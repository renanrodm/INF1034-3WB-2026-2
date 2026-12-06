import pygame
import config


def config_player(skin="amarelo"):
    return {
        "pos_x": config.PLAYER_POS_X,
        "pos_y": config.PLAYER_POS_Y_INICIAL,
        "vel_y": 0,
        "anim_time": 0,
        "curr_frame": 0,
        "skin": skin,
    }


def pular(jogador):
    jogador["vel_y"] = config.FORCA_PULO


def criar_collider(jogador, mapa_x, recursos):
    return pygame.Rect(
        jogador["pos_x"] - mapa_x,
        jogador["pos_y"],
        recursos["largura_player"],
        recursos["altura_player"],
    )


def atualizar_fisica_y(jogador, delta_time, mapa_x, colliders_mapa, recursos):
    old_pos_y = jogador["pos_y"]
    jogador["vel_y"] += config.GRAVIDADE * delta_time
    jogador["pos_y"] += jogador["vel_y"] * delta_time

    # Não deixa o jogador ultrapassar o teto
    if jogador["pos_y"] < 0:
        jogador["pos_y"] = 0
        jogador["vel_y"] = 0

    colidiu = False

    # Não deixa o jogador ultrapassar o chão
    if (jogador["pos_y"] + recursos["altura_player"]) > config.CHAO_Y:
        jogador["pos_y"] = config.CHAO_Y - recursos["altura_player"]
        jogador["vel_y"] = 0
        colidiu = True

    collider_y = criar_collider(jogador, mapa_x, recursos)
    if collider_y.collidelist(colliders_mapa) != -1:
        jogador["pos_y"] = old_pos_y
        jogador["vel_y"] = 0
        colidiu = True

    return colidiu


def atualizar_animacao(jogador, delta_time, recursos):
    frames = recursos["skins"][jogador["skin"]]
    total_frames = len(frames)
    jogador["anim_time"] += delta_time

    if jogador["anim_time"] / 1000 > config.PLAYER_ANIM_INTERVALO:
        jogador["curr_frame"] = (jogador["curr_frame"] + 1) % total_frames
        jogador["anim_time"] = 0


def desenhar(screen, jogador, recursos):
    frames = recursos["skins"][jogador["skin"]]
    frame_atual = frames[jogador["curr_frame"]]
    screen.blit(frame_atual, (jogador["pos_x"], jogador["pos_y"]))
