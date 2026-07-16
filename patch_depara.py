import re

with open('build_matriz.py', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Inject de_para_analitica loader after forn_dict
loader_code = """
    de_para_id = {}
    de_para_desc = {}
    if os.path.exists('de_para_analitica.xlsx'):
        try:
            dp_df = pd.read_excel('de_para_analitica.xlsx')
            for _, r in dp_df.iterrows():
                cls = r.get('CLASSIFICACAO', 'OUTROS')
                pac = r.get('PACOTE', 'SEM PACOTE')
                id_ana = r.get('IDANALITICA')
                if pd.notna(id_ana):
                    try:
                        de_para_id[int(id_ana)] = (cls, pac)
                    except ValueError:
                        pass
                desc = r.get('DESCRICAO_ANALITICA')
                if pd.notna(desc):
                    de_para_desc[str(desc).strip().upper()] = (cls, pac)
        except Exception as e:
            print("Aviso: Nao foi possivel carregar de_para_analitica.xlsx:", e)
"""

# Insert right after forn_dict loading block
forn_dict_end = "            print(f\"Aviso: Nao foi possivel carregar forn_cat: {e}\")"
if forn_dict_end in text:
    text = text.replace(forn_dict_end, forn_dict_end + "\n" + loader_code)
else:
    # Just a fallback if exact string isn't found
    text = text.replace('    # 2. Carregar Fato 1 (Entradas Realizadas)', loader_code + '\n    # 2. Carregar Fato 1 (Entradas Realizadas)')


# 2. Add IDANALITICA and ANALITICA to f1 columns
f1_cols_target = """            if 'DESCRICAO_ANALITICA' in f1.columns: cols.append('DESCRICAO_ANALITICA')
            frames.append(f1[cols])"""
f1_cols_repl = """            if 'DESCRICAO_ANALITICA' in f1.columns: cols.append('DESCRICAO_ANALITICA')
            if 'ANALITICA' in f1.columns: cols.append('ANALITICA')
            if 'IDANALITICA' in f1.columns: cols.append('IDANALITICA')
            frames.append(f1[cols])"""
text = text.replace(f1_cols_target, f1_cols_repl)

# 3. Add IDANALITICA and ANALITICA to f2 columns
f2_cols_target = """            if 'DESCRICAO_ANALITICA' in f2.columns: cols.append('DESCRICAO_ANALITICA')
            frames.append(f2[cols])"""
f2_cols_repl = """            if 'DESCRICAO_ANALITICA' in f2.columns: cols.append('DESCRICAO_ANALITICA')
            if 'ANALITICA' in f2.columns: cols.append('ANALITICA')
            if 'IDANALITICA' in f2.columns: cols.append('IDANALITICA')
            frames.append(f2[cols])"""
text = text.replace(f2_cols_target, f2_cols_repl)


# 4. Modify define_grupo_sub to use the de_para for Saídas
saida_target = """            if not is_entrada:
                # Contas a Pagar (Saídas): Pacote de Despesas -> Conta Patrimonial
                pacote_despesas = analitica if analitica else "Outras Saídas"
                conta_patrimonial = cat_nome or forn_nome or "Sem Categoria"
                return pd.Series([pacote_despesas, conta_patrimonial])
            else:"""

saida_repl = """            if not is_entrada:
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
                    return pd.Series([mapped[0], mapped[1]])
                else:
                    pacote_despesas = analitica if analitica else "Outras Saídas"
                    conta_patrimonial = cat_nome or forn_nome or "Sem Categoria"
                    return pd.Series([pacote_despesas, conta_patrimonial])
            else:"""

text = text.replace(saida_target, saida_repl)

with open('build_matriz.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Patch applied.")
