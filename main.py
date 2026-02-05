import sqlite3
import requests
import pandas as pd
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from datetime import datetime

# buscar olx
produtos = []
busca = input("O que gostaria de buscar?\n")

uc.Chrome.__del__ = lambda self: None
driver = uc.Chrome(version_main=144)
url = f"https://www.olx.com.br/estado-mg?q={busca}"

try:
    driver.get(url)
    conteudo = driver.find_element(
        By.CLASS_NAME, "AdListing_adListContainer__ALQla")
    itens = conteudo.find_elements(By.TAG_NAME, "section")
    for item in itens[:5]:
        produto = {}
        produto["nome"] = item.find_element(By.TAG_NAME, "h2").text
        produto["preco"] = float(item.find_element(
            By.TAG_NAME, "h3").text.split(" ")[1].replace(",", ".").replace(".", ""))
        produtos.append(produto)

except Exception as e:
    print("Falha ao buscar produtos: ", e)

finally:
    driver.quit()

# buscar valor bitcoin
url_bitcoin = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=brl"
try:
    response = requests.get(url_bitcoin).json()
    valor_bitcoin = response['bitcoin']['brl']

    # calcula o valor dos produtos em bitcoin
    for produto in produtos:
        produto['preco_bitcoin'] = (produto['preco'] / valor_bitcoin)
except Exception as e:
    print("Falha ao retornar o valor do bitcoin: ", e)

# insere busca e preços no banco de dados
with sqlite3.connect("data.db") as conexao:
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS produtos (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT, preco REAL, preco_bitcoin REAL, createdAt TEXT)")
        query = "INSERT INTO produtos (nome, preco, preco_bitcoin, createdAt) VALUES (?, ?, ?, ?)"
        cursor.executemany(query, [(produto["nome"],
                           produto["preco"], produto["preco_bitcoin"], datetime.now().strftime('%Y-%m-%d %H:%M:%S')) for produto in produtos])
        conexao.commit()
        print(f"Sucesso! {len(produtos)} foram inseridos no banco de dados.")
        df = pd.read_sql_query("SELECT * FROM produtos", conexao)
        print(df)
    except Exception as e:
        print("Falha ao inserir dados no banco de dados: ", e)
