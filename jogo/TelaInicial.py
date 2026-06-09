import pygame
import sys
import os
from config import screen  # Importando a tela configurada
from sprites import carregar_sprite, tela_inicial_dir  # Importando as funções e o caminho correto

def tela_inicial():
    pygame.init()  # Inicializa o Pygame

    # Inicializa o mixer de áudio
    pygame.mixer.init()

    # Carrega e toca a música da tela inicial
    try:
        pygame.mixer.music.load(os.path.join("sprites", "MusicaInicial", "m_inicio.mp3"))
        pygame.mixer.music.play(-1, 0.0)  # Reproduz a música em loop
        pygame.mixer.music.set_volume(0.5)  # Ajusta o volume
    except pygame.error as e:
        print(f"Erro ao carregar a música: {e}")

    # Carrega a imagem da tela inicial
    imagem_tela = carregar_sprite(os.path.join(tela_inicial_dir, "TelaInicial.png"))
    if imagem_tela is None:
        print("Erro ao carregar a imagem da tela inicial.")
        return

    imagem_tela = pygame.transform.scale(imagem_tela, (screen.get_width(), screen.get_height()))  # Ajusta ao tamanho da tela

    # Configuração da fonte
    font = pygame.font.Font("CaesarDressing-Regular.ttf", 50)  
    texto = font.render("Pressione ENTER para jogar", True, (255, 255, 255))  
    texto_rect = texto.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))

    # Loop da tela inicial
    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: 
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    esperando = False  # Sai do loop e começa o jogo
                elif event.key == pygame.K_ESCAPE:  # Pressionar ESC para fechar o jogo
                    pygame.quit()
                    sys.exit()

        # Desenha a tela inicial
        screen.blit(imagem_tela, (0, 0))  # Exibe a imagem de fundo
        screen.blit(texto, texto_rect)  # Exibe o texto sobre a imagem
        pygame.display.flip()  # Atualiza a tela

        pygame.time.Clock().tick(30)  # Limita a taxa de atualização da tela para 30 FPS

    pygame.mixer.music.stop()  # Para a música da tela inicial

# Chamando a função para testar
#tela_inicial()
