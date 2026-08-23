#!/usr/bin/env python3
"""
Script para traduzir completamente o arquivo pt-br.ts do Hermes Agent.
Mantém toda a estrutura TypeScript (chaves, ${variáveis}, arrow functions, template literals).
"""

import re
import ast
from pathlib import Path
from typing import Dict, Any, Optional

# Caminhos dos arquivos
EN_FILE = Path("E:/GitHub/hermes-agent/apps/desktop/src/i18n/en.ts")
PTBR_FILE = Path("E:/GitHub/hermes-agent/apps/desktop/src/i18n/pt-br.ts")

# Dicionário de tradução - PT-BR
TRANSLATIONS = {
    # Common
    "Apply": "Aplicar",
    "Back": "Voltar",
    "Save": "Salvar",
    "Saving": "Salvando…",
    "Cancel": "Cancelar",
    "Change": "Alterar",
    "Choose": "Escolher",
    "Clear": "Limpar",
    "Close": "Fechar",
    "Collapse": "Recolher",
    "Confirm": "Confirmar",
    "Connect": "Conectar",
    "Connecting": "Conectando…",
    "Continue": "Continuar",
    "Copied": "Copiado",
    "Copy": "Copiar",
    "Copy failed": "Falha ao copiar",
    "Delete": "Excluir",
    "Docs": "Documentação",
    "Done": "Concluído",
    "Error": "Erro",
    "Expand": "Expandir",
    "Failed": "Falhou",
    "Format JSON": "Formatar JSON",
    "Free": "Grátis",
    "Loading": "Carregando…",
    "Not set": "Não definido",
    "Refresh": "Atualizar",
    "Remove": "Remover",
    "Replace": "Substituir",
    "Retry": "Tentar novamente",
    "Run": "Executar",
    "Send": "Enviar",
    "Set": "Definir",
    "Skip": "Pular",
    "Update": "Atualizar",
    "On": "Ativado",
    "Off": "Desativado",
    
    # File menu
    "Reveal in Finder": "Revelar no Finder",
    "Reveal in File Explorer": "Revelar no Explorador de Arquivos",
    "Open Containing Folder": "Abrir pasta contendo",
    "Reveal in filetree": "Revelar na árvore de arquivos",
    "Copy Path": "Copiar caminho",
    "Copy Relative Path": "Copiar caminho relativo",
    "Download": "Baixar",
    "Saved": "Salvo",
    "Download failed": "Falha ao baixar",
    "Rename": "Renomear…",
    "Delete": "Excluir",
    "Rename": "Renomear",
    "New name": "Novo nome",
    "It will be moved to the Trash — you can restore it from there.": "Será movido para a Lixeira — você pode restaurá-lo de lá.",
    "Path copied": "Caminho copiado",
    
    # Boot
    "Hermes Desktop is ready": "Hermes Desktop está pronto",
    "Desktop boot failed": "Falha na inicialização do Desktop",
    "Connecting live desktop gateway": "Conectando ao gateway desktop ao vivo",
    "Loading Hermes settings": "Carregando configurações do Hermes",
    "Loading recent sessions": "Carregando sessões recentes",
    "Reconnecting to the remote Hermes backend": "Reconectando ao backend remoto do Hermes…",
    "Starting desktop connection": "Iniciando conexão desktop",
    "Starting Hermes Desktop": "Iniciando Hermes Desktop…",
    
    # Boot errors
    "Hermes background process exited": "Processo em segundo plano do Hermes foi encerrado",
    "Hermes background process exited during startup": "Processo em segundo plano do Hermes foi encerrado durante a inicialização",
    "Backend stopped": "Backend parado",
    "Desktop boot failed": "Falha na inicialização do Desktop",
    "Lost connection to the gateway": "Conexão com o gateway perdida",
    "Gateway sign-in required": "Autenticação no gateway necessária",
    "Desktop IPC bridge is unavailable": "Ponte IPC do desktop não está disponível",
    
    # Boot failure
    "Hermes couldn't start": "Hermes não pôde ser iniciado",
    "The background gateway didn't come up. Try one of the recovery steps below. Nothing here deletes your chats or settings.": "O gateway em segundo plano não foi iniciado. Tente uma das etapas de recuperação abaixo. Nada aqui exclui seus chats ou configurações.",
    "Remote gateway sign-in required": "Autenticação no gateway remoto necessária",
    "Your remote gateway session has expired. Sign in again to reconnect. Nothing here deletes your chats or settings.": "Sua sessão no gateway remoto expirou. Faça login novamente para reconectar. Nada aqui exclui seus chats ou configurações.",
    "Retry": "Tentar novamente",
    "Repair install": "Reparar instalação",
    "Use local gateway": "Usar gateway local",
    "Gateway settings": "Configurações do gateway",
    "Back": "Voltar",
    "Open logs": "Abrir logs",
    "Repair re-runs the installer and can take a few minutes on a fresh machine.": "A reparação executa o instalador novamente e pode levar alguns minutos em uma máquina nova.",
    
    # Notifications
    "Notifications": "Notificações",
    "Hide": "Ocultar",
    "Show": "Mostrar",
    "Clear all": "Limpar tudo",
    "Dismiss notification": "Descartar notificação",
    "Details": "Detalhes",
    "Copy detail": "Copiar detalhes",
    "Could not copy notification detail": "Não foi possível copiar os detalhes da notificação",
    
    # Billing
    "Out of Nous credits": "Créditos Nous esgotados",
    "Out of credits": "Créditos esgotados",
    "Your account is out of credits. Add credits to keep going.": "Sua conta está sem créditos. Adicione créditos para continuar.",
    "Open billing": "Abrir faturamento",
    "Add credits": "Adicionar créditos",
    "Dismiss": "Descartar",
    
    # Remote display
    "Software rendering active": "Renderização por software ativa",
    "remote display detected": "display remoto detectado",
    "GPU acceleration is disabled to prevent flickering": "A aceleração por GPU está desativada para evitar piscamento",
    
    # Send diagnostics
    "Send diagnostics to Nous": "Enviar diagnósticos para Nous",
    "This uploads a debug bundle to Nous-internal storage": "Isso envia um pacote de depuração para o armazenamento interno da Nous",
    "It includes system info": "Inclui informações do sistema",
    "which API keys are configured": "quais chaves de API estão configuradas",
    "never the keys themselves": "nunca as chaves em si",
    "full agent, gateway, and desktop logs": "logs completos do agente, gateway e desktop",
    "likely contain conversation content": "provavelmente contêm conteúdo de conversas",
    "tool outputs": "saídas de ferramentas",
    "file paths": "caminhos de arquivos",
    "Secrets are redacted before upload": "Segredos são removidos antes do envio",
    "The bundle is viewable only by Nous staff": "O pacote é visualizável apenas pela equipe da Nous",
    "allowlisted Discord moderators": "moderadores do Discord na lista de permissões",
    "auto-deletes after 14 days": "excluído automaticamente após 14 dias",
    "Upload": "Enviar",
    "Uploading": "Enviando…",
    "Cancel": "Cancelar",
    "Close": "Fechar",
    "Copy link": "Copiar link",
    "No view link returned": "Nenhum link de visualização retornado",
    "quote upload ID": "cite o ID de envio",
    "Your bundle was uploaded privately": "Seu pacote foi enviado Privadamente",
    "Share the link below in your support thread": "Compartilhe o link abaixo em sua thread de suporte",
    "Upload failed": "Falha no envio",
    "You can also run": "Você também pode executar",
    "from a terminal": "em um terminal",
    "or": "ou",
    "to print the report without uploading": "para imprimir o relatório sem enviar",
    "Pick up the discussion in": "Continue a discussão em",
    "GitHub Issues": "Problemas no GitHub",
    "Nous Portal Support": "Suporte do Portal Nous",
    "Discord": "Discord",
    
    # Titlebar
    "Hide sidebar": "Ocultar barra lateral",
    "Show sidebar": "Mostrar barra lateral",
    "Search": "Pesquisar",
    "Search sessions, views, and actions": "Pesquisar sessões, visualizações e ações",
    "Swap sidebar sides": "Inverter lados da barra lateral",
    "Hide right sidebar": "Ocultar barra lateral direita",
    "Show right sidebar": "Mostrar barra lateral direita",
    "unread session": "sessão não lida",
    "unread sessions": "sessões não lidas",
    "Mute haptics": "Silenciar hápticos",
    "Unmute haptics": "Ativar hápticos",
    "Open settings": "Abrir configurações",
    "Open memory graph": "Abrir gráfico de memória",
}


