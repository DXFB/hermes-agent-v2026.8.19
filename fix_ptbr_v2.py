#!/usr/bin/env python
"""Script para corrigir strings sem aspas no arquivo pt-br.ts - versão 2"""

import re

def fix_ptbr_file():
    with open('apps/desktop/src/i18n/pt-br.ts', 'r', encoding='utf-8') as f:
        content = f.read()

    lines = content.split('\n')
    fixed_lines = []

    for line in lines:
        # Pular linhas vazias
        if not line.strip():
            fixed_lines.append(line)
            continue
        
        # Se já tem aspas simples ou duplas, manter
        if "'" in line or '"' in line:
            fixed_lines.append(line)
            continue
        
        # Se tem template literal, manter
        if '`' in line:
            fixed_lines.append(line)
            continue
        
        # Se tem arrow function (=>), manter
        if '=>' in line:
            fixed_lines.append(line)
            continue
        
        # Corrigir: key: value (onde value não tem aspas)
        # Precisa lidar com valores que têm espaços: "key: Some text here"
        # Pattern: espaços + palavra: + resto da linha
        match = re.match(r'^([\s]+)(\w+):\s*(.+)', line)
        if match:
            spaces = match.group(1)
            key = match.group(2)
            value = match.group(3).strip()
            
            # Somente adicionar aspas se value não for vazio
            if value and value[0] not in ['"', "'", '`']:
                # Verificar se a linha termina com vírgula
                if line.rstrip().endswith(','):
                    fixed_lines.append(f"{spaces}{key}: '{value}',")
                else:
                    fixed_lines.append(f"{spaces}{key}: '{value}'")
                continue
        
        fixed_lines.append(line)

    with open('apps/desktop/src/i18n/pt-br.ts', 'w', encoding='utf-8') as f:
        f.write('\n'.join(fixed_lines))

    print('Correção aplicada!')

if __name__ == '__main__':
    fix_ptbr_file()
