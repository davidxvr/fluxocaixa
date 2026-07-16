import re

with open('build_matriz.py', 'r', encoding='utf-8') as f:
    c = f.read()

# 1. Update Python logic to output Grupo and Categoria properly
python_regex = r"def define_grupo_sub\(row\):.*?return pd.Series\(\['FORNECEDORES E DESPESAS', nome\]\)"
python_replacement = """def define_grupo_sub(row):
        is_entrada = (row['Tipo'] == 'Entrada')
        
        cat_nome = cat_dict.get(row['ID_CATEGORIA'], None) if pd.notna(row.get('ID_CATEGORIA')) else None
        port_nome = port_dict.get(row['ID_FORMA_PAGTO'], None) if pd.notna(row.get('ID_FORMA_PAGTO')) else None
        forn_nome = forn_dict.get(row['ID_CLIENTE_FORNECEDOR'], None) if pd.notna(row.get('ID_CLIENTE_FORNECEDOR')) else None
        
        parcela = row.get('FORMA_PARCELAMENTO', None)
        if pd.isna(parcela): parcela = None
        
        if is_entrada:
            nome = parcela or port_nome or cat_nome or forn_nome or "Outras Entradas"
            nome_upper = str(nome).upper()
            if any(x in nome_upper for x in ['SAFRA', 'CIELO', 'LM', 'REDE', 'STONE', 'GETNET', 'CARTÃO', 'CARTAO']):
                return pd.Series(['CARTÃO', nome])
            return pd.Series([nome, ''])
        else:
            nome = cat_nome or forn_nome or "Outras Saídas"
            nome_upper = str(nome).upper()
            if any(x in nome_upper for x in ['ANTECIPAÇÃO', 'ANTECIPACAO', 'TAXA']):
                return pd.Series(['ANTECIPAÇÕES', nome])
            return pd.Series([nome, ''])"""

c = re.sub(python_regex, python_replacement, c, flags=re.DOTALL)

# 2. Update JS extraction logic
js_regex = r"let c = r\.Categoria;"
js_replacement = """let g = r.Grupo || '-';\n                let c = r.Categoria;"""
c = re.sub(js_regex, js_replacement, c)

js_matrix_1 = r"if \(\!matrix\[e\]\[t\]\[c\]\) matrix\[e\]\[t\]\[c\] = \{\};"
js_matrix_rep1 = """if (!matrix[e][t][g]) matrix[e][t][g] = {};\n                if (!matrix[e][t][g][c]) matrix[e][t][g][c] = {};"""
c = re.sub(js_matrix_1, js_matrix_rep1, c)

js_matrix_2 = r"if \(\!matrix\[e\]\[t\]\[c\]\[p\]\) matrix\[e\]\[t\]\[c\]\[p\] = \{ 'Previsão': 0, 'Realizado': 0, 'Liquidado': 0 \};"
js_matrix_rep2 = """if (!matrix[e][t][g][c][p]) matrix[e][t][g][c][p] = { 'Previsão': 0, 'Realizado': 0, 'Liquidado': 0 };"""
c = re.sub(js_matrix_2, js_matrix_rep2, c)

js_matrix_3 = r"matrix\[e\]\[t\]\[c\]\[p\]\[s\] \+\= r\.Valor;"
js_matrix_rep3 = """matrix[e][t][g][c][p][s] += r.Valor;"""
c = re.sub(js_matrix_3, js_matrix_rep3, c)

# 3. Update totals loop
js_totals_regex = r"Object\.keys\(matrix\[e\]\[t\]\)\.forEach\(c => \{"
js_totals_rep = """Object.keys(matrix[e][t]).forEach(g => {\n                        Object.keys(matrix[e][t][g]).forEach(c => {"""
c = re.sub(js_totals_regex, js_totals_rep, c)

c = c.replace("if (matrix[e][t][c][p]) {", "if (matrix[e][t][g][c][p]) {")
c = c.replace("matrix[e][t][c][p]['Previsão']", "matrix[e][t][g][c][p]['Previsão']")
c = c.replace("matrix[e][t][c][p]['Realizado']", "matrix[e][t][g][c][p]['Realizado']")
c = c.replace("matrix[e][t][c][p]['Liquidado']", "matrix[e][t][g][c][p]['Liquidado']")
c = c.replace("});\n                    });\n                });", "});\n                        });\n                    });\n                });")

