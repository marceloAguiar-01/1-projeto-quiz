import tkinter as tk
from tkinter import ttk

def exibir_tela_inicial(janela, ao_continuar):
    """Exibe a tela inicial com a imagem de fundo e botão Continuar"""
    for widget in janela.winfo_children():
        widget.destroy()

    quadro = tk.Frame(janela, bg="#2c3e50")
    quadro.pack(expand=True, fill="both")

    try:
        img_fundo = tk.PhotoImage(file="tela_inicial.png")
        rotulo = tk.Label(quadro, image=img_fundo)
        rotulo.image = img_fundo
        rotulo.pack(expand=True, fill="both")
    except Exception as e:
        # Fallback: tela inicial com gradiente e texto
        canvas = tk.Canvas(quadro, bg="#2c3e50", highlightthickness=0)
        canvas.pack(expand=True, fill="both")
        
        # Criar gradiente
        width = janela.winfo_screenwidth()
        height = janela.winfo_screenheight()
        for i in range(height):
            color = "#{:02x}{:02x}{:02x}".format(
                int(44 + (i/height)*50),
                int(62 + (i/height)*50),
                int(80 + (i/height)*50)
            )
            canvas.create_line(0, i, width, i, fill=color)
        
        # Texto principal
        canvas.create_text(width//2, height//3, text="QUIZ.PY", 
                          font=("Arial", 48, "bold"), fill="white")
        canvas.create_text(width//2, height//2, text="Teste seus conhecimentos em TI", 
                          font=("Arial", 20), fill="#ecf0f1")
        
        rotulo = tk.Label(quadro)  # placeholder

    # Botão Continuar com estilo moderno
    style = ttk.Style()
    style.configure('Modern.TButton', 
                   font=('Arial', 16, 'bold'),
                   padding=10,
                   background='#27ae60',
                   foreground='white')
    
    botao = ttk.Button(quadro, text="▶ Continuar", style='Modern.TButton',
                      command=ao_continuar)
    botao.place(relx=0.5, rely=0.85, anchor="center")