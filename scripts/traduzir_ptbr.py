#!/usr/bin/env python3
"""
Script para traduzir o arquivo pt-br.ts do Hermes Agent Desktop.
Mantém a estrutura TypeScript e traduz apenas os valores das strings.
Termos técnicos em inglês são preservados.
"""

import re
from pathlib import Path

# Caminhos dos arquivos
REPO_ROOT = Path("E:/GitHub/hermes-agent")
EN_FILE = REPO_ROOT / "apps" / "desktop" / "src" / "i18n" / "en.ts"
PTBR_FILE = REPO_ROOT / "apps" / "desktop" / "src" / "i18n" / "pt-br.ts"

# Termos técnicos que NÃO devem ser traduzidos
TERMOS_TECNICOS = {
    # Protocols & Standards
    'HTTP', 'HTTPS', 'WebSocket', 'TCP', 'UDP', 'IP', 'URL', 'URI', 'API',
    'JSON', 'XML', 'YAML', 'HTML', 'CSS', 'JavaScript', 'TypeScript', 'SQL',
    'OAuth', 'OpenID', 'JWT', 'SSH', 'SFTP', 'FTP', 'SMTP', 'IMAP', 'DNS',
    
    # Programming
    'function', 'variable', 'parameter', 'argument', 'return', 'import',
    'export', 'class', 'interface', 'type', 'object', 'array', 'string',
    'number', 'boolean', 'null', 'undefined', 'true', 'false', 'void',
    'any', 'unknown', 'never', 'Promise', 'async', 'await', 'yield',
    'constructor', 'method', 'property', 'event', 'handler', 'callback',
    'lambda', 'arrow function', 'template literal', 'regex', 'RegExp',
    
    # Tech Concepts
    'token', 'tokens', 'session', 'sessions', 'cache', 'caching', 'state',
    'context', 'plugin', 'plugins', 'module', 'modules', 'package', 'packages',
    'dependency', 'dependencies', 'framework', 'library', 'libraries',
    'endpoint', 'endpoints', 'route', 'routes', 'middleware',
    'database', 'databases', 'query', 'queries', 'index', 'indices',
    'authentication', 'authorization', 'encryption', 'decryption',
    
    # File System
    'file', 'files', 'directory', 'directories', 'folder', 'folders', 'path',
    'paths', 'relative', 'absolute', 'root', 'home', 'user',
    
    # UI/UX
    'UI', 'UX', 'component', 'components', 'props', 'state', 'hook', 'hooks',
    'render', 'rendering', 're-render', 'mount', 'unmount', 'focus', 'blur',
    'click', 'hover', 'scroll', 'resize', 'drag', 'drop',
    'modal', 'dialog', 'toast', 'notification', 'notifications',
    'sidebar', 'header', 'footer', 'navigation', 'navigate',
    
    # Network
    'request', 'requests', 'response', 'responses', 'payload', 'body',
    'headers', 'status code', 'timeout', 'retry', 'retrying',
    'streaming', 'stream', 'chunk', 'chunks', 'buffer', 'buffers',
    'client', 'clients', 'server', 'servers', 'backend', 'front-end', 'frontend',
    
    # Security
    'secure', 'security', 'permission', 'permissions', 'role', 'roles',
    'access', 'privacy', 'private', 'public', 'secret', 'key', 'keys',
    
    # Storage
    'memory', 'storage', 'disk', 'localStorage', 'sessionStorage',
    
    # Time
    'timestamp', 'timestamps', 'millisecond', 'milliseconds', 'second', 'seconds',
    'minute', 'minutes', 'hour', 'hours', 'day', 'days', 'week', 'weeks',
    'month', 'months', 'year', 'years',
    
    # Data
    'data', 'metadata', 'content', 'text', 'image', 'images', 'audio',
    'video', 'file', 'binary', 'base64', 'encoding', 'decoding',
    
    # Models & AI
    'model', 'models', 'provider', 'providers', 'inference', 'embedding',
    'embeddings', 'prompt', 'prompts', 'completion', 'completions',
    'generation', 'token', 'context window', 'temperature', 'top-p',
    'RAG', 'LLM', 'AI', 'ML', 'NLP',
    
    # System
    'process', 'processes', 'thread', 'threads', 'CPU', 'GPU', 'memory',
    'cache', 'environment', 'environments', 'variable', 'variables', 'config',
    'configuration', 'settings', 'preferences',
    
    # Platforms
    'Windows', 'macOS', 'Linux', 'iOS', 'Android', 'Web', 'Desktop',
    'Mobile', 'Browser', 'Chrome', 'Firefox', 'Edge', 'Safari',
    
    # Tools & Services
    'Git', 'GitHub', 'GitLab', 'Docker', 'Kubernetes', 'AWS', 'Azure', 'GCP',
    'Heroku', 'Vercel', 'Netlify', 'Cloudflare', 'Nginx', 'Apache',
    'PostgreSQL', 'MySQL', 'MongoDB', 'Redis', 'Elasticsearch',
    'Slack', 'Discord', 'Telegram', 'WhatsApp', 'Signal', 'Matrix',
    'Twitter', 'X', 'Facebook', 'Instagram', 'LinkedIn', 'YouTube',
    'Google', 'Microsoft', 'Apple', 'Amazon', 'Meta',
    
    # File Extensions
    '.ts', '.tsx', '.js', '.jsx', '.py', '.java', '.go', '.rs', '.cpp', '.c',
    '.h', '.hpp', '.cs', '.php', '.rb', '.swift', '.kt', '.m', '.mm',
    '.json', '.yaml', '.yml', '.toml', '.xml', '.html', '.css', '.scss',
    '.md', '.markdown', '.txt', '.csv', '.pdf', '.png', '.jpg', '.jpeg',
    '.gif', '.svg', '.webp', '.avif', '.ico', '.mp3', '.mp4', '.webm',
    '.zip', '.tar', '.gz', '.rar', '.7z',
    
    # Units
    'KB', 'MB', 'GB', 'TB', 'PB', 'bytes', 'kB', 'MB', 'GB', 'TB',
    'B', 'KiB', 'MiB', 'GiB', 'TiB',
    
    # Versioning
    'version', 'versions', 'release', 'releases', 'update', 'updates',
    'upgrade', 'upgrades', 'patch', 'patches', 'major', 'minor', 'beta',
    'alpha', 'RC', 'stable', 'unstable', 'deprecated',
    
    # Misc
    'ID', 'IDs', 'UUID', 'hash', 'hashed', 'hashing',
    'algorithm', 'algorithms', 'compile', 'compiling', 'compiled',
    'debug', 'debugging', 'debugger', 'test', 'tests', 'testing',
    'build', 'building', 'built', 'deploy', 'deploying', 'deployed',
    'run', 'running', 'start', 'starting', 'started', 'stop', 'stopping',
    'stopped', 'restart', 'restarting', 'restarted',
}

