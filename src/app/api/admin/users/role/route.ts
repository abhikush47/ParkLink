import { NextRequest, NextResponse } from "next/server";
import { createClientServer, createAdminClient } from "@/lib/supabase/server";

export async function POST(request: NextRequest) {
  try {
    const supabase = await createClientServer();
    const {
      data: { user },
    } = await supabase.auth.getUser();

    if (!user) {
      return NextResponse.json(
        { success: false, error: "UNAUTHORIZED", message: "Not signed in" },
        { status: 401 }
      );
    }

    const { data: callerProfile } = await supabase
      .from("profiles")
      .select("role")
      .eq("id", user.id)
      .single();

    if (!callerProfile || callerProfile.role !== "admin") {
      return NextResponse.json(
        { success: false, error: "FORBIDDEN", message: "Only administrators can change user roles" },
        { status: 403 }
      );
    }

    const { targetUserId, newRole } = await request.json();

    if (!targetUserId || (newRole !== "admin" && newRole !== "user")) {
      return NextResponse.json(
        { success: false, error: "BAD_REQUEST", message: "Invalid targetUserId or newRole" },
        { status: 400 }
      );
    }

    const supabaseAdmin = createAdminClient();
    if (!supabaseAdmin) {
      return NextResponse.json(
        { success: false, error: "CONFIG_ERROR", message: "Supabase Service Role Key is not configured" },
        { status: 500 }
      );
    }

    const { error: updateError } = await supabaseAdmin
      .from("profiles")
      .update({ role: newRole })
      .eq("id", targetUserId);

    if (updateError) {
      return NextResponse.json(
        { success: false, error: "UPDATE_FAILED", message: updateError.message },
        { status: 500 }
      );
    }

    await supabaseAdmin.from("admin_audit_logs").insert({
      admin_id: user.id,
      action: "UPDATE_USER_ROLE",
      target_type: "profile",
      target_id: targetUserId,
      metadata: { new_role: newRole },
    });

    return NextResponse.json({ success: true, role: newRole });
  } catch (err: any) {
    console.error("Admin update role exception:", err);
    return NextResponse.json(
      { success: false, error: "SERVER_ERROR", message: err.message },
      { status: 500 }
    );
  }
}
