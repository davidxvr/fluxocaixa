import pandas as pd
import glob
import os

files = glob.glob('*.csv')
for f in files:
    try:
        df = pd.read_csv(f, sep=';', encoding='utf-8')
        if len(df.columns) <= 1:
            df = pd.read_csv(f, sep=',', encoding='utf-8')
    except Exception as e:
        print(f'Error reading {f} with utf-8: {e}')
        try:
            df = pd.read_csv(f, sep=';', encoding='latin1')
            if len(df.columns) <= 1:
                df = pd.read_csv(f, sep=',', encoding='latin1')
        except:
            continue
            
    print(f'--- File: {f} ---')
    print(f'Rows: {len(df)}')
    print(f'Columns: {list(df.columns)}')
    print('Sample:')
    print(df.head(3).to_string())
    print('Nulls:')
    print(df.isnull().sum().to_string())
    
    # Identify keys and potential problems
    if 'id' in df.columns.str.lower():
        id_cols = [c for c in df.columns if 'id' in c.lower()]
        for c in id_cols:
            dupes = df[c].duplicated().sum()
            print(f'Duplicates in {c}: {dupes}')
            
    date_cols = [c for c in df.columns if 'data' in c.lower() or 'vencimento' in c.lower() or 'emissao' in c.lower() or 'date' in c.lower()]
    for c in date_cols:
        try:
            df[c] = pd.to_datetime(df[c])
            print(f'{c} min: {df[c].min()}, max: {df[c].max()}')
        except:
            pass
            
    print('\n')
