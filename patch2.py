import re

with open('build_matriz.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update Python logic to only group CARTÃO
old_python_logic = """    def define_grupo_sub(row):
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
                return pd.Series(['CARTÕES', nome])
            elif 'BOLETO' in nome_upper or 'BANC' in nome_upper:
                return pd.Series(['BANCOS E BOLETOS', nome])
            else:
                return pd.Series(['OUTRAS ENTRADAS', nome])
        else:
            nome = cat_nome or forn_nome or "Outras Saídas"
            nome_upper = str(nome).upper()
            if any(x in nome_upper for x in ['ANTECIPAÇÃO', 'ANTECIPACAO', 'TAXA', 'SAFRA', 'CIELO', 'LM', 'REDE', 'GETNET']):
                return pd.Series(['ANTECIPAÇÕES E TAXAS', nome])
            elif 'IMPOSTO' in nome_upper:
                return pd.Series(['IMPOSTOS', nome])
            else:
                return pd.Series(['FORNECEDORES E DESPESAS', nome])"""

new_python_logic = """    def define_grupo_sub(row):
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
            if any(x in nome_upper for x in ['ANTECIPAÇÃO', 'ANTECIPACAO']):
                return pd.Series(['ANTECIPAÇÕES', nome])
            return pd.Series([nome, ''])"""
content = content.replace(old_python_logic, new_python_logic)

# 2. Update JS Entradas rendering
old_entradas = """                    Object.keys(matrix[e]['Entrada']).sort().forEach((g, g_idx) => {
                        let g_id = `grp-ent-${e}-${g_idx}`;
                        
                        let t_grupo = {};
                        periods.forEach(p => t_grupo[p] = {p:0, r:0, l:0});
                        Object.keys(matrix[e]['Entrada'][g]).forEach(c => {
                            periods.forEach(p => {
                                if(matrix[e]['Entrada'][g][c][p]) {
                                    t_grupo[p].p += matrix[e]['Entrada'][g][c][p]['Previsão'];
                                    t_grupo[p].r += matrix[e]['Entrada'][g][c][p]['Realizado'];
                                    t_grupo[p].l += matrix[e]['Entrada'][g][c][p]['Liquidado'];
                                }
                            });
                        });

                        html += `<tr class="cat-ent-${e} collapsible hidden" onclick="toggleVisibility('${g_id}')">
                            <td class="td-fixed col-estab"></td>
                            <td class="td-fixed col-tipo"></td>
                            <td class="td-fixed col-subtipo" style="padding-left: 20px;"><strong>> ${g}</strong></td>`;
                        periods.forEach(p => {
                            html += `<td class="val-entrada">${formatCurrency(t_grupo[p].p)}</td><td class="val-entrada">${formatCurrency(t_grupo[p].r)}</td><td class="val-entrada">${formatCurrency(t_grupo[p].l)}</td>`;
                        });
                        html += `</tr>`;

                        sortKeys(Object.keys(matrix[e]['Entrada'][g]), matrix[e]['Entrada'][g]).forEach(c => {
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
                    });"""

new_entradas = """                    Object.keys(matrix[e]['Entrada']).sort().forEach((g, g_idx) => {
                        let keys = Object.keys(matrix[e]['Entrada'][g]);
                        let isSingle = keys.length === 1 && keys[0] === '';

                        if (isSingle) {
                            if(!filters.subtipo || filters.subtipo === g) {
                                html += `<tr class="cat-ent-${e} hidden">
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

                            html += `<tr class="cat-ent-${e} collapsible hidden" onclick="toggleVisibility('${g_id}')">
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
content = content.replace(old_entradas, new_entradas)

# 3. Update JS Saidas rendering
old_saidas = """                    Object.keys(matrix[e]['Saída']).sort().forEach((g, g_idx) => {
                        let g_id = `grp-sai-${e}-${g_idx}`;
                        
                        let t_grupo = {};
                        periods.forEach(p => t_grupo[p] = {p:0, r:0, l:0});
                        Object.keys(matrix[e]['Saída'][g]).forEach(c => {
                            periods.forEach(p => {
                                if(matrix[e]['Saída'][g][c][p]) {
                                    t_grupo[p].p += matrix[e]['Saída'][g][c][p]['Previsão'];
                                    t_grupo[p].r += matrix[e]['Saída'][g][c][p]['Realizado'];
                                    t_grupo[p].l += matrix[e]['Saída'][g][c][p]['Liquidado'];
                                }
                            });
                        });

                        html += `<tr class="cat-sai-${e} collapsible hidden" onclick="toggleVisibility('${g_id}')">
                            <td class="td-fixed col-estab"></td>
                            <td class="td-fixed col-tipo"></td>
                            <td class="td-fixed col-subtipo" style="padding-left: 20px;"><strong>> ${g}</strong></td>`;
                        periods.forEach(p => {
                            html += `<td class="val-saida">${formatCurrency(-t_grupo[p].p)}</td><td class="val-saida">${formatCurrency(-t_grupo[p].r)}</td><td class="val-saida">${formatCurrency(-t_grupo[p].l)}</td>`;
                        });
                        html += `</tr>`;

                        sortKeys(Object.keys(matrix[e]['Saída'][g]), matrix[e]['Saída'][g]).forEach(c => {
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
                    });"""

new_saidas = """                    Object.keys(matrix[e]['Saída']).sort().forEach((g, g_idx) => {
                        let keys = Object.keys(matrix[e]['Saída'][g]);
                        let isSingle = keys.length === 1 && keys[0] === '';

                        if (isSingle) {
                            if(!filters.subtipo || filters.subtipo === g) {
                                html += `<tr class="cat-sai-${e} hidden">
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

                            html += `<tr class="cat-sai-${e} collapsible hidden" onclick="toggleVisibility('${g_id}')">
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
content = content.replace(old_saidas, new_saidas)

with open('build_matriz.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Patch 2 applied.")
