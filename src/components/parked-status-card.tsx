"use client";

import React, { useState } from "react";
import { MapPin, Check, X, Loader2 } from "lucide-react";
import { createClient } from "@/lib/supabase/client";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { useToast } from "@/components/ui/toast";

interface ParkedStatusCardProps {
  vehicleId: string;
  registrationNumber: string;
  initialNote?: string | null;
}

const PRESETS = [
  "In class — back soon",
  "In office meeting",
  "Parked temporarily (5 min)",
  "Call/Alert if blocking",
];

export function ParkedStatusCard({
  vehicleId,
  registrationNumber,
  initialNote,
}: ParkedStatusCardProps) {
  const toast = useToast();
  const [note, setNote] = useState(initialNote || "");
  const [saving, setSaving] = useState(false);

  const saveNote = async (newNote: string) => {
    setSaving(true);
    try {
      const supabase = createClient();
      const { error } = await supabase
        .from("vehicles")
        .update({ parking_location: newNote.trim() || null })
        .eq("id", vehicleId);

      if (error) throw error;
      setNote(newNote);
      toast.success(
        newNote.trim()
          ? `Parked note updated for ${registrationNumber}`
          : `Parked note cleared for ${registrationNumber}`
      );
    } catch (err: any) {
      toast.error(err.message || "Failed to update parked note");
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="p-4 rounded-xl border border-border bg-card space-y-3">
      <div className="flex items-center justify-between gap-2">
        <div className="flex items-center gap-2">
          <MapPin className="h-4 w-4 text-emerald-500" />
          <span className="text-sm font-semibold">
            Temporary Parked Status ({registrationNumber})
          </span>
        </div>
        {note.trim() && (
          <Button
            size="sm"
            variant="ghost"
            onClick={() => saveNote("")}
            disabled={saving}
            className="h-7 px-2 text-xs text-muted-foreground hover:text-foreground"
          >
            <X className="h-3.5 w-3.5 mr-1" /> Clear
          </Button>
        )}
      </div>

      <div className="flex flex-wrap gap-1.5">
        {PRESETS.map((preset) => (
          <button
            key={preset}
            type="button"
            disabled={saving}
            onClick={() => saveNote(preset)}
            className={`text-[11px] px-2.5 py-1 rounded-full border transition-colors ${
              note === preset
                ? "bg-emerald-600 text-white border-emerald-600"
                : "bg-muted/50 text-muted-foreground border-border hover:bg-muted"
            }`}
          >
            {preset}
          </button>
        ))}
      </div>

      <div className="flex items-center gap-2">
        <Input
          value={note}
          onChange={(e) => setNote(e.target.value)}
          placeholder="e.g. Basement B2, Bay 14 or In Lab 302 until 4 PM"
          className="text-xs h-9"
        />
        <Button
          size="sm"
          onClick={() => saveNote(note)}
          disabled={saving}
          className="h-9 px-3 text-xs shrink-0"
        >
          {saving ? <Loader2 className="h-3.5 w-3.5 animate-spin" /> : <Check className="h-3.5 w-3.5 mr-1" />}
          Save
        </Button>
      </div>
    </div>
  );
}
