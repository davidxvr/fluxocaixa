import sys
with open('build_matriz.py', encoding='utf-8') as f:
    for i, line in enumerate(f):
        if '"""' in line:
            print(f"Found at line {i+1}")
