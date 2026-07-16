import re

with open('build_matriz.py', 'r', encoding='utf-8') as f:
    c = f.read()

# Fix the broken totals loop
c = c.replace(
    "Object.keys(matrix[e][t]).forEach(g => {\n                        Object.keys(matrix[e][t][g]).forEach(c => {",
    "Object.keys(matrix[e][t]).forEach(g => {{\n                        Object.keys(matrix[e][t][g]).forEach(c => {{"
)

# Fix Entradas block
broken_ent = """Object.keys(matrix[e]['Entrada']).sort().forEach((g, g_idx) => {
                        let keys = Object.keys(matrix[e]['Entrada'][g]);
                        let isSingle = keys.length === 1 && keys[0] === '';

                        if (isSingle) {
                            if(!filters.subtipo || filters.subtipo === g) {
                                html += `<tr class="cat-ent-${e}">
                                    <td class="td-fixed col-estab"></td>
                                    <td class="td-fixed col-tipo"></td>
                                    <td class="td-fixed col-subtipo" style="padding-left: 20px;">${g}</td>`;
                                periods.forEach(p => {
                                    let vp = matrix[e]['Entrada'][g][''][p] ? matrix[e]['Entrada'][g][''][p]['Previsão'] : 0;
                                    let vr = matrix[e]['Entrada'][g][''][p] ? matrix[e]['Entrada'][g][''][p]['Realizado'] : 0;
                                    let vl = matrix[e]['Entrada'][g][''][p] ? matrix[e]['Entrada'][g][''][p]['Liquidado'] : 0;
                                    html += `<td class="val-entrada">${formatCurrency(vp)}</td><td class="val-entrada">${formatCurrency(vr)}</td><td class="val-entrada">${formatCurrency(vl)}</td>`;
                                });
                                html += `</tr>`;
                            }
                        } else {
                            let g_id = `grp-ent-${e}-${g_idx}`;
                            let t_grupo = {};
                            periods.forEach(p => t_grupo[p] = {p:0, r:0, l:0});
                            keys.forEach(c => {
                                periods.forEach(p => {
                                    if(matrix[e]['Entrada'][g][c][p]) {
                                        t_grupo[p].p += matrix[e]['Entrada'][g][c][p]['Previsão'];
                                        t_grupo[p].r += matrix[e]['Entrada'][g][c][p]['Realizado'];
                                        t_grupo[p].l += matrix[e]['Entrada'][g][c][p]['Liquidado'];
                                    }
                                });
                            });

                            html += `<tr class="cat-ent-${e} collapsible" onclick="toggleVisibility('${g_id}')">
                                <td class="td-fixed col-estab"></td>
                                <td class="td-fixed col-tipo"></td>
                                <td class="td-fixed col-subtipo" style="padding-left: 20px;"><strong>> ${g}</strong></td>`;
                            periods.forEach(p => {
                                html += `<td class="val-entrada">${formatCurrency(t_grupo[p].p)}</td><td class="val-entrada">${formatCurrency(t_grupo[p].r)}</td><td class="val-entrada">${formatCurrency(t_grupo[p].l)}</td>`;
                            });
                            html += `</tr>`;

                            sortKeys(keys, matrix[e]['Entrada'][g]).forEach(c => {
                                if(!filters.subtipo || filters.subtipo === c) {
                                    html += `<tr class="cat-ent-${e} ${g_id} hidden">
                                        <td class="td-fixed col-estab"></td>
                                        <td class="td-fixed col-tipo"></td>
                                        <td class="td-fixed col-subtipo" style="padding-left: 40px;">${c}</td>`;
                                    periods.forEach(p => {
                                        let vp = matrix[e]['Entrada'][g][c][p] ? matrix[e]['Entrada'][g][c][p]['Previsão'] : 0;
                                        let vr = matrix[e]['Entrada'][g][c][p] ? matrix[e]['Entrada'][g][c][p]['Realizado'] : 0;
                                        let vl = matrix[e]['Entrada'][g][c][p] ? matrix[e]['Entrada'][g][c][p]['Liquidado'] : 0;
                                        html += `<td class="val-entrada">${formatCurrency(vp)}</td><td class="val-entrada">${formatCurrency(vr)}</td><td class="val-entrada">${formatCurrency(vl)}</td>`;
                                    });
                                    html += `</tr>`;
                                }
                            });
                        }
                    });"""

