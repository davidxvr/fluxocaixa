import pandas as pd
df = pd.read_csv('dClientesFornecedores.csv', sep=';', encoding='latin1')
matches = df[df['NOME_PESSOA'].str.contains('SAFRA|CIELO|LM|REDE|STONE|GETNET', case=False, na=False)]
for _, row in matches.iterrows():
    print(f"{row['ID_CLIENTE_FORNECEDOR']}: {row['NOME_PESSOA']}")
