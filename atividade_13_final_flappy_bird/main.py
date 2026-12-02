import pygame, sys
from pygame.locals import QUIT
from pathlib import Path
import random
DIRETORIO_BASE = Path(__file__).parent


pygame.init()
pygame.display.set_caption('Flappy Bird')
clock = pygame.time.Clock()
game_over = False
nome_jogador = ""
fonte_pequena = pygame.font.Font(None, 28)
def salvar_pontuacao(nome, pontos):
    caminho = DIRETORIO_BASE / "pontuacoes.txt"
    with open(caminho, "a", encoding="utf-8") as arq:
        arq.write(f"{nome}: {pontos}\n")

bg = pygame.image.load(DIRETORIO_BASE / "assets" / "background-night.png")
LARGURA_BACKGROUND, ALTURA_BACKGROUND = bg.get_size()

screen = pygame.display.set_mode((LARGURA_BACKGROUND, ALTURA_BACKGROUND))
bg = bg.convert()

pipe_cano_baixo = pygame.image.load(DIRETORIO_BASE / "assets" / "pipe-red.png").convert_alpha()
pipe_cano_cima = pygame.transform.flip(pipe_cano_baixo, False, True)
yellowbird_downflap = pygame.image.load(DIRETORIO_BASE / "assets" / "player" /
"yellowbird-downflap.png").convert_alpha()
yellowbird_midflap = pygame.image.load(DIRETORIO_BASE / "assets" / "player" /
"yellowbird-midflap.png").convert_alpha()
yellowbird_upflap = pygame.image.load(DIRETORIO_BASE / "assets" / "player" /
"yellowbird-upflap.png").convert_alpha()
chao = pygame.image.load(DIRETORIO_BASE / "assets" / "base.png").convert()


LARGURA_PIPE_CANO, ALTURA_PIPE_CANO = pipe_cano_baixo.get_size()

yellowbird_frames = [yellowbird_downflap, yellowbird_midflap, yellowbird_upflap]
LARGURA_YELLOWBIRD, ALTURA_YELLOWBIRD = yellowbird_frames[0].get_size()


LARGURA_CHAO, ALTURA_CHAO = chao.get_size()
CHAO_Y = ALTURA_BACKGROUND - 30

screen = pygame.display.set_mode((LARGURA_BACKGROUND, ALTURA_BACKGROUND))

tile_size_joguinho = 64

yellowbird_anim_time = 0
yellowbird_curr_frame = 0

pos_x = 48
pos_y = 0
vel_y = 0
gravidade = 0.001

mapa_x = 0 
TAM_PASSO_GERAR_NOVO_ELEM = 220
coordenada_x_prox_elem = LARGURA_BACKGROUND
vel_mapa = 0.2

pontos = 0
linha_de_chegada = LARGURA_BACKGROUND + LARGURA_PIPE_CANO
fonte_pontos = pygame.font.Font(None, 48)

tiles_mapa = {
    "D": (0, 0, tile_size_joguinho, tile_size_joguinho), 
    "U": (64, 0, tile_size_joguinho, tile_size_joguinho),
}

obstaculos = []      
colliders_mapa = []

GAP_ENTRE_CANOS = 110
Y_GAP_MIN_ENTRE_CANOS = 80
Y_GAP_MAX_ENTRE_CANOS = CHAO_Y - GAP_ENTRE_CANOS - 80


