import tkinter as tk
from tkinter import messagebox, ttk
import quiz  
from tela_inicial import exibir_tela_inicial

# Variáveis globais
janela = None
entrada_nome = None

def limpar_janela():
    """Remove todos os widgets da janela"""
    try:
        for widget in janela.winfo_children():
            widget.destroy()
    except Exception as e:
        print(f"Erro ao limpar janela: {e}")

def mostrar_mensagem(msg, tipo="info"):
    """Exibe mensagem de informação, erro ou aviso"""
    try:
        if tipo == "error":
            messagebox.showerror("Quiz.py - Erro", msg)
        elif tipo == "warning":
            messagebox.showwarning("Quiz.py - Aviso", msg)
        else:
            messagebox.showinfo("Quiz.py", msg)
    except:
        print(f"Mensagem: {msg}")

def tela_login():
    """Tela de login para inserir nome do jogador"""
    global entrada_nome
    try:
        limpar_janela()
        
        # Frame principal com gradiente
        quadro = tk.Frame(janela, bg="#34495e")
        quadro.pack(expand=True, fill="both")
        
        # Canvas para background
        canvas = tk.Canvas(quadro, bg="#34495e", highlightthickness=0)
        canvas.pack(expand=True, fill="both")
        
        # Criar gradiente de fundo
        width = janela.winfo_screenwidth()
        height = janela.winfo_screenheight()
        for i in range(height):
            color = "#{:02x}{:02x}{:02x}".format(
                int(52 + (i/height)*30),
                int(73 + (i/height)*30),
                int(94 + (i/height)*30)
            )
            canvas.create_line(0, i, width, i, fill=color)
        
        # Conteúdo central
        frame_conteudo = tk.Frame(canvas, bg="white", relief="raised", bd=2)
        frame_conteudo.place(relx=0.5, rely=0.5, anchor="center", width=400, height=300)
        
        tk.Label(frame_conteudo, text="🎮 Quiz.py", font=("Arial", 24, "bold"),
                 bg="white", fg="#2c3e50").pack(pady=20)
        
        tk.Label(frame_conteudo, text="Digite seu nome:", font=("Arial", 12),
                 bg="white", fg="#7f8c8d").pack(pady=5)
        
        entrada_nome = ttk.Entry(frame_conteudo, font=("Arial", 14), width=20)
        entrada_nome.pack(pady=10, ipady=5)
        entrada_nome.focus_set()
        
        # Botão com estilo moderno
        style = ttk.Style()
        style.configure('Accent.TButton', font=('Arial', 12, 'bold'),
                       padding=10, background='#27ae60', foreground='white')
        
        ttk.Button(frame_conteudo, text="🎯 Iniciar Quiz", style='Accent.TButton',
                  command=tela_niveis).pack(pady=20)
        
        # Bind Enter para iniciar
        entrada_nome.bind("<Return>", lambda e: tela_niveis())
        
    except Exception as e:
        mostrar_mensagem(f"Erro ao carregar tela de login: {e}", "error")

def tela_niveis():
    """Tela de seleção de nível de dificuldade"""
    try:
        limpar_janela()
        
        quadro = tk.Frame(janela, bg="#ecf0f1")
        quadro.pack(expand=True, fill="both")
        
        tk.Label(quadro, text="🎚️ Escolha o Nível", font=("Arial", 28, "bold"),
                 bg="#ecf0f1", fg="#2c3e50").pack(pady=(50, 30))
        
        tk.Label(quadro, text="Selecione a dificuldade do quiz:", font=("Arial", 14),
                 bg="#ecf0f1", fg="#7f8c8d").pack(pady=(0, 40))
        
        # Frame para os botões de nível
        frame_botoes = tk.Frame(quadro, bg="#ecf0f1")
        frame_botoes.pack(pady=20)
        
        niveis = {
            "Fácil": {"nivel": "facil", "cor": "#27ae60", "desc": "Para iniciantes"},
            "Médio": {"nivel": "medio", "cor": "#f39c12", "desc": "Conhecimento intermediário"},
            "Difícil": {"nivel": "dificil", "cor": "#e74c3c", "desc": "Desafio para experts"}
        }
        
        for nome, info in niveis.items():
            frame_nivel = tk.Frame(frame_botoes, bg=info["cor"], relief="raised", bd=2)
            frame_nivel.pack(pady=15, padx=50, fill="x")
            
            tk.Label(frame_nivel, text=nome, font=("Arial", 16, "bold"),
                    bg=info["cor"], fg="white").pack(pady=(10, 5))
            
            tk.Label(frame_nivel, text=info["desc"], font=("Arial", 10),
                    bg=info["cor"], fg="white").pack(pady=(0, 10))
            
            btn = ttk.Button(frame_nivel, text="Selecionar",
                           command=lambda n=info["nivel"]: iniciar_quiz(n))
            btn.pack(pady=(0, 10))
            
            # Estilizar botão
            btn.configure(style=f"{nome}.TButton")
        
    except Exception as e:
        mostrar_mensagem(f"Erro ao carregar tela de níveis: {e}", "error")
        tela_login()

