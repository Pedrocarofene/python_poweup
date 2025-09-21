#fazer um projeto de automação para acessar uma musica no youtube SIMPLES (basico do basico)
#Passo 1 - instalar biblioteca
import pyautogui
import time

#delay de 1 sec para nao ter erros 
pyautogui.PAUSE = (1) 


#Passo 2 - abrir o chrome
pyautogui.press("win")
pyautogui.write("Chrome")
pyautogui.press("enter")

#Passo 3 - abrir youtube
pyautogui.write("youtube.com")
pyautogui.press("enter")

#delay de 3 sec caso a net esteja lenta para abrir o site
time.sleep(3)


#Passo 4 - colocar a musica na barra de pesquisa e roda-la
 #clicar na barra de pesquisa (o click depende da resolução do monitor, no caso a minha e 1920x1080p)
pyautogui.click(x=700, y=144)

pyautogui.write("imagine Dragons Beliver")
pyautogui.press("enter")
pyautogui.click(x=796, y=389)

#coloquei pra fechar 30 segundos depois para caso ouver um anuncio no começo do video.
time.sleep(246) 

#Passo 5 -fechar o chrome
pyautogui.hotkey("alt","f4")

