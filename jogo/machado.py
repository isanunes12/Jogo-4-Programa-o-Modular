import pygame
import random
import math
from config import SCREEN_WIDTH, SCREEN_HEIGHT, TAMANHO_CELULA, MAPA_LABIRINTO
from sprites import axe_sprite

# Lista para armazenar as posições dos machados já gerados
posicoes_machados = []

class Machado:
    def __init__(self, mapa):
        self.mapa = mapa
        self.posicao = self.gerar_posicao_valida()
        self.rect = pygame.Rect(self.posicao[0], self.posicao[1], TAMANHO_CELULA, TAMANHO_CELULA)

    def gerar_posicao_valida(self):
        global posicoes_machados  # Acessa a lista global de posições dos machados

        # Distância mínima entre machados (em pixels)
        distancia_minima = 100  # Ajuste esse valor conforme necessário

        while True:
            # Gera coordenadas aleatórias dentro dos limites do mapa
            x = random.randint(0, (SCREEN_WIDTH // TAMANHO_CELULA) - 1) * TAMANHO_CELULA
            y = random.randint(0, (SCREEN_HEIGHT // TAMANHO_CELULA) - 1) * TAMANHO_CELULA

            # Converte as coordenadas para índices do mapa
            linha = y // TAMANHO_CELULA
            coluna = x // TAMANHO_CELULA

            # Verifica se os índices estão dentro dos limites do mapa
            if linha < 0 or linha >= len(MAPA_LABIRINTO) or coluna < 0 or coluna >= len(MAPA_LABIRINTO[0]):
                continue  # Gera novas coordenadas se estiver fora dos limites

            # Verifica se a posição no mapa é 0 (corredor) e se não colide com paredes
            if (
                MAPA_LABIRINTO[linha][coluna] == 0  # Verifica se é um corredor
                and pygame.Rect(x, y, TAMANHO_CELULA, TAMANHO_CELULA).collidelist(self.mapa.retangulos_mapa) == -1  # Verifica colisão com paredes
            ):
                # Verifica a distância em relação aos machados já existentes
                posicao_valida = True
                for pos in posicoes_machados:
                    distancia = math.sqrt((x - pos[0]) ** 2 + (y - pos[1]) ** 2)  # Calcula a distância euclidiana
                    if distancia < distancia_minima:
                        posicao_valida = False
                        break

                # Se a posição for válida, adiciona à lista de posições e retorna
                if posicao_valida:
                    posicoes_machados.append((x, y))  # Adiciona a nova posição à lista
                    return x, y

    def desenhar(self, tela, camera):
        sprite_machado = pygame.transform.scale(axe_sprite, (TAMANHO_CELULA, TAMANHO_CELULA))
        tela.blit(sprite_machado, camera.aplicar(self))