# 4. Update Entradas rendering
js_ent_regex = r"sortKeys\(Object\.keys\(matrix\[e\]\['Entrada'\]\), matrix\[e\]\['Entrada'\]\)\.forEach\(c => \{.*?html \+\= `<\/tr>`;\n\s*\}\n\s*\}\);"
js_ent_rep = """Object.keys(matrix[e]['Entrada']).sort().forEach((g, g_idx) => {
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
c = re.sub(js_ent_regex, js_ent_rep, c, flags=re.DOTALL)

# 5. Update Saidas rendering
js_sai_regex = r"sortKeys\(Object\.keys\(matrix\[e\]\['Saída'\]\), matrix\[e\]\['Saída'\]\)\.forEach\(c => \{.*?html \+\= `<\/tr>`;\n\s*\}\n\s*\}\);"
js_sai_rep = """Object.keys(matrix[e]['Saída']).sort().forEach((g, g_idx) => {
                        let keys = Object.keys(matrix[e]['Saída'][g]);
                        let isSingle = keys.length === 1 && keys[0] === '';

                        if (isSingle) {
                            if(!filters.subtipo || filters.subtipo === g) {
                                html += `<tr class="cat-sai-${e}">
                                    <td class="td-fixed col-estab"></td>
                                    <td class="td-fixed col-tipo"></td>
                                    <td class="td-fixed col-subtipo" style="padding-left: 20px;">${g}</td>`;
                                periods.forEach(p => {
                                    let vp = matrix[e]['Saída'][g][''][p] ? matrix[e]['Saída'][g][''][p]['Previsão'] : 0;
                                    let vr = matrix[e]['Saída'][g][''][p] ? matrix[e]['Saída'][g][''][p]['Realizado'] : 0;
                                    let vl = matrix[e]['Saída'][g][''][p] ? matrix[e]['Saída'][g][''][p]['Liquidado'] : 0;
                                    html += `<td class="val-saida">${formatCurrency(-vp)}</td><td class="val-saida">${formatCurrency(-vr)}</td><td class="val-saida">${formatCurrency(-vl)}</td>`;
                                });
                                html += `</tr>`;
                            }
                        } else {
                            let g_id = `grp-sai-${e}-${g_idx}`;
                            let t_grupo = {};
                            periods.forEach(p => t_grupo[p] = {p:0, r:0, l:0});
                            keys.forEach(c => {
                                periods.forEach(p => {
                                    if(matrix[e]['Saída'][g][c][p]) {
                                        t_grupo[p].p += matrix[e]['Saída'][g][c][p]['Previsão'];
                                        t_grupo[p].r += matrix[e]['Saída'][g][c][p]['Realizado'];
                                        t_grupo[p].l += matrix[e]['Saída'][g][c][p]['Liquidado'];
                                    }
                                });
                            });

                            html += `<tr class="cat-sai-${e} collapsible" onclick="toggleVisibility('${g_id}')">
                                <td class="td-fixed col-estab"></td>
                                <td class="td-fixed col-tipo"></td>
                                <td class="td-fixed col-subtipo" style="padding-left: 20px;"><strong>> ${g}</strong></td>`;
                            periods.forEach(p => {
                                html += `<td class="val-saida">${formatCurrency(-t_grupo[p].p)}</td><td class="val-saida">${formatCurrency(-t_grupo[p].r)}</td><td class="val-saida">${formatCurrency(-t_grupo[p].l)}</td>`;
                            });
                            html += `</tr>`;

                            sortKeys(keys, matrix[e]['Saída'][g]).forEach(c => {
                                if(!filters.subtipo || filters.subtipo === c) {
                                    html += `<tr class="cat-sai-${e} ${g_id} hidden">
                                        <td class="td-fixed col-estab"></td>
                                        <td class="td-fixed col-tipo"></td>
                                        <td class="td-fixed col-subtipo" style="padding-left: 40px;">${c}</td>`;
                                    periods.forEach(p => {
                                        let vp = matrix[e]['Saída'][g][c][p] ? matrix[e]['Saída'][g][c][p]['Previsão'] : 0;
                                        let vr = matrix[e]['Saída'][g][c][p] ? matrix[e]['Saída'][g][c][p]['Realizado'] : 0;
                                        let vl = matrix[e]['Saída'][g][c][p] ? matrix[e]['Saída'][g][c][p]['Liquidado'] : 0;
                                        html += `<td class="val-saida">${formatCurrency(-vp)}</td><td class="val-saida">${formatCurrency(-vr)}</td><td class="val-saida">${formatCurrency(-vl)}</td>`;
                                    });
                                    html += `</tr>`;
                                }
                            });
                        }
                    });"""
c = re.sub(js_sai_regex, js_sai_rep, c, flags=re.DOTALL)

with open('build_matriz.py', 'w', encoding='utf-8') as f:
    f.write(c)

print("Patch logic fully generated.")
