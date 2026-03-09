from playwright.sync_api import sync_playwright

INPUT_URL = 'https://the-internet.herokuapp.com/inputs'

def main(headless):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless, slow_mo=100)
        content = browser.new_context()
        page = content.new_page()

        # Parte 1
        page.goto(INPUT_URL, wait_until='networkidle')

        page.locator('//*[@id="content"]/div/div/div/input').type('1000', delay=100)
        page.keyboard.press('Backspace'); page.keyboard.press('Backspace')
        page.keyboard.type('5')
        page.keyboard.press('Control+A')
        page.keyboard.type('9999')

        mensagem = page.get_by_role('input')
        print(mensagem)

if __name__ == '__main__':
    main(headless=False)
