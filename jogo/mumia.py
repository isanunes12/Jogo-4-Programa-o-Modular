import pygame
import random
from config import MONSTRO_SPEED, TAMANHO_CELULA, MAPA_LABIRINTO
from sprites import mum_sprite

class Monstro:
    def __init__(self, mapa):
        self.velocidade_monstro = MONSTRO_SPEED
        self.mapa = mapa
        self.posicao = self.gerar_posicao_valida_monstro()
        self.rect = pygame.Rect(self.posicao[0], self.posicao[1], TAMANHO_CELULA, TAMANHO_CELULA)  # Tamanho correto
        self.direcao = random.choice(["up", "down", "left", "right"])
            
        # Controle de animação
        self.frame_atual = 1
        self.tempo_animacao = 0
        self.intervalo_animacao = 3

    def mover_monstro(self):
        deslocamento = {
        "up": (0, -self.velocidade_monstro),
        "down": (0, self.velocidade_monstro),
        "left": (-self.velocidade_monstro, 0),
        "right": (self.velocidade_monstro, 0)
    }

        # Obtém o deslocamento com base na direção atual
        dx, dy = deslocamento[self.direcao]

        # Cria um novo retângulo para verificar colisões
        novo_rect = self.rect.move(dx, dy)

        # Verifica se o movimento colidiria com alguma parede
        if novo_rect.collidelist(self.mapa.retangulos_mapa) == -1:  # -1 significa sem colisão
            self.rect = novo_rect  # Atualiza a posição real do monstro
        else:
            # Se colidir, escolhe uma nova direção aleatória
            self.direcao = random.choice(["up", "down", "left", "right"])

            # Tenta se mover novamente na nova direção
            dx, dy = deslocamento[self.direcao]
            novo_rect = self.rect.move(dx, dy)
            if novo_rect.collidelist(self.mapa.retangulos_mapa) == -1:
                self.rect = novo_rect

        # Pequena chance de mudar de direção aleatoriamente
        if random.randint(0, 100) == 0:
            self.direcao = random.choice(["up", "down", "left", "right"])
            
        # Atualizar animação
        self.tempo_animacao += 1
        if self.tempo_animacao > self.intervalo_animacao:
            self.frame_atual = (self.frame_atual % 4) + 1  # Alterna entre 1 e 4
            self.tempo_animacao = 0

    def gerar_posicao_valida_monstro(self):
        # Gera uma posição válida dentro do mapa, longe das paredes 
        while True:
            # Escolhe uma posição aleatória dentro do mapa
            linha = random.randint(0, len(MAPA_LABIRINTO) - 1)
            coluna = random.randint(0, len(MAPA_LABIRINTO[0]) - 1)

            # Verifica se a posição é um corredor (valor 0 no mapa)
            if MAPA_LABIRINTO[linha][coluna] == 0:
                # Calcula as coordenadas reais na tela, considerando o deslocamento do mapa
                x = coluna * TAMANHO_CELULA
                y = linha * TAMANHO_CELULA

                # Verifica se a posição não colide com paredes
                rect_temp = pygame.Rect(x, y, TAMANHO_CELULA, TAMANHO_CELULA)
                if rect_temp.collidelist(self.mapa.retangulos_mapa) == -1:  # -1 significa sem colisão
                    return x, y

    def desenhar_monstro(self, tela, camera):
        sprite_key = f"mum_{self.direcao}_{self.frame_atual}"
        sprite = mum_sprite[sprite_key]
        sprite_redimensionado = pygame.transform.scale(sprite, (TAMANHO_CELULA, TAMANHO_CELULA))
        tela.blit(sprite_redimensionado, camera.aplicar(self))