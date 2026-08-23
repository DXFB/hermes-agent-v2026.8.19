# 📋 PLANO DE IMPLEMENTAÇÃO: Suporte a Português do Brasil (pt-BR) - Hermes Agent

**Status:** ✅ Em Andamento  
**Data de Início:** 22 de Agosto de 2026  
**Versão:** 1.0  
**Autor:** Studio CodeAI  
**Líder Técnico:** LuisCard  

---

## 🎯 OBJETIVO PRINCIPAL

Adicionar suporte nativo completo ao **Português do Brasil (pt-BR)** ao Hermes Agent, incluindo:
- Tradução completa de todos os catálogos de i18n
- Seletor de linguagem no frontend (Desktop e TUI)
- Integração perfeita com o sistema existente
- Contribuição para a comunidade via Pull Request

---

## 📊 ESCOPO DO PROJETO

### ✅ INCLUÍDO
1. Criação do catálogo `locales/pt-br.yaml` com tradução completa
2. Atualização de `agent/i18n.py` para adicionar pt-br
3. Atualização de testes de paridade em `tests/agent/test_i18n.py`
4. Criação de arquivos de internacionalização para frontend Desktop
5. Atualização do seletor de linguagem no Desktop
6. Verificação e atualização do TUI (ui-tui)
7. Criação de documentação local (README-PTBR.md, HANDOFF.md)
8. Commit e push de todas as alterações
9. Preparação de Pull Request para a comunidade

### ❌ EXCLUÍDO
- Tradução de skills individuais (fora de escopo)
- Tradução de documentação do website (fora de escopo)
- Modificações em lógica de negócios (apenas i18n)
- Criação de novos recursos (apenas localização)

---

## 📅 TIMELINE E CRONOGRAMA

| Fase | Tarefa | Responsável | Data Início | Data Término | Status |
|------|--------|-------------|-------------|--------------|--------|
| 1 | Análise do sistema i18n existente | LuisCard | 22/08/2026 | 22/08/2026 | ✅ Concluído |
| 2 | Criação do PLAN-PTBR.md | Studio CodeAI | 22/08/2026 | 22/08/2026 | 🔄 Em Andamento |
| 3 | Criação do README-PTBR.md | Studio CodeAI | 22/08/2026 | 22/08/2026 | ⏳ Pendente |
| 4 | Criação do HANDOFF.md | Studio CodeAI | 22/08/2026 | 22/08/2026 | ⏳ Pendente |
| 5 | Criação do catálogo pt-br.yaml | Studio CodeAI | 22/08/2026 | 22/08/2026 | ⏳ Pendente |
| 6 | Atualização agent/i18n.py | Studio CodeAI | 22/08/2026 | 22/08/2026 | ⏳ Pendente |
| 7 | Atualização tests/agent/test_i18n.py | Studio CodeAI | 22/08/2026 | 22/08/2026 | ⏳ Pendente |
| 8 | Criação apps/desktop/src/i18n/locales/pt-br.ts | Studio CodeAI | 22/08/2026 | 22/08/2026 | ⏳ Pendente |
| 9 | Atualização desktop-slash-commands.ts | Studio CodeAI | 22/08/2026 | 22/08/2026 | ⏳ Pendente |
| 10 | Verificação ui-tui/src/i18n/ | Studio CodeAI | 22/08/2026 | 22/08/2026 | ⏳ Pendente |
| 11 | Testes de validação | LuisCard | 22/08/2026 | 22/08/2026 | ⏳ Pendente |
| 12 | Commit de todas as alterações | LuisCard | 22/08/2026 | 22/08/2026 | ⏳ Pendente |
| 13 | Push para repositório | LuisCard | 22/08/2026 | 22/08/2026 | ⏳ Pendente |
| 14 | Criação de Pull Request | LuisCard | 22/08/2026 | 22/08/2026 | ⏳ Pendente |

---

## 🏗️ ARQUITETURA E ESTRUTURA

### Sistema de i18n Existente
```
hermes-agent/
├── agent/
│   └── i18n.py              # Motor de tradução (SUPPORTED_LANGUAGES, aliases)
└── locales/
    ├── en.yaml             # Catálogo base (fonte da verdade)
    ├── pt.yaml             # Português Europeu (já existe)
    └── pt-br.yaml          # NOVO: Português do Brasil
```

### Frontend Desktop
```
apps/desktop/
└── src/
    └── i18n/
        ├── locales/
        │   ├── en.ts         # Inglês
        │   ├── pt.ts         # Português Europeu
        │   └── pt-br.ts      # NOVO: Português do Brasil
        └── context.tsx      # Contexto de i18n
```

### TUI (Terminal UI)
```
ui-tui/
└── src/
    └── i18n/               # Verificar se existe
```

---

## 📝 DETALHES TÉCNICOS

