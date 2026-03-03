import pyautogui
import time
import webbrowser

# Abre o navegador no endereço do server
webbrowser.open_new('http://localhost:8000/')
# Aguarda abrir e clique na página quando abrir
time.sleep(5)
pyautogui.press('tab')
pyautogui.write('Gustavo Nunes de Oliveira', interval=0.2)
pyautogui.press('tab')
pyautogui.write('email@gmail.com', interval=0.2)
pyautogui.press('tab')
pyautogui.write('70372739296', interval=0.2)
pyautogui.press('tab')
pyautogui.write('92993106565', interval=0.2)
pyautogui.press('tab')
pyautogui.write('ndisianbi', interval=0.2)
pyautogui.press('tab')
pyautogui.write('Manaus', interval=0.2)
time.sleep(0.5)
pyautogui.press(['tab', 'enter', 'Down', 'enter', 'tab'])
pyautogui.write('12345678989', interval=0.2)
pyautogui.press(['tab', 'enter', 'Down', 'Down', 'Down', 'Down', 'enter', 'tab'])
pyautogui.write('Observação inserida')
time.sleep(0.5)
pyautogui.press(['tab', 'tab'])
pyautogui.press('space')
pyautogui.moveTo(700, 1000)