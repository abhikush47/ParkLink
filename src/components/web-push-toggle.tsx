"use client";

import React, { useEffect, useState } from "react";
import { Bell, BellOff, Loader2 } from "lucide-react";
import { Button } from "@/components/ui/button";
import { useToast } from "@/components/ui/toast";

function urlBase64ToUint8Array(base64String: string) {
  const padding = "=".repeat((4 - (base64String.length % 4)) % 4);
  const base64 = (base64String + padding).replace(/-/g, "+").replace(/_/g, "/");
  const rawData = window.atob(base64);
  const outputArray = new Uint8Array(rawData.length);
  for (let i = 0; i < rawData.length; ++i) {
    outputArray[i] = rawData.charCodeAt(i);
  }
  return outputArray;
}

export function WebPushToggle() {
  const toast = useToast();
  const [supported, setSupported] = useState(false);
  const [isIosNotStandalone, setIsIosNotStandalone] = useState(false);
  const [enabled, setEnabled] = useState(false);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (typeof window === "undefined") return;
    const isIos = /iPad|iPhone|iPod/.test(navigator.userAgent);
    const isStandalone =
      window.matchMedia("(display-mode: standalone)").matches ||
      Boolean((navigator as any).standalone);

    if (isIos && !isStandalone) {
      setIsIosNotStandalone(true);
      return;
    }

    if ("serviceWorker" in navigator && "PushManager" in window) {
      setSupported(true);
      navigator.serviceWorker.register("/sw.js").then((reg) => {
        reg.pushManager.getSubscription().then((sub) => {
          setEnabled(Boolean(sub));
        });
      }).catch(() => {});
    }
  }, []);

  const handleToggle = async () => {
    if (!supported) {
      toast.error("Web Push is not supported in this browser");
      return;
    }

    const vapidKey = process.env.NEXT_PUBLIC_VAPID_PUBLIC_KEY;
    if (!vapidKey) {
      toast.error("VAPID public key is not configured");
      return;
    }

    setLoading(true);
    try {
      const reg = await navigator.serviceWorker.ready;
      if (enabled) {
        const sub = await reg.pushManager.getSubscription();
        if (sub) {
          await fetch("/api/push/subscribe", {
            method: "DELETE",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ endpoint: sub.endpoint }),
          });
          await sub.unsubscribe();
        }
        setEnabled(false);
        toast.info("Browser push notifications disabled");
      } else {
        const permission = await Notification.requestPermission();
        if (permission !== "granted") {
          toast.warning("Please allow notifications in your browser settings");
          return;
        }
        const sub = await reg.pushManager.subscribe({
          userVisibleOnly: true,
          applicationServerKey: urlBase64ToUint8Array(vapidKey),
        });
        const res = await fetch("/api/push/subscribe", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(sub.toJSON()),
        });
        if (!res.ok) {
          const errData = await res.json().catch(() => ({}));
          throw new Error(errData.error || "Failed to save push subscription");
        }
        setEnabled(true);
        toast.success("Browser push notifications enabled!");
      }
    } catch (err: any) {
      const msg = err?.message || "";
      if (msg.toLowerCase().includes("push service error") || err?.name === "AbortError") {
        toast.error(
          "Push service blocked by browser. If using Brave, enable 'Use Google services for push messaging' in brave://settings/privacy, or test in Chrome/Safari.",
          "Browser Push Blocked"
        );
      } else {
        toast.error(msg || "Could not update push notifications");
      }
    } finally {
      setLoading(false);
    }
  };

  if (isIosNotStandalone) {
    return (
      <div className="flex items-start gap-3 p-4 rounded-xl border border-border bg-card">
        <div className="h-9 w-9 rounded-lg bg-emerald-500/10 text-emerald-500 flex items-center justify-center shrink-0">
          <Bell className="h-4 w-4" />
        </div>
        <div>
          <p className="text-sm font-semibold">Enable iOS Push Notifications</p>
          <p className="text-xs text-muted-foreground mt-0.5">
            On iPhone/iPad: tap <strong>Share</strong> ➔ <strong>Add to Home Screen</strong>, open ParkLink from your Home Screen, then tap <strong>Enable Push</strong>.
          </p>
        </div>
      </div>
    );
  }

  if (!supported) return null;

  return (
    <div className="flex items-center justify-between gap-4 p-4 rounded-xl border border-border bg-card">
      <div className="flex items-start gap-3">
        <div className="h-9 w-9 rounded-lg bg-emerald-500/10 text-emerald-500 flex items-center justify-center shrink-0">
          {enabled ? <Bell className="h-4 w-4" /> : <BellOff className="h-4 w-4 text-muted-foreground" />}
        </div>
        <div>
          <p className="text-sm font-semibold">Browser Push Notifications</p>
          <p className="text-xs text-muted-foreground">
            Receive instant native alerts on this device without needing Telegram or WhatsApp.
          </p>
        </div>
      </div>
      <div className="flex items-center gap-2 shrink-0">
        {enabled && (
          <Button
            size="sm"
            variant="ghost"
            onClick={async () => {
              setLoading(true);
              try {
                const res = await fetch("/api/push/test", { method: "POST" });
                const data = await res.json();
                if (!res.ok) throw new Error(data.error || "Test failed");
                toast.success(`Test push sent (${data.sent} device${data.sent === 1 ? "" : "s"})`);
              } catch (e: any) {
                toast.error(e.message || "Could not send test push");
              } finally {
                setLoading(false);
              }
            }}
            disabled={loading}
            className="text-xs"
          >
            Test
          </Button>
        )}
        <Button
          size="sm"
          variant={enabled ? "outline" : "default"}
          onClick={handleToggle}
          disabled={loading}
          className="text-xs"
        >
          {loading && <Loader2 className="h-3.5 w-3.5 mr-1.5 animate-spin" />}
          {enabled ? "Disable" : "Enable Push"}
        </Button>
      </div>
    </div>
  );
}
