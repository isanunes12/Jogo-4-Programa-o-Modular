import os
import pygame

#diretorio base do projeto
base_dir = os.path.dirname(__file__)
sprites_dir = os.path.join(base_dir, "sprites")

#diretorio para cada sprite
hero_dir = os.path.join(sprites_dir, "hero")
heroaxe_dir = os.path.join(sprites_dir, "heroaxe")
mum_dir = os.path.join(sprites_dir, "mum")
axe_dir = os.path.join(sprites_dir, "axe")
slash_dir = os.path.join(sprites_dir, "axe")
wall_dir = os.path.join(sprites_dir, "wall")
floor_dir = os.path.join(sprites_dir, "floor")
tela_inicial_dir = os.path.join(sprites_dir, "TelaInicial")
tela_game_over_dir = os.path.join(sprites_dir, "TelaGameOver")
tela_vitoria_dir = os.path.join(sprites_dir, "TelaVitoria")


#carrega um sprite
def carregar_sprite(caminho):
    if not os.path.exists(caminho):
        print(f"ERRO: Arquivo não encontrado -> {caminho}")
        return None
    return pygame.image.load(caminho)

#sprites do heroi
hero_sprites = {
    "hero_down_1" : carregar_sprite(os.path.join(hero_dir, "hero_down_1.png")),
    "hero_down_2" : carregar_sprite(os.path.join(hero_dir, "hero_down_2.png")),
    "hero_down_3" : carregar_sprite(os.path.join(hero_dir, "hero_down_3.png")),
    "hero_down_4" : carregar_sprite(os.path.join(hero_dir, "hero_down_4.png")),
    "hero_right_1" : carregar_sprite(os.path.join(hero_dir, "hero_right_1.png")),
    "hero_right_2" : carregar_sprite(os.path.join(hero_dir, "hero_right_2.png")),
    "hero_right_3" : carregar_sprite(os.path.join(hero_dir, "hero_right_3.png")),
    "hero_right_4" : carregar_sprite(os.path.join(hero_dir, "hero_right_4.png")),
    "hero_left_1" : carregar_sprite(os.path.join(hero_dir, "hero_left_1.png")),
    "hero_left_2" : carregar_sprite(os.path.join(hero_dir, "hero_left_2.png")),
    "hero_left_3" : carregar_sprite(os.path.join(hero_dir, "hero_left_3.png")),
    "hero_left_4" : carregar_sprite(os.path.join(hero_dir, "hero_left_4.png")),
    "hero_up_1" : carregar_sprite(os.path.join(hero_dir, "hero_up_1.png")),
    "hero_up_2" : carregar_sprite(os.path.join(hero_dir, "hero_up_2.png")),
    "hero_up_3" : carregar_sprite(os.path.join(hero_dir, "hero_up_3.png")),
    "hero_up_4" : carregar_sprite(os.path.join(hero_dir, "hero_up_4.png"))
}

#sprites do heroi com machado
heroaxe_sprite = {
    "heroaxe_down_1" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_down_1.png")),
    "heroaxe_down_2" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_down_2.png")),
    "heroaxe_down_3" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_down_3.png")),
    "heroaxe_down_4" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_down_4.png")),
    "heroaxe_right_1" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_right_1.png")),
    "heroaxe_right_2" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_right_2.png")),
    "heroaxe_right_3" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_right_3.png")),
    "heroaxe_right_4" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_right_4.png")),
    "heroaxe_left_1" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_left_1.png")),
    "heroaxe_left_2" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_left_2.png")),
    "heroaxe_left_3" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_left_3.png")),
    "heroaxe_left_4" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_left_4.png")),
    "heroaxe_up_1" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_up_1.png")),
    "heroaxe_up_2" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_up_2.png")),
    "heroaxe_up_3" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_up_3.png")),
    "heroaxe_up_4" : carregar_sprite(os.path.join(heroaxe_dir, "heroaxe_up_4.png"))
}

#sprites da mumia
mum_sprite = {
    "mum_down_1" : carregar_sprite(os.path.join(mum_dir, "mum_down_1.png")),
    "mum_down_2" : carregar_sprite(os.path.join(mum_dir, "mum_down_2.png")),
    "mum_down_3" : carregar_sprite(os.path.join(mum_dir, "mum_down_3.png")),
    "mum_down_4" : carregar_sprite(os.path.join(mum_dir, "mum_down_4.png")),
    "mum_right_1" : carregar_sprite(os.path.join(mum_dir, "mum_right_1.png")),
    "mum_right_2" : carregar_sprite(os.path.join(mum_dir, "mum_right_2.png")),
    "mum_right_3" : carregar_sprite(os.path.join(mum_dir, "mum_right_3.png")),
    "mum_right_4" : carregar_sprite(os.path.join(mum_dir, "mum_right_4.png")),
    "mum_left_1" : carregar_sprite(os.path.join(mum_dir, "mum_left_1.png")),
    "mum_left_2" : carregar_sprite(os.path.join(mum_dir, "mum_left_2.png")),
    "mum_left_3" : carregar_sprite(os.path.join(mum_dir, "mum_left_3.png")),
    "mum_left_4" : carregar_sprite(os.path.join(mum_dir, "mum_left_4.png")),
    "mum_up_1" : carregar_sprite(os.path.join(mum_dir, "mum_up_1.png")),
    "mum_up_2" : carregar_sprite(os.path.join(mum_dir, "mum_up_2.png")),
    "mum_up_3" : carregar_sprite(os.path.join(mum_dir, "mum_up_3.png")),
    "mum_up_4" : carregar_sprite(os.path.join(mum_dir, "mum_up_4.png"))
}

#sprite do machado
axe_sprite = carregar_sprite(os.path.join(axe_dir, "axe.png"))
slash_sprite = carregar_sprite(os.path.join(slash_dir, "slash.png"))

#sprite do chao
floor_sprite = carregar_sprite(os.path.join(floor_dir, "floor.png"))

#sprites paredes horizontais
wall_sprites = {
    "wall_horizontal_1" : carregar_sprite(os.path.join(wall_dir, "wall_horizontal_1.png")),   
    "wall_horizontal_2" : carregar_sprite(os.path.join(wall_dir, "wall_horizontal_2.png")),
    "wall_horizontal_3" : carregar_sprite(os.path.join(wall_dir, "wall_horizontal_3.png")),
    "wall_horizontal_4" : carregar_sprite(os.path.join(wall_dir, "wall_horizontal_4.png")),
}

wall_sprites.update({
    "wall_vertical_1" : carregar_sprite(os.path.join(wall_dir, "wall_vertical_1.png")),   # cantos e extremidade do mapa
    "wall_vertical_2" : carregar_sprite(os.path.join(wall_dir, "wall_vertical_2.png")),   # meios verticais
})
