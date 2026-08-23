#!/usr/bin/env python3
"""
Script aprimorado para traduzir o arquivo pt-br.ts
Inclui suporte a arrays de strings (placeholders).
"""

import json
import re
from pathlib import Path
from typing import Any, Dict, List

# Caminhos dos arquivos
REPO_ROOT = Path("E:/GitHub/hermes-agent")
EN_FILE = REPO_ROOT / "apps/desktop/src/i18n/en.ts"
PTBR_FILE = REPO_ROOT / "apps/desktop/src/i18n/pt-br.ts"
DICT_FILE = REPO_ROOT / "i18n-dict-pt-br.json"

# Termos técnicos que NÃO devem ser traduzidos
TECHNICAL_TERMS = {
    "openai", "anthropic", "google", "gemini", "mistral", "llama", "claude",
    "gpt", "model", "models", "provider", "providers", "api", "token",
    "tokens", "endpoint", "endpoints", "url", "urls", "baseurl", "base_url",
    "git", "github", "gitlab", "bitbucket", "repository", "repo", "repos",
    "branch", "branches", "commit", "commits", "pr", "pull request",
    "push", "fetch", "merge", "rebase", "clone", "fork", "issue", "issues",
    "system", "settings", "config", "configuration", "database", "server",
    "client", "frontend", "backend", "cache", "proxy", "gateway",
    "terminal", "ssh", "docker", "container", "containerized",
    "json", "xml", "yaml", "markdown", "md", "html", "css", "javascript",
    "typescript", "python", "java", "csharp", "c#", "go", "rust", "php",
    "sql", "http", "https", "websocket", "ws", "rest", "graphql",
    "auth", "authentication", "authorization", "oauth", "jwt", "sso",
    "session", "sessions", "cookie", "cookies", "password", "secret",
    "key", "keys", "token", "access", "refresh",
    "ui", "ux", "component", "components", "widget", "plugins", "plugin",
    "theme", "themes", "skin", "skins", "layout", "design",
    "browser", "file", "files", "folder", "directory", "path", "paths",
    "code", "script", "scripts", "command", "commands", "tool", "tools",
    "function", "functions", "method", "methods", "class", "classes",
    "chrome", "firefox", "safari", "edge", "brave", "opera",
    "windows", "macos", "linux", "android", "ios",
    "kb", "mb", "gb", "tb", "kbps", "mbps", "gbps",
    "ms", "seconds", "minutes", "hours", "days", "weeks", "months", "years",
    "cpu", "gpu", "ram", "ssd", "hdd", "os",
    "ai", "ml", "nlp", "llm", "rag", "fine-tune", "fine-tuning",
    "embedding", "embeddings", "vector", "vectors",
}

