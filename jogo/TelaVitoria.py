import pygame
from config import screen, BRANCO
import os
from sprites import carregar_sprite, tela_vitoria_dir  # Certifique-se de que o diretório está correto

def tela_vitoria(heroi):
    # Carregar a sprite da tela de vitória
    imagem_tela_vitoria = carregar_sprite(os.path.join(tela_vitoria_dir, "TelaVitoria.png"))
    if imagem_tela_vitoria is None:
        print("Erro ao carregar a imagem da tela de vitória.")
        return

    # Ajusta a imagem para o tamanho da tela
    imagem_tela_vitoria = pygame.transform.scale(imagem_tela_vitoria, (screen.get_width(), screen.get_height()))

    screen.fill((0, 0, 0))  # Preenche a tela com preto
    fonte = pygame.font.Font("CaesarDressing-Regular.ttf", 35)
    texto = fonte.render("PARABÉNS VOCÊ ELIMINOU TODOS OS MONSTROS", True, BRANCO)
    texto2 = fonte.render(f"Total de monstros eliminados: {heroi.monstros_mortos}", True, BRANCO)
    
    # Obtém as dimensões do texto para centralização
    texto_rect = texto.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))
    texto2_rect = texto2.get_rect(center=(screen.get_width() // 2, screen.get_height() // 3))

    # Desenha a imagem da tela de vitória
    screen.blit(imagem_tela_vitoria, (0, 0))  # Exibe a imagem de fundo
    screen.blit(texto, texto_rect.topleft)
    screen.blit(texto2, texto2_rect.topleft)

    pygame.display.flip()
    pygame.time.delay(5000)  # Espera 5 segundos antes de fechar o jogo
