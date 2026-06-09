import pygame
import os
from config import screen, BRANCO
from sprites import carregar_sprite

# Função para carregar imagem
def carregar_sprite(caminho):
    try:
        sprite = pygame.image.load(caminho)
        return sprite
    except pygame.error as e:
        print(f"Erro ao carregar a imagem: {e}")
        return None

def tela_final(heroi):
    # Carrega a imagem da tela final
    tela_final_dir = "sprites/TelaFinal"
    imagem_tela = carregar_sprite(os.path.join(tela_final_dir, "TelaFinal.png"))

    if imagem_tela is None:
        print("Erro ao carregar a imagem da tela final.")
        return

    # Ajusta a imagem para o tamanho da tela
    imagem_tela = pygame.transform.scale(imagem_tela, (screen.get_width(), screen.get_height()))

    # Carrega e reproduz a música da tela final
    musica_final_path = os.path.join("sprites", "MusicaFinal", "m_final.mp3")  # Certifique-se que o arquivo é .mp3 ou .ogg
    if os.path.exists(musica_final_path):
        pygame.mixer.init()
        pygame.mixer.music.load(musica_final_path)
        pygame.mixer.music.play(-1)  # Toca a música em loop
    else:
        print("Erro: Música da tela final não encontrada.")

    # Desenha a imagem de fundo
    screen.blit(imagem_tela, (0, 0))

    # Exibe os textos
    fonte = pygame.font.Font("CaesarDressing-Regular.ttf", 30)
    texto = fonte.render("Jogo Encerrado", True, BRANCO)
    texto2 = fonte.render(f"Total de monstros eliminados: {heroi.monstros_mortos}", True, BRANCO)
    texto3 = fonte.render("Pressione ESC para sair", True, BRANCO)

    # Centraliza os textos
    texto_rect = texto.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))
    texto2_rect = texto2.get_rect(center=(screen.get_width() // 2, screen.get_height() // 3))
    texto3_rect = texto3.get_rect(center=(screen.get_width() // 2, screen.get_height() // 1.2))

    # Desenha os textos na tela
    screen.blit(texto, texto_rect.topleft)
    screen.blit(texto2, texto2_rect.topleft)
    screen.blit(texto3, texto3_rect.topleft)

    pygame.display.flip()

    # Loop para aguardar o jogador pressionar ESC
    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # Fecha o jogo se o jogador clicar no "X" da janela
                esperando = False  # Sai do loop, mas não fecha o Pygame
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:  # Fecha o jogo ao pressionar ESC
                    esperando = False  # Sai do loop, mas mantém o Pygame rodando

