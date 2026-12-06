from pathlib import Path

DIRETORIO_BASE = Path(__file__).parent

#valores de janelas
TITULO_JOGO = "Flappy Bird"
FPS = 60
LARGURA_TELA = 288
ALTURA_TELA = 512
CHAO_Y = ALTURA_TELA - 30

#valores para fisica do player
PLAYER_POS_X = 48
GRAVIDADE = 0.001
FORCA_PULO = -0.35
PLAYER_ANIM_INTERVALO = 0.1

#valores para mapa e obstaculos
VEL_MAPA = 0.2
TAM_PASSO_GERAR_NOVO_ELEM = 220
GAP_ENTRE_CANOS = 110
Y_GAP_MIN_ENTRE_CANOS = 80
Y_GAP_MAX_ENTRE_CANOS = CHAO_Y - GAP_ENTRE_CANOS - 80