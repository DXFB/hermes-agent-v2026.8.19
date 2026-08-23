import re
with open('apps/desktop/src/i18n/pt-br.ts', 'r', encoding='utf-8') as f:
    lines = f.readlines()

english_words = [' the ', ' is ', ' a ', ' to ', ' for ', ' you ', ' your ', ' in ', ' on ', ' and ', ' with ']
found = []
for i, line in enumerate(lines):
    if '//' in line:
        line = line.split('//')[0]
    
    # Extract string literals
    strs = re.findall(r'\'([^\']*)\'|\"([^\"]*)\"|\`([^\`]*)\`', line)
    for s_tuple in strs:
        s = s_tuple[0] or s_tuple[1] or s_tuple[2]
        s_lower = s.lower()
        if any(w in s_lower for w in english_words):
            found.append(f"{i+1}: {s}")

with open('found_english.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(found))
print(f"Found {len(found)} strings with english words")
