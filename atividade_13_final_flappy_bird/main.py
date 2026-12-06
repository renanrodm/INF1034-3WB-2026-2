import random
import sys
import pygame
from pygame.locals import QUIT

import mapa
import assets
import config
import player

pygame.init()
pygame.display.set_caption(config.TITULO_JOGO)
clock = pygame.time.Clock()
screen = pygame.display.set_mode((config.LARGURA_TELA, config.ALTURA_TELA))

recursos = assets.carregar_assets()
jogador = player.config_player()
estado_mapa = mapa.config_mapa(recursos)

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
    
    old_mapa_x = mapa.atualizar(estado_mapa, delta_time, recursos)

    # ==================================
    #    MOVIMENTAÇÃO EIXOS E COLISÕES
    # ==================================
    collider_jogador_x = player.criar_collider(jogador, estado_mapa["mapa_x"], recursos)
    if collider_jogador_x.collidelist(estado_mapa["colliders"]) != -1:
        estado_mapa["mapa_x"] = old_mapa_x

    # ==================================
    #    FÍSICA E ANIMAÇÃO DO PLAYER
    # ==================================
    player.atualizar_fisica_y(jogador, delta_time, estado_mapa["mapa_x"], estado_mapa["colliders"], recursos)
    player.atualizar_animacao(jogador, delta_time, recursos)

    # ==================================
    #             DESENHOS
    # ==================================
    mapa.desenhar(screen, estado_mapa, recursos)
    player.desenhar(screen, jogador, recursos)

    pygame.display.update()
