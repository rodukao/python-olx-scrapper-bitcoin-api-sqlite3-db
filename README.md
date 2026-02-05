# 🛒 OLX Scraper & Crypto Converter

Um pipeline de dados automatizado que extrai anúncios da OLX, realiza a conversão de preços para Bitcoin em tempo real e armazena os resultados de forma estruturada.

## 🚀 Funcionalidades
- **Web Scraping Inteligente:** Utiliza `undetected-chromedriver` para contornar proteções anti-bot.
- **Busca Dinâmica:** O usuário define o termo de busca via CLI.
- **Integração com API:** Consulta cotação atualizada do par BTC/BRL via CoinGecko.
- **Persistência de Dados:** Armazenamento em SQLite com registro de timestamp (`createdAt`).
- **Análise de Dados:** Exibição dos resultados formatados via Pandas DataFrame.

## 🛠️ Tecnologias
- [Python](https://www.python.org/)
- [Selenium](https://www.selenium.dev/) & [Undetected ChromeDriver](https://github.com/ultrafunkamsterdam/undetected-chromedriver)
- [Requests](https://requests.readthedocs.io/) (API Consumption)
- [SQLite3](https://www.sqlite.org/index.html) (Relational Database)
- [Pandas](https://pandas.pydata.org/) (Data Manipulation)

## 📋 Como executar
1. Clone o repositório:
git clone [https://github.com/seu-usuario/seu-repositorio.git](https://github.com/seu-usuario/seu-repositorio.git)

2. Instale as dependências:
pip install -r requirements.txt

3. Execute o script:
python main.py

Projeto desenvolvido para estudos de automação e integração de dados.
