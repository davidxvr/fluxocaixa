import re

with open('build_matriz.py', 'r', encoding='utf-8') as f:
    c = f.read()

saldo_inicial_new = """                // SALDO INICIAL
                if (!filters.tipo || filters.tipo === 'Saldo Inicial') {{
                    if (matrix[e] && matrix[e]['Saldo Inicial'] && Object.keys(matrix[e]['Saldo Inicial']).length > 0) {{
                        html += `<tr class="collapsible" onclick="toggleVisibility('cat-sal-${{e}}')">
                            <td class="td-fixed col-estab"><strong>&#x2304; ${{e}}</strong></td>
                            <td class="td-fixed col-tipo">> 00 - SALDOS (PORTADORES)</td>
                            <td class="td-fixed col-subtipo"></td>`;
                        periods.forEach(p => {{
                            let total_p = 0; let total_r = 0; let total_l = 0;
                            Object.keys(matrix[e]['Saldo Inicial']).forEach(g => {{
                                Object.keys(matrix[e]['Saldo Inicial'][g]).forEach(c => {{
                                    if (matrix[e]['Saldo Inicial'][g][c][p]) {{
                                        total_p += matrix[e]['Saldo Inicial'][g][c][p]['Previsão'];
                                        total_r += matrix[e]['Saldo Inicial'][g][c][p]['Realizado'];
                                        total_l += matrix[e]['Saldo Inicial'][g][c][p]['Liquidado'];
                                    }}
                                }});
                            }});
                            html += `<td class="val-entrada">${{formatCurrency(total_p)}}</td>
                                     <td class="val-entrada">${{formatCurrency(total_r)}}</td>
                                     <td class="val-entrada">${{formatCurrency(total_l)}}</td>`;
                        }});
                        html += `</tr>`;
                        
                        Object.keys(matrix[e]['Saldo Inicial']).sort().forEach((g, g_idx) => {{
                            let keys = Object.keys(matrix[e]['Saldo Inicial'][g]);
                            let isSingle = keys.length === 1 && keys[0] === '';

                            if (isSingle) {{
                                if(!filters.subtipo || filters.subtipo === g) {{
                                    html += `<tr class="cat-sal-${{e}}">
                                        <td class="td-fixed col-estab"></td>
                                        <td class="td-fixed col-tipo"></td>
                                        <td class="td-fixed col-subtipo" style="padding-left: 20px;">${{g}}</td>`;
                                    periods.forEach(p => {{
                                        let vp = matrix[e]['Saldo Inicial'][g][''][p] ? matrix[e]['Saldo Inicial'][g][''][p]['Previsão'] : 0;
                                        let vr = matrix[e]['Saldo Inicial'][g][''][p] ? matrix[e]['Saldo Inicial'][g][''][p]['Realizado'] : 0;
                                        let vl = matrix[e]['Saldo Inicial'][g][''][p] ? matrix[e]['Saldo Inicial'][g][''][p]['Liquidado'] : 0;
                                        html += `<td class="val-entrada">${{formatCurrency(vp)}}</td><td class="val-entrada">${{formatCurrency(vr)}}</td><td class="val-entrada">${{formatCurrency(vl)}}</td>`;
                                    }});
                                    html += `</tr>`;
                                }}
                            }} else {{
                                let g_id = `grp-sal-${{e}}-${{g_idx}}`;
                                let t_grupo = {{}};
                                periods.forEach(p => t_grupo[p] = {{p:0, r:0, l:0}});
                                keys.forEach(c => {{
                                    periods.forEach(p => {{
                                        if(matrix[e]['Saldo Inicial'][g][c][p]) {{
                                            t_grupo[p].p += matrix[e]['Saldo Inicial'][g][c][p]['Previsão'];
                                            t_grupo[p].r += matrix[e]['Saldo Inicial'][g][c][p]['Realizado'];
                                            t_grupo[p].l += matrix[e]['Saldo Inicial'][g][c][p]['Liquidado'];
                                        }}
                                    }});
                                }});

                                html += `<tr class="cat-sal-${{e}} collapsible" onclick="toggleVisibility('${{g_id}}')">
                                    <td class="td-fixed col-estab"></td>
                                    <td class="td-fixed col-tipo"></td>
                                    <td class="td-fixed col-subtipo" style="padding-left: 20px;"><strong>> ${{g}}</strong></td>`;
                                periods.forEach(p => {{
                                    html += `<td class="val-entrada">${{formatCurrency(t_grupo[p].p)}}</td><td class="val-entrada">${{formatCurrency(t_grupo[p].r)}}</td><td class="val-entrada">${{formatCurrency(t_grupo[p].l)}}</td>`;
                                }});
                                html += `</tr>`;

                                sortKeys(keys, matrix[e]['Saldo Inicial'][g]).forEach(c => {{
                                    if(!filters.subtipo || filters.subtipo === c) {{
                                        html += `<tr class="cat-sal-${{e}} ${{g_id}} hidden">
                                            <td class="td-fixed col-estab"></td>
                                            <td class="td-fixed col-tipo"></td>
                                            <td class="td-fixed col-subtipo" style="padding-left: 40px;">${{c}}</td>`;
                                        periods.forEach(p => {{
                                            let vp = matrix[e]['Saldo Inicial'][g][c][p] ? matrix[e]['Saldo Inicial'][g][c][p]['Previsão'] : 0;
                                            let vr = matrix[e]['Saldo Inicial'][g][c][p] ? matrix[e]['Saldo Inicial'][g][c][p]['Realizado'] : 0;
                                            let vl = matrix[e]['Saldo Inicial'][g][c][p] ? matrix[e]['Saldo Inicial'][g][c][p]['Liquidado'] : 0;
                                            html += `<td class="val-entrada">${{formatCurrency(vp)}}</td><td class="val-entrada">${{formatCurrency(vr)}}</td><td class="val-entrada">${{formatCurrency(vl)}}</td>`;
                                        }});
                                        html += `</tr>`;
                                    }}
                                }});
                            }}
                        }});
                    }} else {{
                        html += `<tr>
                            <td class="td-fixed col-estab"><strong>&#x2304; ${{e}}</strong></td>
                            <td class="td-fixed col-tipo">> 00 - SALDOS (PORTADORES)</td>
                            <td class="td-fixed col-subtipo"></td>`;
                        periods.forEach(p => html += `<td class="val-zero">R$ 0,00</td><td class="val-zero">R$ 0,00</td><td class="val-zero">R$ 0,00</td>`);
                        html += `</tr>`;
                    }}
                }}"""

