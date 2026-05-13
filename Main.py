from tkinter import *
from time import strftime
#cria a interface grafica
janela = Tk()
janela.title("Relogio digital")
#constroi os elementos dentro da tela
rotulo_relogio = Label(
    janela,
    font=("Arial",150,"bold"),
    background = "black",
    foreground ="white"
)
#adiciona os elementos no centro
rotulo_relogio.pack(anchor = "center")
#cria uma função para atualizar a cada milisegundo
def atualizar_relogio():
    horario_atual = strftime("%H:%M:%S %p")
    rotulo_relogio.config(text=horario_atual)
    rotulo_relogio.after(1000,atualizar_relogio)
#chama a função de atualização
atualizar_relogio()
#cria um looping para que a tela permaneça aberta
janela.mainloop()
