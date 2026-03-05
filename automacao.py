# bibliotecas 
import pyautogui
import time
import pandas as pd

pyautogui.PAUSE = 1.5
pyautogui.FAILSAFE = True # parar minha automacao com o movimento do mouse
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login" # site criado para ambiente de teste

# passo 1: entrar no sistema da empresa
pyautogui.press("win")
pyautogui.write("edge") 
pyautogui.press("enter") 
pyautogui.write(link)
pyautogui.press("enter")
pyautogui.click(x=445, y=371)
pyautogui.hotkey("win", "up")
#fazer uma pausa maior pro site carregar
time.sleep(2)
# passo 2: fazer login
pyautogui.click(x=409, y=360)
pyautogui.write("username@gmail.com")
pyautogui.press("tab")
pyautogui.write("@senha")
pyautogui.press("tab")  
pyautogui.press("enter")

time.sleep(1)
pyautogui.click(x=1030, y=304) # determinar posicao do mouse na tela
# passo 3: abrir a base de dados
tabela = pd.read_csv("produtos.csv",encoding="utf-8-sig")
print(tabela)
# passo 4: cadastrar um produto
for linha in tabela.index: # cadastro para cada linha dentro da tabela
    #codigo
    pyautogui.click(x=405, y=244)
    codigo = str(tabela.loc[linha,"codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")
    #marca
    marca = str(tabela.loc[linha,"marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")
    #tipo
    tipo = str(tabela.loc[linha,"tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")
    #categoria
    categoria = str(tabela.loc[linha,"categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")
    #preco unitario
    preco = str(tabela.loc[linha,"preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")
    #custo
    custo = str(tabela.loc[linha,"custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")
    #obs
    obs = str(tabela.loc[linha,"obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab")

    pyautogui.press("enter")

    # voltar para o inicio da tela
    pyautogui.scroll(5000)











