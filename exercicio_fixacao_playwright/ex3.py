import pandas as pd
from datetime import datetime
from playwright.sync_api import sync_playwright

dict1 = (
    {'Nome': 'Gustavo', 'Senha': 'S42ax65', 'Descricao': 'disnaidnsoa', 'Qt_imoveis': 'One', 'Cidade': 'San Francisco', 'Data': '20/12/2006'},
    {'Nome': 'Carlos', 'Senha': '1878', 'Descricao': 'disnaidnsoa', 'Qt_imoveis': 'Two', 'Cidade': 'New York', 'Data': '20/12/2006'},
    {'Nome': 'Guilherme', 'Senha': '5564', 'Descricao': 'disnaidnsoa', 'Qt_imoveis': 'Three', 'Cidade': 'Seattle', 'Data': '20/12/2006'},
    {'Nome': 'Guilherme', 'Senha': '5564', 'Descricao': 'disnaidnsoa', 'Qt_imoveis': 'Three', 'Cidade': 'Seattle', 'Data': '20/12/2006'},
    {'Nome': 'Guilherme', 'Senha': '5564', 'Descricao': 'disnaidnsoa', 'Qt_imoveis': 'Three', 'Cidade': 'Seattle', 'Data': '20/12/2006'},
    {'Nome': 'Marcos', 'Senha': '5564', 'Descricao': 'disnaidnsoa', 'Qt_imoveis': 'Three', 'Cidade': 'Seattle', 'Data': '20/12/2006'},
    {'Nome': 'Guilherme', 'Senha': '5564', 'Descricao': 'disnaidnsoa', 'Qt_imoveis': 'Three', 'Cidade': 'Seattle', 'Data': '20/12/2006'},
    {'Nome': 'Guilherme', 'Senha': '5564', 'Descricao': 'disnaidnsoa', 'Qt_imoveis': 'Three', 'Cidade': 'Seattle', 'Data': '20/12/2006'},
    {'Nome': 'Guilherme', 'Senha': '5564', 'Descricao': 'disnaidnsoa', 'Qt_imoveis': 'Three', 'Cidade': 'Seattle', 'Data': '20/12/2006'},
    {'Nome': 'Guilherme', 'Senha': '5564', 'Descricao': 'disnaidnsoa', 'Qt_imoveis': 'Three', 'Cidade': 'Seattle', 'Data': '20/12/2006'},
)
df = pd.DataFrame(dict1).reset_index()
PATH_OUT = 'relatorio.txt'

URL = 'https://www.selenium.dev/selenium/web/web-form.html'

def main(headless):
    resultados = []
    status = ''

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless, slow_mo=100)
        content = browser.new_context()
        page = content.new_page()

        for index, row in df.iterrows():
            page.goto(URL, wait_until='networkidle')

            page.fill('//*[@id="my-text-id"]', row['Nome'])
            page.get_by_label('password').fill(row['Senha'])
            page.get_by_label('Textarea').fill(row['Descricao'])
            select_dropdown = page.locator('[name=my-select]')
            select_dropdown.select_option(row['Qt_imoveis'])
            page.locator('[name=my-datalist]').fill(row['Cidade'])
            page.locator('[name=my-date]').fill(row['Data'])

            nome = f"form_{index}.png"
            page.screenshot(path=nome)

            page.get_by_text('submit').click()
            page.wait_for_load_state('domcontentloaded')

            mensagem = page.locator('#message').text_content()

            data = datetime.now().strftime("%Y/%m/%d %H:%M:%S")

            if mensagem == 'Received!':
                status = 'Sucesso'
                nome = f"form_preenchido_{index}.png"
                page.screenshot(path=nome)
                print(f"Sucesso | {data}")
            else:
                status = 'Falha'
                print(f"Falha | {data}")

            resultado = {
                'Nome_Pessoa': row['Nome'],
                "Status": status,
                "TimeStamp": data
            }

            resultados.append(resultado)

        browser.close()

    df_out = pd.DataFrame(resultados)
    df_out.to_csv(PATH_OUT, index=False)

if __name__ == '__main__':
    main(headless=False)
