#!/usr/bin/env python3
"""
Script para gerar o arquivo pt-br.ts a partir do en.ts.
Preserva TODA a sintaxe TypeScript (aspas, template literals, arrow functions).
Tradução baseada no locales/pt-br.yaml.
"""

import re
import yaml
from pathlib import Path
from typing import Dict, Any

# Caminhos dos arquivos
REPO_ROOT = Path(__file__).parent.parent
EN_TS_PATH = REPO_ROOT / "apps" / "desktop" / "src" / "i18n" / "en.ts"
PT_BR_TS_PATH = REPO_ROOT / "apps" / "desktop" / "src" / "i18n" / "pt-br.ts"
PT_BR_YAML_PATH = REPO_ROOT / "locales" / "pt-br.yaml"


def load_yaml_translations() -> Dict[str, str]:
    """Carrega as traduções do YAML e achata para um dicionário simples."""
    with open(PT_BR_YAML_PATH, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f)
    
    translations = {}
    def flatten(d: Dict[str, Any], prefix: str = ''):
        for key, value in d.items():
            new_key = f"{prefix}.{key}" if prefix else key
            if isinstance(value, dict):
                flatten(value, new_key)
            else:
                translations[new_key] = str(value)
    
    flatten(data)
    return translations


def extract_translation_key_from_yaml(yaml_key: str) -> str:
    """Extrai a chave de tradução do YAML (remove prefixos como 'gateway.')."""
    # Remover prefixos conhecidos que não se aplicam ao en.ts
    prefixes_to_remove = ['approval.', 'gateway.', 'slashes.']
    for prefix in prefixes_to_remove:
        if yaml_key.startswith(prefix):
            return yaml_key[len(prefix):]
    return yaml_key


def parse_ts_value(value: str) -> tuple[str, str, str]:
    """
    Analisa um valor TypeScript e retorna:
    - type: 'string' | 'template' | 'arrow_function'
    - content: o conteúdo entre aspas/backticks
    - full_match: o valor completo original
    """
    value = value.strip()
    
    # Pattern para arrow function: key => `template ${var}` ou key => 'string'
    arrow_pattern = r'^([a-zA-Z_][a-zA-Z0-9_]*)\s*=>\s*(.+)$'
    arrow_match = re.match(arrow_pattern, value)
    if arrow_match:
        var_name = arrow_match.group(1)
        body = arrow_match.group(2).strip()
        
        # Verifica se o body é template literal
        if body.startswith('`') and body.endswith('`'):
            return ('arrow_template', var_name, body[1:-1])
        # Verifica se o body é string literal
        elif (body.startswith("'") and body.endswith("'")) or (body.startswith('"') and body.endswith('"')):
            quote = body[0]
            return ('arrow_string', var_name, body[1:-1])
        else:
            return ('arrow_raw', var_name, body)
    
    # Pattern para template literal: `template ${var}`
    if value.startswith('`') and value.endswith('`'):
        return ('template', '', value[1:-1])
    
    # Pattern para string literal: 'string' ou "string"
    if (value.startswith("'") and value.endswith("'")) or (value.startswith('"') and value.endswith('"')):
        quote = value[0]
        return ('string', '', value[1:-1])
    
    # Se não estiver em aspas (comentários, etc), retorno como raw
    return ('raw', '', value)


def format_ts_value(trans_type: str, translated_content: str, original_value: str, var_name: str = '') -> str:
    """Formata o valor traduzido de volta para TypeScript."""
    
    if trans_type == 'string':
        # Preserva o tipo de aspas do original
        if original_value.startswith('"'):
            return f'"{translated_content}"'
        else:
            return f"'{translated_content}'"
    
    elif trans_type == 'template':
        return f'`{translated_content}`'
    
    elif trans_type == 'arrow_template':
        return f'{var_name} => `{translated_content}`'
    
    elif trans_type == 'arrow_string':
        # Preserva o tipo de aspas do original
        body = original_value.split('=>', 1)[1].strip()
        if body.startswith('"'):
            return f"{var_name} => \"{translated_content}\""
        else:
            return f"{var_name} => '{translated_content}'"
    
    elif trans_type == 'arrow_raw':
        return original_value  # Mantém igual ao original
    
    else:
        return original_value


def translate_variable_in_template(template: str, translations: Dict[str, str]) -> str:
    """
    Traduz partes estáticas de um template literal, preservando variáveis.
    Ex: `Try "${term}"` -> `Tente "${term}"`
    """
    # Padroniza para usar aspas duplas dentro de templates
    # Divide por ${...} e traduz cada parte estática
    parts = re.split(r'(\$\{[^}]+\})', template)
    translated_parts = []
    
    for part in parts:
        if part.startswith('${') and part.endswith('}'):
            # É uma variável, mantém inalterada
            translated_parts.append(part)
        else:
            # É texto estático, tenta traduzir
            translated = part
            # Verifica se existe tradução exata
            if part.strip().lower() in [k.lower() for k in translations.keys()]:
                # Encontra a chave correspondente
                for key, value in translations.items():
                    if key.lower() == part.strip().lower():
                        translated = value
                        break
            translated_parts.append(translated)
    
    return ''.join(translated_parts)


