import pyautogui
import time
import webbrowser

# Abre o navegador no endereço do server
webbrowser.open_new('http://localhost:8000/')
# Aguarda abrir e clique na página quando abrir
time.sleep(5)
# Navega até o botão pop-up
pyautogui.press(['tab', 'tab', 'tab', 'tab', 'tab', 'tab', 'tab', 'tab', 'tab', 'tab', 'tab', 'tab', 'tab', 'enter'])
time.sleep(2)
# Insere no campos do pop-up
pyautogui.write('pop-up campo 01', interval=0.2)
pyautogui.press('tab')
pyautogui.write('pop-up campo 02', interval=0.2)
pyautogui.press('tab')
pyautogui.write('pop-up descricao', interval=0.2)
# Retorna até o botão fechar do pop-up
time.sleep(2)
with pyautogui.hold('shift'):
    pyautogui.press(['tab', 'tab', 'tab'])
time.sleep(2)
pyautogui.press('enter')
# Movendo curso para compo observação
pyautogui.moveTo(700, 1000)