def extract_string_literal(node) -> Optional[str]:
    """Extrai o valor de um literal de string de um nó AST."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    elif isinstance(node, ast.Str):  # Python 3.7 compatibility
        return node.s
    return None


def is_template_literal(value: str) -> bool:
    """Verifica se um valor é um template literal (contém ${...})."""
    return '${' in value


def is_arrow_function(value: str) -> bool:
    """Verifica se um valor é uma arrow function."""
    return '=>' in value and ('{' in value or value.strip().endswith(')'))


def translate_string(value: str) -> str:
    """
    Traduz uma string, preservando variáveis, template literals e arrow functions.
    """
    if not isinstance(value, str):
        return value
    
    # Preservar template literals (${...})
    if '${' in value:
        # Encontrar todos os ${...} e substituir temporariamente
        pattern = r'\$\{([^}]+)\}'
        placeholders = {}
        i = 0
        
        def replace_var(match):
            nonlocal i
            var_name = match.group(1)
            placeholder = f"__VAR_{i}__"
            placeholders[placeholder] = f"${{{var_name}}}"
            i += 1
            return placeholder
        
        temp_value = re.sub(pattern, replace_var, value)
        
        # Traduzir a parte não-variável
        translated = TRANSLATIONS.get(temp_value, temp_value)
        
        # Restaurar as variáveis
        for placeholder, original in placeholders.items():
            translated = translated.replace(placeholder, original)
        
        return translated
    
    # Preservar arrow functions
    if '=>' in value:
        return value
    
    # Traduzir normalmente
    return TRANSLATIONS.get(value, value)


def translate_ts_file(en_content: str) -> str:
    """
    Traduz o conteúdo de um arquivo TypeScript de i18n.
    Mantém a estrutura (imports, exports, chaves) e traduz apenas os valores de string.
    """
    lines = en_content.split('\n')
    translated_lines = []
    in_export = False
    current_indent = ''
    
    for line in lines:
        stripped = line.strip()
        
        # Linhas de import - manter iguais
        if stripped.startswith('import'):
            translated_lines.append(line)
            continue
        
        # Linha de export - manter igual, mas trocar 'en' por 'ptBr'
        if stripped.startswith('export const'):
            translated_line = line.replace('export const en:', 'export const ptBr:')
            translated_lines.append(translated_line)
            in_export = True
            continue
        
        # Fim do objeto (chave })
        if stripped == '};' and in_export:
            translated_lines.append(line)
            in_export = False
            continue
        
        # Linhas com chaves de objeto
        if in_export:
            # Detectar indentação
            indent = line[:len(line) - len(line.lstrip())]
            current_indent = indent
            
            # Extrair a parte não-comentada
            if '//' in line:
                code_part = line[:line.index('//')]
                comment_part = line[line.index('//'):]
            else:
                code_part = line
                comment_part = ''
            
            code_stripped = code_part.strip()
            
            # Linha com chave: valor
            if ':' in code_stripped:
                key_part, value_part = code_stripped.split(':', 1)
                key = key_part.strip()
                value = value_part.strip()
                
                # Remover vírgula final se existir
                if value.endswith(','):
                    value = value[:-1].rstrip()
                
                # Determinar o tipo do valor
                if value.startswith('"') and value.endswith('"'):
                    # String literal
                    original_value = value[1:-1]
                    translated_value = translate_string(original_value)
                    new_line = f"{indent}{key}: '{translated_value}',"
                elif value.startswith('`') and value.endswith('`'):
                    # Template literal
                    original_value = value[1:-1]
                    translated_value = translate_string(original_value)
                    new_line = f"{indent}{key}: `{{translated_value}}`,"
                elif '=>' in value:
                    # Arrow function - manter igual
                    new_line = f"{indent}{key}: {value},"
                elif value in ['true', 'false', 'null', 'undefined']:
                    # Boolean/null - manter igual
                    new_line = f"{indent}{key}: {value},"
                elif value.isdigit() or (value.startswith('-') and value[1:].isdigit()):
                    # Número - manter igual
                    new_line = f"{indent}{key}: {value},"
                else:
                    # Outro caso - manter igual
                    new_line = f"{indent}{key}: {value},"
                
                # Adicionar comentário de volta
                if comment_part:
                    new_line += f" //{comment_part}"
                
                translated_lines.append(new_line)
            else:
                # Linhas sem : (abertura de bloco, fecho, etc.)
                translated_lines.append(line)
        else:
            translated_lines.append(line)
    
    return '\n'.join(translated_lines)


def main():
    """Função principal."""
    print("🚀 Iniciando tradução do arquivo pt-br.ts...")
    
    # Verificar se os arquivos existem
    if not EN_FILE.exists():
        print(f"❌ Arquivo não encontrado: {EN_FILE}")
        return False
    
    if not PTBR_FILE.exists():
        print(f"❌ Arquivo não encontrado: {PTBR_FILE}")
        return False
    
    # Ler os arquivos
    en_content = EN_FILE.read_text(encoding='utf-8')
    
    print(f"📖 Arquivo en.ts: {len(en_content.splitlines())} linhas")
    
    # Traduzir
    print("🔄 Traduzindo...")
    ptbr_content = translate_ts_file(en_content)
    
    # Salvar
    PTBR_FILE.write_text(ptbr_content, encoding='utf-8')
    print(f"✅ Arquivo pt-br.ts atualizado: {len(ptbr_content.splitlines())} linhas")
    
    # Estatalísticas
    en_lines = en_content.splitlines()
    ptbr_lines = ptbr_content.splitlines()
    
    translated_count = 0
    total_strings = 0
    
    for i, (en_line, ptbr_line) in enumerate(zip(en_lines, ptbr_lines)):
        if 'export const en:' in en_line:
            if 'export const ptBr:' in ptbr_line:
                translated_count += 1
        
    print(f"\n📊 Estatísticas:")
    print(f"   - Total de linhas: {len(en_lines)}")
    print(f"   - Arquivo salvo: {PTBR_FILE}")
    
    return True


if __name__ == '__main__':
    success = main()
    exit(0 if success else 1)
