import pandas as pd

df = pd.read_csv("vendas.csv", parse_dates=["data"])
df["total"] = df["quantidade"] * df["preco"]

def produtos_mais_vendidos():
    unidades = df.groupby("produto")["quantidade"].sum()
    return list(unidades[unidades == unidades.max()].index)

def faturamento_por_mes():
    por_mes = df.groupby(df["data"].dt.strftime("%Y-%m"))["total"].sum()
    return por_mes.to_dict()

def vendas_do_produto(produto: str):
    """Retorna unidades vendidas e faturamento em reais de um produto."""
    filtro = df[df["produto"].str.lower() == produto.lower()]
    return {
        "unidades": int(filtro["quantidade"].sum()),
        "faturamento": float(filtro["total"].sum()),
    }

def vendas_por_periodo(data_inicio: str, data_fim: str):
    """Retorna unidades e faturamento entre duas datas no formato AAAA-MM-DD, incluindo as duas."""
    filtro = df[df["data"].between(data_inicio, data_fim)]
    return {
        "unidades": int(filtro["quantidade"].sum()),
        "faturamento": float(filtro["total"].sum()),
    }
