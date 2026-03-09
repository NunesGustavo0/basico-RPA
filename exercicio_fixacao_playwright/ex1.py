import time
from playwright.sync_api import sync_playwright


LOGIN_URL = 'https://the-internet.herokuapp.com/login'
CHECKBOX_URL = 'https://the-internet.herokuapp.com/checkboxes'
USER = 'tomsmith'
PASSWORD = 'SuperSecretPassword!'
NAME_PAGE = 'print.png'

def pegar_mensagem(page):
    return page.locator('//*[@id="flash"]').text_content()

def logar_usuario(page):
    page.fill('//*[@id="username"]', USER)
    page.fill('//*[@id="password"]', PASSWORD)
    page.click('//*[@id="login"]/button/i')
    page.wait_for_load_state('networkidle')

def imprimri_estado_checkbox(page):
    checkbox1 = page.get_by_role('checkbox').first.is_checked()
    checkbox2 = page.get_by_role('checkbox').nth(1).is_checked()
    print(f"Checkbox 1: {checkbox1}\nCheckbox 2: {checkbox2}")

def inverter_checkbox(page):
    page.click('//*[@id="checkboxes"]/input[1]')# checkbox 1
    page.click('//*[@id="checkboxes"]/input[2]')# checkbox 2

def main(headless):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        content = browser.new_context()
        page = content.new_page()
        # Login
        page.goto(LOGIN_URL, wait_until='networkidle')
        logar_usuario(page)
        mensagem = pegar_mensagem(page)
        print(f"Mensagem da notificação: {mensagem}")
        
        # Checkbox
        page.goto(CHECKBOX_URL, wait_until='networkidle')
        imprimri_estado_checkbox(page)
        inverter_checkbox(page)
        imprimri_estado_checkbox(page)
        page.screenshot(path=NAME_PAGE)

        browser.close()

if __name__ == '__main__':
    main(headless=True)
