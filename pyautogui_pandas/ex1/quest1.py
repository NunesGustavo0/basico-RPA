import pyautogui as pag
import pygetwindow as gw
from datetime import datetime
import pandas as pd
import time
import os
import subprocess

PASTA_ATUAL = os.getcwd()
PLANILHA_ENTRADA = "clientes.xlsx"
PLANILHA_SAIDA = "clientes_processados.xlsx"
INTERVALO = 0.5

def ler_planilha(caminho):
    return pd.read_excel(caminho)

def abrir_bloco_de_notas():
    subprocess.Popen(['notepad.exe'])

    titulos_possiveis = ['Bloco de Notas', 'Notepad']
    print('Aguardando o Notepad abrir... ')
    while True:
        notepad_aberto = any(gw.getWindowsWithTitle(t)
            for t in titulos_possiveis)
        if notepad_aberto:
            print('Notepad está aberto. Saindo do bot.')
            break
        time.sleep(0.5)

def digitar_dados(nome, email, cargo, telefone):
    pag.typewrite(f"Nome: {nome}", interval=0.03)
    pag.press("enter")
    pag.typewrite(f"Email: {email}", interval=0.03)
    pag.press("enter")
    pag.typewrite(f"Cargo: {cargo}", interval=0.03)
    pag.press("enter")
    pag.typewrite(f"Telefone: {telefone}", interval=0.03)
    pag.press("enter")

def data_atual():
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def salvar_e_fechar():
    pag.hotkey('ctrl', 's')
    time.sleep(INTERVALO)
    stamp = data_atual()
    caminho = os.path.join(PASTA_ATUAL, f"PyAutoGUI-Pandas-{stamp}.txt")
    pag.typewrite(caminho, interval=0.03)
    pag.press("enter")
    time.sleep(INTERVALO)
    pag.hotkey("alt", "f4")
    time.sleep(INTERVALO)

def exportar_relatorio(resultados, caminho):
    df_saida = pd.DataFrame(resultados)
    df_saida.to_excel(caminho, index=False)
    print(f"\nRelatório salvo em {caminho}")


df = ler_planilha(PLANILHA_ENTRADA)

resultados = []
abrir_bloco_de_notas()

for index, row in df.iterrows():
    nome = str(row['Nome'])
    email = str(row['Email'])
    cargo = str(row['Cargo'])
    telefone = str(row['Telefone'])
        
    digitar_dados(nome, email, cargo, telefone)
    data_hora = data_atual()

    resultados.append({
        "Id": index + 1,
        "Nome": nome,
        "Email": email,
        "Cargo": cargo,
        "Telefone": telefone,
        "Data_hora": data_hora
    })
    print(f"[OK] Linha {index + 1}: {nome}")

salvar_e_fechar()
exportar_relatorio(resultados, PLANILHA_SAIDA)