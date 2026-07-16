with open('build_matriz.py', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
for i, line in enumerate(lines):
    if line.startswith('if __name__ == "__main__":'):
        new_lines.append(line)
        new_lines.append(lines[i+1][:9]) # this is '    run()\n' (or '    run()<')
        break
    new_lines.append(line)

with open('build_matriz.py', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)