### 1. Catálogo pt-br.yaml
- **Localização:** `locales/pt-br.yaml`
- **Base:** Traduzir todas as chaves do `en.yaml`
- **Formato:** YAML com chaves aninhadas
- **Placeholders:** Manter todos os placeholders `{variável}`
- **Diferenças pt-BR vs pt-PT:**
  - "Você" vs "Tu"
  - "Seu" vs "Teu"
  - "Comando" vs "Comando" (mesmo)
  - "Sessão" vs "Sessão" (mesmo)
  - Termos técnicos mantidos em inglês quando apropriado

### 2. Atualização agent/i18n.py
```python
# Adicionar pt-br à SUPPORTED_LANGUAGES
SUPPORTED_LANGUAGES: tuple[str, ...] = (
    "en", "zh", "zh-hant", "ja", "de", "es", "fr", "tr", "uk",
    "af", "ko", "it", "ga", "pt", "pt-br", "ru", "hu", "ar",
)

# Adicionar aliases
_LANGUAGE_ALIASES: dict[str, str] = {
    # ... existentes ...
    "portuguese-brazil": "pt-br",
    "brazilian-portuguese": "pt-br",
    "pt-br": "pt-br",
    "brazilian": "pt-br",
    # ... 
}
```

### 3. Atualização tests/agent/test_i18n.py
- Adicionar "pt-br" à lista de línguas testadas
- Garantir que todos os placeholders sejam validados

### 4. Frontend Desktop (TypeScript)
- Criar `apps/desktop/src/i18n/locales/pt-br.ts`
- Adicionar "Português (Brasil)" ao seletor de linguagem
- Atualizar `desktop-slash-commands.ts` se necessário

---

## 🎨 PADRÕES DE TRADUÇÃO PT-BR

### Termos Técnicos (Manter em Inglês)
- Model names: "gpt-4", "claude-3"
- Provider names: "OpenAI", "Anthropic"
- Technical terms: "token", "API", "context window"
- Commands: "/model", "/reset", "/goal"

### Termos em Português
- "Session" → "Sessão"
- "Command" → "Comando"
- "Approved" → "Aprovado"
- "Denied" → "Negado"
- "Agent" → "Agente"
- "Model" → "Modelo"
- "Provider" → "Provedor"
- "Tokens" → "Tokens" (manter)
- "Context" → "Contexto"

### Convenções de Formatação
- Usar aspas duplas para strings: `"Texto"`
- Manter placeholders: `{count}`, `{model}`, `{error}`
- Usar formatação Markdown onde aplicável
- Linhas não devem exceder 120 caracteres

---

## 🧪 TESTES E VALIDAÇÃO

### Testes Unitários
```bash
# Executar testes de i18n
python -m pytest tests/agent/test_i18n.py -v
```

### Validação Manual
1. Configurar `display.language: pt-br` no config.yaml
2. Iniciar Hermes com pt-br
3. Verificar todas as mensagens estáticas
4. Testar seletor de linguagem no Desktop
5. Verificar TUI

### Checklist de Validação
- [ ] Todas as chaves do en.yaml estão presentes em pt-br.yaml
- [ ] Todos os placeholders estão corretos
- [ ] Nenhum texto está truncado
- [ ] Formatação Markdown está correta
- [ ] Seletor de linguagem funciona
- [ ] Troca de idioma funciona sem restart

---

## 📁 ESTRUTURA DE ARQUIVOS

### Novos Arquivos
```
PLAN-PTBR.md                    # Este documento
README-PTBR.md                   # Documentação local
HANDOFF.md                      # Documentação de handoff
locales/pt-br.yaml              # Catálogo de tradução
apps/desktop/src/i18n/locales/pt-br.ts  # Frontend Desktop
```

### Arquivos Modificados
```
agent/i18n.py                   # Adicionar pt-br
tests/agent/test_i18n.py        # Testes de paridade
apps/desktop/src/lib/desktop-slash-commands.ts  # Seletor
```

---

## 🚀 DEPLOYMENT E CONTRIBUIÇÃO

### Processo de Commit
```bash
# Adicionar todos os arquivos
 git add .

# Commit com mensagem descritiva
git commit -m "feat(i18n): add Brazilian Portuguese (pt-BR) language support

- Add complete pt-br.yaml translation catalog
- Update SUPPORTED_LANGUAGES and aliases in agent/i18n.py
- Add pt-br to i18n parity tests
- Add Desktop frontend pt-br translations
- Add documentation files (PLAN-PTBR.md, README-PTBR.md, HANDOFF.md)

Generated by Studio CodeAI
Co-Authored-By: Mistral Vibe <vibe@mistral.ai>"
```

### Processo de Push
```bash
# Push para branch local
git push origin main
```