fixed_ent = """Object.keys(matrix[e]['Entrada']).sort().forEach((g, g_idx) => {{
                        let keys = Object.keys(matrix[e]['Entrada'][g]);
                        let isSingle = keys.length === 1 && keys[0] === '';

                        if (isSingle) {{
                            if(!filters.subtipo || filters.subtipo === g) {{
                                html += `<tr class="cat-ent-${{e}}">
                                    <td class="td-fixed col-estab"></td>
                                    <td class="td-fixed col-tipo"></td>
                                    <td class="td-fixed col-subtipo" style="padding-left: 20px;">${{g}}</td>`;
                                periods.forEach(p => {{
                                    let vp = matrix[e]['Entrada'][g][''][p] ? matrix[e]['Entrada'][g][''][p]['Previsão'] : 0;
                                    let vr = matrix[e]['Entrada'][g][''][p] ? matrix[e]['Entrada'][g][''][p]['Realizado'] : 0;
                                    let vl = matrix[e]['Entrada'][g][''][p] ? matrix[e]['Entrada'][g][''][p]['Liquidado'] : 0;
                                    html += `<td class="val-entrada">${{formatCurrency(vp)}}</td><td class="val-entrada">${{formatCurrency(vr)}}</td><td class="val-entrada">${{formatCurrency(vl)}}</td>`;
                                }});
                                html += `</tr>`;
                            }}
                        }} else {{
                            let g_id = `grp-ent-${{e}}-${{g_idx}}`;
                            let t_grupo = {{}};
                            periods.forEach(p => t_grupo[p] = {{p:0, r:0, l:0}});
                            keys.forEach(c => {{
                                periods.forEach(p => {{
                                    if(matrix[e]['Entrada'][g][c][p]) {{
                                        t_grupo[p].p += matrix[e]['Entrada'][g][c][p]['Previsão'];
                                        t_grupo[p].r += matrix[e]['Entrada'][g][c][p]['Realizado'];
                                        t_grupo[p].l += matrix[e]['Entrada'][g][c][p]['Liquidado'];
                                    }}
                                }});
                            }});

                            html += `<tr class="cat-ent-${{e}} collapsible" onclick="toggleVisibility('${{g_id}}')">
                                <td class="td-fixed col-estab"></td>
                                <td class="td-fixed col-tipo"></td>
                                <td class="td-fixed col-subtipo" style="padding-left: 20px;"><strong>> ${{g}}</strong></td>`;
                            periods.forEach(p => {{
                                html += `<td class="val-entrada">${{formatCurrency(t_grupo[p].p)}}</td><td class="val-entrada">${{formatCurrency(t_grupo[p].r)}}</td><td class="val-entrada">${{formatCurrency(t_grupo[p].l)}}</td>`;
                            }});
                            html += `</tr>`;

                            sortKeys(keys, matrix[e]['Entrada'][g]).forEach(c => {{
                                if(!filters.subtipo || filters.subtipo === c) {{
                                    html += `<tr class="cat-ent-${{e}} ${{g_id}} hidden">
                                        <td class="td-fixed col-estab"></td>
                                        <td class="td-fixed col-tipo"></td>
                                        <td class="td-fixed col-subtipo" style="padding-left: 40px;">${{c}}</td>`;
                                    periods.forEach(p => {{
                                        let vp = matrix[e]['Entrada'][g][c][p] ? matrix[e]['Entrada'][g][c][p]['Previsão'] : 0;
                                        let vr = matrix[e]['Entrada'][g][c][p] ? matrix[e]['Entrada'][g][c][p]['Realizado'] : 0;
                                        let vl = matrix[e]['Entrada'][g][c][p] ? matrix[e]['Entrada'][g][c][p]['Liquidado'] : 0;
                                        html += `<td class="val-entrada">${{formatCurrency(vp)}}</td><td class="val-entrada">${{formatCurrency(vr)}}</td><td class="val-entrada">${{formatCurrency(vl)}}</td>`;
                                    }});
                                    html += `</tr>`;
                                }}
                            }});
                        }}
                    }});"""
c = c.replace(broken_ent, fixed_ent)

broken_sai = broken_ent.replace("'Entrada'", "'Saída'").replace('cat-ent-', 'cat-sai-').replace('val-entrada', 'val-saida').replace('grp-ent-', 'grp-sai-')
broken_sai = broken_sai.replace('vp)', '-vp)').replace('vr)', '-vr)').replace('vl)', '-vl)').replace('t_grupo[p].p)', '-t_grupo[p].p)').replace('t_grupo[p].r)', '-t_grupo[p].r)').replace('t_grupo[p].l)', '-t_grupo[p].l)')

fixed_sai = fixed_ent.replace("'Entrada'", "'Saída'").replace('cat-ent-', 'cat-sai-').replace('val-entrada', 'val-saida').replace('grp-ent-', 'grp-sai-')
fixed_sai = fixed_sai.replace('vp)}', '-vp)}').replace('vr)}', '-vr)}').replace('vl)}', '-vl)}').replace('t_grupo[p].p)}', '-t_grupo[p].p)}').replace('t_grupo[p].r)}', '-t_grupo[p].r)}').replace('t_grupo[p].l)}', '-t_grupo[p].l)}')

c = c.replace(broken_sai, fixed_sai)

with open('build_matriz.py', 'w', encoding='utf-8') as f:
    f.write(c)

print("Fix applied")
