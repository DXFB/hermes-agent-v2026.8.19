import { describe, expect, it } from 'vitest'

import {
  HEAL_INTERVAL_DEFAULT_MS,
  HEAL_INTERVAL_FLOOR_MS,
  resolveHealIntervalMs,
  resolveHealMode
} from '../app/paintHeal.js'

describe('resolveHealIntervalMs', () => {
  it('defaults to 20000ms when unset', () => {
    expect(resolveHealIntervalMs(undefined)).toBe(HEAL_INTERVAL_DEFAULT_MS)
    expect(HEAL_INTERVAL_DEFAULT_MS).toBe(20_000)
  })

  it('honours a valid override', () => {
    expect(resolveHealIntervalMs('5000')).toBe(5_000)
    expect(resolveHealIntervalMs('60000')).toBe(60_000)
  })

  it('clamps a too-small value up to the 2000ms floor', () => {
    expect(resolveHealIntervalMs('500')).toBe(HEAL_INTERVAL_FLOOR_MS)
    expect(resolveHealIntervalMs('0')).toBe(HEAL_INTERVAL_FLOOR_MS)
    expect(HEAL_INTERVAL_FLOOR_MS).toBe(2_000)
  })

  it('falls back to the default on non-numeric input', () => {
    expect(resolveHealIntervalMs('nope')).toBe(HEAL_INTERVAL_DEFAULT_MS)
    expect(resolveHealIntervalMs('')).toBe(HEAL_INTERVAL_DEFAULT_MS)
  })
})

describe('resolveHealMode', () => {
  it('defaults to redraw when unset', () => {
    expect(resolveHealMode(undefined)).toBe('redraw')
  })

  it('recognises hardreset and off', () => {
    expect(resolveHealMode('hardreset')).toBe('hardreset')
    expect(resolveHealMode('off')).toBe('off')
  })

  it('is case- and whitespace-insensitive', () => {
    expect(resolveHealMode('  HardReset ')).toBe('hardreset')
    expect(resolveHealMode('OFF')).toBe('off')
  })

  it('falls back to redraw on an unknown mode', () => {
    expect(resolveHealMode('sparkle')).toBe('redraw')
  })
})
