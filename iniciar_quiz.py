import os
import sys
import time

# Garante que os arquivos estão na mesma pasta
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def main():
    # --- Etapa 1: Logo ---
    print("Iniciando Quiz.py...")
    
    try:
        import logo
        print("Executando animação de abertura...")
        try:
            logo.rodar_abertura()
            time.sleep(0.5)  # Pequena pausa após animação
        except SystemExit:
            pass
        except Exception as e:
            print(f"[AVISO] Erro na animação: {e}")
    except ImportError:
        print("[AVISO] logo.py não encontrado. Pulando abertura.")
    except Exception as e:
        print(f"[AVISO] Erro ao importar logo: {e}")

    # --- Etapa 2 e 3: Interface ---
    print("Carregando interface gráfica...")
    
    try:
        import interface
        interface.iniciar_interface()
    except ImportError:
        print("[ERRO] interface.py não encontrado.")
        input("Pressione Enter para sair...")
        sys.exit(1)
    except Exception as e:
        print(f"[ERRO] Falha na interface: {e}")
        input("Pressione Enter para sair...")
        sys.exit(1)

if __name__ == "__main__":
    main()