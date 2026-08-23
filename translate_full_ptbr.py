#!/usr/bin/env python3
"""
Comprehensive translation script for en.ts -> pt-br.ts
Translates all string values while preserving TypeScript structure
"""

import re
from pathlib import Path

# Complete Portuguese (Brazil) translation dictionary
# Organized by section for better maintainability

TRANSLATIONS = {
    # Common
    'Apply': 'Aplicar',
    'Back': 'Voltar',
    'Save': 'Salvar',
    'Saving…': 'Salvando…',
    'Cancel': 'Cancelar',
    'Change': 'Alterar',
    'Choose': 'Escolher',
    'Clear': 'Limpar',
    'Close': 'Fechar',
    'Collapse': 'Recolher',
    'Confirm': 'Confirmar',
    'Connect': 'Conectar',
    'Connecting': 'Conectando',
    'Continue': 'Continuar',
    'Copied': 'Copiado',
    'Copy': 'Copiar',
    'Copy failed': 'Falha ao copiar',
    'Delete': 'Excluir',
    'Docs': 'Documentação',
    'Done': 'Concluído',
    'Error': 'Erro',
    'Expand': 'Expandir',
    'Failed': 'Falhou',
    'Format JSON': 'Formatar JSON',
    'Free': 'Gratuito',
    'Loading…': 'Carregando…',
    'Not set': 'Não definido',
    'Refresh': 'Atualizar',
    'Remove': 'Remover',
    'Replace': 'Substituir',
    'Retry': 'Tentar novamente',
    'Run': 'Executar',
    'Send': 'Enviar',
    'Set': 'Definir',
    'Skip': 'Pular',
    'Update': 'Atualizar',
    'On': 'Ligado',
    'Off': 'Desligado',
    'Try “': 'Tente “',
    '”': '”',
    
    # File Menu
    'Reveal in Finder': 'Revelar no Finder',
    'Reveal in File Explorer': 'Revelar no Explorador de Arquivos',
    'Open Containing Folder': 'Abrir Pasta Contêiner',
    'Reveal in filetree': 'Revelar na árvore de arquivos',
    'Copy Path': 'Copiar Caminho',
    'Copy Relative Path': 'Copiar Caminho Relativo',
    'Download': 'Baixar',
    'Saved': 'Salvo',
    'Download failed': 'Falha ao baixar',
    'Rename…': 'Renomear…',
    'Rename': 'Renomear',
    'New name': 'Novo nome',
    'Delete {name}?': 'Excluir {name}?',
    'It will be moved to the Trash — you can restore it from there.': 'Será movido para a Lixeira — você pode restaurá-lo de lá.',
    'Path copied': 'Caminho copiado',
    
    # Boot
    'Hermes Desktop is ready': 'O Hermes Desktop está pronto',
    'Desktop boot failed: {message}': 'Falha na inicialização do Desktop: {message}',
    'Connecting live desktop gateway': 'Conectando ao gateway desktop ao vivo',
    'Loading Hermes settings': 'Carregando configurações do Hermes',
    'Loading recent sessions': 'Carregando sessões recentes',
    'Reconnecting to the remote Hermes backend…': 'Reconectando ao backend remoto do Hermes…',
    'Starting desktop connection': 'Iniciando conexão desktop',
    'Starting Hermes Desktop…': 'Iniciando o Hermes Desktop…',
    
    # Boot errors
    'Hermes background process exited.': 'O processo em segundo plano do Hermes foi encerrado.',
    'Hermes background process exited during startup.': 'O processo em segundo plano do Hermes foi encerrado durante a inicialização.',
    'Backend stopped': 'Backend parado',
    'Desktop boot failed': 'Falha na inicialização do Desktop',
    'Lost connection to the gateway': 'Conexão com o gateway perdida',
    'Gateway sign-in required': 'Login no gateway necessário',
    "Desktop IPC bridge is unavailable.": 'A ponte IPC do Desktop não está disponível.',
    
    # Boot failure
    "Hermes couldn't start": 'O Hermes não pôde iniciar',
    "The background gateway didn't come up. Try one of the recovery steps below. Nothing here deletes your chats or settings.": 'O gateway em segundo plano não foi iniciado. Tente uma das etapas de recuperação abaixo. Nada aqui exclui suas conversas ou configurações.',
    'Remote gateway sign-in required': 'Login no gateway remoto necessário',
    "Your remote gateway session has expired. Sign in again to reconnect. Nothing here deletes your chats or settings.": 'Sua sessão do gateway remoto expirou. Faça login novamente para reconectar. Nada aqui exclui suas conversas ou configurações.',
    'Retry': 'Tentar novamente',
    'Repair install': 'Reparar instalação',
    'Use local gateway': 'Usar gateway local',
    'Gateway settings': 'Configurações do gateway',
    'Back': 'Voltar',
    'Open logs': 'Abrir logs',
    "Repair re-runs the installer and can take a few minutes on a fresh machine.": 'O reparo executa o instalador novamente e pode demorar alguns minutos em uma máquina nova.',
    'Signs out of the saved remote browser session, then opens {signInLabel}. Use local gateway to switch to the bundled backend instead.': 'Faz logout da sessão do navegador remoto salva e então abre {signInLabel}. Use o gateway local para trocar para o backend embutido.',
    'Sign out & sign in': 'Sair e entrar',
    'Check the gateway URL and sign-in under Gateway settings, or switch to the local gateway.': 'Verifique a URL do gateway e o login em Configurações do gateway, ou mude para o gateway local.',
    'Nous Cloud agent is down': 'O agente da Nous Cloud está fora do ar',
    'The Nous-managed cloud agent this gateway connects to is returning a server error. It cannot be restarted from here — check its status, switch to the local gateway, or get support.': 'O agente em nuvem gerenciado pela Nous ao qual este gateway se conecta está retornando um erro de servidor. Não pode ser reiniciado daqui — verifique seu status, mude para o gateway local ou obtenha suporte.',
    'The buttons below open the Nous Portal (instance status and controls) and our Discord for support.': 'Os botões abaixo abrem o Portal Nous (status e controles da instância) e nosso Discord para suporte.',
    'Check Portal status': 'Verificar status do Portal',
    'Get help on Discord': 'Obter ajuda no Discord',
    'Hide recent logs': 'Ocultar logs recentes',
    'Show recent logs': 'Mostrar logs recentes',
    'Signed in': 'Conectado',
    'Reconnecting to the remote gateway…': 'Reconectando ao gateway remoto…',
    'Sign-in incomplete': 'Login incompleto',
    'The login window closed before authentication finished.': 'A janela de login foi fechada antes que a autenticação fosse concluída.',
    'Sign-in failed': 'Falha no login',
    'Sign in to remote gateway': 'Entrar no gateway remoto',
    'Sign in with {provider}': 'Entrar com {provider}',
    'your identity provider': 'seu provedor de identidade',
    
    # Notifications
    'Notifications': 'Notificações',
    'Hide': 'Ocultar',
    'Show': 'Mostrar',
    '{count} more notification': '{count} notificação a mais',
    '{count} more notifications': '{count} notificações a mais',
    'Clear all': 'Limpar todas',
    'Dismiss notification': 'Descartar notificação',
    'Details': 'Detalhes',
    'Copy detail': 'Copiar detalhe',
    'Could not copy notification detail': 'Não foi possível copiar o detalhe da notificação',
    
    # Billing
    'Backend out of date': 'Backend desatualizado',
    'Your Hermes backend is older than this desktop build and may not work correctly. Update to align them.': 'Seu backend do Hermes é mais antigo que esta versão desktop e pode não funcionar corretamente. Atualize para alinhá-los.',
    'Unsupported install method': 'Método de instalação não suportado',
    'Update Hermes': 'Atualizar Hermes',
    'Update ready': 'Atualização disponível',
    '{count} new change': '{count} nova alteração',
    '{count} new changes': '{count} novas alterações',
    'available.': 'disponível.',
    "A new update is available.": 'Uma nova atualização está disponível.',
    "See what's new": 'Ver novidades',
    
    # MCP
    'MCP server needs re-authentication': 'Servidor MCP precisa de reautenticação',
    '{name} MCP needs re-authentication.': 'O {name} MCP precisa de reautenticação.',
    'MCP server unreachable': 'Servidor MCP inacessível',
    '{name} MCP failed its health check.': 'O {name} MCP falhou na verificação de integridade.',
    'Sign in': 'Entrar',
    'View': 'Visualizar',
    
    # Voice errors
    'ElevenLabs STT needs ELEVENLABS_API_KEY.': 'O STT da ElevenLabs precisa da ELEVENLABS_API_KEY.',
    'ElevenLabs rejected the API key (401).': 'A ElevenLabs rejeitou a chave da API (401).',
    'Disk full — free some space, then try again.': 'Disco cheio — libere algum espaço e tente novamente.',
    'Gateway authentication failed — check your API_SERVER_KEY.': 'Falha na autenticação do gateway — verifique sua API_SERVER_KEY.',
    'The desktop backend rejected that request (405 Method Not Allowed). Try restarting Hermes Desktop.': 'O backend desktop rejeitou essa solicitação (405 Método não permitido). Tente reiniciar o Hermes Desktop.',
    'Microphone permission was denied.': 'Permissão do microfone foi negada.',
    'OpenAI rejected the API key.': 'A OpenAI rejeitou a chave da API.',
    'OpenAI rejected the API key ({status} invalid_api_key).': 'A OpenAI rejeitou a chave da API ({status} invalid_api_key).',
    'OpenAI TTS needs VOICE_TOOLS_OPENAI_KEY or OPENAI_API_KEY.': 'O TTS da OpenAI precisa da VOICE_TOOLS_OPENAI_KEY ou OPENAI_API_KEY.',
    
    # Voice
    'Configure speech-to-text to use voice mode.': 'Configure a fala-para-texto para usar o modo de voz.',
    'Could not start voice session': 'Não foi possível iniciar a sessão de voz',
    'Microphone access denied.': 'Acesso ao microfone negado.',
    'Microphone constraints are not supported by this device.': 'As restrições do microfone não são suportadas por este dispositivo.',
    'Microphone failed': 'Falha no microfone',
    'Microphone is already in use by another app.': 'O microfone já está sendo usado por outro aplicativo.',
    'Microphone permission was denied.': 'Permissão do microfone foi negada.',
    'Could not start microphone recording.': 'Não foi possível iniciar a gravação do microfone.',
    'This runtime does not support microphone recording.': 'Este runtime não suporta gravação de microfone.',
    'No microphone was found.': 'Nenhum microfone foi encontrado.',
    'No speech detected': 'Nenhuma fala detectada',
    'Voice playback failed': 'Falha na reprodução de voz',
    'Voice recording failed': 'Falha na gravação de voz',
    'Say "{phrase}" to end the voice chat.': 'Diga "{phrase}" para encerrar o chat de voz.',
    'Voice transcription failed': 'Falha na transcrição de voz',
    'Voice transcription is not available yet.': 'A transcrição de voz ainda não está disponível.',
    'Try recording again.': 'Tente gravar novamente.',
    'Voice unavailable': 'Voz indisponível',
    
    # Native prompts
    'Approval needed': 'Aprovação necessária',
    'Approve': 'Aprovar',
    'Reject': 'Rejeitar',
    'Input needed': 'Entrada necessária',
    'Hermes is waiting for your response.': 'O Hermes está aguardando sua resposta.',
    'Hermes finished': 'Hermes finalizado',
    'Turn failed': 'Turno falhou',
    'Background task finished': 'Tarefa em segundo plano concluída',
    'Background task failed': 'Tarefa em segundo plano falhou',
    'Credits': 'Créditos',
    
    # Remote Display Banner
    'Hermes is controlling a browser on {host} ({os})': 'O Hermes está controlando um navegador em {host} ({os})',
    'View remote display': 'Visualizar display remoto',
    'Remote browser disconnected': 'Navegador remoto desconectado',
    'Trying to reconnect…': 'Tentando reconectar…',
    'Remote browser shared': 'Navegador remoto compartilhado',
    'Shared by': 'Compartilhado por',
    
    # Billing
    'billing block': 'bloqueio de cobrança',
}


