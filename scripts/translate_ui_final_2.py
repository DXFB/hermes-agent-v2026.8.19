import os

def replace_in_file(filepath, replacements):
    with open(filepath, 'r', encoding='utf-8') as f:
        c = f.read()

    for k, v in replacements:
        c = c.replace(k, v)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(c)

ptbr_file = 'apps/desktop/src/i18n/pt-br.ts'
ptbr_replacements = [
    # Top-level navigation / Settings / Sidebar
    ("archivedChats: 'Archived Chats',", "archivedChats: 'Chats Arquivados',"),
    ("gateway: 'Gateway connection...',", "gateway: 'Conexão com gateway...',"),
    ("keys: 'Search API keys...',", "keys: 'Pesquisar chaves de API...',"),
    ("mcp: 'Search MCP servers...',", "mcp: 'Pesquisar servidores MCP...',"),
    ("sessions: 'Search archived sessions...'", "sessions: 'Pesquisar sessões arquivadas...'"),
    
    # Archived Sessions panel
    ("sessions: {", "sessions: {"), # No change, just context
    ("loading: 'Loading archived sessions…',", "loading: 'Carregando sessões arquivadas…',"),
    ("archivedTitle: 'Archived sessions',", "archivedTitle: 'Sessões arquivadas',"),
    ("archivedIntro:\n        'Archived chats are hidden from the sidebar but keep all their messages. Ctrl/⌘-click a chat in the sidebar to archive it.',", "archivedIntro:\n        'Chats arquivados ficam ocultos na barra lateral, mas guardam todas as mensagens. Segure Ctrl/⌘ e clique num chat na barra para arquivá-lo.',"),
    ("emptyArchivedTitle: 'Nothing archived',", "emptyArchivedTitle: 'Nada arquivado',"),
    ("emptyArchivedDesc: 'Archive a chat to hide it here.',", "emptyArchivedDesc: 'Arquive um chat para ocultá-lo aqui.',"),
    ("unarchive: 'Unarchive',", "unarchive: 'Desarquivar',"),
    ("deleteConfirm: title => `Permanently delete \"${title}\"? This cannot be undone.`,", "deleteConfirm: title => `Excluir permanentemente \"${title}\"? Isso não pode ser desfeito.`,"),
    ("autoArchiveTitle: 'Auto-archive stale chats',", "autoArchiveTitle: 'Auto-arquivar chats inativos',"),
    ("autoArchiveDesc:\n        \"Automatically archive chats you haven't touched in a while. Pinned chats are never archived, and nothing is deleted — archived chats just move here.\",", "autoArchiveDesc:\n        'Arquiva automaticamente chats inativos. Chats fixados nunca são arquivados, e nada é excluído — eles apenas vêm para cá.',"),
    ("autoArchiveDaysLabel: 'Archive after',", "autoArchiveDaysLabel: 'Arquivar após',"),
    ("autoArchiveDaysUnit: 'days of inactivity',", "autoArchiveDaysUnit: 'dias de inatividade',"),
    ("autoArchiveFailed: 'Could not update auto-archive',", "autoArchiveFailed: 'Não foi possível atualizar o auto-arquivamento',"),
    
    # Other scattered settings / UI strings
    ("skillDisabled: 'Skill disabled',", "skillDisabled: 'Skill desativada',"),
    ("toolsetEnabled: 'Toolset enabled',", "toolsetEnabled: 'Toolset ativado',"),
    ("toolsetDisabled: 'Toolset disabled',", "toolsetDisabled: 'Toolset desativado',"),
    ("appliesToNewSessions: name => `${name} applies to new sessions.`,", "appliesToNewSessions: name => `${name} se aplica a novas sessões.`,"),
    ("failedToUpdate: name => `Failed to update ${name}`,", "failedToUpdate: name => `Falha ao atualizar ${name}`,"),
    ("sortMostUsed: 'Most used',", "sortMostUsed: 'Mais usados',"),
    ("sortAlpha: 'A–Z',", "sortAlpha: 'A–Z',"),
    ("emptyNoneFound: noun => `No ${noun} found`,", "emptyNoneFound: noun => `Nenhum ${noun} encontrado`,"),
    ("emptyNothingMatches: query => `Nothing matches “${query}”.`,", "emptyNothingMatches: query => `Nada corresponde a “${query}”.`,"),
    ("emptyNoneAvailable: noun => `No ${noun} available yet.`,", "emptyNoneAvailable: noun => `Nenhum ${noun} disponível ainda.`,"),
    ("changesApplyNewSessions: 'Changes apply to new sessions.',", "changesApplyNewSessions: 'Mudanças se aplicam a novas sessões.',"),
    ("skillUpdated: 'Skill updated',", "skillUpdated: 'Skill atualizada',"),
    ("edit: 'Edit',", "edit: 'Editar',"),
    ("archive: 'Archive',", "archive: 'Arquivar',"),
    ("settingsFields: 'Settings fields',", "settingsFields: 'Campos de configuração',"),
    ("mcpServers: 'MCP servers',", "mcpServers: 'Servidores MCP',"),
    ("archivedChats: 'Archived chats',", "archivedChats: 'Chats arquivados',"),
    ("sections: { maintenance: 'Maintenance', sessions: 'Sessions', system: 'System', usage: 'Usage' },", "sections: { maintenance: 'Manutenção', sessions: 'Sessões', system: 'Sistema', usage: 'Uso' },"),
    ("maintenance: 'Diagnostics, backups, curator, and memory data',", "maintenance: 'Diagnósticos, backups, curadoria e memória',"),
    ("sessions: 'Search and manage sessions',", "sessions: 'Buscar e gerenciar sessões',"),
    ("system: 'Status, logs, and system actions',", "system: 'Status, logs e ações do sistema',"),
    ("usage: 'Token, cost, and skill activity over time'", "usage: 'Tokens, custos e atividade de skills no tempo'"),
    ("artifacts: { title: 'Artifacts', detail: 'Browse generated outputs' }", "artifacts: { title: 'Artefatos', detail: 'Navegar nas saídas geradas' }"),
    ("sessions: { title: 'Sessions panel', detail: 'Search, pin, and manage sessions' },", "sessions: { title: 'Painel de sessões', detail: 'Buscar, fixar e gerenciar sessões' },"),
    ("system: { title: 'System panel', detail: 'Gateway status, logs, restart/update' },", "system: { title: 'Painel do Sistema', detail: 'Status do gateway, logs, reiniciar/atualizar' },"),
    ("usage: { title: 'Usage panel', detail: 'Token, cost, and skill activity' }", "usage: { title: 'Painel de Uso', detail: 'Tokens, custo e atividade das skills' }"),
    ("providerNavigate: 'Navigate',", "providerNavigate: 'Navegar',"),
    ("providerSessions: 'Sessions',", "providerSessions: 'Sessões',"),
    ("refresh: 'Refresh',", "refresh: 'Atualizar',"),
    ("refreshing: 'Refreshing...',", "refreshing: 'Atualizando...',"),
    ("noResults: 'No matching results found.',", "noResults: 'Nenhum resultado correspondente.',"),
    ("unpinSession: 'Unpin session',", "unpinSession: 'Desafixar sessão',"),
    ("exportSession: 'Export session',", "exportSession: 'Exportar sessão',"),
    ("deleteSession: 'Delete session',", "deleteSession: 'Excluir sessão',"),
    ("noSessions: 'No sessions yet.',", "noSessions: 'Nenhuma sessão ainda.',"),
    ("gatewayRunning: 'Messaging gateway running',", "gatewayRunning: 'Gateway de mensagens em execução',"),
    ("gatewayStopped: 'Messaging gateway stopped',", "gatewayStopped: 'Gateway de mensagens parado',"),
    ("hermesActiveSessions: (version, count) => `Hermes ${version} · Active sessions ${count}`,", "hermesActiveSessions: (version, count) => `Hermes ${version} · ${count} sessões ativas`,"),
    ("restartGateway: 'Restart gateway',", "restartGateway: 'Reiniciar gateway',"),
    ("openBrowser: 'Open browser',", "openBrowser: 'Abrir navegador',"),
    ("gatewayRestartFailed: 'Gateway restart failed.',", "gatewayRestartFailed: 'Falha ao reiniciar o gateway.',"),
    ("recentLogs: 'Recent logs',", "recentLogs: 'Logs recentes',"),
    ("noLogs: 'No logs loaded yet.',", "noLogs: 'Nenhum log carregado.',"),
    ("days: count => `${count}d`,", "days: count => `${count}d`,"),
    ("statSessions: 'Sessions',", "statSessions: 'Sessões',"),
    ("statApiCalls: 'API calls',", "statApiCalls: 'Chamadas de API',"),
    ("statTokens: 'Tokens in/out',", "statTokens: 'Tokens (in/out)',"),
    ("statCost: 'Est. cost',", "statCost: 'Custo est.',"),
    ("noSessions: 'No sessions yet',", "noSessions: 'Nenhuma sessão ainda',"),
    ("noFilterMatches: 'No sessions match these filters',", "noFilterMatches: 'Nenhuma sessão corresponde a esses filtros',"),
    ("sectionLabel: 'Projects',", "sectionLabel: 'Projetos',")
]

