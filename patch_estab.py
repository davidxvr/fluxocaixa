import re

with open('build_matriz.py', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Remove the col-estab CSS rule
text = re.sub(r'\.col-estab\s*\{\{?\s*left:\s*0;\s*min-width:\s*80px;\s*max-width:\s*80px;\s*\}\}?', '', text)
text = re.sub(r'\.col-estab[^\}]+\}', '', text)

# Update other CSS lefts
text = text.replace('.col-tipo { left: 80px;', '.col-tipo { left: 0px;')
text = text.replace('.col-subtipo { left: 300px;', '.col-subtipo { left: 220px;')

# 2. Merge td-fixed col-estab with col-tipo
# For Saldos (PORTADORES)
saldos_target = '<td class=\"td-fixed col-estab\"><strong>&#x2304; ${{e}}</strong></td>\n                            <td class=\"td-fixed col-tipo\">> 00 - SALDOS (PORTADORES)</td>'
saldos_replacement = '<td class=\"td-fixed col-tipo\"><strong>&#x2304; 00 - SALDOS (PORTADORES)</strong></td>'
text = text.replace(saldos_target, saldos_replacement)

# For ENTRADAS
ent_target = '<td class=\"td-fixed col-estab\"></td>\n                        <td class=\"td-fixed col-tipo\">> 20 - ENTRADAS</td>'
ent_replacement = '<td class=\"td-fixed col-tipo\"><strong>&#x2304; 20 - ENTRADAS</strong></td>'
text = text.replace(ent_target, ent_replacement)

# For SAÍDAS
sai_target = '<td class=\"td-fixed col-estab\"></td>\n                        <td class=\"td-fixed col-tipo\">> 30 - SAÍDAS</td>'
sai_replacement = '<td class=\"td-fixed col-tipo\"><strong>&#x2304; 30 - SAÍDAS</strong></td>'
text = text.replace(sai_target, sai_replacement)

# For TOTAL DIÁRIO
tot_target = '<td class=\"td-fixed col-estab\"></td>\n                    <td class=\"td-fixed col-tipo\">> 50 - TOTAL DIÁRIO</td>'
tot_replacement = '<td class=\"td-fixed col-tipo\"><strong>&#x2304; 50 - TOTAL DIÁRIO</strong></td>'
text = text.replace(tot_target, tot_replacement)

# For the zero balance row
zero_target = '<td class=\"td-fixed col-estab\"><strong>&#x2304; ${{e}}</strong></td>\n                            <td class=\"td-fixed col-tipo\">> 00 - SALDOS (PORTADORES)</td>'
text = text.replace(zero_target, saldos_replacement)

# Remove all other empty col-estab TDs
empty_td = r'\s*<td class=\"td-fixed col-estab\"></td>'
text = re.sub(empty_td, '', text)

# For any rogue remaining ones
text = re.sub(r'<td class=\"td-fixed col-estab\">.*?</td>\n*', '', text)

with open('build_matriz.py', 'w', encoding='utf-8') as f:
    f.write(text)

print('Patch applied successfully')
