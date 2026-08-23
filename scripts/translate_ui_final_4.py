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
    ("Reveal in Finder", "Mostrar no Finder"),
    ("Reveal in File Explorer", "Mostrar no Explorador de Arquivos"),
    ("Open Containing Folder", "Abrir pasta do arquivo"),
    ("Reveal in filetree", "Mostrar na árvore de arquivos"),
    ("Copy Path", "Copiar Caminho"),
    ("Copy Relative Path", "Copiar Caminho Relativo"),
    ("Hermes Desktop is ready", "Hermes Desktop está pronto"),
    ("Desktop boot failed:", "A inicialização do Desktop falhou:"),
    ("Connecting live desktop gateway", "Conectando gateway desktop ao vivo"),
    ("Loading Hermes settings", "Carregando configurações do Hermes"),
    ("Loading recent sessions", "Carregando sessões recentes"),
    ("Reconnecting to the remote Hermes backend…", "Reconectando ao backend remoto do Hermes…"),
    ("Starting desktop connection", "Iniciando conexão do desktop"),
    ("Starting Hermes Desktop…", "Iniciando Hermes Desktop…"),
    ("Hermes background process exited.", "O processo em segundo plano do Hermes foi encerrado."),
    ("Hermes background process exited during startup.", "O processo em segundo plano do Hermes foi encerrado durante a inicialização."),
    ("Backend stopped", "Backend parado"),
    ("Desktop boot failed", "Falha na inicialização do Desktop"),
    ("Lost connection to the gateway", "Conexão com o gateway perdida"),
    ("Gateway sign-in required", "Login no gateway necessário"),
    ("Desktop IPC bridge is unavailable.", "A ponte IPC do Desktop está indisponível."),
    ("Hermes couldn't start", "O Hermes não pôde ser iniciado"),
    ("The background gateway didn't come up. Try one of the recovery steps below. Nothing here deletes your chats or settings.", "O gateway em segundo plano não iniciou. Tente uma das etapas de recuperação abaixo. Nenhuma das opções exclui seus chats ou configurações."),
    ("Remote gateway sign-in required", "Login remoto no gateway necessário"),
    ("Your remote gateway session has expired. Sign in again to reconnect. Nothing here deletes your chats or settings.", "Sua sessão no gateway remoto expirou. Faça login novamente. Nenhuma das opções exclui seus chats ou configurações."),
    ("Repair install", "Reparar instalação"),
    ("Use local gateway", "Usar gateway local"),
    ("Gateway settings", "Configurações do gateway"),
    ("Open logs", "Abrir logs"),
    ("Repair re-runs the installer and can take a few minutes on a fresh machine.", "Reparar executa o instalador novamente e pode levar alguns minutos."),
    ("Signs out of the saved remote browser session, then opens", "Encerra a sessão remota salva e abre"),
    ("Use local gateway to switch to the bundled backend instead.", "Use o gateway local para alternar para o backend integrado."),
    ("Sign out & sign in", "Sair e Entrar"),
    ("Check the gateway URL and sign-in under Gateway settings, or switch to the local gateway.", "Verifique a URL do gateway e o login nas configurações, ou mude para o gateway local."),
    ("Nous Cloud agent is down", "O agente da Nous Cloud está inativo"),
    ("The Nous-managed cloud agent this gateway connects to is returning a server error. It cannot be restarted from here — check its status, switch to the local gateway, or get support.", "O agente gerenciado pela Nous retornou um erro. Ele não pode ser reiniciado por aqui — verifique o status ou obtenha suporte."),
    ("The buttons below open the Nous Portal (instance status and controls) and our Discord for support.", "Os botões abaixo abrem o Portal Nous e nosso Discord para suporte."),
    ("Check Portal status", "Verificar status no Portal"),
    ("Get help on Discord", "Obter ajuda no Discord"),
    ("Hide recent logs", "Ocultar logs recentes"),
    ("Show recent logs", "Mostrar logs recentes"),
    ("Signed in", "Conectado"),
    ("Sign-in incomplete", "Login incompleto"),
    ("The login window closed before authentication finished.", "A janela de login fechou antes da conclusão da autenticação."),
    ("Sign-in failed", "Falha no login"),
    ("Sign in to remote gateway", "Fazer login no gateway remoto"),
    ("Sign in with", "Entrar com"),
    ("your identity provider", "seu provedor de identidade"),
    
    # Notifications and Errors
    ("Backend out of date", "Backend desatualizado"),
    ("Your Hermes backend is older than this desktop build and may not work correctly. Update to align them.", "O backend do Hermes é mais antigo que esta compilação do desktop. Atualize para alinhá-los."),
    ("Unsupported install method", "Método de instalação não suportado"),
    ("Update Hermes", "Atualizar Hermes"),
    ("Update ready", "Atualização pronta"),
    ("A new update is available.", "Uma nova atualização está disponível."),
    ("MCP server needs re-authentication", "O servidor MCP precisa de reautenticação"),
    ("MCP needs re-authentication.", "O MCP precisa de reautenticação."),
    ("MCP server unreachable", "Servidor MCP inacessível"),
    ("MCP failed its health check.", "A verificação de saúde do MCP falhou."),
    ("Sign in", "Entrar"),
    ("ElevenLabs STT needs ELEVENLABS_API_KEY.", "ElevenLabs STT precisa de ELEVENLABS_API_KEY."),
    ("ElevenLabs rejected the API key (401).", "ElevenLabs rejeitou a chave de API (401)."),
    ("Disk full — free some space, then try again.", "Disco cheio — libere espaço e tente novamente."),
    ("Gateway authentication failed — check your API_SERVER_KEY.", "Falha na autenticação do Gateway — verifique API_SERVER_KEY."),
    ("The desktop backend rejected that request (405 Method Not Allowed). Try restarting Hermes Desktop.", "O backend do desktop rejeitou a solicitação (405). Tente reiniciar o aplicativo."),
    ("Microphone permission was denied.", "A permissão do microfone foi negada."),
    ("OpenAI rejected the API key.", "OpenAI rejeitou a chave de API."),
    ("OpenAI TTS needs VOICE_TOOLS_OPENAI_KEY or OPENAI_API_KEY.", "OpenAI TTS precisa da VOICE_TOOLS_OPENAI_KEY ou OPENAI_API_KEY."),
    
    # Voice
    ("Configure speech-to-text to use voice mode.", "Configure a conversão fala-para-texto para usar o modo de voz."),
    ("Could not start voice session", "Não foi possível iniciar a sessão de voz"),
    ("Microphone access denied.", "Acesso ao microfone negado."),
    ("Microphone constraints are not supported by this device.", "Restrições do microfone não são suportadas por este dispositivo."),
    ("Microphone failed", "Falha no microfone"),
    ("Microphone is already in use by another app.", "O microfone já está sendo usado por outro aplicativo."),
    ("Could not start microphone recording.", "Não foi possível iniciar a gravação do microfone."),
    ("This runtime does not support microphone recording.", "O runtime não suporta gravação de microfone."),
    ("No microphone was found.", "Nenhum microfone encontrado."),
    ("No speech detected", "Nenhuma fala detectada"),
    ("Voice playback failed", "Falha na reprodução de voz"),
    ("Voice recording failed", "Falha na gravação de voz"),
    ("Say \"${phrase}\" to end the voice chat.", "Diga \"${phrase}\" para encerrar o chat de voz."),
    ("Voice transcription failed", "Falha na transcrição de voz"),
    ("Voice transcription is not available yet.", "A transcrição de voz ainda não está disponível."),
    ("Try recording again.", "Tente gravar novamente."),
    ("Voice unavailable", "Voz indisponível"),
    
    # Billing & Native
    ("Approval needed", "Aprovação necessária"),
    ("Approve", "Aprovar"),
    ("Reject", "Rejeitar"),
    ("Input needed", "Entrada necessária"),
    ("Hermes is waiting for your response.", "O Hermes está aguardando sua resposta."),
    ("Hermes finished", "Hermes terminou"),
    ("Turn failed", "O turno falhou"),
    ("Background task finished", "Tarefa em segundo plano concluída"),
    ("Background task failed", "A tarefa em segundo plano falhou"),
    ("Credits", "Créditos"),
    ("Out of Nous credits", "Sem créditos Nous"),
    ("Out of credits —", "Sem créditos —"),
    ("Your account is out of credits. Add credits to keep going.", "Sua conta está sem créditos. Adicione mais para continuar."),
    ("Open billing", "Abrir faturamento"),
    ("Add credits", "Adicionar créditos"),
    
    # Find In Page
    ("Next match", "Próxima ocorrência"),
    ("Previous match", "Ocorrência anterior")
]

replace_in_file(ptbr_file, ptbr_replacements)
print('Translated more missing UI strings (Notifications, Errors, Diagnostics).')
