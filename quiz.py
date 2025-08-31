import json
import random
import tkinter as tk
import os

# Caminhos dos arquivos JSON e variáveis globais
ARQUIVO_PERGUNTAS = "perguntas.json"
ARQUIVO_RANKING = "ranking.json"
LETRAS_ALTERNATIVAS = "ABCD"

# ------------------ Funções de Banco de Dados (JSON) ------------------ #
def carregar_perguntas(nivel):
    """Carregar todas as perguntas de um nível com tratamento de erro robusto"""
    try:
        if not os.path.exists(ARQUIVO_PERGUNTAS):
            print(f"Arquivo {ARQUIVO_PERGUNTAS} não encontrado.")
            return []
            
        with open(ARQUIVO_PERGUNTAS, "r", encoding="utf-8") as f:
            todas_perguntas = json.load(f)
        
        perguntas_nivel = [p for p in todas_perguntas if p.get("nivel") == nivel]
        
        if not perguntas_nivel:
            print(f"Nenhuma pergunta encontrada para o nível {nivel}.")
            
        return perguntas_nivel
        
    except FileNotFoundError:
        print(f"Arquivo {ARQUIVO_PERGUNTAS} não encontrado.")
        return []
    except json.JSONDecodeError:
        print(f"Erro ao ler {ARQUIVO_PERGUNTAS} (formato inválido).")
        return []
    except Exception as e:
        print(f"Erro inesperado ao carregar perguntas: {e}")
        return []

def salvar_ranking(nome, pontos, nivel):
    """Salvar o resultado do jogador no ranking com tratamento robusto"""
    try:
        # Garantir que o nome não esteja vazio
        nome = nome.strip() or "Anônimo"
        
        # Carregar ranking existente ou criar novo
        if os.path.exists(ARQUIVO_RANKING):
            try:
                with open(ARQUIVO_RANKING, "r", encoding="utf-8") as f:
                    ranking = json.load(f)
                # Garantir que é uma lista
                if not isinstance(ranking, list):
                    ranking = []
            except (json.JSONDecodeError, UnicodeDecodeError):
                ranking = []
        else:
            ranking = []
        
        # Adicionar novo resultado
        ranking.append({
            "nome": nome, 
            "pontos": pontos, 
            "nivel": nivel
        })
        
        # Salvar backup do arquivo anterior
        if os.path.exists(ARQUIVO_RANKING):
            os.replace(ARQUIVO_RANKING, ARQUIVO_RANKING + ".backup")
        
        # Salvar novo arquivo
        with open(ARQUIVO_RANKING, "w", encoding="utf-8") as f:
            json.dump(ranking, f, indent=2, ensure_ascii=False)
            
        return True
        
    except Exception as e:
        print(f"Erro ao salvar ranking: {e}")
        # Tentar restaurar backup se possível
        try:
            if os.path.exists(ARQUIVO_RANKING + ".backup"):
                os.replace(ARQUIVO_RANKING + ".backup", ARQUIVO_RANKING)
        except:
            pass
        return False

def carregar_ranking(nivel):
    """Carregar ranking de um nível específico com tratamento robusto"""
    try:
        if not os.path.exists(ARQUIVO_RANKING):
            return []
            
        with open(ARQUIVO_RANKING, "r", encoding="utf-8") as f:
            ranking = json.load(f)
            
        if not isinstance(ranking, list):
            return []
            
        ranking_filtrado = [r for r in ranking if r.get("nivel") == nivel]
        ranking_ordenado = sorted(ranking_filtrado, key=lambda x: x.get("pontos", 0), reverse=True)
        
        return ranking_ordenado[:3]
        
    except Exception as e:
        print(f"Erro ao carregar ranking: {e}")
        return []

# ------------------ Funções do Jogo (Terminal) ------------------ #
def exibir_alternativas(alternativas):
    for i, (_, alternativa) in enumerate(alternativas):
        print(f"  {LETRAS_ALTERNATIVAS[i]}) {alternativa}")

def obter_resposta(qtd_alternativas):
    while True:
        resposta = input(f"Sua resposta ({', '.join(LETRAS_ALTERNATIVAS[:qtd_alternativas])}): ").strip().upper()
        if resposta in LETRAS_ALTERNATIVAS[:qtd_alternativas]:
            return LETRAS_ALTERNATIVAS.index(resposta)
        print("Entrada inválida, tente novamente.")

