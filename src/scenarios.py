from typing import Dict
import pandas as pd

from models import CenarioEnergetico
from analysis import (
    carregar_dados_consumo,
    carregar_geracao_solar,
    gerar_graficos_basicos,
    comparar_cenarios,
)
from policies import (
    politica_desligamento_automatico,
    politica_trabalho_hibrido,
    aplicar_geracao_solar,
    calcular_resumo,
)


def montar_cenario_base():
    df = carregar_dados_consumo()
    resumo = calcular_resumo(df)
    # gero os gráficos do cenário bruto pra servir como referência de comparação
    gerar_graficos_basicos(df, prefix="base")
    return CenarioEnergetico(
        nome="Cenário Base",
        descricao="Situação atual, sem automação ou políticas de trabalho híbrido.",
        df=df,
        resumo=resumo,
    )


def montar_cenario_automatizado(df_base):
    df_auto = politica_desligamento_automatico(df_base)
    resumo = calcular_resumo(df_auto)
    # reaproveito o dataframe base, mas salvo gráficos separados pra cada política
    gerar_graficos_basicos(df_auto, prefix="automatizado")
    return CenarioEnergetico(
        nome="Cenário Automatizado",
        descricao="Aplicação de automação de desligamento para zonas ociosas.",
        df=df_auto,
        resumo=resumo,
    )


def montar_cenario_hibrido(df_base):
    datas = sorted(df_base["data"].unique())
    dias_hibridos = [datas[-1]] if datas else None
    # aplico o híbrido sempre no último dia disponível para simular “home office”
    df_hibrido = politica_trabalho_hibrido(df_base, datas=dias_hibridos)
    resumo = calcular_resumo(df_hibrido)
    gerar_graficos_basicos(df_hibrido, prefix="hibrido")
    return CenarioEnergetico(
        nome="Cenário Trabalho Híbrido",
        descricao="Redução de consumo por menor ocupação em dia híbrido.",
        df=df_hibrido,
        resumo=resumo,
    )


def montar_cenario_hibrido_solar(df_base):
    datas = sorted(df_base["data"].unique())
    dias_hibridos = [datas[-1]] if datas else None
    df_hibrido = politica_trabalho_hibrido(df_base, datas=dias_hibridos)
    df_solar = carregar_geracao_solar()
    # aqui aplico a redução do híbrido e depois desconto a geração fotovoltaica
    df_hibrido_solar = aplicar_geracao_solar(df_hibrido, df_solar)
    resumo = calcular_resumo(df_hibrido_solar)
    gerar_graficos_basicos(df_hibrido_solar, prefix="hibrido_solar")
    return CenarioEnergetico(
        nome="Cenário Híbrido + Solar",
        descricao="Combinação de trabalho híbrido com geração solar distribuída.",
        df=df_hibrido_solar,
        resumo=resumo,
    )


def montar_todos_cenarios():
    base = montar_cenario_base()
    auto = montar_cenario_automatizado(base.df)
    hibrido = montar_cenario_hibrido(base.df)
    hibrido_solar = montar_cenario_hibrido_solar(base.df)

    return {
        "base": base,
        "automatizado": auto,
        "hibrido": hibrido,
        "hibrido_solar": hibrido_solar,
    }


def gerar_relatorio_comparativo(cenarios):
    base = cenarios["base"]
    linhas = []
    for chave, c in cenarios.items():
        if chave == "base":
            continue
        comp = comparar_cenarios(base.resumo, c.resumo)
        linhas.append(
            f"- {c.nome}: economia de {comp['economia_percentual_kwh']:.1f}% em kWh "
            f"({comp['economia_kwh']:.1f} kWh), cerca de R$ {comp['economia_custo']:.2f} "
            f"e {comp['economia_co2_t']*1000:.1f} kg de CO₂ evitados."
        )

    relatorio = "Impacto das políticas de energia em relação ao cenário base:\n" + "\n".join(linhas)
    with open("./results/relatorio_comparativo.txt", "w", encoding="utf-8") as f:
        f.write(relatorio)

    return relatorio