while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if not game_over:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                vel_y = -0.35 #valores negativos aqui sobem no eixo y (esquisito!!)
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                vel_y = -0.35
        else:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    nome_jogador = nome_jogador[:-1]
                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    if nome_jogador.strip() != "":
                        salvar_pontuacao(nome_jogador.strip(), pontos)
                        # reinicia o jogo
                        mapa_x = 0
                        pos_y = 0
                        vel_y = 0
                        pontos = 0
                        coordenada_x_prox_elem = LARGURA_BACKGROUND
                        linha_de_chegada = LARGURA_BACKGROUND + LARGURA_PIPE_CANO
                        obstaculos.clear()
                        colliders_mapa.clear()
                        nome_jogador = ""
                        game_over = False
                elif event.unicode.isprintable() and len(nome_jogador) < 12:
                    nome_jogador += event.unicode
            

    clock.tick(60)
    delta_time = clock.get_time()
    if not game_over:
        old_mapa_x = mapa_x
        mapa_x = mapa_x - vel_mapa * delta_time #mapa andando

        # ==================================
        #       pontuação
        # ==================================
        posicao_passaro_na_tela = pos_x - mapa_x
        if posicao_passaro_na_tela > linha_de_chegada:
            pontos += 1
            linha_de_chegada += TAM_PASSO_GERAR_NOVO_ELEM
            print(f"Pontos: {pontos}")


        # ==================================
        #       MOVIMENTAÇÃO EIXOS E COLISÕES
        # ==================================
        LIMITE_DIREITO_MAPA = LARGURA_BACKGROUND - mapa_x

        if LIMITE_DIREITO_MAPA >= coordenada_x_prox_elem:
            y_topo_buraco = random.randint(Y_GAP_MIN_ENTRE_CANOS, Y_GAP_MAX_ENTRE_CANOS)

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
                y_topo_buraco + GAP_ENTRE_CANOS,
                LARGURA_PIPE_CANO,
                ALTURA_PIPE_CANO
            )
            obstaculos.append((pipe_cano_baixo, rect_baixo))
            colliders_mapa.append(rect_baixo)

            coordenada_x_prox_elem += TAM_PASSO_GERAR_NOVO_ELEM
        
        #logica pra deletar os canos gerados q n aparecem mais na tela
        while (len(colliders_mapa) > 0) and (colliders_mapa[0].right + mapa_x < 0):
            obstaculos.pop(0) 
            colliders_mapa.pop(0)
        
        vel_y = vel_y + gravidade * delta_time #Acelerando a cada loop (valores positivos descem no eixo y)
        pos_y += vel_y * delta_time #posicao y sempre em relação a velocidade.

        if pos_y + ALTURA_YELLOWBIRD > CHAO_Y:
            pos_y = CHAO_Y - ALTURA_YELLOWBIRD
            vel_y = 0

        collider_jogador = pygame.Rect(pos_x - mapa_x, pos_y, LARGURA_YELLOWBIRD, ALTURA_YELLOWBIRD)
        if collider_jogador.collidelist(colliders_mapa) != -1:
            game_over = True

        # ==================================
        #         ANIMAÇÃO PLAYER
        # ==================================
            
        total_frames = len(yellowbird_frames)


        yellowbird_curr_frame = yellowbird_curr_frame % total_frames

        yellowbird_anim_time = yellowbird_anim_time + delta_time
        if yellowbird_anim_time / 1000 > 0.1:
            yellowbird_curr_frame = (yellowbird_curr_frame + 1) % total_frames
            yellowbird_anim_time = 0

    # ==================================
    #             DESENHOS
    # ==================================
    screen.blit(bg, (0, 0))


    
    #           DESENHO DOS CANOS
    for img_pipe, rect in obstaculos: #Desenho dos canos
        screen.blit(img_pipe, (rect.x + mapa_x, rect.y))

    #           DESENHO DO CHÃO
    GAP_CHAO_BACKGROUND = LARGURA_CHAO - LARGURA_BACKGROUND
    chao_x = -((-mapa_x) % GAP_CHAO_BACKGROUND)
    screen.blit(chao, (chao_x, CHAO_Y))

    #           DESENHO DO YELLOWBIRD
    frame_atual = yellowbird_frames[yellowbird_curr_frame]
    screen.blit(frame_atual, (pos_x, pos_y)) #Desenha o player 

    if game_over:
        pygame.draw.rect(screen, (0, 0, 0), (24, 150, LARGURA_BACKGROUND - 48, 170))

        txt_go = fonte_pontos.render("GAME OVER", True, (255, 80, 80))
        txt_pts = fonte_pequena.render(f"Pontos: {pontos}", True, (255, 255, 255))
        txt_pedir = fonte_pequena.render("Digite seu nome:", True, (255, 255, 255))
        txt_nome = fonte_pequena.render(nome_jogador + "_", True, (255, 255, 0))
        txt_enter = fonte_pequena.render("ENTER para salvar", True, (180, 180, 180))

        screen.blit(txt_go, txt_go.get_rect(center=(LARGURA_BACKGROUND // 2, 180)))
        screen.blit(txt_pts, txt_pts.get_rect(center=(LARGURA_BACKGROUND // 2, 215)))
        screen.blit(txt_pedir, txt_pedir.get_rect(center=(LARGURA_BACKGROUND // 2, 245)))
        screen.blit(txt_nome, txt_nome.get_rect(center=(LARGURA_BACKGROUND // 2, 272)))
        screen.blit(txt_enter, txt_enter.get_rect(center=(LARGURA_BACKGROUND // 2, 302)))

    

    pygame.display.update()