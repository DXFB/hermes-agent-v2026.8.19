import json

replacements = {
    'Persistent Memory': 'Memória Persistente',
    'Save durable memories that can help future sessions.': 'Salva memórias duráveis que ajudam em sessões futuras.',
    'User Profile': 'Perfil do Usuário',
    'Maintain a compact profile of user preferences.': 'Mantém um perfil compacto com as preferências do usuário.',
    'Memory Budget': 'Orçamento de Memória',
    'Profile Budget': 'Orçamento do Perfil',
    'Memory Provider': 'Provedor de Memória',
    'Memory provider plugin': 'Plugin provedor de memória',
    'Context Engine': 'Motor de Contexto',
    'Strategy for managing long conversations near the context limit.': 'Estratégia para conversas longas perto do limite de contexto.',
    'Auto-Compression': 'Compressão Automática',
    'Summarize older context when conversations get large.': 'Resume contexto antigo quando a conversa cresce.',
    'Compression Threshold': 'Limite para Compressão',
    'Compression Target': 'Alvo da Compressão',
    'Protected Recent Messages': 'Mensagens Recentes Protegidas',

    'Approval Mode': 'Modo de Aprovação',
    'How Hermes handles commands that need explicit approval.': 'Como o Hermes lida com comandos que precisam de aprovação explícita.',
    'Approval Timeout': 'Tempo Limite de Aprovação',
    'How long approval prompts wait before timing out.': 'Quanto tempo o aviso aguarda antes de expirar.',
    'Confirm MCP Reloads': 'Confirmar Recarregamento de MCP',
    'Command Allowlist': 'Comandos Permitidos',
    'Redact Secrets': 'Ocultar Segredos',
    'Hide detected secrets from model-visible content when possible.': 'Oculta segredos detectados do conteúdo visível para o modelo, quando possível.',
    'Allow Private URLs': 'Permitir URLs Privadas',
    'Browser Private URLs': 'URLs Privadas no Navegador',
    'Local Browser For Private URLs': 'Navegador Local para URLs Privadas',
    'File Checkpoints': 'Checkpoints de Arquivos',
    'Create rollback snapshots before file edits.': 'Cria snapshots para reversão antes de edições em arquivos.',

    'Working Directory': 'Diretório de Trabalho',
    'Default project folder for tool and terminal work.': 'Pasta padrão do projeto para ferramentas e terminal.',
    'Automatic Repository Discovery': 'Descoberta Automática de Repositório',
    'Scan local folders for Git repositories to show in Projects.': 'Verifica pastas locais por repositórios Git para mostrar em Projetos.',
    'Repository Discovery Roots': 'Raízes de Descoberta',
    'Folders to scan. Leave empty to scan your home directory.': 'Pastas para verificar. Deixe em branco para verificar a pasta do usuário.',
    'Excluded Repository Paths': 'Caminhos Excluídos',
    'Folders and their descendants to skip during repository discovery.': 'Pastas ignoradas durante a descoberta de repositórios.',
    'Code Execution Mode': 'Modo de Execução de Código',
    'How strictly code execution is scoped to the current project.': 'Quão restrita a execução de código é ao projeto atual.',
    'Persistent Shell': 'Shell Persistente',
    'Keep shell state between commands when the backend supports it.': 'Mantém o estado do shell entre os comandos, quando suportado.',
    'Environment Passthrough': 'Repasse de Ambiente',
    'Environment variables to pass into tool execution.': 'Variáveis de ambiente repassadas para a execução de ferramentas.',
    'File Read Limit': 'Limite de Leitura de Arquivo',
    'Maximum characters Hermes can read from one file request.': 'Máximo de caracteres que o Hermes pode ler em uma solicitação de arquivo.'
}

with open('apps/desktop/src/app/settings/constants.ts', 'r', encoding='utf-8') as f:
    c = f.read()

for k, v in replacements.items():
    # Replace single-quoted versions
    c = c.replace(f"'{k}'", f"'{v}'")
    # Replace double-quoted versions just in case
    c = c.replace(f'"{k}"', f'"{v}"')
    # Replace template literal versions
    c = c.replace(f'`{k}`', f'`{v}`')

with open('apps/desktop/src/app/settings/constants.ts', 'w', encoding='utf-8') as f:
    f.write(c)

print("Constants updated successfully!")
