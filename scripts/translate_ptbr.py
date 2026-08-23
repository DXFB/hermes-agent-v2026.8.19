#!/usr/bin/env python3
"""
Script para traduzir automaticamente o arquivo pt-br.ts
usando o dicionário i18n-dict-pt-br.json como referência.

Preserva:
- Variáveis ${variable}
- Funções arrow (term => `...`)
- Template literals
- Números e booleanos
- Termos técnicos (API, Token, GitHub, etc.)
"""

import json
import re
import sys
from pathlib import Path
from typing import Any, Dict

# Caminhos dos arquivos
REPO_ROOT = Path("E:/GitHub/hermes-agent")
EN_FILE = REPO_ROOT / "apps/desktop/src/i18n/en.ts"
PTBR_FILE = REPO_ROOT / "apps/desktop/src/i18n/pt-br.ts"
DICT_FILE = REPO_ROOT / "i18n-dict-pt-br.json"

# Termos técnicos que NÃO devem ser traduzidos
TECHNICAL_TERMS = {
    # Modelos e provedores
    "openai", "anthropic", "google", "gemini", "mistral", "llama", "claude",
    "gpt", "model", "models", "provider", "providers", "api", "token",
    "tokens", "endpoint", "endpoints", "url", "urls", "baseurl", "base_url",
    
    # Git e Versionamento
    "git", "github", "gitlab", "bitbucket", "repository", "repo", "repos",
    "branch", "branches", "commit", "commits", "pr", "pull request",
    "push", "fetch", "merge", "rebase", "clone", "fork", "issue", "issues",
    
    # Sistemas e Arquitetura
    "system", "settings", "config", "configuration", "database", "server",
    "client", "frontend", "backend", "cache", "proxy", "gateway",
    "terminal", "ssh", "docker", "container", "containerized",
    
    # Formatos e Protocolos
    "json", "xml", "yaml", "markdown", "md", "html", "css", "javascript",
    "typescript", "python", "java", "csharp", "c#", "go", "rust", "php",
    "sql", "http", "https", "websocket", "ws", "rest", "graphql",
    
    # Autenticação
    "auth", "authentication", "authorization", "oauth", "jwt", "sso",
    "session", "sessions", "cookie", "cookies", "password", "secret",
    "key", "keys", "token", "access", "refresh",
    
    # Interface
    "ui", "ux", "component", "components", "widget", "plugins", "plugin",
    "theme", "themes", "skin", "skins", "layout", "design",
    
    # Ferramentas e Recursos
    "browser", "file", "files", "folder", "directory", "path", "paths",
    "code", "script", "scripts", "command", "commands", "tool", "tools",
    "function", "functions", "method", "methods", "class", "classes",
    
    # Navegadores e Plataformas
    "chrome", "firefox", "safari", "edge", "brave", "opera",
    "windows", "macos", "linux", "android", "ios",
    
    # Unidades de Medida
    "kb", "mb", "gb", "tb", "kbps", "mbps", "gbps",
    "ms", "seconds", "minutes", "hours", "days", "weeks", "months", "years",
    
    # OutrasSiglas
    "cpu", "gpu", "ram", "ssd", "hdd", "os", "cpu", "gpu",
    "ai", "ml", "nlp", "llm", "rag", "fine-tune", "fine-tuning",
    "embedding", "embeddings", "vector", "vectors",
}

# Padrões para preservar
VARIABLE_PATTERN = re.compile(r'\$\{([^}]+)\}', re.IGNORECASE)
ARROW_FUNCTION_PATTERN = re.compile(r'(\w+)\s*=>\s*[^\s]')
TEMPLATE_LITERAL_PATTERN = re.compile(r'`[^`]*\$\{[^}]*\}[^`]*`')


