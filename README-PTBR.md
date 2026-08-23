# Hermes Agent - Suporte a Português do Brasil (pt-BR)

## 📋 Visão Geral do Projeto

**Status:** Em Desenvolvimento Ativo  
**Versão Alvo:** v1.0.0  
**Data de Início:** 2026-08-22  
**Líder do Projeto:** LuisCard (Studio CodeAI)  
**Contribuidores:** Comunidade Hermes Agent  

---

## 🎯 Objetivo Principal

Adicionar suporte **nativo** ao **Português do Brasil (pt-BR)** ao Hermes Agent, incluindo:

1. ✅ **Catálogo de Tradução Completo** - `locales/pt-br.yaml` (456+ strings)
2. ✅ **Seletor de Idioma no Frontend** - Integração Desktop e TUI
3. ✅ **Documentação Local** - README e HANDOFF profissionais
4. ✅ **Testes de Paridade** - Garantia de qualidade
5. ✅ **Contribuição à Comunidade** - PR para o repositório oficial

---

## 📁 Estrutura do Projeto

```
hermes-agent/
├── README-PTBR.md                    # Este documento
├── HANDOFF.md                       # Documentação de handoff
├── PLAN-PTBR.md                     # Plano detalhado de execução
├── locales/
│   └── pt-br.yaml                   # Catálogo de tradução (NOVO)
├── agent/
│   └── i18n.py                      # Atualizar: SUPPORTED_LANGUAGES + aliases
├── tests/agent/
│   └── test_i18n.py                 # Atualizar: testes pt-br
└── apps/desktop/src/i18n/locales/
    └── pt-br.ts                     # Frontend Desktop (NOVO)
```

---

## 🚀 Escopo do Trabalho

### ✅ Incluído (IN SCOPE)

| Item | Descrição | Prioridade | Status |
|------|-----------|------------|--------|
| 1.0 | Criar `locales/pt-br.yaml` | Alta | ⏳ Pendente |
| 1.1 | Traduzir todas as 456 strings do `en.yaml` | Alta | ⏳ Pendente |
| 1.2 | Manter todos os placeholders `{variável}` | Alta | ⏳ Pendente |
| 2.0 | Atualizar `agent/i18n.py` | Alta | ⏳ Pendente |
| 2.1 | Adicionar `"pt-br"` a `SUPPORTED_LANGUAGES` | Alta | ⏳ Pendente |
| 2.2 | Adicionar aliases `"pt-br", "pt_br", "ptbr"` | Alta | ⏳ Pendente |
| 3.0 | Atualizar testes | Média | ⏳ Pendente |
| 3.1 | Adicionar `pt-br` a `test_i18n.py` | Média | ⏳ Pendente |
| 4.0 | Frontend Desktop | Média | ⏳ Pendente |
| 4.1 | Criar `apps/desktop/src/i18n/locales/pt-br.ts` | Média | ⏳ Pendente |
| 5.0 | Documentação | Alta | 🟢 Em Andamento |
| 5.1 | Criar `README-PTBR.md` | Alta | 🟢 Em Andamento |
| 5.2 | Criar `HANDOFF.md` | Alta | ⏳ Pendente |
| 6.0 | Commit & Push | Média | ⏳ Pendente |
| 7.0 | Contribuição à Comunidade | Média | ⏳ Pendente |

### ❌ Excluído (OUT OF SCOPE)

- Tradução de arquivos Markdown (documentação do site)
- Tradução de strings dinâmicas (geradas por IA)
- Modificação da estrutura do i18n (apenas adição)
- Suporte a outros dialetos portugueses (apenas pt-BR)

---

## 📖 Referências e Fontes

### 📄 Arquivos Base

| Arquivo | Linhas | Descrição |
|---------|--------|-----------|
| `locales/en.yaml` | 456 | Catálogo fonte (inglês) |
| `locales/pt.yaml` | 443 | Português Europeu (PT-PT) - NÃO sobrescrever |
| `agent/i18n.py` | 43-46 | `SUPPORTED_LANGUAGES` - Adicionar `"pt-br"` |
| `agent/i18n.py` | 74-77 | `_LANGUAGE_ALIASES` - Adicionar aliases pt-br |

### 🎯 Padrões de Tradução

1. **Manter placeholders**: Todos os `{variável}`, `%s`, `%d` devem ser preservados
2. **Consistência com PT-PT**: Usar como referência, mas adaptar para pt-BR
3. **Terminologia técnica**: Manter termos em inglês (ex: "token", "model", "API")
4. **Formato**: Seguir exatamente a estrutura YAML do `en.yaml`

### 🔗 Links Úteis

