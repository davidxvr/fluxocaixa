import re

with open('build_matriz.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update matrix population
old_matrix_pop = """            rawData.forEach(r => {
                let p = getPeriod(r.Data, grouping);
                let e = r.Estab;
                let t = r.Tipo;
                let c = r.Categoria;
                let s = r.Status; // 'Previsão', 'Realizado' or 'Liquidado'
                
                if (!matrix[e][t]) matrix[e][t] = {};
                if (!matrix[e][t][c]) matrix[e][t][c] = {};
                if (!matrix[e][t][c][p]) matrix[e][t][c][p] = { 'Previsão': 0, 'Realizado': 0, 'Liquidado': 0 };
                
                matrix[e][t][c][p][s] += r.Valor;
            });"""

new_matrix_pop = """            rawData.forEach(r => {
                let p = getPeriod(r.Data, grouping);
                let e = r.Estab;
                let t = r.Tipo;
                let g = r.Grupo || '-';
                let c = r.Categoria;
                let s = r.Status; // 'Previsão', 'Realizado' or 'Liquidado'
                
                if (!matrix[e][t]) matrix[e][t] = {};
                if (!matrix[e][t][g]) matrix[e][t][g] = {};
                if (!matrix[e][t][g][c]) matrix[e][t][g][c] = {};
                if (!matrix[e][t][g][c][p]) matrix[e][t][g][c][p] = { 'Previsão': 0, 'Realizado': 0, 'Liquidado': 0 };
                
                matrix[e][t][g][c][p][s] += r.Valor;
            });"""
content = content.replace(old_matrix_pop, new_matrix_pop)

# 2. Update totals loop
old_totals = """                ['Entrada', 'Saída'].forEach(t => {
                    Object.keys(matrix[e][t]).forEach(c => {
                        periods.forEach(p => {
                            if (matrix[e][t][c][p]) {
                                if(t==='Entrada') {
                                    t_estab[p].ent_p += matrix[e][t][c][p]['Previsão'];
                                    t_estab[p].ent_r += matrix[e][t][c][p]['Realizado'];
                                    t_estab[p].ent_l += matrix[e][t][c][p]['Liquidado'];
                                } else {
                                    t_estab[p].sai_p += matrix[e][t][c][p]['Previsão'];
                                    t_estab[p].sai_r += matrix[e][t][c][p]['Realizado'];
                                    t_estab[p].sai_l += matrix[e][t][c][p]['Liquidado'];
                                }
                            }
                        });
                    });
                });"""

new_totals = """                ['Entrada', 'Saída'].forEach(t => {
                    Object.keys(matrix[e][t]).forEach(g => {
                        Object.keys(matrix[e][t][g]).forEach(c => {
                            periods.forEach(p => {
                                if (matrix[e][t][g][c][p]) {
                                    if(t==='Entrada') {
                                        t_estab[p].ent_p += matrix[e][t][g][c][p]['Previsão'];
                                        t_estab[p].ent_r += matrix[e][t][g][c][p]['Realizado'];
                                        t_estab[p].ent_l += matrix[e][t][g][c][p]['Liquidado'];
                                    } else {
                                        t_estab[p].sai_p += matrix[e][t][g][c][p]['Previsão'];
                                        t_estab[p].sai_r += matrix[e][t][g][c][p]['Realizado'];
                                        t_estab[p].sai_l += matrix[e][t][g][c][p]['Liquidado'];
                                    }
                                }
                            });
                        });
                    });
                });"""
content = content.replace(old_totals, new_totals)

# 3. Update Saldo Inicial
old_saldo_inicial = """                        sortKeys(Object.keys(matrix[e]['Saldo Inicial']), matrix[e]['Saldo Inicial']).forEach(c => {
                            if(!filters.subtipo || filters.subtipo === c) {
                                html += `<tr class="cat-sal-${e}">
                                    <td class="td-fixed col-estab"></td>
                                    <td class="td-fixed col-tipo"></td>
                                    <td class="td-fixed col-subtipo">${c}</td>`;
                                periods.forEach(p => {
                                    let vp = matrix[e]['Saldo Inicial'][c][p] ? matrix[e]['Saldo Inicial'][c][p]['Previsão'] : 0;
                                    let vr = matrix[e]['Saldo Inicial'][c][p] ? matrix[e]['Saldo Inicial'][c][p]['Realizado'] : 0;
                                    let vl = matrix[e]['Saldo Inicial'][c][p] ? matrix[e]['Saldo Inicial'][c][p]['Liquidado'] : 0;
                                    html += `<td class="val-entrada">${formatCurrency(vp)}</td><td class="val-entrada">${formatCurrency(vr)}</td><td class="val-entrada">${formatCurrency(vl)}</td>`;
                                });
                                html += `</tr>`;
                            }
                        });"""

new_saldo_inicial = """                        Object.keys(matrix[e]['Saldo Inicial']).forEach(g => {
                            sortKeys(Object.keys(matrix[e]['Saldo Inicial'][g]), matrix[e]['Saldo Inicial'][g]).forEach(c => {
                                if(!filters.subtipo || filters.subtipo === c) {
                                    html += `<tr class="cat-sal-${e}">
                                        <td class="td-fixed col-estab"></td>
                                        <td class="td-fixed col-tipo"></td>
                                        <td class="td-fixed col-subtipo">${c}</td>`;
                                    periods.forEach(p => {
                                        let vp = matrix[e]['Saldo Inicial'][g][c][p] ? matrix[e]['Saldo Inicial'][g][c][p]['Previsão'] : 0;
                                        let vr = matrix[e]['Saldo Inicial'][g][c][p] ? matrix[e]['Saldo Inicial'][g][c][p]['Realizado'] : 0;
                                        let vl = matrix[e]['Saldo Inicial'][g][c][p] ? matrix[e]['Saldo Inicial'][g][c][p]['Liquidado'] : 0;
                                        html += `<td class="val-entrada">${formatCurrency(vp)}</td><td class="val-entrada">${formatCurrency(vr)}</td><td class="val-entrada">${formatCurrency(vl)}</td>`;
                                    });
                                    html += `</tr>`;
                                }
                            });
                        });"""
content = content.replace(old_saldo_inicial, new_saldo_inicial)

# 4. Update Entradas
old_entradas = """                    sortKeys(Object.keys(matrix[e]['Entrada']), matrix[e]['Entrada']).forEach(c => {
                        if(!filters.subtipo || filters.subtipo === c) {
                            html += `<tr class="cat-ent-${e}">
                                <td class="td-fixed col-estab"></td>
                                <td class="td-fixed col-tipo"></td>
                                <td class="td-fixed col-subtipo">${c}</td>`;
                            periods.forEach(p => {
                                let vp = matrix[e]['Entrada'][c][p] ? matrix[e]['Entrada'][c][p]['Previsão'] : 0;
                                let vr = matrix[e]['Entrada'][c][p] ? matrix[e]['Entrada'][c][p]['Realizado'] : 0;
                                let vl = matrix[e]['Entrada'][c][p] ? matrix[e]['Entrada'][c][p]['Liquidado'] : 0;
                                html += `<td class="val-entrada">${formatCurrency(vp)}</td><td class="val-entrada">${formatCurrency(vr)}</td><td class="val-entrada">${formatCurrency(vl)}</td>`;
                            });
                            html += `</tr>`;
                        }
                    });"""

new_entradas = """                    Object.keys(matrix[e]['Entrada']).sort().forEach((g, g_idx) => {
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
content = content.replace(old_entradas, new_entradas)

# 5. Update Saidas
old_saidas = """                    sortKeys(Object.keys(matrix[e]['Saída']), matrix[e]['Saída']).forEach(c => {
                        if(!filters.subtipo || filters.subtipo === c) {
                            html += `<tr class="cat-sai-${e}">
                                <td class="td-fixed col-estab"></td>
                                <td class="td-fixed col-tipo"></td>
                                <td class="td-fixed col-subtipo">${c}</td>`;
                            periods.forEach(p => {
                                let vp = matrix[e]['Saída'][c][p] ? matrix[e]['Saída'][c][p]['Previsão'] : 0;
                                let vr = matrix[e]['Saída'][c][p] ? matrix[e]['Saída'][c][p]['Realizado'] : 0;
                                let vl = matrix[e]['Saída'][c][p] ? matrix[e]['Saída'][c][p]['Liquidado'] : 0;
                                html += `<td class="val-saida">${formatCurrency(-vp)}</td><td class="val-saida">${formatCurrency(-vr)}</td><td class="val-saida">${formatCurrency(-vl)}</td>`;
                            });
                            html += `</tr>`;
                        }
                    });"""

new_saidas = """                    Object.keys(matrix[e]['Saída']).sort().forEach((g, g_idx) => {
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
content = content.replace(old_saidas, new_saidas)

with open('build_matriz.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Patch applied.")
