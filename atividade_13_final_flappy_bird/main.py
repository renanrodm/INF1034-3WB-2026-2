import pygame, sys
from pygame.locals import QUIT
import random
import config

pygame.init()
pygame.display.set_caption(config.TITULO_JOGO)
clock = pygame.time.Clock()
screen = pygame.display.set_mode((config.LARGURA_TELA, config.ALTURA_TELA))

bg = pygame.image.load(config.DIRETORIO_BASE / "assets" / "background-night.png").convert()
pipe_cano_baixo = pygame.image.load(config.DIRETORIO_BASE / "assets" / "pipe-red.png").convert_alpha()
pipe_cano_cima = pygame.transform.flip(pipe_cano_baixo, False, True)
yellowbird_downflap = pygame.image.load(
    config.DIRETORIO_BASE / "assets" / "player" / "yellowbird-downflap.png"
).convert_alpha()
yellowbird_midflap = pygame.image.load(
    config.DIRETORIO_BASE / "assets" / "player" / "yellowbird-midflap.png"
).convert_alpha()
yellowbird_upflap = pygame.image.load(
    config.DIRETORIO_BASE / "assets" / "player" / "yellowbird-upflap.png"
).convert_alpha()
chao = pygame.image.load(config.DIRETORIO_BASE / "assets" / "base.png").convert()

LARGURA_PIPE_CANO, ALTURA_PIPE_CANO = pipe_cano_baixo.get_size()

yellowbird_frames = [yellowbird_downflap, yellowbird_midflap, yellowbird_upflap]
LARGURA_YELLOWBIRD, ALTURA_YELLOWBIRD = yellowbird_frames[0].get_size()

LARGURA_CHAO, ALTURA_CHAO = chao.get_size()

yellowbird_anim_time = 0
yellowbird_curr_frame = 0

pos_x = config.PLAYER_POS_X
pos_y = 0
vel_y = 0

mapa_x = 0
coordenada_x_prox_elem = config.LARGURA_TELA

obstaculos = []
colliders_mapa = []


while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                vel_y = config.FORCA_PULO  # valores negativos aqui sobem no eixo y (esquisito!!)
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                vel_y = config.FORCA_PULO

    clock.tick(config.FPS)
    delta_time = clock.get_time()
    old_mapa_x = mapa_x
    mapa_x = mapa_x - config.VEL_MAPA * delta_time  # mapa andando

    # ==================================
    #       MOVIMENTAÇÃO EIXOS E COLISÕES
    # ==================================
    LIMITE_DIREITO_MAPA = config.LARGURA_TELA - mapa_x

    if LIMITE_DIREITO_MAPA >= coordenada_x_prox_elem:
        y_topo_buraco = random.randint(config.Y_GAP_MIN_ENTRE_CANOS, config.Y_GAP_MAX_ENTRE_CANOS)

        rect_cima = pygame.Rect(
            coordenada_x_prox_elem,
            y_topo_buraco - ALTURA_PIPE_CANO,
            LARGURA_PIPE_CANO,
            ALTURA_PIPE_CANO
        )
        obstaculos.append((pipe_cano_cima, rect_cima))
        colliders_mapa.append(rect_cima)

        rect_baixo = pygame.Rect(
            coordenada_x_prox_elem,
            y_topo_buraco + config.GAP_ENTRE_CANOS,
            LARGURA_PIPE_CANO,
            ALTURA_PIPE_CANO
        )
        obstaculos.append((pipe_cano_baixo, rect_baixo))
        colliders_mapa.append(rect_baixo)

        coordenada_x_prox_elem += config.TAM_PASSO_GERAR_NOVO_ELEM

    # logica pra deletar os canos gerados q n aparecem mais na tela
    while (len(colliders_mapa) > 0) and (colliders_mapa[0].right + mapa_x < 0):
        obstaculos.pop(0)
        colliders_mapa.pop(0)

    collider_jogador_x = pygame.Rect(pos_x - mapa_x, pos_y, LARGURA_YELLOWBIRD, ALTURA_YELLOWBIRD)
    idx_x = collider_jogador_x.collidelist(colliders_mapa)
    if idx_x != -1:
        mapa_x = old_mapa_x

    old_pos_y = pos_y
    vel_y = vel_y + config.GRAVIDADE * delta_time  # Acelerando a cada loop (valores positivos descem no eixo y)
    pos_y += vel_y * delta_time  # posicao y sempre em relação a velocidade.

    if pos_y + ALTURA_YELLOWBIRD > config.CHAO_Y:
        pos_y = config.CHAO_Y - ALTURA_YELLOWBIRD
        vel_y = 0

    collider_jogador_y = pygame.Rect(pos_x - mapa_x, pos_y, LARGURA_YELLOWBIRD, ALTURA_YELLOWBIRD)
    indice_colisor = collider_jogador_y.collidelist(colliders_mapa)
    if indice_colisor != -1:
        pos_y = old_pos_y
        vel_y = 0
        texto_colisao = str(colliders_mapa[indice_colisor])

    # ==================================
    #         ANIMAÇÃO PLAYER
    # ==================================
    total_frames = len(yellowbird_frames)

    yellowbird_curr_frame = yellowbird_curr_frame % total_frames

    yellowbird_anim_time = yellowbird_anim_time + delta_time
    if yellowbird_anim_time / 1000 > config.PLAYER_ANIM_INTERVALO:
        yellowbird_curr_frame = (yellowbird_curr_frame + 1) % total_frames
        yellowbird_anim_time = 0

    # ==================================
    #             DESENHOS
    # ==================================
    screen.blit(bg, (0, 0))

    #           DESENHO DOS CANOS
    for img_pipe, rect in obstaculos:  # Desenho dos canos
        screen.blit(img_pipe, (rect.x + mapa_x, rect.y))

    #           DESENHO DO CHÃO
    GAP_CHAO_BACKGROUND = LARGURA_CHAO - config.LARGURA_TELA
    chao_x = -((-mapa_x) % GAP_CHAO_BACKGROUND)
    screen.blit(chao, (chao_x, config.CHAO_Y))

    #           DESENHO DO YELLOWBIRD
    frame_atual = yellowbird_frames[yellowbird_curr_frame]
    screen.blit(frame_atual, (pos_x, pos_y))  # Desenha o player

    pygame.display.update()