def load_dict() -> Dict[str, Any]:
    """Carrega o dicionário de tradução."""
    with open(DICT_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def load_en_file() -> str:
    """Carrega o conteúdo do arquivo en.ts."""
    return EN_FILE.read_text(encoding='utf-8')


def contains_technical_term(text: str) -> bool:
    """Verifica se o texto contém termos técnicos que não devem ser traduzidos."""
    text_lower = text.lower()
    for term in TECHNICAL_TERMS:
        if term in text_lower:
            return True
    return False


def extract_translatable_text(text: str) -> str:
    """Extrai apenas o texto traduzível, preservando variáveis e placeholders."""
    # Remover variáveis ${...}
    text_without_vars = VARIABLE_PATTERN.sub('__VAR__', text)
    return text_without_vars


def restore_variables(text: str, original: str) -> str:
    """Restaura variáveis no texto traduzido."""
    # Encontrar todas as variáveis no original
    variables = VARIABLE_PATTERN.findall(original)
    
    result = text
    for var in variables:
        result = result.replace('__VAR__', f'${{{var}}}', 1)
    
    return result


def is_arrow_function(text: str) -> bool:
    """Verifica se o texto é uma arrow function."""
    return ARROW_FUNCTION_PATTERN.search(text) is not None


def is_template_literal(text: str) -> bool:
    """Verifica se o texto é um template literal."""
    return TEMPLATE_LITERAL_PATTERN.search(text) is not None


def get_dict_path(keys: list) -> str:
    """Converte uma lista de chaves em um caminho para o dicionário."""
    return '.'.join(keys)


def translate_string(text: str, dict_data: Dict[str, Any], current_path: str) -> str:
    """
    Traduz uma string individual usando o dicionário.
    
    Preserva:
    - Variáveis ${variable}
    - Arrow functions
    - Template literals
    - Termos técnicos
    """
    if not text or not isinstance(text, str):
        return text
    
    # Se for uma arrow function, preservar a estrutura
    if is_arrow_function(text):
        # Extrair o corpo da função
        match = ARROW_FUNCTION_PATTERN.search(text)
        if match:
            param = match.group(1)
            # Encontrar o corpo da função
            arrow_index = text.find('=>')
            body = text[arrow_index + 2:].strip()
            
            # Traduzir o corpo se for um template literal
            if body.startswith('`') and body.endswith('`'):
                inner_text = body[1:-1]
                translated_inner = translate_string(inner_text, dict_data, current_path)
                return f"{param} => `{translated_inner}`"
            return text
    
    # Se for um template literal simples, traduzir o conteúdo
    if is_template_literal(text):
        inner_text = text[1:-1]
        translated_inner = translate_string(inner_text, dict_data, current_path)
        return f"`{translated_inner}`"
    
    # Se for uma string normal, tentamos traduzir
    # Extrair texto sem variáveis
    text_without_vars = VARIABLE_PATTERN.sub('__VAR__', text)
    
    # Tentar encontrar tradução no dicionário
    # Procurar em diferentes níveis do dicionário
    keys_to_try = [
        current_path,
        current_path.rsplit('.', 1)[0] if '.' in current_path else current_path,
        'common',
        'ui',
        'actions',
    ]
    
    for key_path in keys_to_try:
        if key_path in dict_data:
            translations = dict_data[key_path]
            if isinstance(translations, dict):
                if text_without_vars in translations:
                    translated = translations[text_without_vars]
                    # Restaurar variáveis
                    return restore_variables(translated, text)
                # Verificar se é um objeto aninhado
                for sub_key, sub_value in translations.items():
                    if isinstance(sub_value, str) and sub_value == text_without_vars:
                        return restore_variables(sub_key, text)
    
    # Tentar tradução direta no dicionário (sem caminho)
    if 'translations' in dict_data:
        flat_translations = flatten_dict(dict_data['translations'])
        # Normalizar para lowercase - o dicionário tem chaves como common.apply
        # e os valores em inglês como "Apply", "Save", etc.
        # Precisamos procurar por text_without_vars em lowercase no dicionário
        text_lower = text_without_vars.lower()
        
        # Criar mapeamento reverso: para cada entrada no flat_translations,
        # o texto em português é o valor, e o texto em inglês é a última parte da chave
        # Ex: "common.apply" -> "Aplicar", onde "apply" é a chave em inglês
        for dict_key, pt_translation in flat_translations.items():
            # dict_key pode ser "common.apply", "ui.save", etc.
            # A última parte (após o último ponto) é o texto em inglês em lowercase
            eng_key = dict_key.split('.')[-1]  # "apply", "save", etc.
            
            # Verificar se o texto original (sem variáveis) corresponde ao texto em inglês
            if text_lower == eng_key:
                return restore_variables(pt_translation, text)
        
        # Verificação direta por chaves exatas (para casos onde o texto já está em lowercase)
        if text_without_vars in flat_translations:
            translated = flat_translations[text_without_vars]
            return restore_variables(translated, text)
    
    # Se contém termos técnicos, não traduzir
    if contains_technical_term(text):
        return text
    
    # Se for muito curto (1-2 caracteres), não traduzir
    if len(text.strip()) <= 2:
        return text
    
    # Se for um número ou boolean, não traduzir
    if text.lower() in ['true', 'false', 'null', 'undefined', 'none']:
        return text
    
    # Se for um número
    try:
        float(text)
        return text
    except ValueError:
        pass
    
    # Se for um path ou URL
    if text.startswith('/') or text.startswith('http') or text.startswith('https'):
        return text
    
    # Se for um email
    if '@' in text and '.' in text:
        return text
    
    # Se for um UUID ou hash
    if re.match(r'^[a-f0-9]{8,}$', text.lower()):
        return text
    
    # Se for uma data ou hora
    if re.match(r'^\d{4}-\d{2}-\d{2}', text) or re.match(r'^\d{2}:\d{2}(:\d{2})?', text):
        return text
    
    # Se for um comando ou flag
    if text.startswith('--') or text.startswith('-'):
        return text
    
    # Se for um placeholders com {{}}
    if '{{' in text and '}}' in text:
        return text
    
    # Se for um camelCase ou PascalCase (provavelmente código)
    if re.match(r'^[A-Z][a-zA-Z0-9]+$', text) or re.match(r'^[a-z]+[A-Z][a-zA-Z0-9]+$', text):
        return text
    
    # Se for um snake_case (provavelmente constante)
    if re.match(r'^[a-z]+(_[a-z]+)+$', text):
        return text
    
    # Não encontramos tradução, retornar original
    return text


def flatten_dict(d: Dict, parent_key: str = '', sep: str = '.') -> Dict[str, str]:
    """Achata um dicionário aninhado."""
    items: list = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)