def translate_text(text, context_key=None):
    """
    Translate a text string from English to Portuguese (Brazil).
    Preserves template literals, variables, and code syntax.
    """
    if not text or not isinstance(text, str):
        return text
    
    # If it's already in Portuguese, return as is
    if any(word in text for word in ['Salvar', 'Cancelar', 'Aplicar', 'Voltar', 'Concluído']):
        return text
    
    # Check direct translation
    if text in TRANSLATIONS:
        return TRANSLATIONS[text]
    
    # Handle template literals like `Try “${term}”`
    # Extract the template parts
    if '${' in text and '}' in text:
        # This is a template literal, we need to be careful
        # For now, just translate the static parts and keep variables
        parts = re.split(r'(\$\{[^}]+\})', text)
        translated_parts = []
        for part in parts:
            if part.startswith('${') and part.endswith('}'):
                # Keep variable as is
                translated_parts.append(part)
            else:
                # Translate static text
                translated = TRANSLATIONS.get(part.strip(), part)
                translated_parts.append(translated if part.strip() in TRANSLATIONS else part)
        return ''.join(translated_parts)
    
    # Handle arrow functions like `term => 
    if '=>' in text:
        # This is an arrow function, preserve it
        return text
    
    return text


def translate_file(en_path, ptbr_path):
    """
    Translate the entire en.ts file to pt-br.ts
    """
    en_content = Path(en_path).read_text(encoding='utf-8')
    lines = en_content.split('\n')
    
    translated_lines = []
    in_multiline_string = False
    multiline_buffer = []
    
    for i, line in enumerate(lines):
        stripped = line.strip()
        
        # Handle multiline strings
        if in_multiline_string:
            multiline_buffer.append(line)
            # Check if multiline string ends
            if stripped.endswith("',") or stripped.endswith('",') or \
               stripped.endswith("')") or stripped.endswith('")'):
                in_multiline_string = False
                multiline_text = '\n'.join(multiline_buffer)
                # Extract the actual string content
                match = re.search(r"['`]([^'`]*)['`]", multiline_text)
                if match:
                    original_text = match.group(1)
                    # For simplicity, keep multiline strings as-is for now
                    translated_lines.append(line)
                else:
                    translated_lines.extend(multiline_buffer)
                multiline_buffer = []
            continue
        
        # Check if line starts a multiline string
        if "': '" in line or '": "' in line or "': `" in line or '": `" in line:
            # Check if it's a single line or multiline
            if line.count("'") >= 2 or line.count('"') >= 2 or line.count('`') >= 2:
                # Single line string
                translated_line = translate_line(line)
                translated_lines.append(translated_line)
            else:
                # Start of multiline string
                in_multiline_string = True
                multiline_buffer.append(line)
                continue
        
        # Handle comments and empty lines
        if stripped.startswith('//') or stripped.startswith('/*') or stripped.startswith('*') or not stripped:
            translated_lines.append(line)
            continue
        
        # Handle imports and exports
        if stripped.startswith('import') or stripped.startswith('export') or stripped.startswith('}'):
            translated_lines.append(line)
            continue
        
        # Translate the line
        translated_line = translate_line(line)
        translated_lines.append(translated_line)
    
    # Write the translated content
    Path(ptbr_path).write_text('\n'.join(translated_lines), encoding='utf-8')
    print(f"Translated file saved to {ptbr_path}")


def translate_line(line):
    """
    Translate a single line, handling TypeScript structure.
    """
    stripped = line.strip()
    
    # Skip empty lines, braces, and comments
    if not stripped or stripped in ['{', '}', '},']:
        return line
    
    # Handle property assignments with string values
    # Pattern: key: 'value', or key: 