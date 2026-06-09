import pygame
import math
from config import HERO_SPEED, SCREEN_HEIGHT, SCREEN_WIDTH, TAMANHO_CELULA
from sprites import hero_sprites, heroaxe_sprite, slash_sprite

class Hero:
    def __init__(self, x, y, largura, altura, mapa):
        largura, altura = TAMANHO_CELULA, TAMANHO_CELULA
        self.rect = pygame.Rect(x, y, largura, altura)
        self.velocidade = HERO_SPEED
        self.mapa = mapa
        self.ataque_ativo = False  # Define se o ataque está ativo
        self.tempo_ataque = 0  # Contador para animação do ataque
        self.machado_pos = None  # Posição da machado
        self.machado_angulo = -90  # Começa apontando para cima 
        self.direcao = "down"  #direção inicial
        self.tem_machado = False  # Começa sem machado
        self.tempo_com_machado = 0  # Tempo restante com a machado
        self.monstros_mortos = 0 # Guarda quantos monstros o heroi matou
        
        # Controle de animação
        self.frame_atual = 1  # Começa no primeiro frame
        self.tempo_animacao = 0  # Controle de tempo da animação
        self.andando = False #Assume que o heroi nao ta se movendo

    def mover(self, teclas):
        self.andando = False    #heroi parado
        
        dx, dy = 0, 0  # Deslocamento em x e y
        
        if teclas[pygame.K_UP] and self.rect.top > 0:
            dy -= self.velocidade
            self.direcao = "up"
            self.andando = True
            
        if teclas[pygame.K_DOWN] and self.rect.bottom < SCREEN_HEIGHT:
            dy += self.velocidade
            self.direcao = "down"
            self.andando = True
                
        if teclas[pygame.K_LEFT] and self.rect.left > 0:
            dx -= self.velocidade
            self.direcao = "left"
            self.andando = True

        if teclas[pygame.K_RIGHT] and self.rect.right < SCREEN_WIDTH:
            dx += self.velocidade
            self.direcao = "right"
            self.andando = True
            
        # Verifica colisões com paredes
        novo_rect = self.rect.move(dx, dy)
        colidiu = novo_rect.collidelist(self.mapa.retangulos_mapa)
        if colidiu == -1:  # -1 significa sem colisão
            self.rect = novo_rect  # Atualiza a posição do herói
        
        
        #so avanca se o heroi se mover
        if self.andando:
            self.tempo_animacao += 1
            if self.tempo_animacao > 5: #altera o sprite a cada 10 frames
                self.frame_atual = (self.frame_atual % 4) + 1
                self.tempo_animacao = 0
                
        else:
            self.frame_atual = 1 #mantem o heroi no primeiro frame qnd parado

    
    def pegar_machado(self, machado):
        # O herói pega uma machado 
        if self.rect.colliderect(machado.rect):
            self.tem_machado = True
            self.tempo_com_machado = 10 * 30             #time.time() + 10  # A machado dura 10 segundos
            return True
        return False

    def atacar(self):
        # Inicia o ataque apenas se tiver uma machado 
        if self.tem_machado and not self.ataque_ativo:
            self.ataque_ativo = True
            self.tempo_ataque = 5  # Duração do ataque
            # Define o ângulo inicial com base na direção do herói
            if self.direcao == "up":
                self.machado_angulo = 180  # Começa apontando para cima
            elif self.direcao == "down":
                self.machado_angulo = 0  # Começa apontando para baixo
            elif self.direcao == "left":
                self.machado_angulo = 90  # Começa apontando para a esquerda
            elif self.direcao == "right":
                self.machado_angulo = -90  # Começa apontando para a direita

    def atualizar_machados(self):
        # Reduz o tempo restante da machado a cada frame
        if self.tem_machado:
            self.tempo_com_machado -= 1
            if self.tempo_com_machado <= 0:
                self.tem_machado = False  # O herói perde a machado

    def atualizar_ataque(self):
        # Faz a machado atacar para a direção do movimento
        if self.ataque_ativo:
            progresso = (5 - self.tempo_ataque) / 5  # Normaliza de 0 a 1
            raio = 35  # Distância do centro do herói até a ponta da machado

            # O ângulo da machado depende da direção do herói
            if self.direcao == "up":
                self.machado_angulo = 180 + (progresso * 180)  # Gira de 0 a 180 graus
            elif self.direcao == "down":
                self.machado_angulo = 0 + (progresso * 180)  # Gira de 180 a 360 graus
            elif self.direcao == "left":
                self.machado_angulo = 90 + (progresso * 180)  # Gira de 90 a 270 graus
            elif self.direcao == "right":
                self.machado_angulo = -90 + (progresso * 180)  # Gira de -90 a 90 graus

            # Cálculo da posição da machado
            x_offset = math.cos(math.radians(self.machado_angulo)) * raio
            y_offset = math.sin(math.radians(self.machado_angulo)) * raio

            # Posição da machado
            self.machado_pos = (self.rect.centerx + x_offset, self.rect.centery + y_offset)

            self.tempo_ataque -= 1
            if self.tempo_ataque <= 0:
                self.ataque_ativo = False
                self.machado_pos = None

    def verificar_ataque(self, monstros):
        # Verifica se a machado colide com um monstro
        if self.ataque_ativo and self.machado_pos:
            machado_rect = pygame.Rect(self.machado_pos[0] - 15, self.machado_pos[1] - 15, 30, 30)  # Retângulo da machado
            for monstro in monstros:
                if machado_rect.colliderect(monstro.rect):  # Verifica colisão com o monstro
                    return monstro  # Retorna o monstro atingido
        return None  # Nenhum monstro atingido

    def verificar_colisao_com_monstro(self, monstros):
        for monstro in monstros:
            # Ajusta o retângulo de colisão do monstro (opcional)
            monstro_rect_ajustado = pygame.Rect(
                monstro.rect.x + 5,  # Ajusta a posição X
                monstro.rect.y + 5,  # Ajusta a posição Y
                monstro.rect.width - 10,  # Reduz a largura
                monstro.rect.height - 10  # Reduz a altura
            )

            # Ajusta o retângulo de colisão do herói (opcional)
            heroi_rect_ajustado = pygame.Rect(
                self.rect.x + 5,  # Ajusta a posição X
                self.rect.y + 5,  # Ajusta a posição Y
                self.rect.width - 10,  # Reduz a largura
                self.rect.height - 10  # Reduz a altura
            )

            # Verifica colisão entre os retângulos ajustados
            if heroi_rect_ajustado.colliderect(monstro_rect_ajustado):
                return True  # Herói foi atingido
        return False  # Nenhuma colisão

    def desenhar(self, tela, camera):
        # Escolher o sprite correto baseado na direção e se tem machado
        if self.tem_machado:
            sprite_key = f"heroaxe_{self.direcao}_{self.frame_atual}"
            sprite = heroaxe_sprite[sprite_key]
        else:
            sprite_key = f"hero_{self.direcao}_{self.frame_atual}"
            sprite = hero_sprites[sprite_key]

        # Redimensionar e desenhar o sprite do herói
        sprite_redimensionado = pygame.transform.scale(sprite, (TAMANHO_CELULA, TAMANHO_CELULA))
        tela.blit(sprite_redimensionado, camera.aplicar(self))
        
        # Desenha a machado com rotação
        if self.machado_pos:
            sprite_slash = pygame.transform.scale(slash_sprite, (30, 50))
            machado_rotacionada = pygame.transform.rotate(sprite_slash, -self.machado_angulo)
            # Ajusta a posição do machado pela câmera
            machado_pos_ajustada = camera.aplicar(pygame.Rect(self.machado_pos[0] - 15, self.machado_pos[1] - 15, 30, 30))
            tela.blit(machado_rotacionada, machado_pos_ajustada.topleft)