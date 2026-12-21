import * as webpush from "web-push";
import { createAdminClient } from "@/lib/supabase/server";

const VAPID_PUBLIC = (process.env.NEXT_PUBLIC_VAPID_PUBLIC_KEY || "").trim();
const VAPID_PRIVATE = (process.env.VAPID_PRIVATE_KEY || "").trim();

if (VAPID_PUBLIC && VAPID_PRIVATE) {
  webpush.setVapidDetails("mailto:support@parklink.app", VAPID_PUBLIC, VAPID_PRIVATE);
}

export interface WebPushPayload {
  title: string;
  body: string;
  url?: string;
}

/**
 * Sends a Web Push notification to all active browser subscriptions for a user.
 * Silently cleans up expired (410/404) subscriptions.
 */
export async function sendWebPushToUser(userId: string, payload: WebPushPayload) {
  if (!VAPID_PUBLIC || !VAPID_PRIVATE) return { sent: 0 };

  const admin = createAdminClient();
  if (!admin) return { sent: 0 };

  const { data: subs } = await admin
    .from("web_push_subscriptions")
    .select("id, endpoint, p256dh, auth")
    .eq("user_id", userId);

  if (!subs || subs.length === 0) return { sent: 0 };

  let sent = 0;
  const expiredIds: string[] = [];

  await Promise.all(
    subs.map(async (sub) => {
      try {
        await webpush.sendNotification(
          {
            endpoint: sub.endpoint,
            keys: { p256dh: sub.p256dh, auth: sub.auth },
          },
          JSON.stringify(payload),
          {
            urgency: "high",
            TTL: 86400,
          }
        );
        sent++;
      } catch (err: any) {
        console.error("[WebPush Send Error]", err?.statusCode, err?.body || err?.message);
        if (err?.statusCode === 410 || err?.statusCode === 404) {
          expiredIds.push(sub.id);
        }
      }
    })
  );

  if (expiredIds.length > 0) {
    await admin.from("web_push_subscriptions").delete().in("id", expiredIds);
  }

  return { sent };
}
