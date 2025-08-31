import pygame
import sys
import os

def rodar_abertura():
    pygame.init()
    pygame.mixer.init()

    largura, altura = 700, 600
    tela = pygame.display.set_mode((largura, altura))
    pygame.display.set_caption("Animação Fade-in Logo CETAM")

    logo = None
    try:
        if os.path.exists("cetam.png"):
            logo = pygame.image.load("cetam.png").convert_alpha()
            logo = pygame.transform.scale(logo, (600, 500))
        else:
            # Fallback: criar uma logo simples com texto
            logo = pygame.Surface((600, 500), pygame.SRCALPHA)
            pygame.draw.rect(logo, (50, 100, 200), (0, 0, 600, 500), border_radius=20)
            fonte_logo = pygame.font.SysFont('Arial', 60, bold=True)
            texto_logo = fonte_logo.render("QUIZ CETAM", True, (255, 255, 255))
            logo.blit(texto_logo, (150, 200))
    except Exception as e:
        print(f"Erro ao carregar logo: {e}")
        return

    pos_x = (largura - logo.get_width()) // 2
    pos_y = (altura - logo.get_height()) // 2

    preto = (0, 0, 0)
    branco = (255, 255, 255)

    pygame.font.init()
    fonte_cabecalho = pygame.font.SysFont('Arial', 24)
    texto_cabecalho = fonte_cabecalho.render(
        "Cada linha de código é um passo para o futuro!", True, branco
    )
    cabecalho_x = (largura - texto_cabecalho.get_width()) // 2
    cabecalho_y = pos_y + logo.get_height() + 20

    try:
        if os.path.exists("hellou.mp3"):
            pygame.mixer.music.load("hellou.mp3")
            pygame.mixer.music.play()
        else:
            # Fallback: beep simples
            pygame.mixer.Sound.play(pygame.mixer.Sound(buffer=bytes([128]*1000)))
    except:
        print("Música não encontrada, usando fallback.")

    for alpha in range(0, 256, 5):
        tela.fill(preto)
        if logo:
            logo.set_alpha(alpha)
            tela.blit(logo, (pos_x, pos_y))
        tela.blit(texto_cabecalho, (cabecalho_x, cabecalho_y))
        pygame.display.flip()
        pygame.time.delay(50)

    rodando = True
    start_time = pygame.time.get_ticks()
    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT or evento.type == pygame.KEYDOWN or evento.type == pygame.MOUSEBUTTONDOWN:
                rodando = False
        # Timeout após 5 segundos se não houver interação
        if pygame.time.get_ticks() - start_time > 5000:
            rodando = False
        pygame.time.delay(50)

    pygame.quit()
    return