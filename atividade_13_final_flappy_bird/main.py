import sys
import pygame
from pygame.locals import QUIT

import assets
import config
import mapa
import player
import ranking
import telas

pygame.init()
pygame.display.set_caption(config.TITULO_JOGO)
clock = pygame.time.Clock()
screen = pygame.display.set_mode((config.LARGURA_TELA, config.ALTURA_TELA))

recursos = assets.carregar_assets()
lista_ranking = ranking.carregar_ranking()


def reiniciar_jogo():
    novo_jogador = player.config_player()
    novo_mapa = mapa.config_mapa(recursos)
    novo_recorde = ranking.obter_recorde(lista_ranking)
    return novo_jogador, novo_mapa, novo_recorde


jogador, estado_mapa, recorde = reiniciar_jogo()
pontos = 0
nome_jogador = ""
pode_salvar = False
salvou = False
mensagem_ranking = ""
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
                jogador, estado_mapa, recorde = reiniciar_jogo()
                pontos = 0
                nome_jogador = ""
                pode_salvar = False
                salvou = False
                mensagem_ranking = ""

        elif estado_jogo in (config.ESTADO_GAME_OVER, config.ESTADO_VITORIA):
            if event.type == pygame.KEYDOWN:
                if pode_salvar and not salvou:
                    if event.key == pygame.K_ESCAPE:
                        jogador, estado_mapa, recorde = reiniciar_jogo()
                        pontos = 0
                        nome_jogador = ""
                        pode_salvar = False
                        salvou = False
                        mensagem_ranking = ""
                        estado_jogo = config.ESTADO_JOGANDO
                    elif event.key == pygame.K_BACKSPACE:
                        nome_jogador = nome_jogador[:-1]
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        if nome_jogador.strip() != "":
                            lista_ranking, mensagem_ranking = ranking.salvar_pontuacao(
                                nome_jogador.strip(), pontos
                            )
                            salvou = True
                    elif (
                        event.unicode.isprintable()
                        and len(nome_jogador) < config.MAX_TAM_NOME
                    ):
                        nome_jogador += event.unicode
                else:
                    if event.key in (pygame.K_r, pygame.K_SPACE):
                        jogador, estado_mapa, recorde = reiniciar_jogo()
                        pontos = 0
                        nome_jogador = ""
                        pode_salvar = False
                        salvou = False
                        mensagem_ranking = ""
                        estado_jogo = config.ESTADO_JOGANDO

    clock.tick(config.FPS)
    delta_time = clock.get_time()

    if estado_jogo == config.ESTADO_INICIO:
        player.atualizar_animacao(jogador, delta_time, recursos)

    elif estado_jogo == config.ESTADO_JOGANDO:
        old_mapa_x = mapa.atualizar(estado_mapa, delta_time, recursos)
        pontos += mapa.verificar_ponto(estado_mapa, jogador["pos_x"])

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
            if pontos > recorde:
                estado_jogo = config.ESTADO_VITORIA
            else:
                estado_jogo = config.ESTADO_GAME_OVER

            pode_salvar = ranking.pode_entrar_no_ranking(lista_ranking, pontos)
            if not pode_salvar:
                if pontos <= 0:
                    mensagem_ranking = "Faça pelo menos 1 ponto para entrar no ranking"
                else:
                    nota_corte = lista_ranking[config.MAX_RANKING - 1][1]
                    mensagem_ranking = (
                        f"Faça mais de {nota_corte} pts para entrar no Top 5"
                    )

    # ==================================
    #             DESENHOS
    # ==================================
    mapa.desenhar(screen, estado_mapa, recursos)
    player.desenhar(screen, jogador, recursos)

    if estado_jogo == config.ESTADO_INICIO:
        telas.desenhar_inicio(screen, recursos, recorde)
    elif estado_jogo == config.ESTADO_JOGANDO:
        telas.desenhar_hud(screen, recursos, pontos, recorde)
    elif estado_jogo in (config.ESTADO_GAME_OVER, config.ESTADO_VITORIA):
        vitoria = estado_jogo == config.ESTADO_VITORIA
        telas.desenhar_fim(
            screen,
            recursos,
            vitoria,
            pontos,
            recorde,
            nome_jogador,
            pode_salvar,
            salvou,
            mensagem_ranking,
            lista_ranking,
        )

    pygame.display.update()
