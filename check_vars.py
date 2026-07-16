import re
content = open('build_matriz.py', encoding='utf-8').read()
try:
    html = content.split('html_template = f"""')[1].split('"""')[0]
    vars = set(re.findall(r'(?<!\{)\{([a-zA-Z_][a-zA-Z0-9_\.\[\]\(\)\'\"]*)\}(?!\})', html))
    print('Variables:', vars)
except Exception as e:
    print('Error:', e)
