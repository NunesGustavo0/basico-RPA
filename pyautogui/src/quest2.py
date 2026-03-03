import pyautogui
import time
import webbrowser

# Abre o navegador no endereço do server
webbrowser.open_new('http://localhost:8000/')
# Aguarda abrir e clique na página quando abrir
time.sleep(5)
# Insere campo nome e email
pyautogui.press('tab')
pyautogui.write('Gustavo Nunes de Oliveria')
pyautogui.press('tab')
pyautogui.write('email@gmail.com')
# Seleciona e copia campo email
pyautogui.hotkey('ctrl', 'a')
pyautogui.hotkey('ctrl', 'c')
# Navega até observação e cola email
pyautogui.press(['tab', 'tab', 'tab', 'tab', 'tab', 'tab', 'tab', 'tab'])
time.sleep(1)
pyautogui.hotkey('ctrl', 'v')