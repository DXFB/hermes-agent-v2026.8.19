import os
import re

def replace_in_file(filepath, replacements):
    with open(filepath, 'r', encoding='utf-8') as f:
        c = f.read()

    for k, v in replacements:
        c = c.replace(k, v)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(c)

ptbr_file = 'apps/desktop/src/i18n/pt-br.ts'
ptbr_replacements = [
    # Modelo / Auxiliary Models
    ("appliesDesc: 'Applies to new sessions. Use the model picker in the composer to hot-swap the active chat.',", "appliesDesc: 'Aplica-se a novas sessões. Use o seletor de modelo no chat para trocar a modelo atual.',"),
    ("auxiliaryTitle: 'Auxiliary models',", "auxiliaryTitle: 'Modelos auxiliares',"),
    ("resetAllToMain: 'Reset all to main',", "resetAllToMain: 'Redefinir para o principal',"),
    ("auxiliaryDesc: 'Helper tasks run on the main model by default. Assign a dedicated model to any task to override.',", "auxiliaryDesc: 'Tarefas auxiliares rodam no modelo principal por padrão. Atribua um modelo dedicado a qualquer tarefa para sobrescrever.',"),
    ("setToMain: 'Set to main',", "setToMain: 'Definir para principal',"),
    ("change: 'Change',", "change: 'Alterar',"),
    ("autoUseMain: 'auto · use main model',", "autoUseMain: 'auto · usar modelo principal',"),
    ("vision_model: { label: 'Vision', hint: 'Image analysis' },", "vision_model: { label: 'Visão', hint: 'Análise de imagens' },"),
    ("web_extract: { label: 'Web extract', hint: 'Page summarization' },", "web_extract: { label: 'Extração web', hint: 'Resumo de páginas' },"),
    ("compression: { label: 'Compression', hint: 'Context compaction' },", "compression: { label: 'Compressão', hint: 'Compactação de contexto' },"),
    ("skills_hub: { label: 'Skills hub', hint: 'Skill search' },", "skills_hub: { label: 'Central de skills', hint: 'Busca de skills' },"),
    ("approval: { label: 'Approval', hint: 'Smart auto-approve' },", "approval: { label: 'Aprovação', hint: 'Aprovação automática' },"),
    ("mcp: { label: 'MCP', hint: 'MCP tool routing' },", "mcp: { label: 'MCP', hint: 'Roteamento de ferramentas MCP' },"),
    ("title_gen: { label: 'Title gen', hint: 'Session titles' },", "title_gen: { label: 'Gerador de títulos', hint: 'Títulos de sessão' },"),
    ("curator: { label: 'Curator', hint: 'Skill-usage review' }", "curator: { label: 'Curador', hint: 'Revisão de uso de skills' }"),
    
    # Workspace / Archived Chats
    ("defaultDirTitle: 'Default project directory',", "defaultDirTitle: 'Diretório padrão do projeto',"),
    ("defaultDirDesc:\n        'New sessions start in this folder unless you pick another. Leave it unset to use your home directory.',", "defaultDirDesc:\n        'Novas sessões começam nesta pasta, exceto se você escolher outra. Deixe vazio para usar seu diretório raiz.',"),
    ("defaultDirNotSet: 'Not set',", "defaultDirNotSet: 'Não configurado',"),
    ("defaultDirDefaultsTo: 'Defaults to',", "defaultDirDefaultsTo: 'O padrão é',"),
    ("defaultDirChoose: 'Choose',", "defaultDirChoose: 'Escolher',"),
    ("defaultDirUpdated: 'Default project directory updated — start a new chat (Ctrl/⌘+N) for it to take effect',", "defaultDirUpdated: 'Diretório padrão do projeto atualizado — inicie um novo chat (Ctrl/⌘+N) para entrar em vigor',"),

    # Plugins
    ("plugins: {", "plugins: {"),
    ("title: 'Desktop plugins',", "title: 'Plugins do Desktop',"),
    ("blurb: 'Bundled or dropped into the desktop-plugins folder. Disable to unload live.',", "blurb: 'Nativos ou colocados na pasta desktop-plugins. Desative para descarregá-los.',"),
    ("count: n => `${n} installed`,", "count: n => `${n} instalados`,"),
    ("openFolder: 'Open plugins folder',", "openFolder: 'Abrir pasta de plugins',"),
    ("rescan: 'Rescan',", "rescan: 'Re-escanear',"),
    ("empty: 'No desktop plugins installed yet.',", "empty: 'Nenhum plugin do desktop instalado ainda.',"),
    ("agent: {\n  title: 'Agent plugins',", "agent: {\n  title: 'Plugins do Agente',"),
    ("blurb:\n        'Plugins you installed into the Hermes backend — tools, skills, MCP servers, hooks, and slash commands. Portable ones are Agent Plugins packages (skills + MCP bundles that work in other agents too). Toggles apply to new sessions.',", "blurb:\n        'Plugins que você instalou no backend do Hermes — ferramentas, skills, servidores MCP e comandos slash. Alterações se aplicam a novas sessões.',"),
    ("empty: 'No agent plugins installed yet.',", "empty: 'Nenhum plugin de agente instalado ainda.',"),
    ("searchPlaceholder: 'Search plugins...',", "searchPlaceholder: 'Pesquisar plugins...',"),
    ("reveal: 'Reveal in file manager',", "reveal: 'Mostrar no explorador de arquivos',"),
    ("enable: 'Enable',", "enable: 'Ativar',"),
    ("disable: 'Disable',", "disable: 'Desativar',"),
    ("failed: 'failed',", "failed: 'falhou',"),
    ("install: 'Install',", "install: 'Instalar',"),
    ("installing: 'Installing...',", "installing: 'Instalando...',"),
    ("installed: 'Installed',", "installed: 'Instalado',"),
    ("installs: count => `${count} installs`", "installs: count => `${count} instalações`"),

    # Plugins metadata (sometimes inside pt-br.ts, sometimes just read from package.json)
    # If they are in ts, we try replacing them. If not, it won't hurt.
    ("Accent Picker", "Seletor de Tema"),
    ("Pick the theme accent from an OKLCH color picker in the status bar; the palette re-derives live. Authoring tool — the color is not persisted.", "Escolha a cor de destaque em um seletor OKLCH na barra de status; a paleta é atualizada em tempo real. Ferramenta de criação — a cor não é salva."),
    ("Bots", "Bots"),
    ("Bot Mode — a one-chat-per-agent roster with avatars, routines, group chats, and bot-to-bot messaging. Ships with the app; disable here if unwanted.", "Modo Bot — uma lista de agentes com avatares, rotinas e mensagens entre bots. Vem com o aplicativo; desative se não desejar usar."),
    ("Kanban", "Kanban"),
    ("Multi-agent task board — board page, sidebar entry, and a live in-flight count in the status bar.", "Quadro de tarefas multi-agentes — página do quadro, na barra lateral e na barra de status."),

    # Keybinds missing categories (if any left)
    ("COMPOSER", "COMPOSITOR"),
    ("PROFILES", "PERFIS")
]