def tela_ranking(nivel, pontos):
    """Tela de resultados e ranking"""
    try:
        limpar_janela()
        
        quadro = tk.Frame(janela, bg="#ecf0f1")
        quadro.pack(expand=True, fill="both")
        
        # Header
        tk.Label(quadro, text="🏆 Resultados", font=("Arial", 28, "bold"),
                 bg="#ecf0f1", fg="#2c3e50").pack(pady=(40, 10))
        
        tk.Label(quadro, text=f"Nível: {nivel.upper()}", font=("Arial", 16),
                 bg="#ecf0f1", fg="#7f8c8d").pack(pady=(0, 20))
        
        # Pontuação do jogador
        frame_pontos = tk.Frame(quadro, bg="#3498db", relief="raised", bd=2)
        frame_pontos.pack(pady=20, padx=100, fill="x")
        
        tk.Label(frame_pontos, text="Sua Pontuação", font=("Arial", 14),
                 bg="#3498db", fg="white").pack(pady=(10, 5))
        
        tk.Label(frame_pontos, text=str(pontos), font=("Arial", 32, "bold"),
                 bg="#3498db", fg="white").pack(pady=(5, 15))
        
        # Ranking
        tk.Label(quadro, text="🏅 Top 3", font=("Arial", 20, "bold"),
                 bg="#ecf0f1", fg="#2c3e50").pack(pady=(30, 15))
        
        ranking = quiz.carregar_ranking(nivel)
        
        if not ranking:
            tk.Label(quadro, text="Nenhum registro ainda... seja o primeiro!",
                     font=("Arial", 14), bg="#ecf0f1", fg="#95a5a6").pack(pady=20)
        else:
            frame_ranking = tk.Frame(quadro, bg="#ecf0f1")
            frame_ranking.pack(pady=10)
            
            for pos, jogador in enumerate(ranking, start=1):
                cor = "#f1c40f" if pos == 1 else "#bdc3c7" if pos == 2 else "#e67e22" if pos == 3 else "#ecf0f1"
                
                frame_jogador = tk.Frame(frame_ranking, bg=cor, relief="sunken", bd=1)
                frame_jogador.pack(pady=5, padx=50, fill="x")
                
                tk.Label(frame_jogador, 
                         text=f"{pos}º - {jogador['nome']} ({jogador['pontos']} pontos)",
                         font=("Arial", 12, "bold" if pos == 1 else "normal"),
                         bg=cor, fg="#2c3e50").pack(pady=8)
        
        # Botões de ação
        frame_botoes = tk.Frame(quadro, bg="#ecf0f1")
        frame_botoes.pack(pady=40)
        
        ttk.Button(frame_botoes, text="🔄 Jogar Novamente", 
                  command=tela_niveis).pack(side="left", padx=10)
        
        ttk.Button(frame_botoes, text="🚪 Sair", 
                  command=janela.destroy).pack(side="left", padx=10)
        
    except Exception as e:
        mostrar_mensagem(f"Erro ao carregar ranking: {e}", "error")
        tela_niveis()

def iniciar_quiz(nivel):
    """Inicia o quiz do nível selecionado"""
    try:
        perguntas = quiz.carregar_perguntas(nivel)
        
        if not perguntas:
            mostrar_mensagem(f"Nenhuma pergunta encontrada para o nível {nivel}.", "warning")
            tela_niveis()
            return

        def fim_quiz(pontos):
            """Callback quando o quiz termina"""
            nome = entrada_nome.get().strip() if entrada_nome else "Jogador"
            if not nome:
                nome = "Anônimo"
                
            if quiz.salvar_ranking(nome, pontos, nivel):
                print(f"Pontuação de {nome} salva com sucesso!")
            else:
                mostrar_mensagem("Erro ao salvar pontuação no ranking.", "warning")
                
            tela_ranking(nivel, pontos)

        # Iniciar quiz gráfico
        quiz.jogar_quiz_interface(perguntas, nivel, janela, fim_quiz)
        
    except Exception as e:
        mostrar_mensagem(f"Erro ao iniciar quiz: {e}", "error")
        tela_niveis()

def iniciar_interface():
    """Função principal para iniciar a interface"""
    global janela
    
    try:
        # Configurar janela principal
        janela = tk.Tk()
        janela.title("Quiz.py - Teste seus Conhecimentos")
        janela.attributes("-fullscreen", True)
        janela.configure(bg="#FFFFFF")
        
        # Configurar temas e estilos
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar estilos para botões de nível
        for nivel, cor in [("Fácil", "#27ae60"), ("Médio", "#f39c12"), ("Difícil", "#e74c3c")]:
            style.configure(f"{nivel}.TButton", 
                           font=('Arial', 10, 'bold'),
                           padding=5,
                           background=cor,
                           foreground='white')
        
        # Bind Escape para sair do fullscreen
        janela.bind("<Escape>", lambda e: janela.attributes("-fullscreen", False))
        janela.bind("<F11>", lambda e: janela.attributes("-fullscreen", True))
        
        # Iniciar com tela inicial
        exibir_tela_inicial(janela, tela_login)
        
        # Centralizar janela
        janela.update_idletasks()
        width = janela.winfo_width()
        height = janela.winfo_height()
        x = (janela.winfo_screenwidth() // 2) - (width // 2)
        y = (janela.winfo_screenheight() // 2) - (height // 2)
        janela.geometry(f"{width}x{height}+{x}+{y}")
        
        janela.mainloop()
        
    except Exception as e:
        print(f"Erro fatal na interface: {e}")
        messagebox.showerror("Erro", f"Erro ao iniciar a interface: {e}")

# Ponto de entrada se executado diretamente
if __name__ == "__main__":
    iniciar_interface()