def jogar_quiz(perguntas, nivel):
    """Versão terminal do quiz"""
    print(f"\n=== NÍVEL {nivel.upper()} ===")
    random.shuffle(perguntas)
    pontos = 0

    for numero, pergunta in enumerate(perguntas, start=1):
        print(f"\nPergunta {numero}: {pergunta['pergunta']}")
        alternativas = list(enumerate(pergunta["alternativas"]))
        random.shuffle(alternativas)

        # Encontrar índice correto após embaralhar
        indice_correto_original = pergunta["correta"]
        indice_correto = None
        for novo_indice, (indice_original, alternativa) in enumerate(alternativas):
            if indice_original == indice_correto_original:
                indice_correto = novo_indice
                break

        if indice_correto is None:
            print("Erro: Alternativa correta não encontrada.")
            continue

        exibir_alternativas(alternativas)
        escolha = obter_resposta(len(alternativas))

        if escolha == indice_correto:
            print(" ✅ Correto!")
            pontos += 1
        else:
            resposta_correta = alternativas[indice_correto][1]
            print(f" ❌ Errado! Resposta correta: {resposta_correta}")
    
    return pontos

def main():
    """Fluxo principal do terminal"""
    print("=== QUIZ DE PERGUNTAS ===")
    print("Escolha um nível de dificuldade:")
    print("1) Fácil\n2) Médio\n3) Difícil")
    niveis = {"1": "facil", "2": "medio", "3": "dificil"}

    while True:
        escolha = input("Digite o número do nível: ").strip()
        nivel = niveis.get(escolha)
        if nivel:
            break
        print("Opção inválida, tente novamente.")

    perguntas = carregar_perguntas(nivel)
    if not perguntas:
        print(f"Nenhuma pergunta encontrada para o nível {nivel}.")
        return

    pontos = jogar_quiz(perguntas, nivel)
    print(f"\n=== FIM DO QUIZ ({nivel.upper()}) ===")
    print(f"Pontuação final: {pontos}/{len(perguntas)}")

    nome = input("Digite seu nome para salvar no ranking: ").strip()
    if salvar_ranking(nome, pontos, nivel):
        print("Pontuação salva com sucesso!")
    else:
        print("Erro ao salvar pontuação.")

    print(f"\n🏆 Top 3 - Nível {nivel.upper()}:")
    top3 = carregar_ranking(nivel)
    if top3:
        for posicao, jogador in enumerate(top3, start=1):
            print(f"{posicao}º - {jogador['nome']} ({jogador['pontos']} pontos)")
    else:
        print("Nenhum registro no ranking ainda.")

# ------------------ Função para Tkinter (Interface) ------------------ #
def jogar_quiz_interface(perguntas, nivel, janela, fim_quiz_callback):
    """
    Executa o quiz em modo gráfico (Tkinter).
    perguntas: lista de perguntas do nível
    nivel: string ("facil", "medio", "dificil")
    janela: janela principal do Tkinter
    fim_quiz_callback: função chamada no fim do quiz (recebe pontos)
    """
    if not perguntas:
        fim_quiz_callback(0)
        return

    random.shuffle(perguntas)
    pontos = {"valor": 0}
    indice = {"valor": 0}

    def mostrar_pergunta():
        for widget in janela.winfo_children():
            widget.destroy()

        if indice["valor"] >= len(perguntas):
            fim_quiz_callback(pontos["valor"])
            return

        pergunta_atual = perguntas[indice["valor"]]

        quadro = tk.Frame(janela, bg="#FFFFFF")
        quadro.pack(expand=True, fill="both")

        # Header com progresso
        tk.Label(quadro, text=f"Pergunta {indice['valor']+1}/{len(perguntas)} - Nível: {nivel.upper()}",
                 font=("Arial", 16, "bold"), bg="#FFFFFF", fg="#666").pack(pady=10)

        # Pergunta
        tk.Label(quadro, text=pergunta_atual["pergunta"],
                 font=("Arial", 20, "bold"), wraplength=800,
                 bg="#FFFFFF", fg="#2c3e50").pack(pady=30, padx=20)

        # Alternativas
        alternativas = list(enumerate(pergunta_atual["alternativas"]))
        random.shuffle(alternativas)
        correta = pergunta_atual["correta"]
        
        # Encontrar índice correto após embaralhamento
        indice_correto = None
        for i, (orig, _) in enumerate(alternativas):
            if orig == correta:
                indice_correto = i
                break
        
        if indice_correto is None:
            # Pular pergunta se não encontrar alternativa correta
            indice["valor"] += 1
            mostrar_pergunta()
            return

        def responder(escolha):
            if escolha == indice_correto:
                pontos["valor"] += 1
            indice["valor"] += 1
            mostrar_pergunta()

        # Frame para alternativas
        frame_alternativas = tk.Frame(quadro, bg="#FFFFFF")
        frame_alternativas.pack(pady=20)

        for i, (_, texto) in enumerate(alternativas):
            btn = tk.Button(frame_alternativas, text=texto, font=("Arial", 14),
                          bg="#3498db", fg="white", width=40, height=2,
                          relief="flat", cursor="hand2",
                          command=lambda e=i: responder(e))
            btn.pack(pady=8, padx=20)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#2980b9"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#3498db"))

    mostrar_pergunta()

# ------------------ Execução direta ------------------ #
if __name__ == "__main__":
    main()