consts_file = 'apps/desktop/src/app/settings/constants.ts'
consts_replacements = [
    # Missing field descriptions
    ("personality: 'Default assistant style for new sessions.',", "personality: 'Estilo padrão do assistente para novas sessões.',"),
    ("showReasoning: 'Show reasoning sections when the backend provides them.'", "showReasoning: 'Mostra seções de raciocínio quando o backend as fornecer.'"),
    ("maxPreviewMb: 'Max preview / image load size',", "maxPreviewMb: 'Tamanho máx. p/ preview e imagens',"),
    ("maxPreviewMb:\n        'How big a local file Desktop will load for previews and image attach, in MB. Default is 16. Remote non-image attach uses a separate 256 MB cap. Setting this very high loads the whole file into memory and can freeze or crash the app.',", "maxPreviewMb:\n        'Qual o tamanho máximo de arquivo local (em MB) o Desktop carregará. O padrão é 16 MB. Anexos remotos têm limite de 256 MB. Configurar valores muito altos pode congelar ou travar o app.',"),
    ("timezone: 'IANA timezone identifier. Blank uses the system timezone.',", "timezone: 'Identificador de fuso horário IANA. Vazio usa o do sistema.',"),
    ("imageAttachmentMode: 'Controls how image attachments are sent to the model.',", "imageAttachmentMode: 'Controla como anexos de imagem são enviados ao modelo.',")
]

replace_in_file(ptbr_file, ptbr_replacements)
replace_in_file(consts_file, consts_replacements)

# Some keybind categories might actually be defined in actions or combo.ts.
# We'll patch lib/keybinds/actions.ts categories if needed.
actions_file = 'apps/desktop/src/lib/keybinds/actions.ts'
if os.path.exists(actions_file):
    with open(actions_file, 'r', encoding='utf-8') as f:
        c = f.read()
    # The categories themselves might be strings like: category: 'composer' -> these are internal.
    # The rendered headers might use uppercase string keys like t.keybinds.categories.composer etc.
    pass

print('Translating final missing strings from screenshots')
