import sys

def rewrite():
    with open('build_matriz.py', 'r', encoding='utf-8') as f:
        content = f.read()

    # Part 1: Replace define_grupo_sub return values
    old_python = """
        if is_saldo:
            return pd.Series(['SALDO INICIAL', port_nome or 'Conta Desconhecida'])
        elif is_transferencia:
            return pd.Series(['TRANSFERÊNCIAS', port_nome or 'Conta Desconhecida'])
        elif is_card:
            sub_nome = forn_nome if forn_nome else fallback_nome
            if is_entrada:
                return pd.Series(['CARTÃO', f'CARTÃO - {sub_nome}'])
            else:
                return pd.Series(['ANTECIPAÇÕES', f'ANTECIPAÇÕES - {sub_nome}'])
        else:
            if not is_entrada:
                # Pagamentos: De/Para Analitica
                id_ana = row.get('IDANALITICA')
                mapped = None
                if pd.notna(id_ana):
                    try:
                        mapped = de_para_id.get(int(id_ana))
                    except ValueError:
                        pass
                
                if not mapped and analitica:
                    mapped = de_para_desc.get(str(analitica).strip().upper())
                    
                if mapped:
                    if len(mapped) > 2 and mapped[2] == 'N':
                        return pd.Series(['EXCLUIR', 'EXCLUIR'])
                    return pd.Series([f"{mapped[0]} - {mapped[1]}", analitica if analitica else "Sem Descrição"])
                else:
                    pacote_despesas = analitica if analitica else "Outras Saídas"
                    conta_patrimonial = cat_nome or forn_nome or "Sem Categoria"
                    return pd.Series([pacote_despesas, conta_patrimonial])
            else:
                upper_name = str(fallback_nome).upper()
                if 'BOLETO' in upper_name:
                    return pd.Series(['BOLETO', 'BOLETO'])
                elif 'CHEQUE' in upper_name:
                    return pd.Series(['CHEQUE', 'CHEQUE'])
                elif 'PIX' in upper_name:
                    return pd.Series(['PIX', 'PIX'])
                elif 'DINHEIRO' in upper_name:
                    return pd.Series(['DINHEIRO', 'DINHEIRO'])
                elif 'DEPOSITO' in upper_name or 'DEPÓSITO' in upper_name or 'TRANSFER' in upper_name:
                    return pd.Series(['DEPÓSITO / TRANSFERÊNCIA', 'DEPÓSITO / TRANSFERÊNCIA'])
                elif 'RECEBER NA ENTREGA' in upper_name:
                    return pd.Series(['RECEBER NA ENTREGA', 'RECEBER NA ENTREGA'])
                elif 'FECHAMENTO' in upper_name:
                    return pd.Series(['FECHAMENTO', 'FECHAMENTO'])
                
                return pd.Series([fallback_nome, fallback_nome])

    df_all[['Grupo', 'Categoria']] = df_all.apply(define_grupo_sub, axis=1)
    df_all = df_all[df_all['Grupo'] != 'EXCLUIR']
"""

    new_python = """
        if is_saldo:
            return pd.Series(['PORTADORES', 'SALDO INICIAL', port_nome or 'Conta Desconhecida'])
        elif is_transferencia:
            return pd.Series(['TRANSFERÊNCIAS', 'TRANSFERÊNCIAS', port_nome or 'Conta Desconhecida'])
        elif is_card:
            sub_nome = forn_nome if forn_nome else fallback_nome
            if is_entrada:
                return pd.Series(['CARTÕES', 'CARTÃO', f'CARTÃO - {sub_nome}'])
            else:
                return pd.Series(['ANTECIPAÇÕES', 'ANTECIPAÇÕES', f'ANTECIPAÇÕES - {sub_nome}'])
        else:
            if not is_entrada:
                # Pagamentos: De/Para Analitica
                id_ana = row.get('IDANALITICA')
                mapped = None
                if pd.notna(id_ana):
                    try:
                        mapped = de_para_id.get(int(id_ana))
                    except ValueError:
                        pass
                
                if not mapped and analitica:
                    mapped = de_para_desc.get(str(analitica).strip().upper())
                    
                if mapped:
                    if len(mapped) > 2 and mapped[2] == 'N':
                        return pd.Series(['EXCLUIR', 'EXCLUIR', 'EXCLUIR'])
                    return pd.Series([mapped[0], mapped[1], analitica if analitica else "Sem Descrição"])
                else:
                    pacote_despesas = analitica if analitica else "Outras Saídas"
                    conta_patrimonial = cat_nome or forn_nome or "Sem Categoria"
                    return pd.Series(['OUTRAS SAÍDAS', pacote_despesas, conta_patrimonial])
            else:
                upper_name = str(fallback_nome).upper()
                if 'BOLETO' in upper_name:
                    return pd.Series(['CONDIÇÕES DE PAGAMENTO', 'BOLETO', 'BOLETO'])
                elif 'CHEQUE' in upper_name:
                    return pd.Series(['CONDIÇÕES DE PAGAMENTO', 'CHEQUE', 'CHEQUE'])
                elif 'PIX' in upper_name:
                    return pd.Series(['CONDIÇÕES DE PAGAMENTO', 'PIX', 'PIX'])
                elif 'DINHEIRO' in upper_name:
                    return pd.Series(['CONDIÇÕES DE PAGAMENTO', 'DINHEIRO', 'DINHEIRO'])
                elif 'DEPOSITO' in upper_name or 'DEPÓSITO' in upper_name or 'TRANSFER' in upper_name:
                    return pd.Series(['CONDIÇÕES DE PAGAMENTO', 'DEPÓSITO / TRANSFERÊNCIA', 'DEPÓSITO / TRANSFERÊNCIA'])
                elif 'RECEBER NA ENTREGA' in upper_name:
                    return pd.Series(['CONDIÇÕES DE PAGAMENTO', 'RECEBER NA ENTREGA', 'RECEBER NA ENTREGA'])
                elif 'FECHAMENTO' in upper_name:
                    return pd.Series(['CONDIÇÕES DE PAGAMENTO', 'FECHAMENTO', 'FECHAMENTO'])
                
                return pd.Series(['CONDIÇÕES DE PAGAMENTO', fallback_nome, fallback_nome])

    df_all[['Classificacao', 'Grupo', 'Categoria']] = df_all.apply(define_grupo_sub, axis=1)
    df_all = df_all[df_all['Classificacao'] != 'EXCLUIR']
"""
    if old_python not in content:
        print("Error: Could not find old_python chunk")
        sys.exit(1)
    
    content = content.replace(old_python, new_python)

    # Part 2: Replace CSS and Toolbar for Buttons
    old_toolbar = """
        .toolbar {
            display: flex;
            gap: 20px;
            margin-bottom: 20px;
            padding: 15px 20px;
            background: var(--header-bg);
            border-radius: 8px;
            border: 1px solid var(--border);
            align-items: center;
        }
"""
    new_toolbar = """
        .toolbar {
            display: flex;
            gap: 20px;
            margin-bottom: 20px;
            padding: 15px 20px;
            background: var(--header-bg);
            border-radius: 8px;
            border: 1px solid var(--border);
            align-items: center;
            flex-wrap: wrap;
        }
        .action-btn {
            padding: 8px 12px;
            border: 1px solid var(--primary);
            background-color: var(--primary);
            color: white;
            border-radius: 6px;
            cursor: pointer;
            font-weight: 600;
        }
        .action-btn:hover { background-color: #1d4ed8; }
        .action-btn.secondary {
            background-color: white;
            color: var(--primary);
        }
        .action-btn.secondary:hover { background-color: #f1f5f9; }
"""
    if old_toolbar in content:
        content = content.replace(old_toolbar, new_toolbar)

    old_toolbar_html = """
            <div class="radio-group">
                <label><input type="radio" name="grouping" value="Dia" checked onchange="renderMatrix()"> Dia</label>
                <label><input type="radio" name="grouping" value="Mês" onchange="renderMatrix()"> Mês</label>
            </div>
        </div>
"""
    new_toolbar_html = """
            <div class="radio-group">
                <label><input type="radio" name="grouping" value="Dia" checked onchange="renderMatrix()"> Dia</label>
                <label><input type="radio" name="grouping" value="Mês" onchange="renderMatrix()"> Mês</label>
            </div>
            <div style="margin-left: auto;">
                <button class="action-btn secondary" onclick="expandAll()">Expandir Tudo</button>
                <button class="action-btn" onclick="collapseAll()">Recolher Tudo</button>
            </div>
        </div>
"""
    if old_toolbar_html in content:
        content = content.replace(old_toolbar_html, new_toolbar_html)

    # Part 3: Replace Javascript logic
    # Find the start of rawData.forEach
    js_start_pattern = "            rawData.forEach(r => {"
    js_end_pattern = "    </script>"
    start_idx = content.find(js_start_pattern)
    end_idx = content.find(js_end_pattern, start_idx)
    
    if start_idx == -1 or end_idx == -1:
        print("Error: Could not find JS block")
        sys.exit(1)
        
    js_block = """            rawData.forEach(r => {
                let p = r.Tipo === 'Saldo Inicial' ? firstPeriod : getPeriod(r.Data, grouping);
                if (!p) return;
                let e = r.Estab;
                let t = r.Tipo;
                let cls = r.Classificacao || '-';
                let g = r.Grupo || '-';
                let c = r.Categoria || '-';
                let s = r.Status;
                
                if (!matrix[e][t]) matrix[e][t] = {};
                if (!matrix[e][t][cls]) matrix[e][t][cls] = {};
                if (!matrix[e][t][cls][g]) matrix[e][t][cls][g] = {};
                if (!matrix[e][t][cls][g][c]) matrix[e][t][cls][g][c] = {};
                if (!matrix[e][t][cls][g][c][p]) matrix[e][t][cls][g][c][p] = { 'Previsão': 0, 'Realizado': 0, 'Liquidado': 0 };
                
                matrix[e][t][cls][g][c][p][s] += r.Valor;
            });

            // 4. Build HTML
            let html = `<table><thead>
                <tr>
                    <th class="th-fixed col-tipo">
                        Tipo
                        <select class="header-filter" onchange="updateFilter('tipo', this.value)">
                            <option value="">Todos</option>
                            ${allTipos.map(x => `<option value="${x}" ${filters.tipo==x?'selected':''}>${x}</option>`).join('')}
                        </select>
                    </th>
                    <th class="th-fixed col-subtipo">
                        Classificação / Sub-Tipo
                        <select class="header-filter" onchange="updateFilter('subtipo', this.value)">
                            <option value="">Todos</option>
                            ${allSubTipos.map(x => `<option value="${x}" ${filters.subtipo==x?'selected':''}>${x}</option>`).join('')}
                        </select>
                    </th>
            `;
            
            // Period Columns
            periods.forEach(p => {
                html += `<th colspan="3" style="background:var(--header-bg); top: 0; z-index: 20;">${p}</th>`;
            });
            html += `</tr><tr>
                <th class="th-fixed col-tipo" style="top: 39px;"></th>
                <th class="th-fixed col-subtipo" style="top: 39px;"></th>`;
                
            periods.forEach(p => {
                html += `<th style="background:var(--header-bg); top: 39px; z-index: 20;">Previsão</th><th style="background:var(--header-bg); top: 39px; z-index: 20;">Realizado</th><th style="background:var(--header-bg); top: 39px; z-index: 20;">Liquidado</th>`;
            });
            html += `</tr></thead><tbody>`;

            // Data Rows
            ests.forEach(e => {
                ['Saldo Inicial', 'Entrada', 'Saída'].forEach(t => {
                    if (filters.tipo && filters.tipo !== t) return;
                    if (!matrix[e][t] || Object.keys(matrix[e][t]).length === 0) return;
                    
                    let title = t === 'Saldo Inicial' ? '00 - SALDOS (PORTADORES)' : (t === 'Entrada' ? '20 - ENTRADAS' : '30 - SAÍDAS');
                    let css_val = t === 'Saída' ? 'val-saida' : 'val-entrada';
                    let sign = t === 'Saída' ? -1 : 1;

                    // Calculate total for t
                    let t_estab = {};
                    periods.forEach(p => t_estab[p] = {p:0, r:0, l:0});
                    Object.keys(matrix[e][t]).forEach(cls => {
                        Object.keys(matrix[e][t][cls]).forEach(g => {
                            Object.keys(matrix[e][t][cls][g]).forEach(c => {
                                periods.forEach(p => {
                                    if(matrix[e][t][cls][g][c][p]) {
                                        t_estab[p].p += matrix[e][t][cls][g][c][p]['Previsão'];
                                        t_estab[p].r += matrix[e][t][cls][g][c][p]['Realizado'];
                                        t_estab[p].l += matrix[e][t][cls][g][c][p]['Liquidado'];
                                    }
                                });
                            });
                        });
                    });

                    let t_id = `t-${t.replace(' ', '')}-${e}`;
                    html += `<tr class="collapsible" onclick="toggleLevel1('${t_id}')">
                        <td class="td-fixed col-tipo"><strong>&#x2304; ${title}</strong></td>
                        <td class="td-fixed col-subtipo"></td>`;
                    periods.forEach(p => {
                        html += `<td class="${css_val}">${formatCurrency(t_estab[p].p * sign)}</td>
                                 <td class="${css_val}">${formatCurrency(t_estab[p].r * sign)}</td>
                                 <td class="${css_val}">${formatCurrency(t_estab[p].l * sign)}</td>`;
                    });
                    html += `</tr>`;

                    // Loop over Classificacao
                    Object.keys(matrix[e][t]).sort().forEach((cls, cls_idx) => {
                        let cls_id = `cls-${t_id}-${cls_idx}`;
                        let t_cls = {};
                        periods.forEach(p => t_cls[p] = {p:0, r:0, l:0});
                        
                        Object.keys(matrix[e][t][cls]).forEach(g => {
                            Object.keys(matrix[e][t][cls][g]).forEach(c => {
                                periods.forEach(p => {
                                    if(matrix[e][t][cls][g][c][p]) {
                                        t_cls[p].p += matrix[e][t][cls][g][c][p]['Previsão'];
                                        t_cls[p].r += matrix[e][t][cls][g][c][p]['Realizado'];
                                        t_cls[p].l += matrix[e][t][cls][g][c][p]['Liquidado'];
                                    }
                                });
                            });
                        });

                        html += `<tr class="lvl2-${t_id} collapsible" onclick="toggleVisibility('${cls_id}')">
                            <td class="td-fixed col-tipo"></td>
                            <td class="td-fixed col-subtipo" style="padding-left: 15px;"><strong>> ${cls}</strong></td>`;
                        periods.forEach(p => {
                            html += `<td class="${css_val}">${formatCurrency(t_cls[p].p * sign)}</td><td class="${css_val}">${formatCurrency(t_cls[p].r * sign)}</td><td class="${css_val}">${formatCurrency(t_cls[p].l * sign)}</td>`;
                        });
                        html += `</tr>`;

                        // Loop over Grupo
                        Object.keys(matrix[e][t][cls]).sort().forEach((g, g_idx) => {
                            let g_id = `grp-${cls_id}-${g_idx}`;
                            let t_grp = {};
                            periods.forEach(p => t_grp[p] = {p:0, r:0, l:0});
                            
                            Object.keys(matrix[e][t][cls][g]).forEach(c => {
                                periods.forEach(p => {
                                    if(matrix[e][t][cls][g][c][p]) {
                                        t_grp[p].p += matrix[e][t][cls][g][c][p]['Previsão'];
                                        t_grp[p].r += matrix[e][t][cls][g][c][p]['Realizado'];
                                        t_grp[p].l += matrix[e][t][cls][g][c][p]['Liquidado'];
                                    }
                                });
                            });

                            let hasOnlyOneCat = (Object.keys(matrix[e][t][cls][g]).length === 1 && Object.keys(matrix[e][t][cls][g])[0] === g);

                            html += `<tr class="lvl2-${t_id} ${cls_id} collapsible hidden" onclick="toggleVisibility('${g_id}')">
                                <td class="td-fixed col-tipo"></td>
                                <td class="td-fixed col-subtipo" style="padding-left: 30px;"><strong>>> ${g}</strong></td>`;
                            periods.forEach(p => {
                                html += `<td class="${css_val}">${formatCurrency(t_grp[p].p * sign)}</td><td class="${css_val}">${formatCurrency(t_grp[p].r * sign)}</td><td class="${css_val}">${formatCurrency(t_grp[p].l * sign)}</td>`;
                            });
                            html += `</tr>`;

                            // Loop over Categoria
                            sortKeys(Object.keys(matrix[e][t][cls][g]), matrix[e][t][cls][g]).forEach(c => {
                                if (filters.subtipo && filters.subtipo !== c) return;
                                
                                html += `<tr class="lvl2-${t_id} ${cls_id} ${g_id} hidden">
                                    <td class="td-fixed col-tipo"></td>
                                    <td class="td-fixed col-subtipo" style="padding-left: 45px;">${c}</td>`;
                                periods.forEach(p => {
                                    let vp = matrix[e][t][cls][g][c][p] ? matrix[e][t][cls][g][c][p]['Previsão'] : 0;
                                    let vr = matrix[e][t][cls][g][c][p] ? matrix[e][t][cls][g][c][p]['Realizado'] : 0;
                                    let vl = matrix[e][t][cls][g][c][p] ? matrix[e][t][cls][g][c][p]['Liquidado'] : 0;
                                    html += `<td class="${css_val}">${formatCurrency(vp * sign)}</td><td class="${css_val}">${formatCurrency(vr * sign)}</td><td class="${css_val}">${formatCurrency(vl * sign)}</td>`;
                                });
                                html += `</tr>`;
                            });
                        });
                    });
                });
            });

            html += `</tbody></table>`;
            document.getElementById('matrix-container').innerHTML = html;
        }

        function expandAll() {
            document.querySelectorAll('.hidden').forEach(el => el.classList.remove('hidden'));
        }

        function collapseAll() {
            document.querySelectorAll('[class*="lvl2-"]').forEach(el => el.classList.add('hidden'));
        }

        document.addEventListener("DOMContentLoaded", () => {
            renderMatrix();
        });
"""
    
    content = content[:start_idx] + js_block + "\n" + content[end_idx:]

    # Remove extra renderMatrix at the bottom since we added listener
    content = content.replace("renderMatrix();\n    </script>\n</body>", "    </script>\n</body>")
    
    # Save back
    with open('build_matriz.py', 'w', encoding='utf-8') as f:
        f.write(content)

    print("Success")

if __name__ == "__main__":
    rewrite()
