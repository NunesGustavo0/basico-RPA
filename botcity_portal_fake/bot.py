import os
import time
from pathlib import Path
import base64
import pandas as pd

from botcity.web import WebBot, Browser, By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions  as ec

# Configurações
INDEX_HTML = Path(r"C:\\GustavoNunes\\RPA\\projetoBot\\portal_fake\\index.html")
CSV_PATH = Path(r"C:\GustavoNunes\RPA\projetoBot\cadastros_portal_fake_20.csv")
QTDE = 5
DELAY = 0.5

def carregar_usuarios(csv_path):
    df = pd.read_csv(csv_path, dtype=str)
    return df.to_dict(orient='records')

# Função para configurar o webbot da botcity
def iniciar_bot():
    bot = WebBot()
    bot.headless = False
    bot.browser = Browser.CHROME
    bot.driver_path = ChromeDriverManager().install()
    bot.start_browser()
    return bot

def abrir_portal(bot, url_portal):
    url = "file:///" + str(url_portal).replace("\\", "/")
    bot.browse(url)
    # Vamos utilizar o selenium para verificar dentro da arvore do DOM quando o botão de novo cadastro tiver sido carregado, se foi, é um sinal de que o portal foi carregado
    WebDriverWait(bot.driver, timeout=10).until(
        ec.presence_of_element_located((By.CSS_SELECTOR, "#btnNovo"))
    )

def zerar_base(bot):
    bot.find_element("#btnClearAll", By.CSS_SELECTOR).click()
    bot.driver.switch_to.alert.accept()
    time.sleep(DELAY)

def b_cadastrar_usuario(bot, usuario):
    bot.find_element("#btnNovo", By.CSS_SELECTOR).click()
    time.sleep(DELAY)
    for campo_id, coluna in [
        ("f_nome", "nome"),
        ("f_sobrenome", "sobrenome"),
        ("f_cpf", "cpf"),
        ("f_telefone", "telefone"),
        ("f_email", "email"),
        ("f_nascimento", "nascimento"),
        ("f_endereco", "endereco"),
        ("f_observacao", "observacao"),
    ]:
        el = bot.find_element(f"#{campo_id}", By.CSS_SELECTOR)
        el.clear()
        el.send_keys(str(usuario[coluna]))

    Select(bot.find_element("#f_status", By.CSS_SELECTOR)).select_by_value(usuario['status'])
    bot.find_element('#btnSalvar', By.CSS_SELECTOR).click()
    time.sleep(DELAY)

def cadastrar_todos(bot, usuarios, qtd):
    lista = usuarios[:qtd] if qtd else usuarios
    total = len(lista)

    for i, usuario in enumerate(lista, start=1):
        print(f"{i}/{total} {usuario['nome']} {usuario['sobrenome']}")
        b_cadastrar_usuario(bot, usuario)

    print(f'Todos os {total} cadastros foram concluidos com sucesso')

def tirar_screenshot(bot, arquivo="evidencia.png"):
    result = bot.driver.execute_cdp_cmd("Page.captureScreenshot", {
        "format": "png",
        "captureBeyondViewport": True
    })

    with open(arquivo, "wb") as f:
        f.write(base64.b64decode(result['data']))

    print(f"Screenchot Salvo em {arquivo}")

def main():
    # 1. Carregar o csv
    usuarios = carregar_usuarios(CSV_PATH)
    # 2. Iniciar bot
    bot = iniciar_bot()
    # 3. Abrir portal
    try:
        abrir_portal(bot, INDEX_HTML)
        # 4. Zerar o banco de dados
        zerar_base(bot)
        # 5. Cadastrar todos os usuarios
        cadastrar_todos(bot, usuarios, qtd=QTDE)
        # 6. Tirar um evidencia com o printScreen
        tirar_screenshot(bot)
        time.sleep(3) # fechar o navegador
    finally:
        # 7. Fechar o navegador
        bot.stop_browser()

if __name__ == "__main__":
    main()