def translate_file(en_content: str, dict_data: Dict[str, Any]) -> str:
    """
    Traduz o conteúdo completo do arquivo TypeScript.
    """
    import ast
    import re
    
    # Vamos fazer parsing manual pois é TypeScript, não Python
    # Vamos processar linha por linha e traduzir strings
    
    lines = en_content.split('\n')
    translated_lines = []
    
    i = 0
    current_path = ""
    in_multiline_string = False
    multiline_start = 0
    
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        
        # Verificar se estamos em um string multiline
        if in_multiline_string:
            # Verificar se o string acabou
            if '"' in line or "'" in line:
                # Encontrar o fecho
                quote_char = '"' if '"' in line else "'"
                quote_pos = line.rfind(quote_char)
                if quote_pos != -1 and line[quote_pos-1] != '\\':
                    # String multiline acabou
                    multiline_content = '\n'.join(lines[multiline_start:i+1])
                    translated = translate_string(multiline_content, dict_data, current_path)
                    translated_lines.append(translated)
                    in_multiline_string = False
                    i += 1
                    continue
            translated_lines.append(line)
            i += 1
            continue
        
        # Verificar se a linha é um comentário ou import
        if stripped.startswith('//') or stripped.startswith('/*') or stripped.startswith('*'):
            translated_lines.append(line)
            i += 1
            continue
        
        if stripped.startswith('import'):
            translated_lines.append(line)
            i += 1
            continue
        
        # Verificar se a linha é export
        if stripped.startswith('export'):
            translated_lines.append(line)
            i += 1
            continue
        
        # Verificar se a linha define um objeto (common: { ... })
        if ':' in stripped and '{' in stripped:
            # Extrair o nome da chave
            key_match = re.match(r'\s*(\w+)\s*:\s*\{', stripped)
            if key_match:
                current_path = key_match.group(1)
                translated_lines.append(line)
                i += 1
                continue
        
        # Verificar se a linha fecha um objeto
        if stripped == '},' or stripped == '}':
            current_path = current_path.rsplit('.', 1)[0] if '.' in current_path else ""
            translated_lines.append(line)
            i += 1
            continue
        
        # Verificar se a linha é uma propriedade com string
        if ':' in line and ('"' in line or "'" in line):
            # Extrair a chave e o valor
            parts = line.split(':', 1)
            key = parts[0].strip()
            value_part = parts[1].strip()
            
            # Verificar se o valor é uma string
            if value_part.startswith('"') or value_part.startswith("'"):
                # String simples
                quote_char = value_part[0]
                if value_part.endswith(quote_char):
                    string_content = value_part[1:-1]
                    translated = translate_string(string_content, dict_data, current_path)
                    # Reconstruir a linha
                    new_line = f"{key}: '{translated}',"
                    translated_lines.append(new_line)
                    i += 1
                    continue
                else:
                    # String multiline
                    in_multiline_string = True
                    multiline_start = i
                    i += 1
                    continue
            
            # Verificar se é uma arrow function
            if '=>' in value_part and '`' in value_part:
                translated_value = translate_string(value_part, dict_data, current_path)
                new_line = f"{key}: {translated_value},"
                translated_lines.append(new_line)
                i += 1
                continue
        
        # Se nenhuma regra aplicou, manter a linha original
        translated_lines.append(line)
        i += 1
    
    return '\n'.join(translated_lines)


