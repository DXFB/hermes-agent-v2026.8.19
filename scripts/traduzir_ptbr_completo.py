#!/usr/bin/env python3
"""
Script para tradução COMPLETA do arquivo pt-br.ts para Português Brasil.
Mantém 100% da sintaxe TypeScript válida e preserva termos técnicos em inglês.

Uso:
    python scripts/traduzir_ptbr_completo.py
"""

import re
import json
from pathlib import Path
from typing import Dict, Any, List, Tuple

# Caminhos
REPO_ROOT = Path(__file__).parent.parent
EN_FILE = REPO_ROOT / "apps" / "desktop" / "src" / "i18n" / "en.ts"
PTBR_FILE = REPO_ROOT / "apps" / "desktop" / "src" / "i18n" / "pt-br.ts"
BACKUP_FILE = PTBR_FILE.with_suffix('.backup.ts')

# Dicionário de tradução manual para termos específicos
# Formato: "termo_ingles": ["tradução1", "tradução2"]
TRADUCOES_MANUAIS = {
    # Common
    "Apply": ["Aplicar"],
    "Back": ["Voltar"],
    "Save": ["Salvar"],
    "Saving": ["Salvando"],
    "Cancel": ["Cancelar"],
    "Change": ["Alterar"],
    "Choose": ["Escolher"],
    "Clear": ["Limpar"],
    "Close": ["Fechar"],
    "Collapse": ["Recolher"],
    "Confirm": ["Confirmar"],
    "Connect": ["Conectar"],
    "Connecting": ["Conectando"],
    "Continue": ["Continuar"],
    "Copied": ["Copiado"],
    "Copy": ["Copiar"],
    "Copy failed": ["Falha ao copiar"],
    "Delete": ["Excluir"],
    "Docs": ["Documentação"],
    "Done": ["Concluído"],
    "Error": ["Erros"],
    "Expand": ["Expandir"],
    "Failed": ["Falhou"],
    "Format JSON": ["Formatar JSON"],
    "Free": ["Grátis"],
    "Loading": ["Carregando"],
    "Not set": ["Não definido"],
    "Refresh": ["Atualizar"],
    "Remove": ["Remover"],
    "Replace": ["Substituir"],
    "Retry": ["Tentar novamente"],
    "Run": ["Executar"],
    "Send": ["Enviar"],
    "Set": ["Definir"],
    "Skip": ["Pular"],
    "Update": ["Atualizar"],
    "On": ["Ativado"],
    "Off": ["Desativado"],
    
    # File Menu
    "Reveal in Finder": ["Mostrar no Finder"],
    "Reveal in File Explorer": ["Mostrar no Explorador de Arquivos"],
    "Open Containing Folder": ["Abrir pasta contendo"],
    "Reveal in filetree": ["Mostrar na árvore de arquivos"],
    "Copy Path": ["Copiar caminho"],
    "Copy Relative Path": ["Copiar caminho relativo"],
    "Download": ["Baixar"],
    "Saved": ["Salvo"],
    "Download failed": ["Falha ao baixar"],
    "Rename": ["Renomear"],
    "Delete": ["Excluir"],
    "New name": ["Novo nome"],
    "Delete ${name}?": ["Excluir ${name}?"],
    "It will be moved to the Trash": ["Será movido para a lixeira"],
    "Path copied": ["Caminho copiado"],
    
    # Boot
    "Hermes Desktop is ready": ["Hermes Desktop está pronto"],
    "Desktop boot failed": ["Falha ao iniciar o Desktop"],
    "Connecting live desktop gateway": ["Conectando ao gateway desktop ao vivo"],
    "Loading Hermes settings": ["Carregando configurações do Hermes"],
    "Loading recent sessions": ["Carregando sessões recentes"],
    "Reconnecting to the remote Hermes backend": ["Reconectando ao backend remoto do Hermes"],
    "Starting desktop connection": ["Iniciando conexão desktop"],
    "Starting Hermes Desktop": ["Iniciando Hermes Desktop"],
    "Hermes background process exited": ["Processo em segundo plano do Hermes foi encerrado"],
    "Hermes background process exited during startup": ["Processo em segundo plano do Hermes foi encerrado durante a inicialização"],
    "Backend stopped": ["Backend parado"],
    "Lost connection to the gateway": ["Conexão com o gateway perdida"],
    "Gateway sign-in required": ["Login no gateway necessário"],
    "Desktop IPC bridge is unavailable": ["Ponte IPC desktop não está disponível"],
    
    "The background gateway didn't come up": ["O gateway em segundo plano não foi iniciado"],
    "Try one of the recovery steps below": ["Tente uma das etapas de recuperação abaixo"],
    "Nothing here deletes your chats or settings": ["Nada aqui exclui seus chats ou configurações"],
    "Your remote gateway session has expired": ["Sua sessão do gateway remoto expirou"],
    "Sign in again to reconnect": ["Faça login novamente para reconectar"],
    "Retry": ["Tentar novamente"],
    "Repair install": ["Reparar instalação"],
    "Use local gateway": ["Usar gateway local"],
    "Gateway settings": ["Configurações do gateway"],
    "Back": ["Voltar"],
    "Open logs": ["Abrir logs"],
    "Repair re-runs the installer": ["O reparo executa o instalador novamente"],
    
    # Chat
    "New chat": ["Novo chat"],
    "Chat with ${name}": ["Chat com ${name}"],
    "Continue last chat": ["Continuar último chat"],
    "No active agent": ["Nenhum agente ativo"],
    "Select an agent": ["Selecione um agente"],
    "Start chatting with ${name}": ["Comece a conversar com ${name}"],
    "No sessions yet": ["Nenhuma sessão ainda"],
    "Start a new chat to begin": ["Inicie um novo chat para começar"],
    "Type a message": ["Digite uma mensagem"],
    "Send a message": ["Enviar uma mensagem"],
    "Stop generating": ["Parar geração"],
    "Regenerate response": ["Regenerar resposta"],
    "Copy last response": ["Copiar última resposta"],
    "Edit last prompt": ["Editar último prompt"],
    "New chat with ${name}": ["Novo chat com ${name}"],
    
    # Settings
    "Settings": ["Configurações"],
    "General": ["Geral"],
    "Appearance": ["Aparência"],
    "Behavior": ["Comportamento"],
    "Features": ["Recursos"],
    "Experimental": ["Experimental"],
    "About": ["Sobre"],
    "Theme": ["Tema"],
    "System": ["Sistema"],
    "Light": ["Claro"],
    "Dark": ["Escuro"],
    "Auto": ["Automático"],
    "Language": ["Idioma"],
    "Font Size": ["Tamanho da fonte"],
    "Small": ["Pequena"],
    "Medium": ["Média"],
    "Large": ["Grande"],
    
    # Models
    "Model": ["Modelo"],
    "Provider": ["Provedor"],
    "Default model": ["Modelo padrão"],
    "Available models": ["Modelos disponíveis"],
    "Select a model": ["Selecione um modelo"],
    "No models available": ["Nenhum modelo disponível"],
    
    # Terminal
    "Terminal": ["Terminal"],
    "Open terminal": ["Abrir terminal"],
    "New terminal": ["Novo terminal"],
    "Command": ["Comando"],
    "Working directory": ["Diretório de trabalho"],
    "Run in background": ["Executar em segundo plano"],
    
    # Browser
    "Browser": ["Navegador"],
    "Open browser": ["Abrir navegador"],
    "Navigate to URL": ["Navegar para URL"],
    "Take screenshot": ["Tirar captura de tela"],
    "Browser tools": ["Ferramentas do navegador"],
    
    # Tools
    "Tools": ["Ferramentas"],
    "Available tools": ["Ferramentas disponíveis"],
    "Tool settings": ["Configurações de ferramentas"],
    "Enable all": ["Ativar todas"],
    "Disable all": ["Desativar todas"],
    
    # Sessions
    "Sessions": ["Sessões"],
    "Session history": ["Histórico de sessões"],
    "Session name": ["Nome da sessão"],
    "Rename session": ["Renomear sessão"],
    "Delete session": ["Excluir sessão"],
    "Export session": ["Exportar sessão"],
    "Import session": ["Importar sessão"],
    
    # Memory
    "Memory": ["Memória"],
    "Memory settings": ["Configurações de memória"],
    "Clear memory": ["Limpar memória"],
    "Export memory": ["Exportar memória"],
    
    # Search
    "Search": ["Pesquisar"],
    "Search sessions": ["Pesquisar sessões"],
    "Search messages": ["Pesquisar mensagens"],
    "No results found": ["Nenhum resultado encontrado"],
    
    # Plugins
    "Plugins": ["Plugins"],
    "Install plugin": ["Instalar plugin"],
    "Uninstall plugin": ["Desinstalar plugin"],
    "Plugin settings": ["Configurações do plugin"],
    
    # Notifications
    "Notifications": ["Notificações"],
    "Notification settings": ["Configurações de notificações"],
    "Enable notifications": ["Ativar notificações"],
    
    # Help
    "Help": ["Ajuda"],
    "Documentation": ["Documentação"],
    "Community": ["Comunidade"],
    "Report an issue": ["Reportar um problema"],
    
    # Updates
    "Updates": ["Atualizações"],
    "Check for updates": ["Verificar atualizações"],
    "Update available": ["Atualização disponível"],
    "Updating": ["Atualizando"],
    
    # Error messages
    "Something went wrong": ["Algo deu errado"],
    "Please try again": ["Por favor, tente novamente"],
    "Invalid input": ["Entrada inválida"],
    "Connection failed": ["Falha na conexão"],
    "Timeout": ["Tempo esgotado"],
    "Not found": ["Não encontrado"],
    "Access denied": ["Acesso negado"],
    
    # Success messages
    "Success": ["Sucesso"],
    "Completed": ["Concluído"],
    "Ready": ["Pronto"],
    
    # Actions
    "Create": ["Criar"],
    "Edit": ["Editar"],
    "View": ["Visualizar"],
    "Share": ["Compartilhar"],
    "Export": ["Exportar"],
    "Import": ["Importar"],
    "Refresh": ["Atualizar"],
    "Reset": ["Redefinir"],
    
    # States
    "Enabled": ["Ativado"],
    "Disabled": ["Desativado"],
    "Active": ["Ativo"],
    "Inactive": ["Inativo"],
    "Pending": ["Pendente"],
    "Completed": ["Concluído"],
    
    # Time
    "Now": ["Agora"],
    "Today": ["Hoje"],
    "Yesterday": ["Ontem"],
    "Tomorrow": ["Amanhã"],
    "Just now": ["Agora mesmo"],
    "minutes ago": ["minutos atrás"],
    "hours ago": ["horas atrás"],
    "days ago": ["dias atrás"],
    
    # Units
    "seconds": ["segundos"],
    "minutes": ["minutos"],
    "hours": ["horas"],
    "days": ["dias"],
    "weeks": ["semanas"],
    "months": ["meses"],
    "years": ["anos"],
    
    # File types
    "File": ["Arquivo"],
    "Files": ["Arquivos"],
    "Folder": ["Pasta"],
    "Folders": ["Pastas"],
    "Image": ["Imagem"],
    "Images": ["Imagens"],
    "Document": ["Documento"],
    "Documents": ["Documentos"],
    
    # Directions
    "Left": ["Esquerda"],
    "Right": ["Direita"],
    "Up": ["Acima"],
    "Down": ["Abaixo"],
    "Top": ["Topo"],
    "Bottom": ["Inferior"],
}

# Termos que NÃO devem ser traduzidos (manter em inglês)
TERMOS_TECNICOS = {
    "API", "JSON", "URL", "HTTP", "HTTPS", "TypeScript", "JavaScript",
    "Python", "React", "Node", "npm", "yarn", "Git", "GitHub", "Docker",
    "Terminal", "Browser", "Server", "Client", "Database", "SQL",
    "Token", "Session", "Cookie", "Cache", "Proxy", "Firebase",
    "WebSocket", "REST", "GraphQL", "SSH", "VPN", "TLS", "SSL",
    "UI", "UX", "CSS", "HTML", "XML", "YAML", "Markdown",
    "Linux", "Windows", "macOS", "Mac", "Unix", "Android", "iOS",
    "Electron", "Vite", "Webpack", "Babel", "ESLint", "Prettier",
    "OpenAI", "Anthropic", "Mistral", "Gemini", "Claude",
    "Model", "Provider", "Endpoint", "Request", "Response",
    "Error"
}