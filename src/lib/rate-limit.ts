const cooldownMap = new Map<string, number>();

const COOLDOWN_MS = 2 * 60 * 1000; // 2 minutes

/**
 * Checks if a client IP is within the 2-minute cooldown for a given vehicle/action.
 * Returns { allowed: true } or { allowed: false, retryAfterSeconds }.
 */
export function checkCooldown(ip: string, key: string): { allowed: boolean; retryAfterSeconds?: number } {
  const now = Date.now();
  const compositeKey = `${ip}:${key}`;
  const lastTime = cooldownMap.get(compositeKey);

  if (lastTime && now - lastTime < COOLDOWN_MS) {
    const retryAfterSeconds = Math.ceil((COOLDOWN_MS - (now - lastTime)) / 1000);
    return { allowed: false, retryAfterSeconds };
  }

  cooldownMap.set(compositeKey, now);

  // Periodic cleanup to prevent unbounded memory growth
  if (cooldownMap.size > 5000) {
    for (const [k, ts] of cooldownMap.entries()) {
      if (now - ts > COOLDOWN_MS) {
        cooldownMap.delete(k);
      }
    }
  }

  return { allowed: true };
}