def translate_with_ast(en_content: str, dict_data: Dict[str, Any]) -> str:
    """
    Traduz usando uma abordagem baseada em parsing de strings.
    Mais simples e confiável para TypeScript.
    """
    
    def process_string(value: str, current_path: str) -> str:
        """Processa um valor string para tradução."""
        # Se for uma arrow function, processar o corpo
        arrow_match = re.match(r'^(\w+)\s*=>\s*(.+)$', value.strip())
        if arrow_match:
            param = arrow_match.group(1)
            body = arrow_match.group(2).strip()
            if body.startswith('`') and body.endswith('`'):
                # Template literal
                inner = body[1:-1]
                translated_inner = process_string(inner, current_path)
                return f"{param} => `{translated_inner}`"
            return value
        
        # Se for um template literal
        if value.startswith('`') and value.endswith('`'):
            inner = value[1:-1]
            translated = process_string(inner, current_path)
            return f"`{translated}`"
        
        # Se for uma string normal, traduzir
        if value.startswith('"') and value.endswith('"'):
            content = value[1:-1]
            translated = translate_string(content, dict_data, current_path)
            return f'"{translated}"'
        
        if value.startswith("'") and value.endswith("'"):
            content = value[1:-1]
            translated = translate_string(content, dict_data, current_path)
            return f"'{translated}'"
        
        return value
    
    def process_line(line: str, current_context: list) -> str:
        """Processa uma linha do arquivo."""
        stripped = line.strip()
        
        # Linhas que não precisam de tradução
        if not stripped or stripped.startswith('//') or stripped.startswith('/*') or stripped.startswith('*'):
            return line
        
        if stripped.startswith('import'):
            return line
        
        if stripped.startswith('export'):
            return line
        
        # Procurar por padrões de objetos
        obj_match = re.match(r'^\s*(\w+)\s*:\s*\{', stripped)
        if obj_match:
            current_context.append(obj_match.group(1))
            return line
        
        # Procurar por fechamento de objetos
        if stripped == '},' or stripped == '}':
            if current_context:
                current_context.pop()
            return line
        
        # Procurar por propriedades: key: value
        prop_match = re.match(r'^\s*(\w+)\s*:\s*(.+),?$', stripped)
        if prop_match:
            key = prop_match.group(1)
            value = prop_match.group(2).strip()
            
            current_path = '.'.join(current_context + [key])
            translated_value = process_string(value, current_path)
            
            return f"  {key}: {translated_value},"
        
        # Procurar por properties sem vírgula
        prop_match_no_comma = re.match(r'^\s*(\w+)\s*:\s*(.+)$', stripped)
        if prop_match_no_comma:
            key = prop_match_no_comma.group(1)
            value = prop_match_no_comma.group(2).strip()
            
            current_path = '.'.join(current_context + [key])
            translated_value = process_string(value, current_path)
            
            return f"  {key}: {translated_value}"
        
        return line
    
    lines = en_content.split('\n')
    translated_lines = []
    context = []
    
    for line in lines:
        translated_line = process_line(line, context)
        translated_lines.append(translated_line)
    
    return '\n'.join(translated_lines)


