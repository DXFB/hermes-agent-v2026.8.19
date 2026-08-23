#!/usr/bin/env python3
"""
Script para traduzir o arquivo en.ts para pt-br.ts
Mantém a estrutura TypeScript e traduz os valores string
"""

# Dicionário de tradução English -> Portuguese (Brazil)
TRANSLATIONS = {
    # Common words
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
    
    # Try hint
    'Try “': 'Tente “',
    
    # File menu
    'Reveal in Finder': 'Mostrar no Finder',
    'Reveal in File Explorer': 'Mostrar no Explorador de Arquivos',
    'Open Containing Folder': 'Abrir pasta contêiner',
    'Reveal in filetree': 'Mostrar na árvore de arquivos',
    'Copy Path': 'Copiar caminho',
    'Copy Relative Path': 'Copiar caminho relativo',
    'Download': 'Baixar',
    'Saved': 'Salvo',
    'Download failed': 'Falha ao baixar',
    'Rename…': 'Renomear…',
    'Rename': 'Renomear',
    'New name': 'Novo nome',
    'It will be moved to the Trash — you can restore it from there.': 'Será movido para a Lixeira — você pode restaurá-lo de lá.',
    'Path copied': 'Caminho copiado',
    
    # Boot
    'Hermes Desktop is ready': 'Hermes Desktop está pronto',
    'Desktop boot failed: ': 'Falha ao iniciar o Desktop: ',
    'Connecting live desktop gateway': 'Conectando ao gateway desktop ao vivo',
    'Loading Hermes settings': 'Carregando configurações do Hermes',
    'Loading recent sessions': 'Carregando sessões recentes',
    'Reconnecting to the remote Hermes backend…': 'Reconectando ao backend remoto do Hermes…',
    'Starting desktop connection': 'Iniciando conexão desktop',
    'Starting Hermes Desktop…': 'Iniciando Hermes Desktop…',
    
    # Boot errors
    'Hermes background process exited.': 'Processo em segundo plano do Hermes foi encerrado.',
    'Hermes background process exited during startup.': 'Processo em segundo plano do Hermes foi encerrado durante a inicialização.',
    'Backend stopped': 'Backend pararou',
    'Desktop boot failed': 'Falha ao iniciar o Desktop',
    "Lost connection to the gateway": 'Conexão com o gateway foi perdida',
    'Gateway sign-in required': 'Login no gateway necessário',
    'Desktop IPC bridge is unavailable.': 'Ponte IPC do Desktop não está disponível.',
    
    # Boot failure
    "Hermes couldn't start": 'Hermes não pode ser iniciado',
    "The background gateway didn't come up. Try one of the recovery steps below. Nothing here deletes your chats or settings.": 'O gateway em segundo plano não foi iniciado. Tente uma das etapas de recuperação abaixo. Nada aqui exclui seus chats ou configurações.',
    'Remote gateway sign-in required': 'Login no gateway remoto necessário',
    'Your remote gateway session has expired. Sign in again to reconnect. Nothing here deletes your chats or settings.': 'Sua sessão do gateway remoto expirou. Faça login novamente para reconectar. Nada aqui exclui seus chats ou configurações.',
    'Retry': 'Tentar novamente',
    'Repair install': 'Reparar instalação',
    'Use local gateway': 'Usar gateway local',
    'Gateway settings': 'Configurações do gateway',
    'Back': 'Voltar',
    'Open logs': 'Abrir logs',
    'Repair re-runs the installer and can take a few minutes on a fresh machine.': 'O reparo executa o instalador novamente e pode levar alguns minutos em uma máquina nova.',
    'Signs out of the saved remote browser session, then opens ': 'Faz logout da sessão do navegador remoto salva, então abre ',
    '. Use local gateway to switch to the bundled backend instead.': '. Use o gateway local para mudar para o backend agregado em vez disso.',
    'Sign out & sign in': 'Sair & entrar',
    'Check the gateway URL and sign-in under Gateway settings, or switch to the local gateway.': 'Verifique a URL do gateway e o login em Configurações do Gateway, ou mude para o gateway local.',
    'Nous Cloud agent is down': 'Agente do Nous Cloud está fora do ar',
    'The Nous-managed cloud agent this gateway connects to is returning a server error. It cannot be restarted from here — check its status, switch to the local gateway, or get support.': 'O agente de nuvem gerenciado pelo Nous ao qual este gateway se conecta está retornando um erro de servidor. Ele não pode ser reiniciado daqui — verifique seu status, mude para o gateway local ou obtenha suporte.',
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
    'Sign in with ': 'Entrar com ',
    'your identity provider': 'seu provedor de identidade',
    
    # Notifications
    'Notifications': 'Notificações',
    'Hide': 'Ocultar',
    'Show': 'Mostrar',
    'notification': 'notificação',
    'notifications': 'notificações',
    'Clear all': 'Limpar todas',
    'Dismiss notification': 'Descartar notificação',
    'Details': 'Detalhes',
    'Copy detail': 'Copiar detalhe',
    'Could not copy notification detail': 'Não foi possível copiar o detalhe da notificação',
    'Backend out of date': 'Backend desatualizado',
    'Your Hermes backend is older than this desktop build and may not work correctly. Update to align them.': 'Seu backend do Hermes é mais antigo do que esta versão do desktop e pode não funcionar corretamente. Atualize para alinhá-los.',
    'Unsupported install method': 'Método de instalação não suportado',
    'Update Hermes': 'Atualizar Hermes',
    'Update ready': 'Atualização disponível',
    'new change': 'nova alteração',
    'changes': 'alterações',
    'available.': 'disponível.',
    'A new update is available.': 'Uma nova atualização está disponível.',
    "See what's new": 'Ver novidades',
    
    # MCP notifications
    'MCP server needs re-authentication': 'Servidor MCP precisa de reautenticação',
    'MCP needs re-authentication.': 'MCP precisa de reautenticação.',
    'MCP server unreachable': 'Servidor MCP inacessível',
    'MCP failed its health check.': 'MCP falhou na verificação de saúde.',
    'Sign in': 'Entrar',
    'View': 'Visualizar',
    
    # Notification errors
    'ElevenLabs STT needs ELEVENLABS_API_KEY.': 'ElevenLabs STT precisa da ELEVENLABS_API_KEY.',
    'ElevenLabs rejected the API key (401).': 'ElevenLabs rejeitou a chave da API (401).',
    'Disk full — free some space, then try again.': 'Disco cheio — libere algum espaço e tente novamente.',
    'Gateway authentication failed — check your API_SERVER_KEY.': 'Falha na autenticação do gateway — verifique sua API_SERVER_KEY.',
    'The desktop backend rejected that request (405 Method Not Allowed). Try restarting Hermes Desktop.': 'O backend do desktop rejeitou essa solicitação (405 Método Não Permitido). Tente reiniciar o Hermes Desktop.',
    'Microphone permission was denied.': 'Permissão do microfone foi negada.',
    'OpenAI rejected the API key.': 'OpenAI rejeitou a chave da API.',
    'OpenAI rejected the API key (': 'OpenAI rejeitou a chave da API (',
    'invalid_api_key).': 'chave_api_inválida).',
    'OpenAI TTS needs VOICE_TOOLS_OPENAI_KEY or OPENAI_API_KEY.': 'OpenAI TTS precisa da VOICE_TOOLS_OPENAI_KEY ou OPENAI_API_KEY.',
    
    # Voice
    'Configure speech-to-text to use voice mode.': 'Configure texto para fala para usar o modo de voz.',
    'Could not start voice session': 'Não foi possível iniciar a sessão de voz',
    'Microphone access denied.': 'Acesso ao microfone negado.',
    'Microphone constraints are not supported by this device.': 'Restrições do microfone não são suportadas por este dispositivo.',
    'Microphone failed': 'Microfone falhou',
    'Microphone is already in use by another app.': 'Microfone já está sendo usado por outro aplicativo.',
    'Microphone permission was denied.': 'Permissão do microfone foi negada.',
    'Could not start microphone recording.': 'Não foi possível iniciar a gravação do microfone.',
    'This runtime does not support microphone recording.': 'Este ambiente de execução não suporta gravação de microfone.',
    'No microphone was found.': 'Nenhum microfone foi encontrado.',
    'No speech detected': 'Nenhuma fala detectada',
    'Voice playback failed': 'Reprodução de voz falhou',
    'Voice recording failed': 'Gravação de voz falhou',
    'Say ': 'Diga ',
    ' to end the voice chat.': ' para encerrar o chat de voz.',
    'Voice transcription failed': 'Transcrição de voz falhou',
    'Voice transcription is not available yet.': 'Transcrição de voz ainda não está disponível.',
    'Try recording again.': 'Tente gravar novamente.',
    'Voice unavailable': 'Voz indisponível',
    
    # Native
    'Approval needed': 'Aprovação necessária',
    'Approve': 'Aprovar',
    'Reject': 'Rejeitar',
    'Input needed': 'Entrada necessária',
    'Hermes is waiting for your response.': 'Hermes está esperando sua resposta.',
    'Hermes finished': 'Hermes terminou',
    'Turn failed': 'Turno falhou',
    'Background task finished': 'Tarefa em segundo plano concluída',
    'Background task failed': 'Tarefa em segundo plano falhou',
    'Credits': 'Créditos',
}

