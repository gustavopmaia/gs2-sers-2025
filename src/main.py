import os

from scenarios import montar_todos_cenarios, gerar_relatorio_comparativo

os.makedirs("./results", exist_ok=True)

def imprimir_resumo(cenario):
    print(f"\n=== {cenario.nome} ===")
    print(cenario.descricao)
    print(f"Consumo total: {cenario.resumo['total_kwh']:.2f} kWh")
    print(f"Custo estimado: R$ {cenario.resumo['custo']:.2f}")
    print(f"Emissões: {cenario.resumo['co2_t']*1000:.1f} kg CO₂")


def main():
    cenarios = montar_todos_cenarios()

    while True:
        print("\n=== EnergyFlow – Gestão Inteligente de Energia ===")
        print("1) Ver resumo de todos os cenários")
        print("2) Ver apenas cenário base")
        print("3) Ver cenário automatizado")
        print("4) Ver cenário trabalho híbrido")
        print("5) Ver cenário híbrido + solar")
        print("6) Gerar relatório comparativo")
        print("0) Sair")

        opcao = input("Selecione uma opção: ").strip()

        if opcao == "1":
            for c in cenarios.values():
                imprimir_resumo(c)
        elif opcao == "2":
            imprimir_resumo(cenarios["base"])
        elif opcao == "3":
            imprimir_resumo(cenarios["automatizado"])
        elif opcao == "4":
            imprimir_resumo(cenarios["hibrido"])
        elif opcao == "5":
            imprimir_resumo(cenarios["hibrido_solar"])
        elif opcao == "6":
            rel = gerar_relatorio_comparativo(cenarios)
            print("\n" + rel)
            print("\nRelatório salvo em ./results/relatorio_comparativo.txt")
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
