"""
Testes de Integração — AwesomeAPI
Valida a comunicação real e o fluxo de dados da aplicação.
"""

import pytest
import requests
from unittest.mock import patch, MagicMock
from app import buscar_cotacao, formatar_cotacao, MOEDAS_DISPONIVEIS, API_BASE_URL


# ──────────────────────────────────────────────
# Fixture: resposta simulada (mock) da API
# ──────────────────────────────────────────────
MOCK_RESPONSE = {
    "USDBRL": {
        "code": "USD",
        "codein": "BRL",
        "name": "Dólar Americano/Real Brasileiro",
        "high": "5.20",
        "low": "5.10",
        "varBid": "0.05",
        "pctChange": "1.00",
        "bid": "5.15",
        "ask": "5.16",
        "timestamp": "1700000000",
        "create_date": "2024-01-01 10:00:00",
    }
}


# ──────────────────────────────────────────────
# Testes de Integração (com mock da API)
# ──────────────────────────────────────────────

class TestBuscarCotacaoMock:
    """Testa buscar_cotacao simulando a resposta da API (sem internet)."""

    def test_retorna_dicionario_com_chaves_esperadas(self):
        """A função deve retornar um dict com as chaves essenciais."""
        with patch("app.requests.get") as mock_get:
            mock_resp = MagicMock()
            mock_resp.json.return_value = MOCK_RESPONSE
            mock_resp.raise_for_status.return_value = None
            mock_get.return_value = mock_resp

            resultado = buscar_cotacao("USD-BRL")

        assert isinstance(resultado, dict)
        assert "bid" in resultado
        assert "ask" in resultado
        assert "name" in resultado
        assert "pctChange" in resultado

    def test_url_correta_e_chamada(self):
        """A função deve chamar a URL correta da API."""
        with patch("app.requests.get") as mock_get:
            mock_resp = MagicMock()
            mock_resp.json.return_value = MOCK_RESPONSE
            mock_resp.raise_for_status.return_value = None
            mock_get.return_value = mock_resp

            buscar_cotacao("USD-BRL")

            mock_get.assert_called_once_with(
                f"{API_BASE_URL}/USD-BRL", timeout=10
            )

    def test_valores_bid_e_ask_sao_numericos(self):
        """Os valores de bid e ask devem ser conversíveis para float."""
        with patch("app.requests.get") as mock_get:
            mock_resp = MagicMock()
            mock_resp.json.return_value = MOCK_RESPONSE
            mock_resp.raise_for_status.return_value = None
            mock_get.return_value = mock_resp

            resultado = buscar_cotacao("USD-BRL")

        assert float(resultado["bid"]) == 5.15
        assert float(resultado["ask"]) == 5.16

    def test_erro_de_conexao_levanta_excecao(self):
        """Deve propagar ConnectionError quando sem internet."""
        with patch("app.requests.get") as mock_get:
            mock_get.side_effect = requests.exceptions.ConnectionError

            with pytest.raises(requests.exceptions.ConnectionError):
                buscar_cotacao("USD-BRL")

    def test_timeout_levanta_excecao(self):
        """Deve propagar Timeout quando a requisição demora demais."""
        with patch("app.requests.get") as mock_get:
            mock_get.side_effect = requests.exceptions.Timeout

            with pytest.raises(requests.exceptions.Timeout):
                buscar_cotacao("USD-BRL")

    def test_http_error_levanta_excecao(self):
        """Deve propagar HTTPError em caso de resposta de erro (4xx/5xx)."""
        with patch("app.requests.get") as mock_get:
            mock_resp = MagicMock()
            mock_resp.raise_for_status.side_effect = requests.exceptions.HTTPError("404")
            mock_get.return_value = mock_resp

            with pytest.raises(requests.exceptions.HTTPError):
                buscar_cotacao("USD-BRL")


# ──────────────────────────────────────────────
# Testes de Formatação
# ──────────────────────────────────────────────

class TestFormatarCotacao:
    """Testa a formatação dos dados retornados pela API."""

    def test_saida_contem_valores_de_bid_e_ask(self):
        dados = MOCK_RESPONSE["USDBRL"]
        saida = formatar_cotacao(dados, "Dólar → Real")
        assert "5.1500" in saida
        assert "5.1600" in saida

    def test_saida_contem_variacao(self):
        dados = MOCK_RESPONSE["USDBRL"]
        saida = formatar_cotacao(dados, "Dólar → Real")
        assert "1.00%" in saida

    def test_saida_contem_nome_da_moeda(self):
        dados = MOCK_RESPONSE["USDBRL"]
        saida = formatar_cotacao(dados, "Dólar → Real")
        assert "Dólar Americano" in saida

    def test_variacao_negativa_exibe_sinal_correto(self):
        dados = {**MOCK_RESPONSE["USDBRL"], "pctChange": "-2.50"}
        saida = formatar_cotacao(dados, "Dólar → Real")
        assert "-2.50%" in saida
        assert "📉" in saida

    def test_variacao_positiva_exibe_sinal_correto(self):
        dados = MOCK_RESPONSE["USDBRL"]
        saida = formatar_cotacao(dados, "Dólar → Real")
        assert "📈" in saida


# ──────────────────────────────────────────────
# Teste de Integração Real (opcional, marcado)
# ──────────────────────────────────────────────

@pytest.mark.integration
def test_integracao_real_api_usd_brl():
    """
    Teste de integração real: faz uma requisição HTTP de verdade.
    Execute com: pytest -m integration
    Requer conexão com a internet.
    """
    resultado = buscar_cotacao("USD-BRL")
    assert "bid" in resultado
    assert "ask" in resultado
    assert float(resultado["bid"]) > 0


# ──────────────────────────────────────────────
# Testes de Configuração do Projeto
# ──────────────────────────────────────────────

class TestConfiguracaoProjeto:
    """Garante que o dicionário de moedas está correto."""

    def test_moedas_disponiveis_nao_esta_vazio(self):
        assert len(MOEDAS_DISPONIVEIS) > 0

    def test_todas_as_entradas_tem_par_e_descricao(self):
        for chave, valor in MOEDAS_DISPONIVEIS.items():
            assert isinstance(chave, str)
            assert isinstance(valor, tuple)
            assert len(valor) == 2
            par, descricao = valor
            assert "-" in par
            assert len(descricao) > 0