def translate_line(line: str, context: dict) -> str:
    """Translate a single line preserving TypeScript structure"""
    import re
    
    # Skip empty lines, comments, imports, and structural lines
    stripped = line.strip()
    if not stripped or stripped.startswith('//') or stripped.startswith('import') or stripped.startswith('export') or stripped.startswith('{') or stripped.startswith('}') or stripped.startswith(','):
        return line
    
    # Check if it's a type annotation or variable declaration
    if ':' in stripped and ('string' in stripped or 'number' in stripped or 'boolean' in stripped or '=>' in stripped):
        # This is a TypeScript property with a type
        # Pattern: propertyName: 'value', or propertyName: type
        parts = stripped.split(':', 1)
        if len(parts) == 2:
            prop_name = parts[0].strip()
            value_part = parts[1].strip().rstrip(',')
            
            # Check if it's a string value
            if value_part.startswith('"') and value_part.endswith('"') or value_part.startswith("'") and value_part.endswith("'"):
                # Extract the actual string value
                quote_char = value_part[0]
                actual_value = value_part[1:-1]
                
                # Check for template literals or special patterns
                if '${' in actual_value:
                    # Template literal - need to handle carefully
                    # For now, return original if complex
                    return line
                
                # Try to translate
                translated = TRANSLATIONS.get(actual_value)
                if translated:
                    return f"    {prop_name}: '{translated}',"
                else:
                    # Keep original if no translation found
                    return line
            elif '=>' in value_part:
                # Arrow function - preserve as is
                return line
            else:
                return line
    
    # For lines with string values in various formats
    string_patterns = [
        r"([\w\s]+):\s*['\"]([^'\"]+)['\"]",
        r"tryHint:\s*term\s*=>\s*[`\"']Try \"\$\{term\}\$(?:[`\"'])",
    ]
    
    for pattern in string_patterns:
        match = re.search(pattern, stripped)
        if match:
            # Handle tryHint specially
            if 'tryHint' in pattern:
                return line  # Keep original for now
            
            prop_name = match.group(1)
            original_value = match.group(2)
            
            translated = TRANSLATIONS.get(original_value)
            if translated:
                # Reconstruct the line
                indent = len(line) - len(line.lstrip())
                return ' ' * indent + f"{prop_name}: '{translated}',"
    
    return line


def main():
    input_path = 'apps/desktop/src/i18n/en.ts'
    output_path = 'apps/desktop/src/i18n/pt-br.ts'
    
    with open(input_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    translated_lines = []
    for line in lines:
        translated_line = translate_line(line, {})
        translated_lines.append(translated_line)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.writelines(translated_lines)
    
    print(f"Translated {len(lines)} lines")
    print(f"Output written to {output_path}")


if __name__ == '__main__':
    main()
