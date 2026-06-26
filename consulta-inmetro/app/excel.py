import pandas as pd

def carregar_excel(arquivo):
    return pd.read_excel(arquivo)

def salvar_excel(df, destino):
    df.to_excel(destino,index=False)
