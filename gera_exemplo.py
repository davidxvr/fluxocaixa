import pandas as pd
import os

def load_data(file_name, date_col, val_col):
    if not os.path.exists(file_name):
        return pd.Series(dtype=float)
    df = pd.read_excel(file_name)
    df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
    # Filter for July 2026
    df = df[(df[date_col] >= '2026-07-01') & (df[date_col] <= '2026-07-31')]
    return df.groupby(df[date_col].dt.date)[val_col].sum()

print("Carregando bases de dados...")
saidas_cp = load_data('fContasPagar.xlsx', 'DTVENCTO', 'VALORLIQ')
entradas_dup = load_data('fDuplicatas.xlsx', 'Data Vencimento', 'Valor Líq. a Receber')
entradas_car = load_data('fCartoes.xlsx', 'Dt. Lançto.', 'Valor')
entradas_che = load_data('fCheques.xlsx', 'Data BomPara', 'Valor Cheque')

# Combine todas as datas únicas
all_dates = pd.date_range(start='2026-07-01', end='2026-07-31').date

df_fluxo = pd.DataFrame(index=all_dates)
df_fluxo['Entradas_Duplicatas'] = entradas_dup
df_fluxo['Entradas_Cartoes'] = entradas_car
df_fluxo['Entradas_Cheques'] = entradas_che
df_fluxo['Saidas_ContasPagar'] = saidas_cp

df_fluxo = df_fluxo.fillna(0)
df_fluxo['Total_Entradas'] = df_fluxo['Entradas_Duplicatas'] + df_fluxo['Entradas_Cartoes'] + df_fluxo['Entradas_Cheques']
df_fluxo['Total_Saidas'] = df_fluxo['Saidas_ContasPagar']
df_fluxo['Saldo_Dia'] = df_fluxo['Total_Entradas'] - df_fluxo['Total_Saidas']
df_fluxo['Saldo_Acumulado'] = df_fluxo['Saldo_Dia'].cumsum()

# Format as Markdown
md_lines = []
md_lines.append("# Exemplo de Fluxo de Caixa (Julho 2026)")
md_lines.append("")
md_lines.append("Este fluxo foi gerado consolidando as bases de dados disponíveis na pasta. Assumimos saldo inicial R$ 0,00.")
md_lines.append("")
md_lines.append("| Data | Entradas (Boletos, Cartões, Cheques) | Saídas (Contas a Pagar) | Saldo do Dia | Saldo Acumulado |")
md_lines.append("|---|---|---|---|---|")

def fmoeda(val):
    return f"R$ {val:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

for date, row in df_fluxo.iterrows():
    data_str = date.strftime('%d/%m/%Y')
    entradas_str = fmoeda(row['Total_Entradas'])
    saidas_str = fmoeda(row['Total_Saidas'])
    saldo_dia_str = fmoeda(row['Saldo_Dia'])
    saldo_acum_str = fmoeda(row['Saldo_Acumulado'])
    md_lines.append(f"| {data_str} | {entradas_str} | {saidas_str} | {saldo_dia_str} | {saldo_acum_str} |")

md_lines.append("")
md_lines.append("## Resumo do Mês")
md_lines.append(f"* **Total de Entradas:** {fmoeda(df_fluxo['Total_Entradas'].sum())}")
md_lines.append(f"* **Total de Saídas:** {fmoeda(df_fluxo['Total_Saidas'].sum())}")
md_lines.append(f"* **Geração de Caixa no Mês:** {fmoeda(df_fluxo['Saldo_Dia'].sum())}")

with open('fluxo_caixa_exemplo.md', 'w', encoding='utf-8') as f:
    f.write("\n".join(md_lines))

print("Arquivo fluxo_caixa_exemplo.md gerado com sucesso!")
