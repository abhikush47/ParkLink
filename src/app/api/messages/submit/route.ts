import { NextRequest, NextResponse } from "next/server";
import { createClientServer } from "@/lib/supabase/server";
import { isSupabaseConfigured } from "@/lib/supabase/client";
import { anonymousMessageSubmissionSchema } from "@/lib/validations";
import { dispatchTelegramAnonymousMessage } from "@/lib/telegram";
import { sendWebPushToUser } from "@/lib/web-push";
import { createAdminClient } from "@/lib/supabase/server";
import { checkCooldown } from "@/lib/rate-limit";

export async function POST(request: NextRequest) {
  try {
    const json = await request.json();
    const parsed = anonymousMessageSubmissionSchema.safeParse(json);

    if (!parsed.success) {
      return NextResponse.json(
        { success: false, error: "VALIDATION_FAILED", details: parsed.error.format() },
        { status: 400 }
      );
    }

    const { token, message } = parsed.data;

    if (isSupabaseConfigured) {
      const ip = request.headers.get("x-forwarded-for")?.split(",")[0]?.trim() || "unknown";
      const cooldown = checkCooldown(ip, `msg:${token}`);
      if (!cooldown.allowed) {
        return NextResponse.json(
          {
            success: false,
            error: "RATE_LIMITED",
            message: `Please wait ${cooldown.retryAfterSeconds}s before sending another message for this vehicle.`,
          },
          { status: 429 }
        );
      }
      const userAgent = request.headers.get("user-agent") || "unknown";
      const salt = new Date().toISOString().slice(0, 10);
      const sessionHash = Buffer.from(`${ip}-${userAgent}-${salt}`).toString("base64").slice(0, 24);

      const supabase = await createClientServer();
      const { data, error } = await supabase.rpc("submit_anonymous_message", {
        p_token: token,
        p_message: message,
        p_sender_session_hash: sessionHash,
      });

      if (error) {
        return NextResponse.json(
          { success: false, error: "DB_ERROR", message: error.message },
          { status: 500 }
        );
      }

      if (!data.success) {
        const statusCode = data.error === "RATE_LIMITED" ? 429 : 400;
        return NextResponse.json(data, { status: statusCode });
      }

      // Dispatch Telegram Anonymous Message notification instantly
      if (data.message_id) {
        try {
          await dispatchTelegramAnonymousMessage(data.message_id);

          const admin = createAdminClient();
          if (admin) {
            const { data: msgRow } = await admin
              .from("messages")
              .select("message_text, vehicle:vehicles(owner_id, registration_number)")
              .eq("id", data.message_id)
              .single();
            const v = Array.isArray(msgRow?.vehicle) ? msgRow.vehicle[0] : msgRow?.vehicle;
            if (v?.owner_id) {
              await sendWebPushToUser(v.owner_id, {
                title: `💬 New Message: ${v.registration_number || "Your Vehicle"}`,
                body: msgRow?.message_text || "You received an anonymous message.",
                url: "/dashboard/messages",
              });
            }
          }
        } catch (tgErr) {
          console.error("[Telegram Anonymous Message Dispatch Error]", tgErr);
        }
      }

      return NextResponse.json(data, { status: 200 });
    }

    // Local / demo fallback
    return NextResponse.json({
      success: true,
      message_id: "demo-msg-" + Date.now(),
      message: "Message relayed to owner successfully.",
    });
  } catch (err: any) {
    return NextResponse.json(
      { success: false, error: "SERVER_ERROR", message: err.message },
      { status: 500 }
    );
  }
}
