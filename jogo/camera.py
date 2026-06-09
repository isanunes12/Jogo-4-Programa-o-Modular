import pygame

class Camera:
    def __init__(self, width, height):
        self.camera = pygame.Rect(0, 0, width, height)
        self.width = width
        self.height = height

    def aplicar(self, entidade):
        # Se a entidade for um Rect, aplica o deslocamento diretamente
        if isinstance(entidade, pygame.Rect):
            return entidade.move(self.camera.topleft)
        # Caso contrário, assume que a entidade tem um atributo rect
        return entidade.rect.move(self.camera.topleft)

    def atualizar(self, alvo):
        # Calcula o deslocamento da câmera com base no alvo (personagem)
        x = -alvo.rect.centerx + self.width // 2
        y = -alvo.rect.centery + self.height // 2

        # Limita a câmera para não sair dos limites do mapa
        x = min(0, x)  # Limita à esquerda
        x = max(-(self.mapa_largura - self.width), x)  # Limita à direita
        y = min(0, y)  # Limita ao topo
        y = max(-(self.mapa_altura - self.height), y)  # Limita à base

        self.camera = pygame.Rect(x, y, self.width, self.height)

    def set_limites_mapa(self, mapa_largura, mapa_altura):
        # Define os limites do mapa para a câmera
        self.mapa_largura = mapa_largura
        self.mapa_altura = mapa_altura