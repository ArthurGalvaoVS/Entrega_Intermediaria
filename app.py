import requests

API_BASE_URL = "https://economia.awesomeapi.com.br/json/last"

MOEDAS_DISPONIVEIS = {
    "1": ("USD-BRL", "Dólar Americano → Real"),
    "2": ("EUR-BRL", "Euro → Real"),
    "3": ("BTC-BRL", "Bitcoin → Real"),
    "4": ("GBP-BRL", "Libra Esterlina → Real"),
    "5": ("ARS-BRL", "Peso Argentino → Real"),
}


def buscar_cotacao(par: str) -> dict:
    """Busca a cotação de um par de moedas na AwesomeAPI."""
    url = f"{API_BASE_URL}/{par}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    chave = par.replace("-", "")
    return data[chave]


def formatar_cotacao(dados: dict, descricao: str) -> str:
    """Formata os dados da cotação para exibição."""
    nome = dados.get("name", descricao)
    bid = float(dados.get("bid", 0))
    ask = float(dados.get("ask", 0))
    variacao = float(dados.get("pctChange", 0))
    data_hora = dados.get("create_date", "N/A")

    sinal = "📈" if variacao >= 0 else "📉"
    cor_var = f"+{variacao:.2f}%" if variacao >= 0 else f"{variacao:.2f}%"
    separador = "=" * 45

    return (
        f"\n{separador}\n"
        f"  💱  {nome}\n"
        f"{separador}\n"
        f"  Compra (bid):   R$ {bid:.4f}\n"
        f"  Venda (ask):    R$ {ask:.4f}\n"
        f"  Variação:       {sinal} {cor_var}\n"
        f"  Atualizado em:  {data_hora}\n"
        f"{separador}\n"
    )


def exibir_menu():
    """Exibe o menu de seleção de moedas."""
    print("\n" + "=" * 45)
    print("       💰  COTAÇÃO DE MOEDAS - AwesomeAPI")
    print("=" * 45)
    print("  Escolha a moeda para consultar:\n")
    for numero, (_, descricao) in MOEDAS_DISPONIVEIS.items():
        print(f"  [{numero}] {descricao}")
    print("  [0] Sair")
    print("=" * 45)


def main():
    """Loop principal da aplicação CLI."""
    print("\n  Bem-vindo ao Consultor de Cotações! 🌎")

    while True:
        exibir_menu()
        escolha = input("\n  Digite sua opção: ").strip()

        if escolha == "0":
            print("\n  Até logo! 👋\n")
            break

        if escolha not in MOEDAS_DISPONIVEIS:
            print("\n  ⚠️  Opção inválida. Tente novamente.")
            continue

        par, descricao = MOEDAS_DISPONIVEIS[escolha]

        try:
            print(f"\n  🔄 Buscando cotação de {descricao}...")
            dados = buscar_cotacao(par)
            print(formatar_cotacao(dados, descricao))
        except requests.exceptions.ConnectionError:
            print("\n  ❌ Erro: sem conexão com a internet.")
        except requests.exceptions.Timeout:
            print("\n  ❌ Erro: a requisição demorou muito (timeout).")
        except requests.exceptions.HTTPError as e:
            print(f"\n  ❌ Erro HTTP: {e}")
        except (KeyError, ValueError) as e:
            print(f"\n  ❌ Erro ao processar os dados: {e}")

        input("\n  Pressione Enter para continuar...")


if __name__ == "__main__":
    main()