entradas_new = """                // ENTRADAS
                if (!filters.tipo || filters.tipo === 'Entrada') {{
                    html += `<tr class="collapsible" onclick="toggleVisibility('cat-ent-${{e}}')">
                        <td class="td-fixed col-estab"></td>
                        <td class="td-fixed col-tipo">> 20 - ENTRADAS</td>
                        <td class="td-fixed col-subtipo"></td>`;
                    periods.forEach(p => {{
                        html += `<td class="val-entrada">${{formatCurrency(t_estab[p].ent_p)}}</td>
                                 <td class="val-entrada">${{formatCurrency(t_estab[p].ent_r)}}</td>
                                 <td class="val-entrada">${{formatCurrency(t_estab[p].ent_l)}}</td>`;
                    }});
                    html += `</tr>`;
                    
                    Object.keys(matrix[e]['Entrada']).sort().forEach((g, g_idx) => {{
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
                    }});
                }}"""

saidas_new = """                // SAÍDAS
                if (!filters.tipo || filters.tipo === 'Saída') {{
                    html += `<tr class="collapsible" onclick="toggleVisibility('cat-sai-${{e}}')">
                        <td class="td-fixed col-estab"></td>
                        <td class="td-fixed col-tipo">> 30 - SAÍDAS</td>
                        <td class="td-fixed col-subtipo"></td>`;
                    periods.forEach(p => {{
                        html += `<td class="val-saida">${{formatCurrency(-t_estab[p].sai_p)}}</td>
                                 <td class="val-saida">${{formatCurrency(-t_estab[p].sai_r)}}</td>
                                 <td class="val-saida">${{formatCurrency(-t_estab[p].sai_l)}}</td>`;
                    }});
                    html += `</tr>`;
                    
                    Object.keys(matrix[e]['Saída']).sort().forEach((g, g_idx) => {{
                        let keys = Object.keys(matrix[e]['Saída'][g]);
                        let isSingle = keys.length === 1 && keys[0] === '';

                        if (isSingle) {{
                            if(!filters.subtipo || filters.subtipo === g) {{
                                html += `<tr class="cat-sai-${{e}}">
                                    <td class="td-fixed col-estab"></td>
                                    <td class="td-fixed col-tipo"></td>
                                    <td class="td-fixed col-subtipo" style="padding-left: 20px;">${{g}}</td>`;
                                periods.forEach(p => {{
                                    let vp = matrix[e]['Saída'][g][''][p] ? matrix[e]['Saída'][g][''][p]['Previsão'] : 0;
                                    let vr = matrix[e]['Saída'][g][''][p] ? matrix[e]['Saída'][g][''][p]['Realizado'] : 0;
                                    let vl = matrix[e]['Saída'][g][''][p] ? matrix[e]['Saída'][g][''][p]['Liquidado'] : 0;
                                    html += `<td class="val-saida">${{formatCurrency(-vp)}}</td><td class="val-saida">${{formatCurrency(-vr)}}</td><td class="val-saida">${{formatCurrency(-vl)}}</td>`;
                                }});
                                html += `</tr>`;
                            }}
                        }} else {{
                            let g_id = `grp-sai-${{e}}-${{g_idx}}`;
                            let t_grupo = {{}};
                            periods.forEach(p => t_grupo[p] = {{p:0, r:0, l:0}});
                            keys.forEach(c => {{
                                periods.forEach(p => {{
                                    if(matrix[e]['Saída'][g][c][p]) {{
                                        t_grupo[p].p += matrix[e]['Saída'][g][c][p]['Previsão'];
                                        t_grupo[p].r += matrix[e]['Saída'][g][c][p]['Realizado'];
                                        t_grupo[p].l += matrix[e]['Saída'][g][c][p]['Liquidado'];
                                    }}
                                }});
                            }});

                            html += `<tr class="cat-sai-${{e}} collapsible" onclick="toggleVisibility('${{g_id}}')">
                                <td class="td-fixed col-estab"></td>
                                <td class="td-fixed col-tipo"></td>
                                <td class="td-fixed col-subtipo" style="padding-left: 20px;"><strong>> ${{g}}</strong></td>`;
                            periods.forEach(p => {{
                                html += `<td class="val-saida">${{formatCurrency(-t_grupo[p].p)}}</td><td class="val-saida">${{formatCurrency(-t_grupo[p].r)}}</td><td class="val-saida">${{formatCurrency(-t_grupo[p].l)}}</td>`;
                            }});
                            html += `</tr>`;

                            sortKeys(keys, matrix[e]['Saída'][g]).forEach(c => {{
                                if(!filters.subtipo || filters.subtipo === c) {{
                                    html += `<tr class="cat-sai-${{e}} ${{g_id}} hidden">
                                        <td class="td-fixed col-estab"></td>
                                        <td class="td-fixed col-tipo"></td>
                                        <td class="td-fixed col-subtipo" style="padding-left: 40px;">${{c}}</td>`;
                                        periods.forEach(p => {{
                                        let vp = matrix[e]['Saída'][g][c][p] ? matrix[e]['Saída'][g][c][p]['Previsão'] : 0;
                                        let vr = matrix[e]['Saída'][g][c][p] ? matrix[e]['Saída'][g][c][p]['Realizado'] : 0;
                                        let vl = matrix[e]['Saída'][g][c][p] ? matrix[e]['Saída'][g][c][p]['Liquidado'] : 0;
                                        html += `<td class="val-saida">${{formatCurrency(-vp)}}</td><td class="val-saida">${{formatCurrency(-vr)}}</td><td class="val-saida">${{formatCurrency(-vl)}}</td>`;
                                    }});
                                    html += `</tr>`;
                                }}
                            }});
                        }}
                    }});
                }}"""


c = re.sub(r'// SALDO INICIAL.*?// ENTRADAS', saldo_inicial_new + '\n\n                // ENTRADAS', c, flags=re.DOTALL)
c = re.sub(r'// ENTRADAS.*?// SAÍDAS', entradas_new + '\n\n                // SAÍDAS', c, flags=re.DOTALL)
c = re.sub(r'// SAÍDAS.*?// ENTRADA - SAIDA', saidas_new + '\n\n                // ENTRADA - SAIDA', c, flags=re.DOTALL)

with open('build_matriz.py', 'w', encoding='utf-8') as f:
    f.write(c)

print("Patch applied")
