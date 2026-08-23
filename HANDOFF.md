# 📋 HANDOFF DOCUMENT - Hermes Agent pt-BR Localization

**Project:** Hermes Agent - Portuguese (Brazil) Language Support  
**Handoff Type:** Development → QA/Review  
**Created:** 2026-08-22  
**Created By:** LuisCard / Studio CodeAI  
**Version:** 1.0.0  

---

## 📌 Executive Summary

This handoff document captures the complete state of the **Portuguese (Brazil) pt-BR localization** project for Hermes Agent. It serves as a single source of truth for development status, decisions, risks, and next steps.

**Objective:** Add native pt-BR language support to Hermes Agent with full translation catalog, frontend language selector, comprehensive documentation, and community contribution.

**Status:** Development Phase - Documentation Complete, Core Implementation Pending

---

## 🎯 Project Overview

### Business Context

Hermes Agent is an open-source AI agent that runs across CLI, messaging platforms (Telegram, Discord, Slack, etc.), TUI, and Electron desktop app. The project currently supports multiple languages but **lacks Portuguese (Brazil) support**, which is a significant gap for the Brazilian developer community.

### Strategic Importance

- **Market Expansion:** Brazil has one of the largest developer communities in Latin America
- **Community Growth:** Enables Brazilian developers to use Hermes in their native language
- **Competitive Advantage:** First major AI agent with comprehensive pt-BR support
- **Open Source Contribution:** Strengthens the Hermes Agent ecosystem

---

## 📁 Deliverables

### ✅ Completed (100%)

| # | Deliverable | File | Status | Owner | Date |
|---|-------------|------|--------|-------|------|
| 1 | Project Plan | PLAN-PTBR.md | ✅ Complete | LuisCard | 2026-08-22 |
| 2 | Local README | README-PTBR.md | ✅ Complete | LuisCard | 2026-08-22 |
| 3 | Handoff Document | HANDOFF.md | ✅ Complete | LuisCard | 2026-08-22 |

### 🟡 In Progress (0%)

| # | Deliverable | File | Status | Owner | ETA |
|---|-------------|------|--------|-------|-----|
| 4 | Translation Catalog | locales/pt-br.yaml | ⏳ Not Started | LuisCard | 2026-08-25 |
| 5 | i18n Module Update | agent/i18n.py | ⏳ Not Started | LuisCard | 2026-08-25 |
| 6 | Frontend Desktop | apps/desktop/src/i18n/locales/pt-br.ts | ⏳ Not Started | LuisCard | 2026-08-25 |
| 7 | Test Updates | tests/agent/test_i18n.py | ⏳ Not Started | LuisCard | 2026-08-26 |

### ❌ Not Started (0%)

| # | Deliverable | File | Status | Owner | ETA |
|---|-------------|------|--------|-------|-----|
| 8 | Validation & Testing | All tests | ⏳ Not Started | LuisCard | 2026-08-27 |
| 9 | Commit & Push | Git | ⏳ Not Started | LuisCard | 2026-08-28 |
| 10 | Community PR | GitHub | ⏳ Not Started | LuisCard | 2026-08-29 |

---

## 🔧 Technical Architecture

### System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                      Hermes Agent Core                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐       │
│  │   agent/    │    │   locales/  │    │   tools/    │       │
│  │  i18n.py     │◄──►│ pt-br.yaml  │    │  (all)      │       │
│  └──────────────┘    └──────────────┘    └──────────────┘       │
│           ▲                     ▲                               │
│           │                     │                               │
│  ┌──────────────┐    ┌──────────────┐                           │
│  │   CLI        │    │   Gateway   │                           │
│  └──────────────┘    └──────────────┘                           │
│           ▲                     ▲                               │
│  ┌──────────────┐    ┌──────────────┐                           │
│  │   TUI        │    │   Desktop    │                           │
│  └──────────────┘    └──────────────┘                           │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Key Components

#### 1. Translation Catalog (`locales/pt-br.yaml`)

- **Purpose:** Complete Portuguese (Brazil) translations for all UI strings
- **Source:** Based on `locales/en.yaml` (456 strings)
- **Format:** YAML with preserved placeholders
- **Reference:** `locales/pt.yaml` (PT-PT) - Do NOT overwrite

#### 2. i18n Module (`agent/i18n.py`)

**Changes Required:**
```python
# Line 43-46: SUPPORTED_LANGUAGES
SUPPORTED_LANGUAGES = [
    "en",
    "zh",
    "fr",
    "de",
    "es",
    "ja",
    "pt",      # Existing PT-PT
    "pt-br",   # NEW: Portuguese (Brazil)
    # ... others
]

# Line 74-77: _LANGUAGE_ALIASES
_LANGUAGE_ALIASES = {
    "zh-cn": "zh",
    "zh-hans": "zh",
    "zh-hant": "zh-tw",
    "pt-br": "pt-br",    # NEW
    "pt_br": "pt-br",    # NEW
    "ptbr": "pt-br",     # NEW
}
```

