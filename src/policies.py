from typing import Optional, Sequence
import pandas as pd

# uso um fator simplificado de emissão só para ter ordem de grandeza
EMISSAO_CO2_POR_KWH = 0.00007  # equivale a ~0,07 tCO2/MWh
ZONAS_OPEN_SPACE = {"Paddock"}
ZONAS_REUNIAO = {"Salas Reunião", "Salas de Reunião", "Sala de Reunião"}

def calcular_resumo(df, tarifa = 0.95):
    total_kwh = df["consumo_kwh"].sum()
    custo = total_kwh * tarifa
    co2_t = total_kwh * EMISSAO_CO2_POR_KWH
    return {
        "total_kwh": total_kwh,
        "custo": custo,
        "co2_t": co2_t
    }


def politica_desligamento_automatico(df):
    df_mod = df.copy()
    # pego só a parte da hora para comparar sem precisar montar datetime
    df_mod["hora_int"] = df_mod["hora"].str.slice(0, 2).astype(int)

    zonas_alvo = ZONAS_OPEN_SPACE.union(ZONAS_REUNIAO)
    mask_zonas = df_mod["zona"].isin(zonas_alvo)
    mask_horario = (df_mod["hora_int"] < 8) | (df_mod["hora_int"] > 18)
    mask_ocupacao = df_mod["ocupacao"] == 0

    mask = mask_zonas & mask_horario & mask_ocupacao
    df_mod.loc[mask, "consumo_kwh"] *= 0.6  # reduz 40%

    df_mod.drop(columns=["hora_int"], inplace=True)
    return df_mod


def politica_trabalho_hibrido(df, datas = None, zonas = None,reducao_percentual = 0.25):
    if not datas:
        datas = ["2025-10-22"]
    if not zonas:
        zonas = ZONAS_OPEN_SPACE
    reducao_percentual = max(0.0, min(1.0, reducao_percentual))
    fator = 1 - reducao_percentual

    df_mod = df.copy()
    # se a linha tem zona e data marcadas como híbridas, reduzo o consumo direto
    mask = df_mod["zona"].isin(zonas) & df_mod["data"].isin(datas)
    df_mod.loc[mask, "consumo_kwh"] *= fator
    return df_mod


def aplicar_geracao_solar(df, df_solar):
    df_mod = df.copy()
    # somo o consumo por data/hora para saber o quanto cada zona deve ceder
    soma = df_mod.groupby(["data", "hora"])["consumo_kwh"].transform("sum")
    df_mod["consumo_total_hora"] = soma

    df_merged = df_mod.merge(df_solar, on="hora", how="left")
    df_merged["geracao_kw"].fillna(0, inplace=True)

    consumo_total = df_merged["consumo_total_hora"]
    fator = (consumo_total - df_merged["geracao_kw"]).clip(lower=0)
    fator = fator / consumo_total.replace(0, pd.NA)
    # se uma hora tiver consumo zero, mantenho o valor original para não explodir NaN
    fator = fator.fillna(1.0)
    df_merged["consumo_kwh"] = df_merged["consumo_kwh"] * fator

    df_merged.drop(columns=["consumo_total_hora"], inplace=True)
    return df_merged
