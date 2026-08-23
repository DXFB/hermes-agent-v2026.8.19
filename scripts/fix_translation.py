import json
import re
from pathlib import Path

TS_PATH = Path('apps/desktop/src/i18n/en.ts')
OUT_PATH = Path('apps/desktop/src/i18n/pt-br.ts')
JSON_PATH = Path('i18n-dict-pt-br.json')

def load_dict():
    with open(JSON_PATH, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data.get('translations', {})

def fix_ts():
    translations = load_dict()
    lines = TS_PATH.read_text(encoding='utf-8').split('\n')
    
    out_lines = []
    scope_stack = []
    
    for line in lines:
        stripped = line.strip()
        
        # Change export name
        if 'export const en:' in line:
            line = line.replace('export const en:', 'export const ptBr:')
            out_lines.append(line)
            continue
            
        # Scope tracking
        if stripped.endswith('{'):
            m = re.match(r'^(\w+)\s*:\s*\{', stripped)
            if m:
                scope_stack.append(m.group(1))
            else:
                scope_stack.append('UNKNOWN')
            out_lines.append(line)
            continue
            
        if stripped == '},' or stripped == '}':
            if scope_stack:
                scope_stack.pop()
            out_lines.append(line)
            continue
            
        # Key-Value match
        kv_match = re.match(r'^(\s*)(\w+)\s*:\s*(.+?)(\s*,)?\s*$', stripped)
        if kv_match and scope_stack and scope_stack[-1] != 'UNKNOWN':
            indent = kv_match.group(1)
            key = kv_match.group(2)
            val = kv_match.group(3)
            comma = kv_match.group(4) or ''
            
            # Walk dictionary to find translation
            cur_dict = translations
            found = True
            for scope in scope_stack:
                if scope in cur_dict and isinstance(cur_dict[scope], dict):
                    cur_dict = cur_dict[scope]
                else:
                    found = False
                    break
                    
            if found and key in cur_dict:
                trans = cur_dict[key]
                if val.startswith("'") and val.endswith("'"):
                    val = f"'{trans}'"
                elif val.startswith('"') and val.endswith('"'):
                    val = f'"{trans}"'
                elif val.startswith('`') and val.endswith('`'):
                    val = f'`{trans}`'
                elif '=>' in val:
                    # Original is an arrow function. 
                    # If trans also contains '=>', we extract the body.
                    if '=>' in trans:
                        t_parts = trans.split('=>', 1)
                        t_body = t_parts[1].strip()
                        # Clean quotes from dictionary body if any
                        if t_body.startswith('"') and t_body.endswith('"'):
                            t_body = t_body[1:-1]
                        val = f"{t_parts[0].strip()} => `{t_body}`"
                    else:
                        # trans is just the text, original has the arrow function
                        parts = val.split('=>', 1)
                        val = f"{parts[0].strip()} => `{trans}`"
            
            out_lines.append(f"{indent}{key}: {val}{comma}")
            continue
            
        out_lines.append(line)
        
    OUT_PATH.write_text('\n'.join(out_lines), encoding='utf-8')
    print('Translations applied.')

if __name__ == '__main__':
    fix_ts()