#### 3. Frontend Desktop (`apps/desktop/src/i18n/locales/pt-br.ts`)

- **Purpose:** TypeScript locale file for Electron desktop app
- **Format:** Follow existing pattern from `en.ts`, `pt.ts`
- **Structure:** JSON-like object export

#### 4. Test Suite (`tests/agent/test_i18n.py`)

**Changes Required:**
- Add `pt-br` to language parity tests
- Add specific pt-BR validation test
- Verify all placeholders preserved

---

## 📊 Implementation Details

### File Changes Matrix

| File | Action | Lines Changed | Risk Level | Review Required |
|------|--------|---------------|------------|-----------------|
| locales/pt-br.yaml | Create | +456 | Low | No (new file) |
| agent/i18n.py | Modify | +4 | Low | Yes |
| apps/desktop/src/i18n/locales/pt-br.ts | Create | ~+500 | Low | Yes (frontend) |
| tests/agent/test_i18n.py | Modify | +10 | Low | Yes |

**Total:** ~1,000 lines added/modified

### Dependencies

| Dependency | Type | Source | Status |
|------------|------|--------|--------|
| Python 3.11+ | Runtime | System | Required |
| PyYAML | Library | pip | Already in project |
| TypeScript | Build | npm | For desktop only |

**No new dependencies required** - All existing dependencies suffice.

---

## 🎯 Translation Guidelines

### 📝 General Rules

1. **Preserve Placeholders:** All `{variable}`, `%s`, `%d` MUST remain unchanged
2. **Technical Terms:** Keep in English (token, model, API, chat, skill, etc.)
3. **Consistency:** Use PT-PT as reference but adapt to pt-BR conventions
4. **Natural Language:** Translations should sound natural to Brazilian Portuguese speakers

### 🎨 Terminology Mapping

| English | pt-BR | Rationale |
|---------|------|-----------|
| model | modelo | Standard translation |
| models | modelos | Plural form |
| token | token | Technical term - keep English |
| tokens | tokens | Technical term - keep English |
| API | API | Acronym - keep English |
| chat | chat | Technical term - keep English |
| session | sessão | Standard translation |
| message | mensagem | Standard translation |
| user | usuário | Standard translation |
| agent | agente | Standard translation |
| memory | memória | Standard translation |
| skill | skill | Technical term - keep English |
| tool | ferramenta | Standard translation |
| provider | provedor | Standard translation |
| settings | configurações | Standard translation |
| profile | perfil | Standard translation |

### ⚠️ Common Pitfalls

1. **False Friends:**
   - "actual" ≠ "atual" (use "real" or "efetivo")
   - "eventually" ≠ "eventualmente" (use "eventualmente" or "finalmente")
   - "support" ≠ "suporte" (use "suporte" for help, "suportar" for verb)

2. **Grammar Differences:**
   - Use "você" instead of "tu"
   - Use "- do Brasil" suffix for clarity (ex: "Português do Brasil")
   - Prefer " pt-BR" over "BR" alone

3. **Formatting:**
   - Use double quotes for YAML strings
   - Preserve all punctuation and capitalization
   - Match the structure of `en.yaml` exactly

---

## 🧪 Quality Assurance

### Test Plan

#### Unit Tests

1. **Parity Test** (`tests/agent/test_i18n.py`)
   ```python
   def test_pt_br_translation_parity():
       """Verify pt-br has same keys as en.yaml"""
       assert len(LOADERS['pt-br'].data) == len(LOADERS['en'].data)
   ```

2. **Placeholder Test**
   ```python
   def test_pt_br_placeholders_preserved():
       """Verify all placeholders are preserved in pt-br"""
       for key, value in LOADERS['pt-br'].data.items():
           assert '{' not in value or value.count('{') == LOADERS['en'].data[key].count('{')
   ```

3. **Language Detection Test**
   ```python
   def test_pt_br_aliases():
       """Verify pt-br aliases work correctly"""
       assert detect_language("pt-br") == "pt-br"
       assert detect_language("pt_br") == "pt-br"
       assert detect_language("ptbr") == "pt-br"
   ```

#### Integration Tests

1. **CLI Test:** Verify `/language pt-br` command works
2. **Frontend Test:** Verify language selector shows "Português do Brasil"
3. **TUI Test:** Verify pt-BR strings display correctly
4. **Desktop Test:** Verify Electron app switches to pt-BR

#### Manual Tests