def translate_text(text: str, translations: Dict[str, str]) -> str:
    """
    Traduz um texto estático usando o dicionário de traduções.
    Tenta: 1) correspondência exata, 2) correspondência case-insensitive, 3) retorna original.
    """
    if not text:
        return text
    
    # Tenta correspondência exata
    if text in translations:
        return translations[text]
    
    # Tenta correspondência case-insensitive
    for key, value in translations.items():
        if key.lower() == text.lower():
            return value
    
    # Retorna original se não encontrar
    return text


def process_ts_file(en_content: str, translations: Dict[str, str]) -> str:
    """
    Processa o conteúdo do arquivo TypeScript.
    Preserva imports, comments, estrutura.
    Traduz apenas os valores de string.
    """
    # Troca a exportação de 'en' para 'ptBR'
    en_content = en_content.replace('export const en: Translations = {', 'export const ptBR: Translations = {')
    
    lines = en_content.split('\n')
    result_lines = []
    i = 0
    
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        
        # Linhas de import - mantém inalteradas
        if stripped.startswith('import') or stripped.startswith('export') and 'from' in stripped:
            result_lines.append(line)
            i += 1
            continue
        
        # Linhas vazio ou apenas chaves - mantém inalteradas
        if not stripped or stripped in ['{', '}', ',']:
            result_lines.append(line)
            i += 1
            continue
        
        # Comentários - mantém inalterados
        if stripped.startswith('//') or stripped.startswith('/*') or stripped.startswith('*'):
            result_lines.append(line)
            i += 1
            continue
        
        # Linhas com chaves de objeto (key: value)
        # Pattern: /^\s*(\w+)\s*:\s*(.+?),?\s*$/
        key_value_match = re.match(r'^(\s*)(\w+)\s*:\s*(.+?)(\s*,)?\s*$', stripped)
        if key_value_match:
            indent = key_value_match.group(1)
            key = key_value_match.group(2)
            value = key_value_match.group(3)
            trailing_comma = key_value_match.group(4) or ''
            
            # Analisa o valor
            trans_type, var_name, content = parse_ts_value(value)
            
            # Traduz com base no tipo
            if trans_type == 'string':
                translated = translate_text(content, translations)
                new_value = format_ts_value(trans_type, translated, value)
            elif trans_type == 'template':
                translated = translate_variable_in_template(content, translations)
                new_value = format_ts_value(trans_type, translated, value)
            elif trans_type in ['arrow_template', 'arrow_string']:
                translated = translate_variable_in_template(content, translations)
                new_value = format_ts_value(trans_type, translated, value, var_name)
            else:
                # Para raw (números, booleanos, etc.) ou arrow_raw, mantém inalterado
                new_value = value
            
            result_lines.append(f"{indent}{key}: {new_value}{trailing_comma}")
            i += 1
            continue
        
        # Linhas que não correspondem a nenhum padrão - mantém inalteradas
        result_lines.append(line)
        i += 1
    
    return '\n'.join(result_lines)


def main():
    print("Carregando traduções do YAML...")
    translations = load_yaml_translations()
    print(f"Carregadas {len(translations)} entradas de tradução")
    
    print("\nLendo arquivo en.ts...")
    en_content = EN_TS_PATH.read_text(encoding='utf-8')
    
    print("Processando traduções...")
    pt_br_content = process_ts_file(en_content, translations)
    
    print(f"\nSalvando pt-br.ts...")
    PT_BR_TS_PATH.write_text(pt_br_content, encoding='utf-8')
    
    # Verifica se o arquivo foi criado corretamente
    print(f"\nArquivo gerado com {len(pt_br_content.splitlines())} linhas")
    
    # Teste básico de sintaxe TypeScript
    print("\nVerificando sintaxe básica...")
    errors = []
    for line_num, line in enumerate(pt_br_content.splitlines(), 1):
        # Verifica por erros comuns
        if line.strip().startswith('{') or line.strip().startswith('}') or line.strip().startswith(','):
            continue
        if ': {' in line and not line.strip().startswith(('//', '/*', '*', 'import', 'export')):
            # Verifica se há aspas ou backticks após os dois pontos
            after_colon = line.split(': ', 1)[1] if ': ' in line else line.split(':', 1)[1]
            if after_colon.strip() and after_colon.strip() not in ['{', '}', ',']:
                if not (after_colon.strip().startswith("'") or 
                        after_colon.strip().startswith('"') or 
                        after_colon.strip().startswith('`') or
                        '=>' in after_colon.strip()):
                    errors.append(f"Linha {line_num}: valor sem aspas - {line.strip()}")
    
    if errors:
        print("⚠️  Possíveis erros encontrados:")
        for error in errors[:10]:  # Mostra apenas os primeiros 10
            print(f"  {error}")
    else:
        print("✓ Nenhum erro óbvio de sintaxe encontrado")
    
    print("\n✅ Processo concluído!")


if __name__ == '__main__':
    main()
