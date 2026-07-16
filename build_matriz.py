import pandas as pd
import json
import os

def load_data(file_name, date_col, val_col, tipo, categ, status='Realizado', estab_col=None):
    if not os.path.exists(file_name):
        return pd.DataFrame()
    df = pd.read_excel(file_name)
    df['Data'] = pd.to_datetime(df[date_col], errors='coerce')
    df = df.dropna(subset=['Data'])
    
    res = pd.DataFrame()
    res['Data'] = df['Data'].dt.strftime('%Y-%m-%d')
    
    if estab_col and estab_col in df.columns:
        res['Estab'] = '1001' # df[estab_col].fillna('1001').astype(str)
    else:
        res['Estab'] = '1001'
        
    res['Tipo'] = tipo
    res['Categoria'] = df[categ] if categ in df.columns else categ
    res['Valor'] = df[val_col].apply(lambda x: float(abs(x)))
    res['Status'] = status
    return res

def run():
    print("Gerando dados para Matriz de Fluxo (Star Schema)...")
    
    frames = []
    
    # 1. Carregar Dicionario de Categorias (Dimensão 3)
    cat_dict = {}
    if os.path.exists('dCategoriaFluxoCaixa.csv'):
        try:
            dim_cat = pd.read_csv('dCategoriaFluxoCaixa.csv', sep=';', encoding='utf-8')
            cat_dict = dict(zip(dim_cat['ID_CATEGORIA'], dim_cat['NOME_CATEGORIA']))
        except Exception as e:
            print(f"Aviso: Nao foi possivel carregar dim_cat: {e}")

    port_dict = {}
    if os.path.exists('dPortadores.csv'):
        try:
            dim_port = pd.read_csv('dPortadores.csv', sep=';', encoding='utf-8')
            port_dict = dict(zip(dim_port['ID_FORMA_PAGTO'], dim_port['FORMA_PAGAMENTO']))
        except Exception as e:
            print(f"Aviso: Nao foi possivel carregar dim_port: {e}")

    forn_dict = {}
    if os.path.exists('dClientesFornecedores.csv'):
        try:
            dim_forn = pd.read_csv('dClientesFornecedores.csv', sep=';', encoding='utf-8')
            forn_dict = dict(zip(dim_forn['ID_CLIENTE_FORNECEDOR'], dim_forn['NOME_PESSOA']))
        except Exception as e:
            print(f"Aviso: Nao foi possivel carregar dim_forn: {e}")


    de_para_id = {}
    de_para_desc = {}
    if os.path.exists('de_para_analitica.xlsx'):
        try:
            dp_df = pd.read_excel('de_para_analitica.xlsx')
            for _, r in dp_df.iterrows():
                cls = r.get('CLASSIFICACAO', 'OUTROS')
                pac = r.get('PACOTE', 'SEM PACOTE')
                afeta = str(r.get('AFETACAIXA', '')).strip().upper()
                id_ana = r.get('IDANALITICA')
                if pd.notna(id_ana):
                    try:
                        de_para_id[int(id_ana)] = (cls, pac, afeta)
                    except ValueError:
                        pass
                desc = r.get('DESCRICAO_ANALITICA')
                if pd.notna(desc):
                    de_para_desc[str(desc).strip().upper()] = (cls, pac, afeta)
        except Exception as e:
            print("Aviso: Nao foi possivel carregar de_para_analitica.xlsx:", e)

    # 2. Carregar Fato 1 (Entradas Realizadas)
    if os.path.exists('fEntradasRealizadas.csv'):
        f1 = pd.read_csv('fEntradasRealizadas.csv', sep=';', encoding='utf-8')
        if not f1.empty:
            f1['Data'] = pd.to_datetime(f1['DATA_MOVIMENTO'], errors='coerce')
            f1['Tipo'] = 'Entrada'
            f1['Status'] = 'Liquidado'
            f1['Estab'] = '1001'
            f1['Valor'] = f1['VALOR_FLUXO'].fillna(0).apply(abs)
            cols = ['Estab', 'Data', 'Tipo', 'ID_CATEGORIA', 'ID_FORMA_PAGTO', 'Status', 'Valor']
            if 'FORMA_PARCELAMENTO' in f1.columns: cols.append('FORMA_PARCELAMENTO')
            if 'ID_CLIENTE_FORNECEDOR' in f1.columns: cols.append('ID_CLIENTE_FORNECEDOR')
            if 'DESCRICAO_ANALITICA' in f1.columns: cols.append('DESCRICAO_ANALITICA')
            if 'ANALITICA' in f1.columns: cols.append('ANALITICA')
            if 'IDANALITICA' in f1.columns: cols.append('IDANALITICA')
            frames.append(f1[cols])

    # 3. Carregar Fato 2 (Saídas Realizadas)
    if os.path.exists('fSaidasRealizadas.csv'):
        f2 = pd.read_csv('fSaidasRealizadas.csv', sep=';', encoding='utf-8')
        if not f2.empty:
            f2['Data'] = pd.to_datetime(f2['DATA_MOVIMENTO'], errors='coerce')
            f2['Tipo'] = 'Saída'
            f2['Status'] = 'Liquidado'
            f2['Estab'] = '1001'
            f2['Valor'] = f2['VALOR_FLUXO'].fillna(0).apply(abs)
            cols = ['Estab', 'Data', 'Tipo', 'ID_CATEGORIA', 'ID_FORMA_PAGTO', 'Status', 'Valor']
            if 'FORMA_PARCELAMENTO' in f2.columns: cols.append('FORMA_PARCELAMENTO')
            if 'ID_CLIENTE_FORNECEDOR' in f2.columns: cols.append('ID_CLIENTE_FORNECEDOR')
            if 'DESCRICAO_ANALITICA' in f2.columns: cols.append('DESCRICAO_ANALITICA')
            if 'ANALITICA' in f2.columns: cols.append('ANALITICA')
            if 'IDANALITICA' in f2.columns: cols.append('IDANALITICA')
            frames.append(f2[cols])

    # 4. Carregar Fato 3 (Fluxo Projetado)
    if os.path.exists('fFluxoProjetado.csv'):
        f3 = pd.read_csv('fFluxoProjetado.csv', sep=';', encoding='utf-8')
        if not f3.empty:
            f3['Data'] = pd.to_datetime(f3['DATA_MOVIMENTO'], errors='coerce')
            f3['Tipo'] = f3['TIPO_MOVIMENTO'].apply(lambda x: 'Saída' if 'SAI' in str(x).upper() else 'Entrada')
            f3['Status'] = 'Realizado'
            f3['Estab'] = '1001'
            f3['Valor'] = f3['VALOR_FLUXO'].fillna(0).apply(abs)
            cols = ['Estab', 'Data', 'Tipo', 'ID_CATEGORIA', 'ID_FORMA_PAGTO', 'Status', 'Valor']
            if 'FORMA_PARCELAMENTO' in f3.columns: cols.append('FORMA_PARCELAMENTO')
            if 'ID_CLIENTE_FORNECEDOR' in f3.columns: cols.append('ID_CLIENTE_FORNECEDOR')
            if 'DESCRICAO_ANALITICA' in f3.columns: cols.append('DESCRICAO_ANALITICA')
            if 'ANALITICA' in f3.columns: cols.append('ANALITICA')
            if 'IDANALITICA' in f3.columns: cols.append('IDANALITICA')
            frames.append(f3[cols])

    # 5. Carregar Saldo Inicial
    if os.path.exists('fSaldoPortador.xlsx'):
        try:
            fs = pd.read_excel('fSaldoPortador.xlsx')
            if not fs.empty:
                saldos = []
                for _, r in fs.iterrows():
                    saldos.append({
                        'Estab': '1001', # Unificado
                        'Data': '2000-01-01', # Data genérica para Saldo Inicial
                        'Tipo': 'Saldo Inicial',
                        'ID_CATEGORIA': None,
                        'ID_FORMA_PAGTO': r.get('X_PORTADOR', None),
                        'Status': 'Liquidado',
                        'Valor': float(r.get('X_SALDOINI', 0))
                    })
                frames.append(pd.DataFrame(saldos))
        except Exception as e:
            print(f"Aviso: Nao foi possivel carregar fSaldoPortador: {e}")

    if not frames:
        print("Sem dados nas tabelas Fato.")
        return

    df_all = pd.concat(frames, ignore_index=True)
    df_all['Data'] = pd.to_datetime(df_all['Data'], errors='coerce').dt.strftime('%Y-%m-%d')
    
    def define_grupo_sub(row):
        is_entrada = (row['Tipo'] == 'Entrada')
        is_saldo = (row['Tipo'] == 'Saldo Inicial')
        
        cat_nome = cat_dict.get(row['ID_CATEGORIA'], None) if pd.notna(row.get('ID_CATEGORIA')) else None
        port_nome = port_dict.get(row['ID_FORMA_PAGTO'], None) if pd.notna(row.get('ID_FORMA_PAGTO')) else None
        
        forn_id = row.get('ID_CLIENTE_FORNECEDOR', None)
        forn_nome = forn_dict.get(forn_id, None) if pd.notna(forn_id) else None
        
        parcela = row.get('FORMA_PARCELAMENTO', None)
        if pd.isna(parcela): parcela = None
        
        analitica = row.get('DESCRICAO_ANALITICA', '')
        if pd.isna(analitica) or not analitica: 
            analitica = row.get('ANALITICA', '')
        if pd.isna(analitica): analitica = ''
        
        # Identificar Transferências (Regra Nova)
        is_transferencia = False
        if row.get('ID_CATEGORIA') == 3 or 'TRANSFER' in str(analitica).upper() or 'TRANSFER' in str(cat_nome).upper():
            is_transferencia = True
        
        # Identificar cartões estritamente pelos IDs de fornecedores (962 = Safra, 25 = Leo Sistemas/LM)
        is_card = False
        if pd.notna(forn_id):
            try:
                if int(forn_id) in [962, 25]:
                    if is_entrada:
                        is_card = True
                    else:
                        if 'ANTECIPA' in str(analitica).upper():
                            is_card = True
            except ValueError:
                pass
            
        fallback_nome = parcela or port_nome or cat_nome or forn_nome or ("Outras Entradas" if is_entrada else "Outras Saídas")
        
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
    
    df_all = df_all.fillna('-')
    df_all = df_all.sort_values('Data')
    
    data_json = df_all.to_dict(orient='records')
    
    html_template = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Matriz Pivot de Fluxo de Caixa</title>
    <style>
        * {{ box-sizing: border-box; }}
        :root {{
            --bg-color: #f1f5f9;
            --surface: #ffffff;
            --border: #e2e8f0;
            --text: #334155;
            --text-light: #64748b;
            --primary: #2563eb;
            --entrada: #10b981;
            --saida: #ef4444;
            --header-bg: #f8fafc;
        }}
        body {{
            font-family: 'Inter', 'Segoe UI', system-ui, sans-serif;
            background-color: var(--bg-color);
            color: var(--text);
            margin: 0;
            padding: 20px;
        }}
        .container {{
            background: var(--surface);
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1);
            max-width: 100%;
            overflow-x: auto;
            max-height: 85vh; /* To enable vertical scrolling with sticky headers */
            overflow-y: auto;
        }}
        h1 {{ margin-top: 0; font-size: 1.5rem; font-weight: 600; color: #0f172a; }}
        
        .toolbar {{
            display: flex;
            gap: 20px;
            margin-bottom: 20px;
            padding: 15px 20px;
            background: var(--header-bg);
            border-radius: 8px;
            border: 1px solid var(--border);
            align-items: center;
        }}
        .radio-group label {{
            margin-right: 15px;
            cursor: pointer;
            font-weight: 500;
        }}
        .toolbar select, .filter-group select {{
            padding: 8px 12px; 
            border: 1px solid var(--border); 
            border-radius: 6px;
            background: var(--surface);
            font-size: 0.9rem;
            color: var(--text);
            outline: none;
        }}
        .toolbar select:focus {{ border-color: var(--primary); }}
        
        table {{
            width: 100%;
            border-collapse: separate;
            border-spacing: 0;
            font-size: 0.85rem;
            white-space: nowrap;
        }}
        th, td {{
            border-bottom: 1px solid var(--border);
            border-right: 1px solid var(--border);
            padding: 10px 12px;
        }}
        th {{
            background: var(--header-bg);
            font-weight: 600;
            text-align: center;
            border-top: 1px solid var(--border);
            position: sticky;
            top: 0;
            z-index: 20;
        }}
        th:first-child, td:first-child {{ border-left: 1px solid var(--border); }}
        
        /* The top-left corner headers need highest z-index */
        th.th-fixed {{
            z-index: 40;
            background: var(--header-bg);
        }}
        
        .td-fixed {{
            position: sticky;
            z-index: 10;
            background: var(--surface);
            overflow: hidden;
            text-overflow: ellipsis;
        }}
        
        /* Fixed columns widths and positions */
        
        .col-tipo {{ left: 80px; min-width: 220px; max-width: 220px; }}
        .col-subtipo {{ left: 300px; min-width: 350px; max-width: 350px; }}
        
        /* Add shadow to the last fixed column to create depth */
        .col-subtipo::after {{
            content: "";
            position: absolute;
            top: 0;
            right: -5px;
            width: 5px;
            height: 100%;
            box-shadow: inset 5px 0 5px -5px rgba(0,0,0,0.15);
            pointer-events: none;
        }}
        
        /* Dropdowns in headers */
        .header-filter {{
            width: 100%;
            margin-top: 8px;
            font-size: 0.8rem;
            padding: 4px;
            border: 1px solid var(--border);
            border-radius: 4px;
            background: var(--surface);
        }}

        .collapsible {{ cursor: pointer; user-select: none; transition: background 0.2s; }}
        .collapsible:hover {{ background-color: #f8fafc; }}
        .hidden {{ display: none !important; }}
        
        .val-entrada {{ color: var(--entrada); text-align:right; font-weight: 500; }}
        .val-saida {{ color: var(--saida); text-align:right; font-weight: 500; }}
        .val-zero {{ color: var(--text-light); text-align:right; }}
        
        .row-total td {{ font-weight: 700; background: #e0e7ff !important; }}
        
        .icon-btn {{ cursor: pointer; color: var(--text-light); margin-right:5px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Fluxo de Caixa (Visão Pivot)</h1>
        
        <div class="toolbar">
            <div>
                <strong>Mês Referência:</strong>
                <select id="mesRef" onchange="updateMes()">
                    <!-- Populated by JS -->
                </select>
            </div>
            <div>
                <strong>Dia Referência:</strong>
                <select id="diaRef" onchange="renderMatrix()">
                    <option value="">Todos os Dias</option>
                </select>
            </div>
            <div>
                <strong>Ordenar por:</strong>
                <select id="sortBy" onchange="renderMatrix()">
                    <option value="alfabetica">Ordem Alfabética</option>
                    <option value="valor">Maior Valor</option>
                </select>
            </div>
            <div>
                <strong>Agrupar Por:</strong>
            </div>
            <div class="radio-group">
                <label><input type="radio" name="grouping" value="Dia" checked onchange="renderMatrix()"> Dia</label>
                <label><input type="radio" name="grouping" value="Mês" onchange="renderMatrix()"> Mês</label>
            </div>
            <div style="margin-left: auto;">
                <button class="action-btn secondary" onclick="expandAll()">Expandir Tudo</button>
                <button class="action-btn" onclick="collapseAll()">Recolher Tudo</button>
            </div>
        </div>

        <div id="matrix-container"></div>
    </div>

    <script>
    </script>
    <script id="data-json" type="application/json">
        __DATA_JSON__
    </script>
    <script>
        const originalData = JSON.parse(document.getElementById('data-json').textContent);
        
        // Populate Month options
        let monthsSet = new Set();
        originalData.forEach(r => {{
            const [y, m] = r.Data.split('-');
            monthsSet.add(`${{y}}-${{m}}`);
        }});
        let monthsArr = Array.from(monthsSet).sort();
        let mesSelect = document.getElementById('mesRef');
        let diaSelect = document.getElementById('diaRef');

        function updateMes() {{
            let mes = mesSelect.value;
            let daysSet = new Set();
            originalData.filter(r => r.Data.startsWith(mes)).forEach(r => {{
                daysSet.add(r.Data);
            }});
            let daysArr = Array.from(daysSet).sort();
            
            diaSelect.innerHTML = '<option value="">Todos os Dias</option>';
            daysArr.forEach((d, index) => {{
                let opt = document.createElement('option');
                opt.value = d;
                let dObj = new Date(d + 'T00:00:00');
                let dias = ['Dom','Seg','Ter','Qua','Qui','Sex','Sáb'];
                let [y, m, day] = d.split('-');
                opt.text = `${{day}}/${{m}}/${{y}} (${{dias[dObj.getDay()]}})`;
                
                // Select the first day by default so the user analyzes one day at a time
                if (index === 0) {{
                    opt.selected = true;
                }}
                
                diaSelect.appendChild(opt);
            }});
            renderMatrix();
        }}

        monthsArr.forEach(m => {{
            let opt = document.createElement('option');
            opt.value = m;
            opt.text = m;
            // Padrao julho de 2026
            if (m === '2026-07') opt.selected = true;
            mesSelect.appendChild(opt);
        }});
        // Se 2026-07 nao existir mas tiver outros, seleciona o ultimo
        if (!monthsArr.includes('2026-07') && monthsArr.length > 0) {{
            mesSelect.value = monthsArr[monthsArr.length - 1];
        }}
        
        const formatCurrency = (val) => {{
            if (val === 0) return 'R$ 0,00';
            let formatted = new Intl.NumberFormat('pt-BR', {{ style: 'currency', currency: 'BRL' }}).format(Math.abs(val));
            return val < 0 ? '-' + formatted : formatted;
        }};

        function getPeriod(dateStr, grouping) {{
            if (grouping === 'Dia') {{
                const dObj = new Date(dateStr + 'T00:00:00'); // avoid timezone offset
                const dias = ['Dom','Seg','Ter','Qua','Qui','Sex','Sáb'];
                const diaSemana = dias[dObj.getDay()];
                const [y, m, d] = dateStr.split('-');
                return `${{d}}/${{m}}/${{y}} (${{diaSemana}})`;
            }} else if (grouping === 'Mês') {{
                const [y, m] = dateStr.split('-');
                return `${{m}}/${{y}}`;
            }}
        }}

        let filters = {{
            estab: '',
            tipo: '',
            subtipo: ''
        }};

        function updateFilter(col, val) {{
            filters[col] = val;
            renderMatrix();
        }}

        function toggleLevel1(prefix) {{
            let lvl2 = document.querySelectorAll('.lvl2-' + prefix);
            let lvl3 = document.querySelectorAll('.lvl3-' + prefix);
            
            let isCollapsing = false;
            if (lvl2.length > 0 && !lvl2[0].classList.contains('hidden')) {{
                isCollapsing = true;
            }}
            
            if (isCollapsing) {{
                lvl2.forEach(el => el.classList.add('hidden'));
                lvl3.forEach(el => el.classList.add('hidden'));
            }} else {{
                lvl2.forEach(el => el.classList.remove('hidden'));
            }}
        }}

        function toggleVisibility(id) {{
            let els = document.querySelectorAll('.' + id);
            els.forEach(el => el.classList.toggle('hidden'));
        }}

        function renderMatrix() {{
            const grouping = document.querySelector('input[name="grouping"]:checked').value;
            const mesRef = document.getElementById('mesRef').value;
            const diaRef = document.getElementById('diaRef').value;
            const sortBy = document.getElementById('sortBy').value;
            
            function sortKeys(dictKeys, dictObj) {{
                if (sortBy === 'alfabetica') return dictKeys.sort();
                return dictKeys.sort((a, b) => {{
                    let totalA = 0;
                    Object.values(dictObj[a]).forEach(pObj => {{
                        totalA += Math.abs(pObj['Previsão'] || 0) + Math.abs(pObj['Realizado'] || 0) + Math.abs(pObj['Liquidado'] || 0);
                    }});
                    let totalB = 0;
                    Object.values(dictObj[b]).forEach(pObj => {{
                        totalB += Math.abs(pObj['Previsão'] || 0) + Math.abs(pObj['Realizado'] || 0) + Math.abs(pObj['Liquidado'] || 0);
                    }});
                    return totalB - totalA;
                }});
            }}
            
            // 1. Filter Data
            let rawData = originalData.filter(r => r.Data.startsWith(mesRef) || r.Tipo === 'Saldo Inicial');
            if (diaRef) rawData = rawData.filter(r => r.Data === diaRef || r.Tipo === 'Saldo Inicial');
            if (filters.estab) rawData = rawData.filter(r => r.Estab === filters.estab);
            if (filters.tipo) rawData = rawData.filter(r => r.Tipo === filters.tipo);
            if (filters.subtipo) rawData = rawData.filter(r => r.Categoria === filters.subtipo);

            let allEstabs = Array.from(new Set(originalData.map(r => r.Estab))).sort();
            let allTipos = ['Entrada', 'Saída'];
            let allSubTipos = Array.from(new Set(originalData.map(r => r.Categoria))).sort();

            // 2. Determine unique periods for columns
            let periodsMap = {};
            rawData.forEach(r => {{
                if (r.Tipo !== 'Saldo Inicial') {{
                    let p = getPeriod(r.Data, grouping);
                    if (!periodsMap[p]) periodsMap[p] = r.Data;
                }}
            }});
            let periods = Object.keys(periodsMap).sort((a,b) => periodsMap[a].localeCompare(periodsMap[b]));
            let firstPeriod = periods.length > 0 ? periods[0] : null;

            // 3. Build Matrix
            let ests = Array.from(new Set(rawData.map(r => r.Estab))).sort();
            let matrix = {};
            ests.forEach(e => {{
                matrix[e] = {{ 'Entrada': {}, 'Saída': {}, 'Saldo Inicial': {} }};
            }});

            rawData.forEach(r => {{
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
                if (!matrix[e][t][cls][g][c][p]) matrix[e][t][cls][g][c][p] = {{ 'Previsão': 0, 'Realizado': 0, 'Liquidado': 0 }};
                
                matrix[e][t][cls][g][c][p][s] += r.Valor;
            }});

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
            updateMes();
        });

    </script>
</body>
</html>"""

    html_template = html_template.replace('{{', '{').replace('}}', '}')
    html_template = html_template.replace('__DATA_JSON__', json.dumps(data_json).replace('<', '\\u003c').replace('>', '\\u003e'))

    with open('matriz_fluxo.html', 'w', encoding='utf-8') as f:
        f.write(html_template)
    
    print("Matriz de Fluxo (Estilo Pivot) gerada com sucesso!")

if __name__ == "__main__":
    run()