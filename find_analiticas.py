import json

with open('matriz_fluxo.html', 'r', encoding='utf-8') as f:
    html = f.read()

start = html.find('<script id="data-json" type="application/json">')
if start != -1:
    start += len('<script id="data-json" type="application/json">\n')
    end = html.find('</script>', start)
    data_str = html[start:end].strip()
    data = json.loads(data_str)
    
    outras_saidas = [d for d in data if d.get('Grupo') == 'Outras Saídas' or d.get('Categoria') == 'Outras Saídas']
    print(f'Encontrados {len(outras_saidas)} registros de Outras Saídas.')
    
    analiticas = set()
    for d in outras_saidas:
        ana = str(d.get('DESCRICAO_ANALITICA', ''))
        if not ana.strip():
            ana = str(d.get('ANALITICA', ''))
        analiticas.add(ana)
        
    for a in sorted(analiticas):
        print('-', a)
else:
    print('JSON not found in HTML')
