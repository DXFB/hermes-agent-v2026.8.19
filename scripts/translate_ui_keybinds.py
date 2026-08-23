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
    # Keybinds UI
    ("reset: 'Reset to default',", "reset: 'Redefinir para padrão',"),
    ("resetAll: 'Reset all',", "resetAll: 'Redefinir tudo',"),
    ("pressKey: 'Press a key…',", "pressKey: 'Pressione uma tecla…',"),
    ("set: 'set',", "set: 'definir',"),
    ("conflictWith: label => `Also bound to “${label}”`,", "conflictWith: label => `Também atribuído a “${label}”`,"),

    # Keybind Categories
    ("composer: 'Composer',", "composer: 'Compositor',"),
    ("profiles: 'Profiles',", "profiles: 'Perfis',"),
    ("session: 'Session',", "session: 'Sessão',"),
    ("navigation: 'Navigation',", "navigation: 'Navegação',"),
    ("view: 'View'", "view: 'Visualização'"),

    # Keybind Actions (the ones in the screenshot & more)
    ("'nav.commandPalette': 'Open command palette',", "'nav.commandPalette': 'Abrir paleta de comandos',"),
    ("'nav.commandCenter': 'Open command center',", "'nav.commandCenter': 'Abrir central de comandos',"),
    ("'nav.settings': 'Open settings',", "'nav.settings': 'Abrir configurações',"),
    ("'nav.profiles': 'Open profiles',", "'nav.profiles': 'Abrir perfis',"),
    ("'nav.skills': 'Open skills',", "'nav.skills': 'Abrir skills',"),
    ("'nav.messaging': 'Open messaging',", "'nav.messaging': 'Abrir mensageria',"),
    ("'nav.artifacts': 'Open artifacts',", "'nav.artifacts': 'Abrir artefatos',"),
    ("'nav.cron': 'Open scheduled jobs',", "'nav.cron': 'Abrir tarefas agendadas',"),
    ("'nav.agents': 'Open agents',", "'nav.agents': 'Abrir agentes',"),
    ("'session.new': 'New session',", "'session.new': 'Nova sessão',"),
    ("'session.newTab': 'New session tab',", "'session.newTab': 'Nova aba de sessão',"),
    ("'session.newWindow': 'New window',", "'session.newWindow': 'Nova janela',"),
    ("'session.next': 'Next session',", "'session.next': 'Próxima sessão',"),
    ("'session.prev': 'Previous session',", "'session.prev': 'Sessão anterior',"),
    ("'session.slot.1': 'Switch to recent session 1',", "'session.slot.1': 'Alternar para sessão recente 1',"),
    ("'session.slot.2': 'Switch to recent session 2',", "'session.slot.2': 'Alternar para sessão recente 2',"),
    ("'session.slot.3': 'Switch to recent session 3',", "'session.slot.3': 'Alternar para sessão recente 3',"),
    ("'session.slot.4': 'Switch to recent session 4',", "'session.slot.4': 'Alternar para sessão recente 4',"),
    ("'session.slot.5': 'Switch to recent session 5',", "'session.slot.5': 'Alternar para sessão recente 5',"),
    ("'session.pin': 'Pin session',", "'session.pin': 'Fixar sessão',"),
    ("'session.delete': 'Delete session',", "'session.delete': 'Excluir sessão',"),
    ("'session.rename': 'Rename session',", "'session.rename': 'Renomear sessão',"),
    ("'composer.focus': 'Focus composer',", "'composer.focus': 'Focar compositor',"),
    ("'composer.openModelPicker': 'Open model picker',", "'composer.openModelPicker': 'Abrir seletor de modelo',"),
    ("'composer.startVoice': 'Start / stop voice conversation',", "'composer.startVoice': 'Iniciar / parar conversa por voz',"),
    ("'composer.send': 'Send message',", "'composer.send': 'Enviar mensagem',"),
    ("'composer.sendNewline': 'Insert newline',", "'composer.sendNewline': 'Inserir nova linha',"),
    ("'composer.sendQueued': 'Send next queued turn',", "'composer.sendQueued': 'Enviar próximo turno na fila',"),
    ("'composer.steer': 'Steer the running turn',", "'composer.steer': 'Direcionar o turno em andamento',"),
    ("'composer.queue': 'Queue message',", "'composer.queue': 'Colocar mensagem na fila',"),
    ("'composer.mention': 'Reference files, folders, URLs',", "'composer.mention': 'Referenciar arquivos, pastas, URLs',"),
    ("'composer.slash': 'Slash command palette',", "'composer.slash': 'Paleta de comandos slash',"),
    ("'composer.help': 'Quick help',", "'composer.help': 'Ajuda rápida',"),
    ("'composer.history': 'Cycle popover / history',", "'composer.history': 'Navegar histórico / popover',"),
    ("'composer.cancel': 'Close popover · cancel run',", "'composer.cancel': 'Fechar popover · cancelar execução',"),
    ("'profiles.default': 'Switch to default profile',", "'profiles.default': 'Alternar para perfil padrão',"),
    ("'profiles.1': 'Switch to profile 1',", "'profiles.1': 'Alternar para perfil 1',"),
    ("'profiles.2': 'Switch to profile 2',", "'profiles.2': 'Alternar para perfil 2',"),
    ("'profiles.3': 'Switch to profile 3',", "'profiles.3': 'Alternar para perfil 3',"),
    ("'profiles.4': 'Switch to profile 4',", "'profiles.4': 'Alternar para perfil 4',"),
    ("'profiles.5': 'Switch to profile 5',", "'profiles.5': 'Alternar para perfil 5',"),
    ("'profiles.6': 'Switch to profile 6',", "'profiles.6': 'Alternar para perfil 6',"),
    ("'profiles.7': 'Switch to profile 7',", "'profiles.7': 'Alternar para perfil 7',"),
    ("'view.zoomIn': 'Zoom in',", "'view.zoomIn': 'Aumentar zoom',"),
    ("'view.zoomOut': 'Zoom out',", "'view.zoomOut': 'Diminuir zoom',"),
    ("'view.zoomReset': 'Reset zoom',", "'view.zoomReset': 'Redefinir zoom',"),
    ("'view.fullscreen': 'Toggle fullscreen',", "'view.fullscreen': 'Alternar tela cheia',"),
    ("'view.devtools': 'Toggle developer tools',", "'view.devtools': 'Alternar ferramentas de desenvolvedor',")
]

replace_in_file(ptbr_file, ptbr_replacements)

print('Translated keybind actions and categories.')