- [Repositório Oficial Hermes Agent](https://github.com/NousResearch/hermes-agent)
- [Documentação Oficial](https://github.com/NousResearch/hermes-agent/wiki)
- [Guia de Contribuição](https://github.com/NousResearch/hermes-agent/blob/main/CONTRIBUTING.md)

---

## 🛠️ Ferramentas Utilizadas

| Ferramenta | Versão | Uso |
|------------|--------|-----|
| Python | 3.11+ | Execução e validação |
| YAML Lint | - | Validação de sintaxe YAML |
| Git | 2.x | Controle de versão |
| VS Code | - | Editor de código |
| Mistral Vibe | - | Assistente de desenvolvimento |

---

## 📝 Convenções de Código

### 📁 Nomeação de Arquivos

- **pt-BR**: Usar hífen (`pt-br.yaml`, `pt-br.ts`)
- **Consistência**: Seguir o padrão existente (`pt.yaml` para PT-PT)

### 📝 Formato YAML

```yaml
# Correto
key: "Valor traduzido"
key_with_placeholder: "Valor {variável} traduzido"

# Incorreto
key: 'Valor traduzido'  # Usar aspas duplas
key: Valor traduzido    # Sem aspas para strings com espaços
```

### 🧪 Testes

- Todos os testes de paridade devem passar
- Novo teste específico para pt-BR
- Validação de todos os placeholders

---

## 🎨 Terminologia pt-BR

### ✅ Termos a Usar

| Inglês | pt-BR | Notas |
|--------|------|-------|
| model | modelo | Singular |
| models | modelos | Plural |
| token | token | Manter em inglês |
| tokens | tokens | Manter em inglês |
| API | API | Manter sigla |
| chat | chat | Manter em inglês |
| session | sessão | Traduzir |
| message | mensagem | Traduzir |
| user | usuário | Traduzir |
| agent | agente | Traduzir |
| memory | memória | Traduzir |
| skill | skill | Manter em inglês |
| tool | ferramenta | Traduzir |

### ⚠️ Termos a Evitar

- "português" → Usar "Português do Brasil" ou "pt-BR"
- "brasileiro" → Usar "Português do Brasil"
- "BR" sozinho → Usar "pt-BR" para clareza

---

## 📊 Métricas de Qualidade

### ✅ Critérios de Aceitação

- [ ] Todas as 456 strings traduzidas
- [ ] Todos os placeholders preservados
- [ ] Sintaxe YAML válida
- [ ] Testes de paridade passando
- [ ] Integração com seletor de idioma
- [ ] Documentação completa

### 📈 Cobertura

| Área | Cobertura Alvo | Status |
|------|----------------|--------|
| Catálogo de Tradução | 100% | 0% |
| Testes Unitários | 100% | 0% |
| Documentação | 100% | 50% |

---

## 🤝 Contribuição à Comunidade

### 📦 Entregáveis para PR

1. **Arquivos Novos**:
   - `locales/pt-br.yaml`
   - `apps/desktop/src/i18n/locales/pt-br.ts`
   - `README-PTBR.md` (opcional - documentação local)
   - `HANDOFF.md` (opcional - handoff)

2. **Arquivos Modificados**:
   - `agent/i18n.py` (+2 linhas)
   - `tests/agent/test_i18n.py` (+1 teste)

3. **Documentação Opcional**:
   - Atualização do `CONTRIBUTING.md` (se aplicável)
   - Atualização do `README.md` (menção ao pt-BR)

### 📝 Mensagem do Commit

```
feat(i18n): add Portuguese (Brazil) pt-BR language support

- Add locales/pt-br.yaml with complete translation (456 strings)
- Add pt-br to SUPPORTED_LANGUAGES and _LANGUAGE_ALIASES
- Add pt-br tests to test_i18n.py
- Add desktop frontend locale file (pt-br.ts)
- Maintain all existing placeholders and formatting

Co-authored-by: LuisCard <luis.cardoso@studio-codeai.com>
Generated by Mistral Vibe.
```

### 🏷️ Labels Sugeridos

- `enhancement`
- `i18n`
- `localization`
- `pt-br`
- `documentation`

---

## 📅 Cronograma

| Fase | Duração | Data Início | Data Fim | Status |
|------|---------|-------------|----------|--------|
| Planejamento | 1 dia | 2026-08-22 | 2026-08-22 | ✅ Concluído |
| Documentação | 1 dia | 2026-08-22 | 2026-08-22 | 🟢 Em Andamento |
| Tradução | 3 dias | 2026-08-22 | 2026-08-25 | ⏳ Pendente |
| Integração | 1 dia | 2026-08-25 | 2026-08-26 | ⏳ Pendente |
| Testes | 1 dia | 2026-08-26 | 2026-08-27 | ⏳ Pendente |
| Revisão | 1 dia | 2026-08-27 | 2026-08-28 | ⏳ Pendente |
| PR & Contribuição | 1 dia | 2026-08-28 | 2026-08-29 | ⏳ Pendente |

---

## 🎯 Próximos Passos

1. **Finalizar Documentação**
   - [x] Criar README-PTBR.md
   - [ ] Criar HANDOFF.md

2. **Criar Catálogo de Tradução**
   - [ ] Analisar `locales/en.yaml`
   - [ ] Criar `locales/pt-br.yaml`
   - [ ] Traduzir todas as strings
   - [ ] Validar placeholders

3. **Atualizar Código**
   - [ ] Atualizar `agent/i18n.py`
   - [ ] Criar `apps/desktop/src/i18n/locales/pt-br.ts`
   - [ ] Atualizar testes

4. **Testar e Validar**
   - [ ] Executar testes de paridade
   - [ ] Validar sintaxe YAML
   - [ ] Testar seletor de idioma

5. **Commit e Contribuição**
   - [ ] Fazer commit com mensagem clara
   - [ ] Fazer push para branch dedicada
   - [ ] Criar PR para repositório oficial

---

## 📞 Contatos

| Nome | Função | Email | GitHub |
|------|--------|-------|-------|
| LuisCard | Líder do Projeto | luis.cardoso@studio-codeai.com | @LuisCard |

---

## 📃 Licença

Este projeto segue a mesma licença do Hermes Agent: **MIT License**

---

## 🙏 Agradecimentos

- À comunidade **Hermes Agent** pela criação do projeto
- À **Nous Research** pelo desenvolvimento contínuo
- Ao **Studio CodeAI** pelo suporte e infraestrutura

---

**Documento criado em:** 2026-08-22  
**Última atualização:** 2026-08-22  
**Versão:** 1.0.0-draft  

---

*"O futuro é construído por aqueles que ousam sonhar e executar."*  
*- Studio CodeAI*
