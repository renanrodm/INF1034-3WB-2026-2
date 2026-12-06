import random
import sys
import pygame
from pygame.locals import QUIT

import assets
import config
import player

pygame.init()
pygame.display.set_caption(config.TITULO_JOGO)
clock = pygame.time.Clock()
screen = pygame.display.set_mode((config.LARGURA_TELA, config.ALTURA_TELA))

recursos = assets.carregar_assets()
jogador = player.config_player()

mapa_x = 0
coordenada_x_prox_elem = config.LARGURA_TELA
gap_chao_background = recursos["largura_chao"] - config.LARGURA_TELA

obstaculos = []
colliders_mapa = []


while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            player.pular(jogador)
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            player.pular(jogador)

    clock.tick(config.FPS)
    delta_time = clock.get_time()
    old_mapa_x = mapa_x
    mapa_x -= config.VEL_MAPA * delta_time  # mapa andando

    # ==================================
    #    MOVIMENTAÇÃO EIXOS E COLISÕES
    # ==================================
    limite_direito_mapa = config.LARGURA_TELA - mapa_x

    if limite_direito_mapa >= coordenada_x_prox_elem:
        y_topo_buraco = random.randint(
            config.Y_GAP_MIN_ENTRE_CANOS, config.Y_GAP_MAX_ENTRE_CANOS
        )

        rect_cima = pygame.Rect(
            coordenada_x_prox_elem,
            y_topo_buraco - recursos["altura_pipe"],
            recursos["largura_pipe"],
            recursos["altura_pipe"],
        )
        obstaculos.append((recursos["pipe_cima"], rect_cima))
        colliders_mapa.append(rect_cima)

        rect_baixo = pygame.Rect(
            coordenada_x_prox_elem,
            y_topo_buraco + config.GAP_ENTRE_CANOS,
            recursos["largura_pipe"],
            recursos["altura_pipe"],
        )
        obstaculos.append((recursos["pipe_baixo"], rect_baixo))
        colliders_mapa.append(rect_baixo)

        coordenada_x_prox_elem += config.TAM_PASSO_GERAR_NOVO_ELEM

    # Remove canos que já saíram da tela pela esquerda
    while colliders_mapa and (colliders_mapa[0].right + mapa_x < 0):
        obstaculos.pop(0)
        colliders_mapa.pop(0)

    collider_jogador_x = player.criar_collider(jogador, mapa_x, recursos)
    if collider_jogador_x.collidelist(colliders_mapa) != -1:
        mapa_x = old_mapa_x

    # ==================================
    #    FÍSICA E ANIMAÇÃO DO PLAYER
    # ==================================
    player.atualizar_fisica_y(jogador, delta_time, mapa_x, colliders_mapa, recursos)
    player.atualizar_animacao(jogador, delta_time, recursos)

    # ==================================
    #             DESENHOS
    # ==================================
    screen.blit(recursos["bg"], (0, 0))

    # Desenho dos canos
    for img_pipe, rect in obstaculos:
        screen.blit(img_pipe, (rect.x + mapa_x, rect.y))

    # Desenho do chão
    chao_x = -((-mapa_x) % gap_chao_background)
    screen.blit(recursos["chao"], (chao_x, config.CHAO_Y))

    # Desenho do player
    player.desenhar(screen, jogador, recursos)

    pygame.display.update()