1. **Visual Review:** Check all UI strings render correctly
2. **Placeholder Rendering:** Verify dynamic values insert correctly
3. **Fallback Test:** Verify fallback to English for missing strings

### Validation Checklist

- [ ] All 456 strings translated
- [ ] All placeholders preserved
- [ ] YAML syntax valid
- [ ] No missing commas or colons
- [ ] Proper indentation (2 spaces)
- [ ] All quotes are double quotes
- [ ] Language detection works
- [ ] Aliases work correctly
- [ ] Frontend integration works
- [ ] Tests pass

---

## ⚠️ Risks and Mitigations

### 🟢 Low Risk

| Risk | Probability | Impact | Mitigation | Owner |
|------|-------------|--------|------------|-------|
| Translation errors | Medium | Low | Peer review by native speakers | Community |
| Missing strings | Low | Low | Automated parity test | LuisCard |
| YAML syntax errors | Low | Low | YAML lint validation | LuisCard |

### 🟡 Medium Risk

| Risk | Probability | Impact | Mitigation | Owner |
|------|-------------|--------|------------|-------|
| Placeholder mismatch | Medium | Medium | Automated placeholder test | LuisCard |
| Frontend integration issues | Medium | Medium | Follow existing patterns | LuisCard |
| Test failures | Medium | Medium | Comprehensive test suite | LuisCard |

### 🔴 High Risk

| Risk | Probability | Impact | Mitigation | Owner |
|------|-------------|--------|------------|-------|
| Breaking existing i18n | Low | High | Isolated changes, comprehensive testing | LuisCard |
| Merge conflicts | Medium | High | Frequent sync with main | LuisCard |

**Overall Risk Assessment:** 🟢 LOW - Project is well-scoped with clear boundaries

---

## 📞 Stakeholders

### Internal Team

| Name | Role | Email | GitHub | Responsibility |
|------|------|-------|-------|----------------|
| LuisCard | Project Lead | luis.cardoso@studio-codeai.com | @LuisCard | Overall delivery |

### External Stakeholders

| Name/Group | Role | Contact | Expectations |
|------------|------|---------|--------------|
| Hermes Community | Users | Discord #plugins-skills-and-skins | Quality feedback |
| Nous Research | Maintainers | GitHub | PR review |
| Brazilian Dev Community | Target Users | Various | Adoption |

---

## 📅 Timeline

### Milestones

| Milestone | Date | Deliverables | Status |
|-----------|------|--------------|--------|
| M1: Planning | 2026-08-22 | PLAN-PTBR.md, README-PTBR.md, HANDOFF.md | ✅ Complete |
| M2: Translation | 2026-08-25 | locales/pt-br.yaml | ⏳ Not Started |
| M3: Integration | 2026-08-26 | agent/i18n.py, pt-br.ts, test updates | ⏳ Not Started |
| M4: Testing | 2026-08-27 | All tests, manual validation | ⏳ Not Started |
| M5: Delivery | 2026-08-28 | Commit, push, PR preparation | ⏳ Not Started |
| M6: Contribution | 2026-08-29 | GitHub PR, community handoff | ⏳ Not Started |

### Daily Schedule (Aug 22-29)

```
Aug 22 (Fri):
  ✅ Morning: Create PLAN-PTBR.md
  ✅ Afternoon: Create README-PTBR.md
  🟢 Evening: Create HANDOFF.md
  
Aug 23 (Sat):
  ⏳ Full Day: Translation - First 200 strings (locales/pt-br.yaml)
  
Aug 24 (Sun):
  ⏳ Full Day: Translation - Remaining 256 strings
  
Aug 25 (Mon):
  ⏳ Morning: Review and validate translations
  ⏳ Afternoon: Update agent/i18n.py
  ⏳ Evening: Create apps/desktop/src/i18n/locales/pt-br.ts
  
Aug 26 (Tue):
  ⏳ Morning: Update tests/agent/test_i18n.py
  ⏳ Afternoon: Run all tests
  ⏳ Evening: Fix any issues
  
Aug 27 (Wed):
  ⏳ Morning: Manual testing (CLI, TUI, Desktop)
  ⏳ Afternoon: Final validation
  ⏳ Evening: Prepare commit message
  
Aug 28 (Thu):
  ⏳ Morning: Commit changes
  ⏳ Afternoon: Push to feature branch
  ⏳ Evening: Create draft PR
  
Aug 29 (Fri):
  ⏳ Morning: Final PR review
  ⏳ Afternoon: Submit PR to community
  ⏳ Evening: Celebrate! 🎉
```

---

## 📁 File Locations

### Repository Structure

