import pygame
import sys
from hero import Hero
from mapa import Mapa 
from mumia import Monstro
from machado import Machado
from TelaInicial import tela_inicial
from TelaGameOver import tela_game_over
from TelaVitoria import tela_vitoria
from config import screen, TAMANHO_CELULA, PRETO, BRANCO, CAMERA_HEIGHT, CAMERA_WIDTH, MAPA_LABIRINTO, qnt_monstros, qnt_machados
from camera import Camera
import os

pygame.init()

def main():
    pygame.display.set_caption("Labirinto")
    clock = pygame.time.Clock()
    
    # Inicializa o mixer de áudio para o jogo
    pygame.mixer.init()

    # Carrega e toca a música do jogo
    try:
        pygame.mixer.music.load(os.path.join("sprites", "MusicaJogo", "m_jogo.mp3"))
        pygame.mixer.music.play(-1, 0.0)  # Reproduz a música em loop
        pygame.mixer.music.set_volume(0.5)  # Ajusta o volume
    except pygame.error as e:
        print(f"Erro ao carregar a música: {e}")

    # Inicializa a câmera
    camera = Camera(CAMERA_WIDTH, CAMERA_HEIGHT)

    tempo_limite = 180000  # 3 minutos (em milissegundos)
    inicio_tempo = pygame.time.get_ticks()  # Guarda o momento em que o jogo começou

    # Chama a tela inicial antes de começar o jogo
    tela_inicial()  # Tela inicial

    # Instanciando a classe hero e a classe monstro
    mapa = Mapa()
    mapa.carregar_mapa()
    heroi = Hero(TAMANHO_CELULA, TAMANHO_CELULA, TAMANHO_CELULA, TAMANHO_CELULA, mapa)
    
    machados = [Machado(mapa) for _ in range(qnt_machados)]  # Gera machados no mapa
    monstros = [Monstro(mapa) for _ in range(qnt_monstros)]  # Gera monstros no mapa

    # Calcula o tamanho total do mapa em pixels
    mapa_largura = len(MAPA_LABIRINTO[0]) * TAMANHO_CELULA  # Largura total do mapa
    mapa_altura = len(MAPA_LABIRINTO) * TAMANHO_CELULA  # Altura total do mapa

    # Passa os limites do mapa para a câmera
    camera.set_limites_mapa(mapa_largura, mapa_altura)

    # Loop principal
    running = True
    while running:
        # Atualiza a câmera para seguir o herói
        camera.atualizar(heroi)
        
        # Atualiza a tela
        screen.fill(PRETO)
        mapa.desenhar_labirinto(screen, camera)
        heroi.desenhar(screen, camera)

        # Calcula o tempo restante
        tempo_decorrido = pygame.time.get_ticks() - inicio_tempo
        tempo_restante = max(0, (tempo_limite - tempo_decorrido) // 1000)  # Converte para segundos

        # Renderiza o tempo na tela
        fonte = pygame.font.Font("CaesarDressing-Regular.ttf", 20)  # Define a fonte
        texto_tempo = fonte.render(f"Tempo: {tempo_restante}s", True, BRANCO)  
        screen.blit(texto_tempo, (10, 10)) 

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    heroi.atacar()
                if event.key == pygame.K_ESCAPE:
                    running = False

        fonte = pygame.font.Font("CaesarDressing-Regular.ttf", 20)
        texto = fonte.render(f"Monstros Mortos: {heroi.monstros_mortos}", True, BRANCO)
        screen.blit(texto, (10, 30))  

        # Movimentação do personagem
        keys = pygame.key.get_pressed()
        heroi.mover(keys)
        heroi.atualizar_ataque()

        # Atualiza o tempo do machado
        heroi.atualizar_machados()

        # Verifica se o herói pegou algum machado
        for machado in machados:
            if heroi.pegar_machado(machado):
                machados.remove(machado)  # Remove o machado que foi pego
                machados.append(Machado(mapa))  # Adiciona um novo machado em outro local

        if heroi.tem_machado:
            fonte = pygame.font.Font("CaesarDressing-Regular.ttf", 20)
            texto = fonte.render(f"Machado: {heroi.tempo_com_machado // 30}s", True, BRANCO)
            screen.blit(texto, (10, 50))  # Posição no canto superior esquerdo

        # Desenha os machados restantes
        for machado in machados:
            machado.desenhar(screen, camera)

        # Verifica se algum monstro foi atingido e remove ele
        monstro_atingido = heroi.verificar_ataque(monstros)
        if monstro_atingido:
            monstros.remove(monstro_atingido)  # Remove o monstro da lista
            heroi.monstros_mortos += 1  # Contador para monstros

        # Atualiza os monstros restantes
        for monstro in monstros:
            monstro.mover_monstro()
            monstro.desenhar_monstro(screen, camera)

        if len(monstros) == 0:
            tela_vitoria(heroi)
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:  # Verifica se é um evento de tecla pressionada
                    if event.key == pygame.K_ESCAPE:                                                                                                                                                
                        pygame.quit()
                        sys.exit()

        # Verifica se o herói foi atingido por um monstro
        if heroi.verificar_colisao_com_monstro(monstros) or tempo_restante <= 0:
            if tela_game_over(heroi):
                main()
                return
            else:
                running = False  # Encerra o jogo
                pygame.quit()

        pygame.display.flip()
        # Controla a taxa de quadros
        clock.tick(30)

    pygame.mixer.music.stop()  # Para a música do jogo
    pygame.quit()
    sys.exit()

# Inicia o jogo
main()
