#!/usr/bin/env python3
"""
Script para gerar o arquivo pt-br.ts a partir do dicionário de tradução.

Este script:
1. Parseia o arquivo en.ts para extrair a estrutura e chaves
2. Faz lookup das traduições no i18n-dict-pt-br.json
3. Preserva template literals, arrow functions e variáveis
4. Gera o novo pt-br.ts com export const ptBR

Uso: python scripts/generate_ptbr_translations.py
"""

import json
import re
import ast
from pathlib import Path
from typing import Any, Dict

# Caminhos dos arquivos
REPO_ROOT = Path("E:/GitHub/hermes-agent")
EN_TS_PATH = REPO_ROOT / "apps" / "desktop" / "src" / "i18n" / "en.ts"
PT_BR_TS_PATH = REPO_ROOT / "apps" / "desktop" / "src" / "i18n" / "pt-br.ts"
DICT_PATH = REPO_ROOT / "i18n-dict-pt-br.json"

def load_json_dict() -> Dict[str, Any]:
    """Carrega o dicionário de tradução pt-br."""
    with open(DICT_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def extract_translations_from_en_ts() -> Dict[str, Any]:
    """
    Extrai a estrutura de tradução do arquivo en.ts.
    Parseia o TypeScript manualmente para preservar a estrutura exata.
    """
    with open(EN_TS_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Extrair o objeto exportado (entre chaves após export const en: Translations = )
    # Usamos regex para extrair o objeto principal
    # O padrão precisa capturar de { até o } correspondente (nested braces)
    pattern = r'export\s+const\s+en\s*:\s*Translations\s*=\s*\{'
    match_start = re.search(pattern, content)
    
    if not match_start:
        raise ValueError("Não foi possível encontrar o inicio do objeto de tradução em en.ts")
    
    # Encontrar o start index
    start_idx = match_start.end() - 1  # -1 para incluir a {
    
    # Contar chaves aninhadas para encontrar o } correspondente
    brace_count = 0
    end_idx = start_idx
    for i in range(start_idx, len(content)):
        if content[i] == '{':
            brace_count += 1
        elif content[i] == '}':
            brace_count -= 1
            if brace_count == 0:
                end_idx = i + 1
                break
    
    if brace_count != 0:
        raise ValueError("Não foi possível encontrar o fecho do objeto de tradução")
    
    en_obj_content = content[start_idx:end_idx]
    
    # Parsear o conteúdo entre chaves como um dicionário Python
    # Precisamos converter a sintaxe TypeScript para algo que o Python entenda
    ts_content = en_obj_content
    
    # Converter para JSON válido
    # 1. Remover comments
    ts_content = re.sub(r'//.*', '', ts_content)
    ts_content = re.sub(r'/\*.*?\*/', '', ts_content, flags=re.DOTALL)
    
    # 2. Converter template literals para strings normais (vamos tratar depois)
    # 3. Converter arrow functions para uma representação serializável
    
    # Para simplificar, vamos usar uma abordagem diferente:
    # Vamos extrair todas as chaves e seus valores manualmente
    return parse_typescript_object(en_obj_content[1:-1])  # Remover as chaves externas

def parse_typescript_object(ts_obj_str: str) -> Dict[str, Any]:
    """
    Parseia um objeto TypeScript manualmente.
    Retorna um dicionário Python com a estrutura.
    """
    result = {}
    lines = ts_obj_str.split('\n')
    stack = []  # Pilha de objetos aninhados
    current_dict = result
    current_key = None
    in_string = False
    string_char = None
    escape_next = False
    
    i = 0
    while i < len(ts_obj_str):
        char = ts_obj_str[i]
        
        if escape_next:
            escape_next = False
            i += 1
            continue
            
        if char == '\\' and in_string:
            escape_next = True
            i += 1
            continue
            
        if char in ('"', "'") and not in_string:
            in_string = True
            string_char = char
            i += 1
            continue
            
        if char == string_char and in_string:
            in_string = False
            string_char = None
            i += 1
            continue
            
        if not in_string:
            if char == '{':
                # Novo objeto aninhado
                if current_key is not None:
                    new_dict = {}
                    current_dict[current_key] = new_dict
                    stack.append((current_dict, current_key))
                    current_dict = new_dict
                    current_key = None
                i += 1
                continue
                
            elif char == '}':
                # Fechar objeto aninhado
                if stack:
                    current_dict, current_key = stack.pop()
                i += 1
                continue
                
            elif char == ':':
                # Separador chave:valor
                # A chave já deve ter sido capturada
                i += 1
                continue
                
            elif char == ',':
                # Fim de um par chave:valor
                current_key = None
                i += 1
                continue
                
            elif char.isalnum() or char in ('_', '$'):
                # Parte de uma chave ou valor
                if current_key is None:
                    # Começo de uma nova chave
                    key_start = i
                    while i < len(ts_obj_str) and (ts_obj_str[i].isalnum() or ts_obj_str[i] in ('_', '$')):
                        i += 1
                    current_key = ts_obj_str[key_start:i]
                    continue
        
        i += 1
    
    return result

def extract_all_keys_and_values(ts_content: str) -> Dict[str, str]:
    """
    Extrai todas as chaves e valores do arquivo TypeScript.
    Retorna um dicionário com o caminho completo da chave e o valor original.
    
    Exemplo: {
        "common.apply": "'Apply'",
        "common.save": "'Save'",
        "common.tryHint": "term => `Try "${term}"`",
    }
    """
    result = {}
    
    # Pattern para capturar chaves e valores
    # Vamos usar uma abordagem mais simples: dividir por linhas e processar
    lines = ts_content.split('\n')
    
    current_path = []
    i = 0
    
    while i < len(lines):
        line = lines[i].strip()
        
        # Ignorar linhas vazias e comentários
        if not line or line.startswith('//') or line.startswith('/*'):
            i += 1
            continue
            
        # Fechar bloco
        if line == '},' or line == '}':
            if current_path:
                current_path.pop()
            i += 1
            continue
            
        # Abrir bloco
        if line.endswith('{') or line == '{':
            # Extrair nome do bloco
            if ':' in line:
                key = line.split(':')[0].strip()
                current_path.append(key)
            i += 1
            continue
            
        # Par chave:valor
        if ':' in line and not line.strip().startswith('//'):
            parts = line.split(':', 1)
            key = parts[0].strip()
            value = parts[1].strip().rstrip(',')
            
            if key and value:
                full_key = '.'.join(current_path + [key])
                result[full_key] = value
        
        i += 1
    
    return result

def extract_en_translations_simple() -> Dict[str, str]:
    """
    Método simplificado para extrair traduições do en.ts.
    Usa regex para capturar chaves e valores.
    """
    with open(EN_TS_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Remover a parte inicial (imports e export const en: Translations = )
    # Encontrar o início do objeto
    start_idx = content.find('export const en: Translations = {')
    if start_idx == -1:
        raise ValueError("Não encontrado export const en")
    
    start_idx = content.find('{', start_idx) + 1
    # Encontrar o fechamento do objeto principal
    brace_count = 1
    end_idx = start_idx
    while end_idx < len(content) and brace_count > 0:
        if content[end_idx] == '{':
            brace_count += 1
        elif content[end_idx] == '}':
            brace_count -= 1
        end_idx += 1
    
    obj_content = content[start_idx:end_idx-1]
    
    # Agora extrair todas as chaves e valores
    result = {}
    
    # Pattern para capturar: key: 'value' ou key: "value"
    # Ou key: term => `...${term}...`
    # Ou key: function() { ... }
    
    # Vamos processar linha por linha
    lines = obj_content.split('\n')
    current_path = []
    brace_level = 0
    
    for line in lines:
        stripped = line.strip()
        
        # Ignorar comentários
        if stripped.startswith('//') or stripped.startswith('/*') or stripped.startswith('*') or not stripped:
            continue
            
        # Tratar fechamento de bloco
        if stripped == '},' or stripped == '}':
            if brace_level > 0:
                brace_level -= 1
                if current_path:
                    current_path.pop()
            continue
            
        # Tratar abertura de bloco
        if stripped.endswith('{') or stripped == '{':
            # Extrair nome
            if ':' in stripped:
                key = stripped.split(':')[0].strip()
                current_path.append(key)
                brace_level += 1
            else:
                brace_level += 1
            continue
            
        # Tratar par chave:valor
        if ':' in stripped and brace_level >= 0:
            key_part, value_part = stripped.split(':', 1)
            key = key_part.strip()
            value = value_part.strip().rstrip(',')
            
            if key and value and not value.startswith('//'):
                full_key = '.'.join(current_path + [key])
                result[full_key] = value
    
    return result

def parse_ts_value(value_str: str) -> tuple[str, bool]:
    """
    Parseia um valor TypeScript e retorna (valor_original, é_função_ou_template).
    
    Para strings simples: retorna o texto entre aspas
    Para template literals: retorna o conteúdo completo
    Para arrow functions: retorna o código completo
    """
    value_str = value_str.strip()
    
    # Remover comentário no final
    if ' //' in value_str:
        value_str = value_str.split(' //')[0].strip()
    
    # Template literal (começa com `)
    if value_str.startswith('`'):
        # Encontrar o fechamento
        end_idx = value_str.find('`', 1)
        if end_idx != -1:
            content = value_str[1:end_idx]
            return value_str, True  # É template literal
    
    # String com aspas simples ou duplas
    if value_str.startswith('"') and value_str.endswith('"'):
        return value_str[1:-1], False
    
    if value_str.startswith("'") and value_str.endswith("'"):
        return value_str[1:-1], False
    
    # Arrow function ou código
    if '=>' in value_str or value_str.startswith('function'):
        return value_str, True  # Preservar como está
    
    return value_str, False

def translate_value(value_str: str, dict_data: Dict[str, Any], key_path: str) -> str:
    """
    Traduz um valor com base no dicionário.
    """
    # Verificar se é uma função ou template literal
    is_complex, _ = parse_ts_value(value_str)
    
    if is_complex:
        # Para valores complexos, tentamos extrair o texto base
        # e aplicar tradução se for um template simples
        
        # Caso especial: term => `Try "${term}"`
        # Queremos traduzir para: term => `Tente "${term}"`
        
        # Procurar no dicionário pelo key_path
        dict_value = get_nested_dict_value(dict_data, key_path)
        
        if dict_value is not None:
            # Se o dicionário tem uma tradução para esta chave
            # e é uma string, usamos diretamente
            if isinstance(dict_value, str):
                return dict_value
        
        # Se não encontrado, tentamos processar template literals
        if value_str.startswith('`'):
            # Extrair conteúdo entre `
            start = value_str.find('`') + 1
            end = value_str.rfind('`')
            template_content = value_str[start:end]
            
            # Procurar pelo conteúdo base no dicionário
            dict_value = get_nested_dict_value(dict_data, key_path)
            if dict_value is not None and isinstance(dict_value, str):
                # Substituir o conteúdo do template
                return value_str[:start] + dict_value + value_str[end:]
        
        # Para arrow functions, tentamos manter a estrutura
        if '=>' in value_str:
            # Exemplo: term => `Try "${term}"`
            # Queremos: term => `Tente "${term}"`
            dict_value = get_nested_dict_value(dict_data, key_path)
            if dict_value is not None and isinstance(dict_value, str):
                # Se a tradução já inclui a arrow function
                if '=>' in dict_value:
                    return dict_value
                # Senão, tentamos reconstruir
                parts = value_str.split('=>', 1)
                if len(parts) == 2:
                    before = parts[0].strip()
                    after = parts[1].strip()
                    return f"{before} => {dict_value}"
        
        # Se nada funcionou, retornamos o original
        return value_str
    else:
        # String simples - traduzir diretamente
        dict_value = get_nested_dict_value(dict_data, key_path)
        
        if dict_value is not None:
            return dict_value
        
        # Se não encontrado, retornamos o original
        return value_str

def get_nested_dict_value(dict_data: Dict[str, Any], key_path: str) -> Any:
    """
    Obtém um valor do dicionário aninhado usando um caminho com pontos.
    Exemplo: get_nested_dict_value(dict, "common.apply") -> "Aplicar"
    """
    keys = key_path.split('.')
    current = dict_data
    
    # Navegar até o nó translations
    if 'translations' in current:
        current = current['translations']
    
    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        elif isinstance(current, dict):
            # Tentar com case insensitive
            key_lower = key.lower()
            for k, v in current.items():
                if k.lower() == key_lower:
                    current = v
                    break
            else:
                return None
        else:
            return None
    
    return current

def generate_ptbr_ts():
    """
    Gera o arquivo pt-br.ts completo.
    """
    print("Carregando dicionário de tradução...")
    dict_data = load_json_dict()
    
    print("Extraindo estrutura do en.ts...")
    # Lemos o arquivo completo e processamos
    with open(EN_TS_PATH, "r", encoding="utf-8") as f:
        en_content = f.read()
    
    # Extrair imports
    import_pattern = r'(import.*\n)+'
    imports_match = re.search(import_pattern, en_content)
    imports = imports_match.group(0) if imports_match else ""
    
    # Extrair o objeto principal usando contagem de chaves (como em extract_translations_from_en_ts)
    pattern = r'export\s+const\s+en\s*:\s*Translations\s*=\s*\{'
    match_start = re.search(pattern, en_content)
    
    if not match_start:
        raise ValueError("Não foi possível encontrar o inicio do objeto de tradução em en.ts")
    
    # Encontrar o start index
    start_idx = match_start.end() - 1  # -1 para incluir a {
    
    # Contar chaves aninhadas para encontrar o } correspondente
    brace_count = 0
    end_idx = start_idx
    for i in range(start_idx, len(en_content)):
        if en_content[i] == '{':
            brace_count += 1
        elif en_content[i] == '}':
            brace_count -= 1
            if brace_count == 0:
                end_idx = i + 1
                break
    
    if brace_count != 0:
        raise ValueError("Não foi possível encontrar o fecho do objeto de tradução")
    
    en_obj_content = en_content[start_idx:end_idx]
    
    # Processar o conteúdo para gerar a versão pt-br
    # Extrair conteúdo entre as chaves
    obj_inner_content = en_obj_content[1:-1]  # Remover as chaves externas
    ptbr_obj_content = process_content(obj_inner_content, dict_data)
    
    # Gerar o arquivo completo
    ptbr_content = f"""{imports}
import type {{ Translations }} from './types'

export const ptBR: Translations = {{{ptbr_obj_content}
}};
"""
    
    return ptbr_content

def process_content(content: str, dict_data: Dict[str, Any], path_prefix: str = '') -> str:
    """
    Processa o conteúdo do objeto TypeScript e traduz os valores.
    """
    lines = content.split('\n')
    result_lines = []
    current_path = []
    brace_level = 0
    
    for line in lines:
        stripped = line.strip()
        
        # Ignorar comentários
        if stripped.startswith('//') or stripped.startswith('/*') or not stripped:
            result_lines.append(line)
            continue
            
        # Tratar fechamento de bloco
        if stripped == '},' or stripped == '}':
            if current_path:
                current_path.pop()
            result_lines.append(line)
            brace_level -= 1
            continue
            
        # Tratar abertura de bloco
        if stripped.endswith('{') or stripped == '{':
            # Extrair nome do bloco
            if ':' in stripped:
                key = stripped.split(':')[0].strip()
                current_path.append(key)
                brace_level += 1
            else:
                brace_level += 1
            result_lines.append(line)
            continue
            
        # Tratar par chave:valor
        if ':' in stripped and brace_level > 0:
            # Verificar se é uma chave de objeto
            parts = line.split(':', 1)
            if len(parts) < 2:
                result_lines.append(line)
                continue
                
            key_part = parts[0].strip()
            value_part = parts[1].strip()
            
            # Verificar se é um bloco (termina com {)
            if value_part.strip().endswith('{'):
                # É um objeto aninhado
                current_path.append(key_part)
                result_lines.append(line)
                continue
            
            # É um valor
            if key_part and value_part:
                full_key = '.'.join(current_path + [key_part])
                
                # Traduzir o valor
                translated_value = translate_value(value_part, dict_data, full_key)
                
                # Reconstruir a linha
                new_line = f"{line[:line.find(':') + 1]} {translated_value}"
                result_lines.append(new_line)
            else:
                result_lines.append(line)
        else:
            result_lines.append(line)
    
    return '\n'.join(result_lines)

def main():
    """Função principal."""
    print("=" * 60)
    print("Gerando arquivo pt-br.ts")
    print("=" * 60)
    
    try:
        # Gerar o conteúdo
        ptbr_content = generate_ptbr_ts()
        
        # Verificar se o arquivo existe e fazer backup
        if PT_BR_TS_PATH.exists():
            backup_path = PT_BR_TS_PATH.with_suffix('.ts.bak')
            print(f"Fazendo backup do arquivo existente em {backup_path}")
            PT_BR_TS_PATH.rename(backup_path)
        
        # Salvar o novo arquivo
        print(f"Salvando novo pt-br.ts em {PT_BR_TS_PATH}")
        with open(PT_BR_TS_PATH, "w", encoding="utf-8") as f:
            f.write(ptbr_content)
        
        # Validar o arquivo gerado
        with open(PT_BR_TS_PATH, "r", encoding="utf-8") as f:
            generated_content = f.read()
        
        lines = generated_content.split('\n')
        print(f"\nArquivo gerado com {len(lines)} linhas")
        
        # Verificar se tem export const ptBR
        if 'export const ptBR' in generated_content:
            print("✓ Export const ptBR encontrado")
        else:
            print("✗ Export const ptBR NÃO encontrado")
        
        # Verificar se tem strings em português
        sample_terms = ['Aplicar', 'Salvar', 'Voltar', 'Concluído']
        found_terms = sum(1 for term in sample_terms if term in generated_content)
        print(f"✓ Encontrados {found_terms}/{len(sample_terms)} termos em português")
        
        # Verificar se tem strings em inglês que não deveriam estar lá
        bad_terms = ['Saving…', 'Copy failed', 'Not set', 'Loading…']
        found_bad = sum(1 for term in bad_terms if term in generated_content)
        if found_bad > 0:
            print(f"✗ AINDA tem {found_bad} termos em inglês não traduzidos")
        else:
            print("✓ Nenhum termo em inglês não traduzido encontrado")
        
        print("\n" + "=" * 60)
        print("Geracao concluida!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n✗ Erro ao gerar pt-br.ts: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
