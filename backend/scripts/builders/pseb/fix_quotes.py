# -*- coding: utf-8 -*-
with open('backend/scripts/builders/pseb/c10/cs_c10.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
for line in lines:
    if "input type=\"text\"" in line and "ਇੱਕ ਲਾਈਨ" in line:
        new_lines.append('         "<input type=\'text\'> ਇੱਕ ਲਾਈਨ ਦਾ ਟੈਕਸਟ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ।",\n')
    elif "input type=\"password\"" in line and "ਅੱਖਰਾਂ ਨੂੰ ਬੁਲੇਟ" in line:
        new_lines.append('         "<input type=\'password\'> ਅੱਖਰਾਂ ਨੂੰ ਬੁਲੇਟ ਜਾਂ ਸਟਾਰ ਵਜੋਂ ਲੁਕਾਉਂਦਾ ਹੈ।",\n')
    else:
        new_lines.append(line)

with open('backend/scripts/builders/pseb/c10/cs_c10.py', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("Successfully patched cs_c10.py!")