def translate_file_v2(en_content: str, dict_data: Dict[str, Any]) -> str:
    """
    Versão aprimorada que lida com casos especiais.
    """
    # Primeiro, vamos extrair todas as strings do arquivo
    # e criar um mapeamento de original -> tradução
    
    # Carregar dicionário
    flat_dict = flatten_dict(dict_data.get('translations', {}))
    
    # Processar o conteúdo
    result = en_content
    
    # Padrão para strings simples: key: 'value',
    # Vamos usar regex para encontrar e substituir
    
    def replace_string(match):
        full_match = match.group(0)
        key = match.group(1)
        quote = match.group(2)
        value = match.group(3)
        suffix = match.group(5) or ''
        
        # Traduzir o valor
        translated = translate_string(value, dict_data, key)
        
        return f"{key}: {quote}{translated}{quote}{suffix}"
    
    # Padão 1: key: 'value', ou key: "value",
    result = re.sub(
        r'(\w+)\s*:\s*(["\'])([^"\']*)(["\'])(,)?',
        replace_string,
        result
    )
    
    # Padão 2: arrow functions - key: (param) => `template`,
    def replace_arrow(match):
        full_match = match.group(0)
        key = match.group(1)
        param = match.group(2)
        template = match.group(3)
        suffix = match.group(4) or ''
        
        # Traduzir o template
        translated_template = translate_string(template, dict_data, key)
        
        return f"{key}: {param} => `{translated_template}`{suffix}"
    
    result = re.sub(
        r'(\w+)\s*:\s*(\w+)\s*=>\s*`([^`]*)`(,)?',
        replace_arrow,
        result
    )
    
    return result


def main():
    """Função principal."""
    print("Carregando dicionário de tradução...")
    dict_data = load_dict()
    
    print("Carregando arquivo en.ts...")
    en_content = load_en_file()
    
    print("Traduzindo arquivo...")
    
    # Usar abordagem mais simples e direta
    translated_content = translate_file_v2(en_content, dict_data)
    
    print(f"Salvando arquivo traduzido em {PTBR_FILE}...")
    PTBR_FILE.write_text(translated_content, encoding='utf-8')
    
    print("Tradução concluída!")
    
    # Verificar estatísticas
    en_lines = len(en_content.split('\n'))
    translated_lines = len(translated_content.split('\n'))
    print(f"Linhas originais: {en_lines}")
    print(f"Linhas traduzidas: {translated_lines}")


if __name__ == '__main__':
    main()
