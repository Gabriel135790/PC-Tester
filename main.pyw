import customtkinter as ctk
import os
import time
from tkinter import messagebox

if not os.path.exists(rf'C:\\Windows\\Fonts\\'):
    os.system('copy "ArchivoBlack-Regular.ttf" "C:\\Windows\\Fonts\\"')
    


ctk.set_appearance_mode('dark')

rep = ''
app = ctk.CTk()

def testar(loops=None):
    rep = 0
    if loops == None or loops == '' or not loops.isnumeric():
        loop = 10000
    else:
        loop = int(loops)
    
    start = time.time()
    for _ in range(loop):
        rep =+ 1
        print(rep)
    end = time.time()
    tempo = end - start
    tempo_normalizado = tempo * (10000 / loop)

    if loop <= 6387:
        messagebox.showwarning('Número Instável', 'Por Favor, Coloque números maiores que 6387 para resultados mais precisos')
    elif tempo_normalizado >= 0.15:
        messagebox.showinfo('Muito Ruim', f'Até uma Batata é mais rápido que isso! Tempo: {tempo}')
    elif tempo_normalizado >= 0.008:
        messagebox.showinfo('Médio', f'O seu computador é + ou - Tempo: {tempo}')
    elif tempo_normalizado >= 0.0004:
        messagebox.showinfo('Rápido', f'O seu computador é bem rápido! Tempo: {tempo}')
    else:
        messagebox.showinfo('Muito Rápido', f'O seu computador é mais rápido do que a NASA! Tempo: {tempo}')
      
    
app.geometry('400x300')
app.title('Teste de Desempenho')
label = ctk.CTkLabel(app, text='Bem-Vindo(a) ao Teste de Desempenho!', font=('Archivo Black', 20), anchor='center')
entry = ctk.CTkEntry(app, placeholder_text='Loops (deixe vazio para padrão):', width=220, font=('Archivo Black', 14))
button = ctk.CTkButton(app, text='Começar', command=lambda: testar(entry.get()), width=170, height= 50, font=('Archivo Black', 16))
label.pack(pady=10)
entry.pack(pady=40)
button.pack()
app.mainloop()