replace_in_file(ptbr_file, ptbr_replacements)

# Additional Constants fixes for Workspace/Advanced
consts_replacements = [
    ("'Diretório de Trabalho'", "'Diretório de Trabalho'"),
    ("'Execution Backend'", "'Backend de Execução'"),
    ("'Command Timeout'", "'Tempo Limite de Comando'"),
    ("'Docker Image'", "'Imagem Docker'"),
    ("'Singularity Image'", "'Imagem Singularity'"),
    ("'Modal Image'", "'Imagem Modal'"),
    ("'Daytona Image'", "'Imagem Daytona'"),
    ("'Terminal Output Limit'", "'Limite de Saída do Terminal'"),
    ("'File Page Limit'", "'Limite de Página de Arquivo'"),
    ("'Line Length Limit'", "'Limite de Tamanho da Linha'"),
    ("'Checkpoint Limit'", "'Limite de Checkpoints'"),
    ("'Voice Shortcut'", "'Atalho de Voz'"),
    ("'Max Recording Length'", "'Tempo Máximo de Gravação'"),
    ("'Read Responses Aloud'", "'Ler Respostas em Voz Alta'"),
    ("'Speech To Text'", "'Voz para Texto (STT)'"),
    ("'Echo Transcripts'", "'Ecoar Transcrições'"),
    ("'Speech-To-Text Provider'", "'Provedor de STT'"),
    ("'Local Transcription Model'", "'Modelo de Transcrição Local'"),
    ("'Transcription Language'", "'Idioma de Transcrição'"),
    ("'OpenAI STT Model'", "'Modelo STT OpenAI'"),
    ("'Groq STT Model'", "'Modelo STT Groq'"),
    ("'Mistral STT Model'", "'Modelo STT Mistral'"),
    ("'ElevenLabs STT Model'", "'Modelo STT ElevenLabs'"),
    ("'ElevenLabs Language'", "'Idioma ElevenLabs'"),
    ("'Tag Audio Events'", "'Marcar Eventos de Áudio'"),
    ("'Speaker Diarization'", "'Diarização de Locutor'"),
    ("'Text-To-Speech Provider'", "'Provedor de Texto para Voz (TTS)'"),
    ("'Edge Voice'", "'Voz Edge'"),
    ("'OpenAI TTS Model'", "'Modelo TTS OpenAI'"),
    ("'OpenAI Voice'", "'Voz OpenAI'"),
    ("'ElevenLabs Voice'", "'Voz ElevenLabs'"),
    ("'ElevenLabs Model'", "'Modelo ElevenLabs'"),
    ("'xAI (Grok) Voice'", "'Voz xAI (Grok)'"),
    ("'xAI Language'", "'Idioma xAI'"),
    ("'xAI Playback Speed'", "'Velocidade de Reprodução xAI'"),
    ("'xAI Auto Speech Tags'", "'Tags Automáticas de Fala xAI'"),
    ("'xAI Streaming Latency Optimization'", "'Otimização de Latência xAI'"),
    ("'xAI Sample Rate'", "'Taxa de Amostragem xAI'"),
    ("'xAI Bit Rate'", "'Taxa de Bits xAI'"),
    ("'MiniMax TTS Model'", "'Modelo TTS MiniMax'"),
    ("'MiniMax Voice'", "'Voz MiniMax'"),
    ("'Mistral TTS Model'", "'Modelo TTS Mistral'"),
    ("'Mistral Voice'", "'Voz Mistral'"),
    ("'Gemini TTS Model'", "'Modelo TTS Gemini'"),
    ("'Gemini Voice'", "'Voz Gemini'"),
    ("'NeuTTS Model'", "'Modelo NeuTTS'"),
    ("'NeuTTS Device'", "'Dispositivo NeuTTS'"),
    ("'Default Model'", "'Modelo Padrão'"),
    ("'Context Window'", "'Janela de Contexto'"),
    ("'Fallback Models'", "'Modelos de Fallback'"),
    ("'Enabled Toolsets'", "'Ferramentas Habilitadas'"),
    ("'Timezone'", "'Fuso Horário'"),
    ("'Personality'", "'Personalidade'"),
    ("'Reasoning Blocks'", "'Blocos de Raciocínio'"),
    ("'Max Agent Steps'", "'Passos Máximos do Agente'"),
    ("'Image Attachments'", "'Anexos de Imagem'"),
    ("'API Retries'", "'Tentativas de API'"),
    ("'Service Tier'", "'Nível de Serviço'"),
    ("'Tool-Use Enforcement'", "'Imposição de Uso de Ferramentas'")
]
consts_file = 'apps/desktop/src/app/settings/constants.ts'
replace_in_file(consts_file, consts_replacements)

print('Everything successfully translated part 2!')
