import { NextResponse } from "next/server";
import { createClientServer } from "@/lib/supabase/server";
import { sendWebPushToUser } from "@/lib/web-push";

export async function POST() {
  try {
    const supabase = await createClientServer();
    const {
      data: { user },
      error: authErr,
    } = await supabase.auth.getUser();

    if (authErr || !user) {
      return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
    }

    const result = await sendWebPushToUser(user.id, {
      title: "ParkLink Test Notification",
      body: "Web Push is working on this device!",
      url: "/dashboard/settings",
    });

    return NextResponse.json({ success: true, sent: result.sent });
  } catch (err: any) {
    return NextResponse.json({ error: err.message || "Failed to send test push" }, { status: 500 });
  }
}
