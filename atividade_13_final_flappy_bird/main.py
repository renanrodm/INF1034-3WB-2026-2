import sys
import pygame
from pygame.locals import QUIT

import mapa
import assets
import config
import player
import telas

pygame.init()
pygame.display.set_caption(config.TITULO_JOGO)
clock = pygame.time.Clock()
screen = pygame.display.set_mode((config.LARGURA_TELA, config.ALTURA_TELA))

recursos = assets.carregar_assets()


def reiniciar_jogo():
    return player.config_player(), mapa.config_mapa(recursos)


jogador, estado_mapa = reiniciar_jogo()
estado_jogo = config.ESTADO_INICIO


while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if estado_jogo == config.ESTADO_INICIO:
            if (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE) or (
                event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
            ):
                estado_jogo = config.ESTADO_JOGANDO
                player.pular(jogador)

        elif estado_jogo == config.ESTADO_JOGANDO:
            if (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE) or (
                event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
            ):
                player.pular(jogador)
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                jogador, estado_mapa = reiniciar_jogo()

        elif estado_jogo in (config.ESTADO_GAME_OVER, config.ESTADO_VITORIA):
            if event.type == pygame.KEYDOWN and event.key in (
                pygame.K_r,
                pygame.K_SPACE,
            ):
                jogador, estado_mapa = reiniciar_jogo()
                estado_jogo = config.ESTADO_JOGANDO

    clock.tick(config.FPS)
    delta_time = clock.get_time()

    if estado_jogo == config.ESTADO_INICIO:
        player.atualizar_animacao(jogador, delta_time, recursos)
    elif estado_jogo == config.ESTADO_JOGANDO:
        old_mapa_x = mapa.atualizar(estado_mapa, delta_time, recursos)
        # ==================================
        #    MOVIMENTAÇÃO EIXOS E COLISÕES
        # ==================================
        collider_x = player.criar_collider(jogador, estado_mapa["mapa_x"], recursos)
        colidiu_x = collider_x.collidelist(estado_mapa["colliders"]) != -1
        if colidiu_x:
            estado_mapa["mapa_x"] = old_mapa_x
        # ==================================
        #    FÍSICA E ANIMAÇÃO DO PLAYER
        # ==================================
        colidiu_y = player.atualizar_fisica_y(
            jogador,
            delta_time,
            estado_mapa["mapa_x"],
            estado_mapa["colliders"],
            recursos,
        )
        player.atualizar_animacao(jogador, delta_time, recursos)
        if colidiu_x or colidiu_y:
            estado_jogo = config.ESTADO_GAME_OVER

    # ==================================
    #             DESENHOS
    # ==================================
    mapa.desenhar(screen, estado_mapa, recursos)
    player.desenhar(screen, jogador, recursos)

    if estado_jogo == config.ESTADO_INICIO:
        telas.desenhar_inicio(screen, recursos)
    elif estado_jogo == config.ESTADO_GAME_OVER:
        telas.desenhar_game_over(screen, recursos)
    elif estado_jogo == config.ESTADO_VITORIA:
        telas.desenhar_vitoria(screen, recursos)

    pygame.display.update()
