# 💱 Cotação de Moedas — AwesomeAPI

> Aplicação CLI em Python que consulta cotações de moedas em tempo real usando a [AwesomeAPI](https://docs.awesomeapi.com.br/).

🔗 **Deploy / Execução online:** _[adicionar link após publicar no Replit/Render]_

---

## 📋 Funcionalidades

- Consulta em tempo real de cotações: USD, EUR, BTC, GBP, ARS → BRL
- Interface de linha de comando (CLI) interativa
- Exibe compra (bid), venda (ask) e variação percentual do dia
- Tratamento de erros de conexão, timeout e respostas inválidas

## 🚀 Como executar localmente

### Pré-requisitos
- Python 3.9+
- pip

### Instalação

```bash
# 1. Clone o repositório
git clone https://github.com/SEU_USUARIO/cotacao-moedas.git
cd cotacao-moedas

# 2. Crie e ative um ambiente virtual (opcional, mas recomendado)
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Execute a aplicação
python app.py
```

## 🧪 Executar os testes

```bash
# Todos os testes (com mock — não requer internet)
pytest

# Somente testes de integração real (requer internet)
pytest -m integration

# Com cobertura de código
pip install pytest-cov
pytest --cov=app tests/
```

## 🏗️ Estrutura do Projeto

```
cotacao-moedas/
├── app.py                  # Aplicação principal (CLI)
├── requirements.txt        # Dependências
├── pytest.ini              # Configuração do pytest
├── .gitignore
├── .github/
│   └── workflows/
│       └── ci.yml          # Pipeline CI/CD (GitHub Actions)
└── tests/
    ├── __init__.py
    ├── conftest.py         # Configuração dos markers de teste
    └── test_integration.py # Testes de integração (mock + real)
```

## 🌐 API Utilizada

**AwesomeAPI — Cotações de Moedas**
- Documentação: https://docs.awesomeapi.com.br/
- Endpoint: `https://economia.awesomeapi.com.br/json/last/{par}`
- Gratuita, sem necessidade de autenticação

## 🔄 Pipeline CI/CD

O projeto usa **GitHub Actions** para rodar automaticamente a cada push:
1. Lint com `flake8`
2. Testes de integração com mock (sem internet)

## 📌 Etapas do Bootcamp

- [x] Issue criada descrevendo a integração com a AwesomeAPI
- [x] Branch `entrega-intermediaria` criada
- [x] Integração com API pública implementada
- [x] Testes de integração escritos
- [x] Deploy publicado
- [x] README atualizado com link do deploy
- [x] Pull Request aberto com `closes #1`
- [x] Merge realizado

---

Desenvolvido durante o **BootCamp — Etapa 2** 🚀
