import random
import pygame
import config


def config_mapa(recursos):
    return {
        "mapa_x": 0,
        "coordenada_x_prox_elem": config.LARGURA_TELA,
        "proxima_linha_ponto": config.LARGURA_TELA + recursos["largura_pipe"],
        "obstaculos": [],
        "colliders": [],
    }


def verificar_ponto(estado_mapa, pos_x_player):
    pos_mundo_player = pos_x_player - estado_mapa["mapa_x"]
    if pos_mundo_player > estado_mapa["proxima_linha_ponto"]:
        estado_mapa["proxima_linha_ponto"] += config.TAM_PASSO_GERAR_NOVO_ELEM
        return 1
    return 0


def gerar_par_canos(estado_mapa, recursos, modo_noite):
    x = estado_mapa["coordenada_x_prox_elem"]
    y_topo_buraco = random.randint(
        config.Y_GAP_MIN_ENTRE_CANOS, config.Y_GAP_MAX_ENTRE_CANOS
    )

    if modo_noite:
        img_cima = recursos["pipe_vermelho_cima"]
        img_baixo = recursos["pipe_vermelho_baixo"]
    else:
        img_cima = recursos["pipe_verde_cima"]
        img_baixo = recursos["pipe_verde_baixo"]

    rect_cima = pygame.Rect(
        x,
        y_topo_buraco - recursos["altura_pipe"],
        recursos["largura_pipe"],
        recursos["altura_pipe"],
    )
    estado_mapa["obstaculos"].append((img_cima, rect_cima))
    estado_mapa["colliders"].append(rect_cima)

    rect_baixo = pygame.Rect(
        x,
        y_topo_buraco + config.GAP_ENTRE_CANOS,
        recursos["largura_pipe"],
        recursos["altura_pipe"],
    )
    estado_mapa["obstaculos"].append((img_baixo, rect_baixo))
    estado_mapa["colliders"].append(rect_baixo)

    estado_mapa["coordenada_x_prox_elem"] += config.TAM_PASSO_GERAR_NOVO_ELEM


def atualizar(estado_mapa, delta_time, recursos, modo_noite):
    old_mapa_x = estado_mapa["mapa_x"]
    estado_mapa["mapa_x"] -= config.VEL_MAPA * delta_time

    limite_direito_mapa = config.LARGURA_TELA - estado_mapa["mapa_x"]
    if limite_direito_mapa >= estado_mapa["coordenada_x_prox_elem"]:
        gerar_par_canos(estado_mapa, recursos, modo_noite)

    # Remover canos fora da tela
    while estado_mapa["colliders"] and (
        estado_mapa["colliders"][0].right + estado_mapa["mapa_x"] < 0
    ):
        estado_mapa["obstaculos"].pop(0)
        estado_mapa["colliders"].pop(0)

    return old_mapa_x


def desenhar(screen, estado_mapa, recursos, modo_noite):
    if modo_noite:
        bg = recursos["bg_noite"]
    else:
        bg = recursos["bg_dia"]

    largura_bg = bg.get_width()
    for x in range(0, config.LARGURA_TELA, largura_bg):
        screen.blit(bg, (x, 0))

    for img_pipe, rect in estado_mapa["obstaculos"]:
        screen.blit(img_pipe, (rect.x + estado_mapa["mapa_x"], rect.y))

    # Desenho do chão contínuo
    deslocamento = int((-estado_mapa["mapa_x"]) % recursos["largura_chao"])
    x = -deslocamento
    while x < config.LARGURA_TELA:
        screen.blit(recursos["chao"], (x, config.CHAO_Y))
        x += recursos["largura_chao"]
