import pygame
import os
from config import MAPA_LABIRINTO, TAMANHO_CELULA
from sprites import wall_sprites, floor_sprite

class Mapa:
    def __init__(self):
        self.retangulos_mapa = []
        self.machado_mapa = []
        self.musica_tocando = False  # Variável para controlar se a música já foi iniciada

    def carregar_mapa(self):
        # Inicializa o mixer de áudio se ainda não estiver iniciado
        if not self.musica_tocando:
            self.musica_tocando = True
            try:
                pygame.mixer.music.load(os.path.join("sprites", "MusicaJogo", "m_jogo.mp3"))
                pygame.mixer.music.play(-1, 0.0)  # Reproduz a música em loop
                pygame.mixer.music.set_volume(0.5)  # Ajusta o volume
            except pygame.error as e:
                print(f"Erro ao carregar a música: {e}")
        
        # Convertendo o mapa em uma lista de retângulos
        self.retangulos_mapa = []  # Limpa a lista de retângulos de colisão
        for y, linha in enumerate(MAPA_LABIRINTO):
            for x, celula in enumerate(linha):
                if celula == 1:  # Somente para paredes
                    retangulo = pygame.Rect(x * TAMANHO_CELULA, y * TAMANHO_CELULA, TAMANHO_CELULA, TAMANHO_CELULA)
                    self.retangulos_mapa.append(retangulo)

    # Função para desenhar o labirinto
    def desenhar_labirinto(self, screen, camera):
        for linha in range(len(MAPA_LABIRINTO)):
            for coluna in range(len(MAPA_LABIRINTO[0])):
                x = coluna * TAMANHO_CELULA
                y = linha * TAMANHO_CELULA

                if MAPA_LABIRINTO[linha][coluna] == 0:
                    # Desenha o chão
                    sprite_chao = pygame.transform.scale(floor_sprite, (TAMANHO_CELULA, TAMANHO_CELULA))
                    screen.blit(sprite_chao, camera.aplicar(pygame.Rect(x, y, TAMANHO_CELULA, TAMANHO_CELULA)))
                elif MAPA_LABIRINTO[linha][coluna] == 1:
                    # Desenha a parede
                    sprite = self.def_wall_sprite(linha, coluna)
                    if sprite:
                        sprite_redimensionado = pygame.transform.scale(sprite, (TAMANHO_CELULA, TAMANHO_CELULA))
                        screen.blit(sprite_redimensionado, camera.aplicar(pygame.Rect(x, y, TAMANHO_CELULA, TAMANHO_CELULA)))
    
    def def_wall_sprite(self, linha, coluna):
        # Determina qual sprite vai ser usado com base em sua posição
        mapa = MAPA_LABIRINTO
        
        # Verifica se há parede ao lado (horizontal)
        wall_left = mapa[linha][coluna - 1] == 1 if coluna > 0 else False
        wall_right = mapa[linha][coluna + 1] == 1 if coluna < len(mapa[0]) - 1 else False
        wall_up = mapa[linha - 1][coluna] == 1 if linha > 0 else False
        wall_down = mapa[linha + 1][coluna] == 1 if linha < len(mapa) - 1 else False
        
        # Define sprites horizontais
        if not wall_left and wall_right and not wall_down and not wall_up:
            return wall_sprites["wall_horizontal_1"]
        if not wall_left and wall_right and not wall_down and wall_up:
            return wall_sprites["wall_horizontal_1"]    # Começo da linha
        if wall_left and wall_right and not wall_down and not wall_up:
            return wall_sprites["wall_horizontal_2"]
        if wall_left and wall_right and not wall_down and wall_up:
            return wall_sprites["wall_horizontal_2"]
        if wall_left and not wall_right and not wall_down and wall_up:
            return wall_sprites["wall_horizontal_3"]   # Fim da linha
        if wall_left and not wall_right and not wall_down and not wall_up:
            return wall_sprites["wall_horizontal_3"]
        if wall_up and not wall_down and not wall_right and not wall_left:
            return wall_sprites["wall_horizontal_4"]    # Extremidade coluna embaixo
        if not wall_left and not wall_up and not wall_down and not wall_right:
            return wall_sprites["wall_horizontal_5"]  
        
        # Define sprites verticais
        if wall_up and wall_down and not wall_right and not wall_left:
            return wall_sprites["wall_vertical_1"]
        if not wall_left and wall_up and wall_down and wall_right:
            return wall_sprites["wall_vertical_1"]  
        if wall_left and wall_up and wall_down and not wall_right:
            return wall_sprites["wall_vertical_1"]  
        if wall_left and wall_up and wall_down and wall_right:
            return wall_sprites["wall_vertical_1"]    
        
        if wall_down and not wall_up and not wall_left and not wall_right:
            return wall_sprites["wall_vertical_2"]      
        if not wall_left and not wall_up and wall_down and wall_right:
            return wall_sprites["wall_vertical_2"]  
        if wall_left and not wall_up and wall_down and wall_right:
            return wall_sprites["wall_vertical_2"]  
        if wall_left and not wall_up and wall_down and not wall_right:
            return wall_sprites["wall_vertical_2"]     
        
        return None