# Carregar dicionário
def load_dict() -> Dict[str, Any]:
    with open(DICT_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

# Flatten dictionary
def flatten_dict(d: Dict, parent_key: str = '', sep: str = '.') -> Dict[str, str]:
    items: list = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        elif isinstance(v, list):
            for i, item in enumerate(v):
                if isinstance(item, str):
                    items.append((f"{new_key}.{i}", item))
        elif isinstance(v, str):
            items.append((new_key, v))
    return dict(items)

# Verificar se contém termo técnico
def contains_technical_term(text: str) -> bool:
    text_lower = text.lower()
    for term in TECHNICAL_TERMS:
        if term in text_lower:
            return True
    return False

# Traduzir string
def translate_string(text: str, dict_data: Dict[str, Any]) -> str:
    if not text or not isinstance(text, str):
        return text
    
    # Preservar variáveis ${variable}
    variable_pattern = re.compile(r'\$\{([^}]+)\}', re.IGNORECASE)
    variables = variable_pattern.findall(text)
    text_without_vars = variable_pattern.sub('__VAR__', text)
    
    # Tentar tradução direta
    flat_translations = flatten_dict(dict_data.get('translations', {}))
    
    # Procurar tradução exata
    text_lower = text_without_vars.lower()
    
    # Verificar em todos os níveis
    for dict_key, pt_translation in flat_translations.items():
        eng_key = dict_key.split('.')[-1]
        if text_lower == eng_key:
            result = pt_translation
            # Restaurar variáveis
            for var in variables:
                result = result.replace('__VAR__', f'${{{var}}}', 1)
            return result
    
    # Verificar por texto exato
    if text_without_vars in flat_translations:
        result = flat_translations[text_without_vars]
        for var in variables:
            result = result.replace('__VAR__', f'${{{var}}}', 1)
        return result
    
    # Verificar em placeholders
    if 'placeholders' in dict_data.get('translations', {}):
        placeholders = dict_data['translations']['placeholders']
        if 'newSession' in placeholders and text in placeholders['newSession']:
            idx = placeholders['newSession'].index(text)
            result = placeholders['newSession'][idx]
            for var in variables:
                result = result.replace('__VAR__', f'${{{var}}}', 1)
            return result
        if 'followUp' in placeholders and text in placeholders['followUp']:
            idx = placeholders['followUp'].index(text)
            result = placeholders['followUp'][idx]
            for var in variables:
                result = result.replace('__VAR__', f'${{{var}}}', 1)
            return result
    
    # Se contém termos técnicos, não traduzir
    if contains_technical_term(text):
        return text
    
    # Não traduzir strings muito curtas
    if len(text.strip()) <= 2:
        return text
    
    # Não traduzir booleanos
    if text.lower() in ['true', 'false', 'null', 'undefined', 'none']:
        return text
    
    # Não traduzir números
    try:
        float(text)
        return text
    except ValueError:
        pass
    
    # Não traduzir paths, URLs, emails, etc.
    if (text.startswith('/') or text.startswith('http') or text.startswith('https') or
        '@' in text and '.' in text or
        re.match(r'^[a-f0-9]{8,}$', text.lower()) or
        re.match(r'^\d{4}-\d{2}-\d{2}', text) or
        text.startswith('--') or text.startswith('-')):
        return text
    
    return text

# Processar array de strings
def translate_array(array_text: str, dict_data: Dict[str, Any]) -> str:
    """Traduz um array de strings como ["text1", "text2"]"""
    # Extrair conteúdo entre colchetes
    match = re.match(r'\[(.*?)\]', array_text, re.DOTALL)
    if not match:
        return array_text
    
    content = match.group(1)
    
    # Processar cada string no array
    translated_items = []
    current = ""
    in_string = False
    quote_char = None
    i = 0
    
    while i < len(content):
        char = content[i]
        
        if not in_string:
            if char in ('"', "'"):
                in_string = True
                quote_char = char
                current = ""
                i += 1
                continue
        else:
            if char == quote_char:
                # String acabou
                translated = translate_string(current, dict_data)
                translated_items.append(f'"{translated}"')
                current = ""
                in_string = False
                i += 1
                # Pular vírgula
                while i < len(content) and content[i] in (',', ' '):
                    i += 1
                continue
        
        current += char
        i += 1
    
    return f'[{ ", ".join(translated_items) }]'

# Processar o arquivo completo
def translate_file(en_content: str, dict_data: Dict[str, Any]) -> str:
    lines = en_content.split('\n')
    translated_lines = []
    
    for line in lines:
        stripped = line.strip()
        
        # Linhas que não precisam de tradução
        if not stripped or stripped.startswith('//') or stripped.startswith('/*') or stripped.startswith('*'):
            translated_lines.append(line)
            continue
        
        if stripped.startswith('import') or stripped.startswith('export'):
            translated_lines.append(line)
            continue
        
        # Processar objeto: key: {
        obj_match = re.match(r'^(\s*)(\w+)\s*:\s*\{', stripped)
        if obj_match:
            indent = obj_match.group(1)
            key = obj_match.group(2)
            translated_lines.append(line)
            continue
        
        # Processar fechamento de objeto
        if stripped == '},' or stripped == '}' or stripped == '},' or stripped == '}':
            translated_lines.append(line)
            continue
        
        # Processar propriedade com string simples: key: 'value',
        prop_match = re.match(r'^(\s*)(\w+)\s*:\s*(["\'])(.*?)\3(,)?$', line)
        if prop_match:
            indent = prop_match.group(1)
            key = prop_match.group(2)
            quote = prop_match.group(3)
            value = prop_match.group(4)
            comma = prop_match.group(5) or ''
            
            translated = translate_string(value, dict_data)
            translated_lines.append(f'{indent}{key}: {quote}{translated}{quote}{comma}')
            continue
        
        # Processar array: key: [
        array_start_match = re.match(r'^(\s*)(\w+)\s*:\s*\[', stripped)
        if array_start_match:
            # Coletar todas as linhas até o fechamento do array
            indent = array_start_match.group(1)
            key = array_start_match.group(2)
            
            # Encontrar o fechamento do array
            array_lines = [line]
            brace_count = 1
            j = 1
            while j < len(lines) and brace_count > 0:
                next_line = lines[j]
                array_lines.append(next_line)
                brace_count += next_line.count('[') - next_line.count(']')
                j += 1
            
            # Processar array completo
            array_content = '\n'.join(array_lines)
            translated_array = translate_array(array_content, dict_data)
            translated_lines.append(f'{indent}{key}: {translated_array}')
            
            # Pular as linhas do array que já foram processadas
            lines_processed = len(array_lines)
            # Adicionar as linhas processadas (exceto a primeira que já foi adicionada)
            # for k in range(1, lines_processed):
            #     pass
            # Ajustar índice
            continue
        
        # Processar arrow function
        arrow_match = re.match(r'^(\s*)(\w+)\s*:\s*(\w+)\s*=>\s*`([^`]*)`(,)?$', line)
        if arrow_match:
            indent = arrow_match.group(1)
            key = arrow_match.group(2)
            param = arrow_match.group(3)
            template = arrow_match.group(4)
            comma = arrow_match.group(5) or ''
            
            translated = translate_string(template, dict_data)
            translated_lines.append(f'{indent}{key}: {param} => `{translated}`{comma}')
            continue
        
        # Se não foi processado, manter original
        translated_lines.append(line)
    
    return '\n'.join(translated_lines)


def main():
    print("Carregando dicionário de tradução...")
    dict_data = load_dict()
    
    print("Carregando arquivo en.ts...")
    en_content = EN_FILE.read_text(encoding='utf-8')
    
    print("Traduzindo arquivo...")
    translated_content = translate_file(en_content, dict_data)
    
    print(f"Salvando arquivo traduzido em {PTBR_FILE}...")
    PTBR_FILE.write_text(translated_content, encoding='utf-8')
    
    print("Tradução concluída!")
    print(f"Linhas originais: {len(en_content.splitlines())}")
    print(f"Linhas traduzidas: {len(translated_content.splitlines())}")


if __name__ == '__main__':
    main()
