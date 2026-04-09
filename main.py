from tkinter import *

def milhas_para_quiômetros():
    milhas = float(entrada_milhas.get())
    km = milhas * 1.609
    resultado_quilometro_texto.config(text=f"{km}")

# Criação de objetos
window = Tk()
window.title("Conversor de milhas para quilômetros")
window.config(padx=20, pady=20)

entrada_milhas = Entry(width=7)

texto_milhas = Label(text="Milhas")

é_igual_a_milhas = Label(text="É igual a")

resultado_quilometro_texto = Label(text="0")

unidade_quilômetro = Label(text="Km")

botão_cálculo = Button(text="Calcular", command=milhas_para_quiômetros)

# Posicionamento dos objetos
entrada_milhas.grid(column=1, row= 0)

texto_milhas.grid(column=2, row= 0)

é_igual_a_milhas.grid(column=0, row= 1)

resultado_quilometro_texto.grid(column=1, row= 1)

unidade_quilômetro.grid(column=2, row= 1)

botão_cálculo.grid(column=1, row= 2)

window.mainloop()