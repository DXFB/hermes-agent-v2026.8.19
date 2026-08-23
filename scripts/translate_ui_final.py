import os

def replace_in_file(filepath, replacements):
    with open(filepath, 'r', encoding='utf-8') as f:
        c = f.read()

    for k, v in replacements:
        c = c.replace(k, v)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(c)

# --- pt-br.ts REPLACEMENTS ---
ptbr_file = 'apps/desktop/src/i18n/pt-br.ts'
ptbr_replacements = [
    # Sidebar
    ("apiKeys: 'Tools & Keys',", "apiKeys: 'Ferramentas & Chaves',"),
    ("keybinds: 'Keyboard Shortcuts',", "keybinds: 'Atalhos de Teclado',"),
    ("keysTools: 'Tools',", "keysTools: 'Ferramentas',"),
    ("keysSettings: 'Settings',", "keysSettings: 'Configurações',"),
    ("gateway: 'Gateways',", "gateway: 'Gateways',"),
    ("about: 'About',", "about: 'Sobre',"),
    ("billing: 'Billing',", "billing: 'Faturamento',"),
    ("plugins: 'Plugins'", "plugins: 'Plugins'"),
    ("notifications: 'Notifications',", "notifications: 'Notificações',"),
    ("providerCustomEndpoints: 'Custom Endpoints',", "providerCustomEndpoints: 'Endpoints Personalizados',"),
    
    # Notifications Panel
    ("notifications: {\nregion: 'Notifications',", "notifications: {\nregion: 'Notificações',"),
    ("title: 'Notifications',", "title: 'Notificações',"),
    ("intro: 'OS notifications (not in-app toasts). Per device.',", "intro: 'Notificações do sistema (não alertas internos). Por dispositivo.',"),
    ("enableAll: 'Enable notifications',", "enableAll: 'Habilitar notificações',"),
    ("enableAllDesc: 'Off silences every notification below.',", "enableAllDesc: 'Desativado silencia todas as notificações abaixo.',"),
    ("label: 'Plugin notifications',", "label: 'Notificações de plugin',"),
    ("description: 'A desktop plugin sent a notification while Hermes was in the background.'", "description: 'Um plugin enviou uma notificação enquanto o Hermes estava em segundo plano.'"),
    ("test: 'Send test notification',", "test: 'Enviar notificação de teste',"),
    ("testBody: 'Notifications are working.',", "testBody: 'As notificações estão funcionando.',"),
    ("testUnsupported: 'This system does not support native notifications.',", "testUnsupported: 'Este sistema não suporta notificações nativas.',"),
    ("completionSoundTitle: 'Completion Sound',", "completionSoundTitle: 'Som de Conclusão',"),
    ("completionSoundDesc: 'Plays when an agent turn finishes. Pick a preset and preview it here.',", "completionSoundDesc: 'Toca quando o turno do agente termina. Escolha um som e teste aqui.',"),
    ("focusedHint: 'Completion alerts only fire while Hermes is in the background.',", "focusedHint: 'Alertas de conclusão só disparam enquanto o Hermes está em segundo plano.',"),
    
    # Keyboard Shortcuts
    ("title: 'Keyboard shortcuts',", "title: 'Atalhos de teclado',"),
    ("subtitle: open => `Click a shortcut to rebind it · ${open} reopens this panel.`,", "subtitle: open => `Clique em um atalho para reatribuir · ${open} reabre este painel.`,"),
    ("'keybinds.openPanel': 'Open keyboard shortcuts',", "'keybinds.openPanel': 'Abrir atalhos de teclado',"),
    ("'keybinds.openPanel': 'all keyboard shortcuts',", "'keybinds.openPanel': 'todos os atalhos de teclado',"),
    ("search: 'Search shortcuts…',", "search: 'Pesquisar atalhos…',"),
    ("rebind: 'Rebind',", "rebind: 'Reatribuir',"),
    
    # About Panel
    ("heading: 'Hermes Desktop',", "heading: 'Hermes Desktop',"),
    ("versionUnavailable: 'Version unavailable',", "versionUnavailable: 'Versão indisponível',"),
    ("bundleOutOfSync: 'App build out of date',", "bundleOutOfSync: 'Build do app desatualizado',"),
    ("bundleOutOfSyncDesc:\n        'The Hermes runtime was updated, but the desktop app itself is still an older build — new interface features (like Bot Mode) will be missing until it updates. Run the update below to rebuild the app. If that doesn\\u2019t clear this warning, reinstall from the latest desktop installer.',", "bundleOutOfSyncDesc:\n        'O runtime do Hermes foi atualizado, mas o app desktop ainda é uma versão antiga — novas funcionalidades (como o Bot Mode) não aparecerão até que seja atualizado. Rode a atualização abaixo para recompilar o app. Se o aviso continuar, reinstale a partir do instalador mais recente.',"),
    ("bundleOutOfSyncAction: 'Get the installer',", "bundleOutOfSyncAction: 'Baixar instalador',"),
    ("updates: 'Updates',", "updates: 'Atualizações',"),
    ("checkNow: 'Check now',", "checkNow: 'Verificar agora',"),
    ("checking: 'Checking…',", "checking: 'Verificando…',"),
    ("seeWhatsNew: \"See what's new\",", "seeWhatsNew: \"Ver o que há de novo\","),
    ("updateNow: 'Update now',", "updateNow: 'Atualizar agora',"),
    ("releaseNotes: 'Release notes',", "releaseNotes: 'Notas de lançamento',"),
    ("onLatest: \"You're on the latest version.\",", "onLatest: \"Você está na versão mais recente.\","),
    ("installing: 'An update is currently installing.',", "installing: 'Uma atualização está sendo instalada.',"),
    ("cantUpdate: \"This build can't update itself from inside the app.\",", "cantUpdate: \"Este build não pode se atualizar dentro do aplicativo.\","),
    ("cantReach: \"We couldn't reach the update server.\",", "cantReach: \"Não conseguimos alcançar o servidor de atualizações.\","),
    ("tapCheck: 'Tap \"Check now\" to look for updates.',", "tapCheck: 'Toque em \"Verificar agora\" para buscar atualizações.',"),
    ("updateReady: count => `A new update is ready (${count} change${count === 1 ? '' : 's'} included).`,", "updateReady: count => `Uma nova atualização está pronta (${count} ${count === 1 ? 'mudança incluída' : 'mudanças incluídas'}).`,"),
    ("updateReadyUnknown: 'A new update is ready.',", "updateReadyUnknown: 'Uma nova atualização está pronta.',"),
    ("automaticUpdates: 'Automatic updates',", "automaticUpdates: 'Atualizações automáticas',"),
    ("automaticUpdatesDesc:\n        'Hermes checks for updates automatically in the background and lets you know when one is ready.',", "automaticUpdatesDesc:\n        'O Hermes verifica atualizações automaticamente em segundo plano e avisa quando uma está pronta.',"),
    
    # Missing labels for notifications categories
    ("about: 'About',", "about: 'Sobre',"),
    ("billing: 'Billing',", "billing: 'Faturamento',"),
    
    # Other translations from screenshots
    ("sessionDensityTitle: 'Session List Density',", "sessionDensityTitle: 'Densidade da Lista de Sessões',"),
    ("sessionDensityDesc: 'Choose how much context appears beneath session titles in the sidebar.',", "sessionDensityDesc: 'Escolha quanto contexto aparece abaixo dos títulos das sessões na barra lateral.',"),
    ("sessionDensityCompact: 'Compact',", "sessionDensityCompact: 'Compacta',"),
    ("sessionDensityComfortable: 'Comfortable',", "sessionDensityComfortable: 'Confortável',"),
    ("sessionDensityDetailed: 'Detailed',", "sessionDensityDetailed: 'Detalhada',"),
    ("tabStripTitle: 'Tab Strip',", "tabStripTitle: 'Barra de Abas',"),
    ("tabStripDesc: 'Show tabs above a zone. Auto hides them when a zone holds a single pane.',", "tabStripDesc: 'Mostra abas acima de uma zona. Oculta automaticamente quando há apenas um painel.',"),
    ("tabStripAuto: 'Auto',", "tabStripAuto: 'Auto',"),
    ("tabStripAlways: 'Always',", "tabStripAlways: 'Sempre',"),
    ("tabStripNever: 'Never',", "tabStripNever: 'Nunca',"),
    ("terminalFontTitle: 'Terminal Font',", "terminalFontTitle: 'Fonte do Terminal',"),
    ("terminalFontDesc:\n        'Choose an installed font for Desktop terminals. Nerd Fonts render Powerlevel10k and shell icons; leave blank to use bundled JetBrains Mono.',", "terminalFontDesc:\n        'Escolha uma fonte instalada para terminais do Desktop. Nerd Fonts renderizam ícones de shell e Powerlevel10k; deixe em branco para usar a JetBrains Mono padrão.',"),
    ("terminalFontPlaceholder: 'MesloLGS NF or a CSS font stack',", "terminalFontPlaceholder: 'MesloLGS NF ou uma pilha de fontes CSS',"),
    ("terminalFontPreview: 'Glyph preview',", "terminalFontPreview: 'Pré-visualização de glifos',"),
    ("terminalFontReset: 'Use default',", "terminalFontReset: 'Usar padrão',"),
    ("translucencyTitle: 'Window Translucency',", "translucencyTitle: 'Translucidez da Janela',"),
    ("translucencyDesc: 'See your desktop through the whole window, text and all. Tuned separately for light and dark.',", "translucencyDesc: 'Veja sua área de trabalho através de toda a janela. Ajustado separadamente para temas claro e escuro.',"),
    ("translucencyGlassDesc:\n        'Matte glass: the desktop shows through as a smooth blur while text stays sharp. Tuned separately for light and dark.',", "translucencyGlassDesc:\n        'Vidro fosco: o desktop aparece como um desfoque suave enquanto o texto permanece nítido. Ajustado separadamente.',"),
    ("translucencyModeClear: 'Clear',", "translucencyModeClear: 'Transparente',"),
    ("translucencyModeGlass: 'Glass',", "translucencyModeGlass: 'Vidro Fosco',"),
    ("translucencyTintTitle: 'Tint',", "translucencyTintTitle: 'Tonalidade',"),
    ("translucencyFadeTitle: 'Fade',", "translucencyFadeTitle: 'Desvanecimento',"),
    ("translucencyFrostTitle: 'Frost',", "translucencyFrostTitle: 'Fosco',"),
    ("translucencyScopeTitle: 'Area',", "translucencyScopeTitle: 'Área',"),
    ("window: 'Whole window',", "window: 'Janela inteira',"),
    ("sidebar: 'Sidebar only'", "sidebar: 'Apenas barra lateral'"),
    ("backdropTitle: 'Chat Backdrop',", "backdropTitle: 'Plano de Fundo do Chat',"),
    ("backdropDesc: 'The faint statue image behind the conversation.',", "backdropDesc: 'A imagem suave da estátua atrás da conversa.',"),
    ("introSplashTitle: 'Intro Splash',", "introSplashTitle: 'Tela de Abertura',"),
    ("introSplashDesc: 'The wordmark and prompt shown on an empty chat.',", "introSplashDesc: 'A marca e o prompt exibidos em um chat vazio.',"),
    ("reactionsTitle: 'Message Reactions',", "reactionsTitle: 'Reações de Mensagem',"),
    ("reactionsDesc: 'iMessage-style emoji tapbacks — react to messages, and Hermes can react to yours.',", "reactionsDesc: 'Reações de emoji estilo iMessage — reaja a mensagens, e o Hermes pode reagir às suas.',"),
    ("composerPopoutTitle: 'Floating Composer',", "composerPopoutTitle: 'Compositor Flutuante',"),
    ("composerPopoutDesc: 'Allow dragging the composer out of its dock. Turn this off to keep it locked at the bottom.',", "composerPopoutDesc: 'Permite arrastar a caixa de mensagens para fora da doca. Desative para mantê-la fixa no fundo.',"),
    ("embedsTitle: 'Inline Embeds',", "embedsTitle: 'Visualizações Integradas',"),
    ("embedsDesc:\n        'Rich previews load from third-party sites (YouTube, X, …). Ask shows a placeholder until you allow each one; Always loads them automatically; Off keeps plain links.',", "embedsDesc:\n        'Visualizações ricas carregam de sites (YouTube, X, …). \"Perguntar\" mostra um espaço reservado até você permitir; \"Sempre\" carrega automaticamente; \"Desativado\" mantém links normais.',"),
    ("embedsAsk: 'Ask',", "embedsAsk: 'Perguntar',"),
    ("embedsAlways: 'Always',", "embedsAlways: 'Sempre',"),
    ("embedsOff: 'Off',", "embedsOff: 'Desativado',"),
    ("product: 'Product',", "product: 'Produto',"),
    ("productDesc: 'Human-friendly tool activity with concise summaries.',", "productDesc: 'Atividade de ferramentas amigável com resumos concisos.',"),
    ("technical: 'Technical',", "technical: 'Técnico',"),
    ("technicalDesc: 'Include raw tool args/results and low-level details.',", "technicalDesc: 'Inclui argumentos reais, resultados puros e detalhes técnicos.',"),
    ("themeTitle: 'Theme',", "themeTitle: 'Tema',"),
    ("themeDesc: 'Desktop palettes only. The selected mode is applied on top.',", "themeDesc: 'Apenas paletas do desktop. O modo selecionado é aplicado por cima.',"),
    ("title: 'Pet',", "title: 'Mascote',"),
    ("intro:\n          'Adopt an animated petdex mascot that floats over the app and reacts to what Hermes is doing — running while tools execute, celebrating on success, sulking on errors.',", "intro:\n          'Adote um mascote animado que flutua sobre o aplicativo e reage ao que o Hermes faz — corre quando as ferramentas executam, comemora o sucesso e fica chateado com erros.',"),
    ("scaleTitle: 'Size',", "scaleTitle: 'Tamanho',"),
    ("scaleDesc: 'Resize the floating mascot. Applies everywhere instantly.',", "scaleDesc: 'Redimensiona o mascote flutuante. Aplicado instantaneamente.',"),
    ("roamTitle: 'Roam',", "roamTitle: 'Vagar livremente',"),
    ("roamDesc: 'Let the pet wander the window on its own while idle.',", "roamDesc: 'Deixa o mascote vagar pela janela sozinho quando inativo.',"),
    ("chooseTitle: 'Choose a pet',", "chooseTitle: 'Escolha um mascote',"),
    ("chooseDesc: 'Picking one installs it (if needed) and makes it active.',", "chooseDesc: 'Escolher um instala-o (se necessário) e o torna ativo.',")
]