# Dicionário de tradução para termos comuns
TRADUCOES_COMUNS = {
    # Common actions
    'Apply': 'Aplicar',
    'Back': 'Voltar',
    'Save': 'Salvar',
    'Saving': 'Salvando…',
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
    'Free': 'Livre',
    'Loading': 'Carregando…',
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
    'On': 'Ativado',
    'Off': 'Desativado',
    
    # File operations
    'Reveal in Finder': 'Revelar no Finder',
    'Reveal in File Explorer': 'Revelar no Explorador de Arquivos',
    'Open Containing Folder': 'Abrir pasta contêiner',
    'Reveal in filetree': 'Revelar na árvore de arquivos',
    'Copy Path': 'Copiar caminho',
    'Copy Relative Path': 'Copiar caminho relativo',
    'Download': 'Baixar',
    'Saved': 'Salvo',
    'Download failed': 'Falha ao baixar',
    'Rename': 'Renomear',
    'Rename…': 'Renomear…',
    'New name': 'Novo nome',
    'Delete': 'Excluir',
    'It will be moved to the Trash — you can restore it from there.': 
        'Será movido para a Lixeira — você pode restaurá-lo de lá.',
    'Path copied': 'Caminho copiado',
    
    # Boot messages
    'Hermes Desktop is ready': 'Hermes Desktop está pronto',
    'Desktop boot failed': 'Falha ao inicializar o Desktop',
    'Connecting live desktop gateway': 'Conectando ao gateway desktop ao vivo',
    'Loading Hermes settings': 'Carregando configurações do Hermes',
    'Loading recent sessions': 'Carregando sessões recentes',
    'Reconnecting to the remote Hermes backend…': 'Reconectando ao backend remoto do Hermes…',
    'Starting desktop connection': 'Iniciando conexão desktop',
    'Starting Hermes Desktop…': 'Iniciando Hermes Desktop…',
    
    # Errors
    'Hermes background process exited.': 'Processo em segundo plano do Hermes foi encerrado.',
    'Hermes background process exited during startup.': 'Processo em segundo plano do Hermes foi encerrado durante a inicialização.',
    'Backend stopped': 'Backend parado',
    'Lost connection to the gateway': 'Conexão com o gateway perdida',
    'Gateway sign-in required': 'Login no gateway necessário',
    "Desktop IPC bridge is unavailable.": 'Ponte IPC do Desktop não está disponível.',
    
    # Failure messages
    "Hermes couldn't start": 'Hermes não pôde ser iniciado',
    "The background gateway didn't come up. Try one of the recovery steps below. Nothing here deletes your chats or settings.": 
        'O gateway em segundo plano não foi iniciado. Tente uma das etapas de recuperação abaixo. Nada aqui exclui seus chats ou configurações.',
    'Remote gateway sign-in required': 'Login no gateway remoto necessário',
    "Your remote gateway session has expired. Sign in again to reconnect. Nothing here deletes your chats or settings.": 
        'Sua sessão do gateway remoto expirou. Faça login novamente para reconectar. Nada aqui exclui seus chats ou configurações.',
    'Retry': 'Tentar novamente',
    'Repair install': 'Reparar instalação',
    'Use local gateway': 'Usar gateway local',
    'Gateway settings': 'Configurações do gateway',
    'Open logs': 'Abrir logs',
    "Repair re-runs the installer and can take a few minutes on a fresh machine.": 
        'Reparar executa o instalador novamente e pode demorar alguns minutos em uma máquina nova.',
}


