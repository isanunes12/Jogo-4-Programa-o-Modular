import pygame
import sys
from TelaFinal import tela_final
from config import PRETO, screen
from sprites import carregar_sprite, tela_game_over_dir  # Importa a função e o diretório da imagem
import os 

def tela_game_over(heroi):
    # Exibe a tela de Game Over com a opção de revanche
    fonte = pygame.font.Font("CaesarDressing-Regular.ttf", 45)  # Fonte do texto
    opcao_selecionada = 0  # 0 = "Sim", 1 = "Não"
    
    # Carrega a imagem da tela de Game Over
    imagem_game_over = carregar_sprite(os.path.join(tela_game_over_dir, "TelaGameOver.png"))
    if imagem_game_over is None:
        print("Erro ao carregar a imagem da tela de Game Over.")
        return

    
    while True:
        screen.fill(PRETO)  # Fundo preto
        screen.blit(imagem_game_over, (0, 0))  # Desenha a imagem de fundo da tela de Game Over

        texto_game_over = fonte.render("Você morreu! Deseja uma revanche?", PRETO, (255, 255, 255))
        screen.blit(texto_game_over, (screen.get_width() // 20, screen.get_height() // 4))

        # Opções "Sim" e "Não"
        cor_sim = (255, 255, 255) if opcao_selecionada == 0 else (100, 100, 100)
        cor_nao = (255, 255, 255) if opcao_selecionada == 1 else (100, 100, 100)

        texto_sim = fonte.render("Sim", True, cor_sim)
        texto_nao = fonte.render("Não", True, cor_nao)

        screen.blit(texto_sim, (screen.get_width() // 2.25, screen.get_height() // 2.5))
        screen.blit(texto_nao, (screen.get_width() // 2.23, screen.get_height() // 2))

        pygame.display.flip()

        # Captura os eventos do teclado
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN:
                    opcao_selecionada = 1  # Muda para "Não"
                elif event.key == pygame.K_UP:
                    opcao_selecionada = 0  # Muda para "Sim"
                elif event.key == pygame.K_RETURN:
                    if opcao_selecionada == 0:
                        return True  # Reinicia o jogo
                    else:
                        tela_final(heroi)  # Chama a ultima tela
                        pygame.quit()
                        sys.exit()

