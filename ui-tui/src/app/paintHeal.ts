/**
 * Pure helpers for the automatic TUI paint-heal (see useMainApp.ts).
 *
 * Extracted so the env-knob semantics (default cadence, floor, mode
 * parsing) are unit-testable without mounting the Ink tree. The heal
 * itself is a resize-grade repaint on a timer that keeps pace with
 * terminal paint decay and clears corruption from foreign writes to the
 * shared TTY (live shell notifications: compression notices, rate-limit
 * warnings, connect-failure banners, delegated-task feedback).
 */

/** Default heal cadence in milliseconds. */
export const HEAL_INTERVAL_DEFAULT_MS = 20_000

/** Lower bound: never heal faster than this, even if the env asks. */
export const HEAL_INTERVAL_FLOOR_MS = 2_000

export type HealMode = 'redraw' | 'hardreset' | 'off'

/**
 * Resolve the heal cadence from HERMES_TUI_HEAL_INTERVAL_MS. Unset,
 * non-numeric, and sub-floor values all clamp to a safe cadence: the
 * default when unset/garbage, the floor when a too-small number is given.
 */
export const resolveHealIntervalMs = (raw: string | undefined): number => {
  const parsed = parseInt(raw ?? String(HEAL_INTERVAL_DEFAULT_MS), 10)
  const wanted = Number.isNaN(parsed) ? HEAL_INTERVAL_DEFAULT_MS : parsed

  return Math.max(HEAL_INTERVAL_FLOOR_MS, wanted)
}

/**
 * Resolve the heal mode from HERMES_TUI_HEAL_MODE. 'redraw' (default) is
 * the tmux-scroll-safe in-place repaint; 'hardreset' is the strong
 * ?1049h buffer swap; 'off' disables the automatic heal (the manual
 * Ctrl+L / Ctrl+T / slash commands still work). Unknown values fall back
 * to 'redraw'.
 */
export const resolveHealMode = (raw: string | undefined): HealMode => {
  const mode = (raw ?? 'redraw').trim().toLowerCase()

  if (mode === 'off' || mode === 'hardreset') {
    return mode
  }

  return 'redraw'
}
