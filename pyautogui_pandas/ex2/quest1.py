import pyautogui as pag
import pandas as pd
import pyperclip
import time
import subprocess

PAUSA = 0.5
RELATORIO_SAIDA = "relatorio_pedidos.xlsx"

def abrir_calculadora():
    subprocess.Popen(['calc'])
    time.sleep(2)

def fechar_calculadora():
    pag.hotkey("alt", "f4")
    time.sleep(0.5)

def calc_total(qtd, preco):
    abrir_calculadora()
    pag.typewrite(str(qtd), interval=0.05)
    pag.press('*')
    pag.typewrite(str(preco), interval=0.05)
    pag.press('=')
    time.sleep(PAUSA)
    pag.hotkey("ctrl", "c")
    time.sleep(0.3)
    fechar_calculadora()

    valor = pyperclip.paste()
    return float(valor.replace(',', '.'))

def processar_pedidos(pedido_id, produto, qtd, preco_unidade, desconto):
    total_bruto = calc_total(qtd, preco_unidade)
    valor_desconto = round(total_bruto * (desconto / 100), 2)
    total_liquido = round(total_bruto - valor_desconto, 2)
    status = "Aprovado" if total_liquido <= 20000 else "Revisao"
    categoria = ''
    if total_liquido <= 1000:
        categoria = 'Pequeno'
    elif total_liquido >= 1001 and total_liquido <= 20000:
        categoria = 'Medio'
    elif total_liquido > 20000:
        categoria = 'Grande'

    return {
        'ID_Pedido' : pedido_id,
        'Produto' : produto,
        'Quantidade'  : qtd,
        'Preco_unitario' : preco_unidade,
        'Desconto_%' : desconto,
        'Total_Bruto' : total_bruto,
        'Total_Liquido' : total_liquido,
        'Status' : status,
        'Categoria' : categoria
    }

def exportar_relatorio(resultados, saida):
    df_out = pd.DataFrame(resultados)


    soma_liquido = df_out.groupby('Status', dropna=True)['Total_Liquido'].agg('sum')
    df_out.to_excel(saida, index=False)

    print(f"Soma dos liquidos: {soma_liquido}")


dados = [
    {'ID_Pedido  ': 'P001', '  Produto ': 'Notebook', 'Quantidade': 3, 'Preco_unitario': 2500, 'Desconto_%': 10},
    {'ID_Pedido  ': 'P002', '  Produto ': 'Monitor', 'Quantidade': 1, 'Preco_unitario': 1300, 'Desconto_%': 8},
    {'ID_Pedido  ': 'P003', '  Produto ': 'Teclado', 'Quantidade': 4, 'Preco_unitario': 5640, 'Desconto_%': 5},
    {'ID_Pedido  ': 'P004', '  Produto ': 'Mouse', 'Quantidade': 2, 'Preco_unitario': 1999, 'Desconto_%': 12},
    {'ID_Pedido  ': 'P005', '  Produto ': 'Notebook', 'Quantidade': 8, 'Preco_unitario': 2500, 'Desconto_%': 0},
]

df = pd.DataFrame(dados)
df.columns = df.columns.str.strip()

resultados = []

for _, row in df.iterrows():
    resultado = processar_pedidos(
        pedido_id = row['ID_Pedido'],
        produto = str(row['Produto']),
        qtd = int(row['Quantidade']),
        preco_unidade = float(row['Preco_unitario']),
        desconto = float(row.get("Desconto_%", 0))
    )

    resultados.append(resultado)

exportar_relatorio(resultados, RELATORIO_SAIDA)