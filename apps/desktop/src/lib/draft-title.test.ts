import { describe, expect, it } from 'vitest'
import { deriveDraftTitle } from '@/lib/draft-title'

describe('deriveDraftTitle', () => {
  it('returns text as-is for short content', () => {
    expect(deriveDraftTitle('Hello')).toBe('Hello')
  })

  it('truncates long content', () => {
    const long = 'A'.repeat(200)
    const result = deriveDraftTitle(long)
    expect(result.length).toBeLessThanOrEqual(80)
  })

  it('handles empty string', () => {
    expect(deriveDraftTitle('')).toBeTruthy()
  })

  it('strips newlines', () => {
    const result = deriveDraftTitle('line1 line2')
    expect(result).not.toContain('\n')
  })
})