# --- constants.ts REPLACEMENTS ---
consts_file = 'apps/desktop/src/app/settings/constants.ts'
consts_replacements = [
    # General missing constants
    ("'Keyboard Shortcuts'", "'Atalhos de Teclado'"),
    ("'Language'", "'Idioma'"),
    ("'Theme'", "'Tema'"),
    ("'Plugins'", "'Plugins'"),
    ("'About'", "'Sobre'"),
    ("'Tools & Keys'", "'Ferramentas & Chaves'"),
    ("'Archived Chats'", "'Chats Arquivados'"),
    ("'Providers'", "'Provedores'"),
    ("'Gateways'", "'Gateways'"),
    
    # Keyboard shortcut labels in constants.ts if they exist (usually defined here for actions)
    ("'Focus composer'", "'Focar compositor'"),
    ("'Open model picker'", "'Abrir seletor de modelo'"),
    ("'Start / stop voice conversation'", "'Iniciar / parar conversa por voz'"),
    ("'Send message'", "'Enviar mensagem'"),
    ("'Insert newline'", "'Inserir nova linha'"),
    ("'Steer the running turn'", "'Direcionar turno em andamento'"),
    ("'Queue message'", "'Enfileirar mensagem'"),
    ("'Send next queued turn'", "'Enviar próximo turno enfileirado'"),
    ("'Reference files, folders, URLs'", "'Referenciar arquivos, pastas, URLs'"),
    ("'Slash command palette'", "'Paleta de comandos barra (/)'"),
    ("'Quick help'", "'Ajuda rápida'"),
    ("'Cycle popover / history'", "'Alternar popover / histórico'"),
    ("'Close popover · cancel run'", "'Fechar popover · cancelar execução'"),
    ("'Switch to default profile'", "'Mudar para perfil padrão'"),
    ("'Switch to profile '", "'Mudar para perfil '")
]

replace_in_file(ptbr_file, ptbr_replacements)
replace_in_file(consts_file, consts_replacements)

print('Everything successfully translated!')
