import time
from pathlib import Path
from datetime import datetime
import pyautogui as pag
import pygetwindow as gw
import subprocess

# Segurança: mover o mouse para o canto superior esquerdo aborta
pag.FAILSAFE = True
pag.PAUSE = 0.2

print("Começando em 3 segundos...")
time.sleep(3)

# Abrir notepad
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

# escrevendo mensagem
agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
mensagem = f"Exercicio de fixação rpa 2 Windows + PyAutoGui feito {agora}\n"
pag.write(mensagem, interval=0.01)
time.sleep(0.3)

# Salvar a prova que mensagem foi escrita
pag.screenshot('tela.png')
time.sleep(2)

# Salvar no Documents do usuário
desktop = Path.home() / "Documents"
stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
arquivo_txt = desktop / f"caso_rpa_notepad_{stamp}.txt"

pag.hotkey("ctrl", "s")
time.sleep(1.0)

# digita o caminho completo e confirma
pag.write(str(arquivo_txt))
time.sleep(0.2)
pag.press("enter")
time.sleep(1.0)

# Fechar Bloco de Notas
pag.hotkey("alt", "f4")
pag.hotkey("ctrl", "w")
time.sleep(0.3)

print("Concluído.")
print("Arquivo TXT:", arquivo_txt)