### Criação de Pull Request
1. Acessar https://github.com/NousResearch/hermes-agent
2. Clicar em "Pull Requests" → "New Pull Request"
3. Selecionar branch `main` como base
4. Selecionar seu fork/branch como compare
5. Preencher título e descrição:
   - **Título:** "feat(i18n): add Brazilian Portuguese (pt-BR) language support"
   - **Descrição:** Incluir link para este PLAN-PTBR.md
6. Adicionar labels: `i18n`, `enhancement`, `portuguese`
7. Solicitar review dos maintainers

---

## 📞 CONTATOS E RESPONSÁVEIS

| Papel | Nome | Email | GitHub |
|-------|------|-------|--------|
| Líder de Projeto | LuisCard | - | @LuisCard |
| Desenvolvedor | Studio CodeAI | - | - |
| Revisor | - | - | - |

---

## 📚 RECURSOS E REFERÊNCIAS

1. [Documentação Oficial Hermes](https://github.com/NousResearch/hermes-agent)
2. [Sistema de i18n do Hermes](agent/i18n.py)
3. [Catálogo Base en.yaml](locales/en.yaml)
4. [Catálogo pt.yaml Existente](locales/pt.yaml)
5. [Testes de i18n](tests/agent/test_i18n.py)

---

## 🎉 CRITÉRIOS DE ACEITAÇÃO

- [ ] Catálogo pt-br.yaml completo e validado
- [ ] Todas as chaves do en.yaml presentes em pt-br.yaml
- [ ] Todos os placeholders corretos
- [ ] agent/i18n.py atualizado
- [ ] Testes de paridade passando
- [ ] Frontend Desktop funcionando
- [ ] TUI verificado (se aplicável)
- [ ] Documentação local completa
- [ ] Commit e push realizados
- [ ] Pull Request criado e submetido

---

## ⚠️ RISCOS E MITIGAÇÕES

| Risco | Probabilidade | Impacto | Mitigação |
|-------|---------------|---------|------------|
| Tradução incorreta | Média | Alto | Revisão manual de todas as tradução |
| Placeholders ausentes | Baixa | Alto | Validação automática via testes |
| Conflito com pt.yaml | Baixa | Médio | Usar código distinto (pt-br) |
| Frontend não funcional | Média | Médio | Testes manuais antes do commit |
| Rejeição do PR | Baixa | Alto | Seguir todas as diretrizes de contribuição |

---

## 📊 MÉTRICAS DE SUCESSO

- **Cobertura de Tradução:** 100% das chaves do en.yaml
- **Testes Passando:** 100% dos testes de i18n
- **Tempo de Implementação:** < 24 horas
- **Tamanho do PR:** < 500 linhas alteradas (excluindo catálogo)
- **Aprovação da Comunidade:** PR merged sem alterações significativas

---

## 🏆 ENTREGÁVEIS

1. ✅ PLAN-PTBR.md (este documento)
2. ⏳ README-PTBR.md
3. ⏳ HANDOFF.md
4. ⏳ locales/pt-br.yaml
5. ⏳ Atualizações em agent/i18n.py
6. ⏳ Atualizações em tests/agent/test_i18n.py
7. ⏳ apps/desktop/src/i18n/locales/pt-br.ts
8. ⏳ Commit e Push
9. ⏳ Pull Request

---

## 📝 NOTAS ADICIONAIS

### Diferenças entre pt-PT e pt-BR
O Português do Brasil tem diferenças significativas do Português Europeu:
- **Pronomes:** "Você" (BR) vs "Tu" (PT)
- **Possessivos:** "Seu" (BR) vs "Teu" (PT)
- **Verbos:** Conjugações diferentes
- **Vocabulário:** Algumas palavras são diferentes

### Decisões de Design
1. **Código de Idioma:** Usar `pt-br` (padrão BCP-47)
2. **Nome de Exibição:** "Português (Brasil)" ou "Brazilian Portuguese"
3. **Fallback:** pt-br → pt → en (cadeia de fallback)
4. **Aliases:** Suportar "portuguese-brazil", "brazilian-portuguese", "pt-br"

### Considerações de Desempenho
- Catálogo será carregado em cache (já implementado em i18n.py)
- Nenhum impacto em performance
- Tamanho adicional: ~10KB

---

## 🔄 HISTÓRICO DE ALTERAÇÕES

| Data | Versão | Autor | Descrição |
|------|--------|-------|-------------|
| 22/08/2026 | 1.0 | Studio CodeAI | Versão inicial do plano |

---

**Próximos Passos:**
1. Criar README-PTBR.md
2. Criar HANDOFF.md
3. Criar catálogo pt-br.yaml
4. Implementar alterações no código
5. Testar e validar
6. Fazer commit, push e PR

---

*Documento gerado por Studio CodeAI para o projeto Hermes Agent - Suporte a pt-BR*