```
hermes-agent/
├── README-PTBR.md                    # Local project documentation
├── HANDOFF.md                       # This document
├── PLAN-PTBR.md                     # Detailed execution plan
├── agent/
│   └── i18n.py                      # Core i18n module (MODIFY)
├── locales/
│   ├── en.yaml                      # Source catalog (REFERENCE)
│   ├── pt.yaml                      # PT-PT catalog (DO NOT MODIFY)
│   └── pt-br.yaml                   # NEW: PT-BR catalog
├── tests/agent/
│   └── test_i18n.py                 # i18n tests (MODIFY)
└── apps/desktop/src/i18n/locales/
    ├── en.ts                        # Reference
    ├── pt.ts                        # PT-PT reference
    └── pt-br.ts                     # NEW: PT-BR frontend
```

### Important Paths

- **Source of Truth:** `locales/en.yaml` (456 strings)
- **Reference Catalog:** `locales/pt.yaml` (443 strings, PT-PT)
- **Core Module:** `agent/i18n.py` (lines 43-46, 74-77)
- **Test File:** `tests/agent/test_i18n.py`
- **Desktop i18n:** `apps/desktop/src/i18n/locales/`

---

## 🔄 Handoff to Next Phase

### To: Development Team (LuisCard)

**Action Items:**
1. ✅ Review this HANDOFF.md
2. ⏳ Start translation of `locales/pt-br.yaml`
3. ⏳ Update `agent/i18n.py`
4. ⏳ Create `apps/desktop/src/i18n/locales/pt-br.ts`
5. ⏳ Update `tests/agent/test_i18n.py`

**Questions for You:**
- [ ] Are all acceptance criteria clear?
- [ ] Do you have access to all required systems?
- [ ] Are there any blockers or concerns?

**Escalation Path:**
1. Check README-PTBR.md for common questions
2. Check PLAN-PTBR.md for detailed procedures
3. Contact LuisCard directly

### To: QA Team (TBD)

**Action Items:**
1. ⏳ Review HANDOFF.md for completeness
2. ⏳ Prepare test environment
3. ⏳ Execute test plan once development complete
4. ⏳ Report any issues found

**Expected Start:** 2026-08-27

### To: Community Maintainers (Nous Research)

**Action Items:**
1. ⏳ Review incoming PR
2. ⏳ Verify translation quality
3. ⏳ Test integration
4. ⏳ Merge if approved

**Expected PR Date:** 2026-08-29

---

## 📝 Sign-off

### Development Lead

**Name:** LuisCard  
**Date:** 2026-08-22  
**Status:** ✅ Approved for Development  
**Comments:** All documentation complete. Ready to begin implementation.

### QA Lead

**Name:** TBD  
**Date:** -  
**Status:** ⏳ Pending  
**Comments:** -

### Product Owner

**Name:** Studio CodeAI  
**Date:** 2026-08-22  
**Status:** ✅ Approved  
**Comments:** Strategic initiative for Brazilian market expansion.

---

## 📚 Appendix

### A. File Templates

#### locales/pt-br.yaml

```yaml
# Example structure - follow en.yaml exactly
welcome: "Bem-vindo ao Hermes Agent!"
welcome_subtitle: "Seu assistente de IA pessoal."
goodbye: "Até logo!"
loading: "Carregando..."
# ... 450+ more strings
```

#### apps/desktop/src/i18n/locales/pt-br.ts

```typescript
// Example structure - follow en.ts pattern
export default {
  translation: {
    common: {
      welcome: "Bem-vindo ao Hermes Agent!",
      // ...
    },
    // ...
  },
};
```

### B. Useful Commands

```bash
# Validate YAML syntax
python -c "import yaml; yaml.safe_load(open('locales/pt-br.yaml'))"

# Run i18n tests
python -m pytest tests/agent/test_i18n.py -v

# Check for placeholder mismatches
grep -n '{' locales/pt-br.yaml | wc -l
grep -n '{' locales/en.yaml | wc -l

# Switch language in CLI
hermes /language pt-br
```

### C. Resources

- [YAML Spec](https://yaml.org/spec/1.2/spec.html)
- [Python i18n Docs](https://docs.python.org/3/library/i18n.html)
- [Hermes Agent Docs](https://github.com/NousResearch/hermes-agent/wiki)

---

## 🎯 Quick Start for New Team Members

If you're joining this project, start here:

1. **Read** README-PTBR.md (project overview)
2. **Read** PLAN-PTBR.md (detailed execution plan)
3. **Read** this HANDOFF.md (current state and next steps)
4. **Check** the todo list for assigned tasks
5. **Ask** questions in the project Discord channel

---

**Document Version:** 1.0.0  
**Last Updated:** 2026-08-22  
**Next Review:** 2026-08-27 (Before Testing Phase)  

---

*"Clarity is the first casualty of complexity. Keep it simple."*  
*- Studio CodeAI Development Philosophy*