def traduzir_texto(texto, contexto=""):
    """
    Traduz um texto do inglês para português Brasil.
    Mantém termos técnicos, variáveis e sintaxe TypeScript.
    """
    if not texto or not isinstance(texto, str):
        return texto
    
    # Verificar se é uma função lambda ou template literal
    if '=>' in texto or '${' in texto or texto.startswith('function') or texto.startswith('('):
        # Manter funções e templates intactos
        return texto
    
    # Verificar se é uma variável ou expressões TypeScript
    if re.match(r'^[a-zA-Z_$][a-zA-Z0-9_$]*$', texto):
        return texto
    
    # Traduzir usando o dicionário
    if texto in TRADUCOES_COMUNS:
        return TRADUCOES_COMUNS[texto]
    
    # Manter termos técnicos
    for termo in TERMOS_TECNICOS:
        # Case insensitive match
        if re.search(r'\b' + re.escape(termo) + r'\b', texto, re.IGNORECASE):
            # Não traduzir se o termo for encontrado
            return texto
    
    # Traduzir automaticamente (simplificado para o exemplo)
    # Em um ambiente real, você usaria uma API de tradução ou um dicionário completo
    return f"[TRADUZIR: {texto}]"


def processar_arquivo(en_path, ptbr_path):
    """
    Processa o arquivo de tradução.
    """
    with open(en_path, 'r', encoding='utf-8') as f:
        en_content = f.read()
    
    # Substituir 'export const en' por 'export const ptBR'
    en_content = en_content.replace('export const en:', 'export const ptBR:')
    
    # Processar cada linha para traduzir os valores
    lines = en_content.split('\n')
    translated_lines = []
    
    in_multiline_string = False
    current_string = []
    
    for line in lines:
        stripped = line.strip()
        
        # Detectar início de string multiline
        if stripped.startswith('"') or stripped.startswith("'") or stripped.startswith('`'):
            # Verificar se é o início de um template literal
            if stripped.startswith('`'):
                in_multiline_string = True
                current_string = [line]
                continue
            # Verificar se termina na mesma linha
            elif stripped.endswith('"') or stripped.endswith("'") or stripped.endswith(','):
                # String de uma linha
                translated_lines.append(line)
                continue
            else:
                in_multiline_string = True
                current_string = [line]
                continue
        
        if in_multiline_string:
            current_string.append(line)
            if stripped.endswith('"') or stripped.endswith("'") or stripped.endswith('`'):
                # Fim da string multiline
                full_string = '\n'.join(current_string)
                translated_lines.append(full_string)
                in_multiline_string = False
                current_string = []
            continue
        
        # Processar linha normal
        translated_lines.append(line)
    
    # Juntar tudo
    translated_content = '\n'.join(translated_lines)
    
    # Traduzir os valores das strings (simplificação - preciso de uma abordagem melhor)
    # Vou usar regex para encontrar padrões de chave: valor
    
    return translated_content


def criar_dicionario_completo():
    """
    Cria um dicionário completo de tradução lendo ambos os arquivos.
    """
    with open(EN_FILE, 'r', encoding='utf-8') as f:
        en_lines = f.readlines()
    
    with open(PTBR_FILE, 'r', encoding='utf-8') as f:
        ptbr_lines = f.readlines()
    
    # Analisar a estrutura
    en_structure = {}
    ptbr_structure = {}
    current_path_en = []
    current_path_ptbr = []
    
    for i, (en_line, ptbr_line) in enumerate(zip(en_lines, ptbr_lines)):
        # Ignorar linhas iguais (imports, etc.)
        if en_line.strip() == ptbr_line.strip():
            continue
        
        # Contar linhas
        if i >= 100:
            break
    
    print(f"Arquivos têm {len(en_lines)} linhas cada")
    print("Estrutura inicial:")
    for i in range(min(20, len(en_lines))):
        print(f"{i+1:3d}: EN: {en_lines[i].rstrip()}")
        print(f"     PT: {ptbr_lines[i].rstrip()}")


if __name__ == '__main__':
    print("Analisando arquivos de tradução...")
    criar_dicionario_completo()
    
    print("\n\nTraduzindo arquivo...")
    translated = processar_arquivo(EN_FILE, PTBR_FILE)
    
    # Salvar tradução inicial
    output_path = REPO_ROOT / "scripts" / "pt-br_traduzido.ts"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(translated)
    
    print(f"Arquivo traduzido salvo em: {output_path}")
