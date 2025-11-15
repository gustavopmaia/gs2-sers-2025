import os
import pandas as pd
import matplotlib.pyplot as plt
from typing import Dict

os.makedirs("./results", exist_ok=True)

def carregar_dados_consumo(path = "./data/consumo_zonas.csv"):
    df = pd.read_csv(path)
    return df

def carregar_geracao_solar(path = "./data/geracao_solar.csv"):
    df = pd.read_csv(path)
    return df

def gerar_graficos_basicos(df, prefix):
    # junto os registros por hora pra ter uma visão geral do expediente
    df_hora = df.groupby("hora")["consumo_kwh"].sum().reset_index()

    plt.figure(figsize=(10, 5))
    plt.plot(df_hora["hora"], df_hora["consumo_kwh"], marker="o")
    plt.title(f"Consumo total por hora - {prefix}")
    plt.xlabel("Hora")
    plt.ylabel("Consumo (kWh)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(f"./results/{prefix}_consumo_por_hora.png")
    plt.close()

    # faço o mesmo por zona para entender quem pesa mais na fatura
    df_zona = df.groupby("zona")["consumo_kwh"].sum().reset_index()

    plt.figure(figsize=(8, 5))
    plt.bar(df_zona["zona"], df_zona["consumo_kwh"])
    plt.title(f"Consumo total por zona - {prefix}")
    plt.xlabel("Zona")
    plt.ylabel("Consumo (kWh)")
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig(f"./results/{prefix}_consumo_por_zona.png")
    plt.close()


def comparar_cenarios(resumo_base, resumo_outro):
    delta_kwh = resumo_base["total_kwh"] - resumo_outro["total_kwh"]
    delta_custo = resumo_base["custo"] - resumo_outro["custo"]
    delta_co2 = resumo_base["co2_t"] - resumo_outro["co2_t"]

    perc = (delta_kwh / resumo_base["total_kwh"]) * 100 if resumo_base["total_kwh"] > 0 else 0

    return {
        "economia_kwh": delta_kwh,
        "economia_custo": delta_custo,
        "economia_co2_t": delta_co2,
        "economia_percentual_kwh": perc
    }
