import pygame
import config


def carregar_fonte(tamanho):
    if config.CAMINHO_FONTE.exists():
        return pygame.font.Font(str(config.CAMINHO_FONTE), tamanho)
    return pygame.font.Font(None, tamanho)


def carregar_som(caminho):
    if pygame.mixer.get_init() is not None and caminho.exists():
        return pygame.mixer.Sound(str(caminho))
    return None


def tocar_som(recursos, nome):
    som = recursos["sons"][nome]
    if som is not None:
        som.play()


def carregar_frames_passaro(pasta_player, prefixo):
    return [
        pygame.image.load(pasta_player / f"{prefixo}-downflap.png").convert_alpha(),
        pygame.image.load(pasta_player / f"{prefixo}-midflap.png").convert_alpha(),
        pygame.image.load(pasta_player / f"{prefixo}-upflap.png").convert_alpha(),
    ]


def carregar_assets():
    pasta_assets = config.DIRETORIO_BASE / "assets"
    pasta_player = pasta_assets / "player"
    pasta_ui = pasta_assets / "ui"
    pasta_numeros = pasta_assets / "numeros"
    pasta_audio = pasta_assets / "audio"

    bg_dia = pygame.image.load(pasta_assets / "background-day.png").convert()
    bg_noite = pygame.image.load(pasta_assets / "background-night.png").convert()

    pipe_verde_baixo = pygame.image.load(pasta_assets / "pipe-green.png").convert_alpha()
    pipe_verde_cima = pygame.transform.flip(pipe_verde_baixo, False, True)

    pipe_vermelho_baixo = pygame.image.load(
        pasta_assets / "pipe-red.png"
    ).convert_alpha()
    pipe_vermelho_cima = pygame.transform.flip(pipe_vermelho_baixo, False, True)

    skins = {
        "amarelo": carregar_frames_passaro(pasta_player, "yellowbird"),
        "azul": carregar_frames_passaro(pasta_player, "bluebird"),
        "vermelho": carregar_frames_passaro(pasta_player, "redbird"),
    }

    chao = pygame.image.load(pasta_assets / "base.png").convert()
    img_inicio = pygame.image.load(pasta_ui / "message.png").convert_alpha()
    img_gameover = pygame.image.load(pasta_ui / "gameover.png").convert_alpha()

    numeros = []
    for digito in range(10):
        img_num = pygame.image.load(pasta_numeros / f"{digito}.png").convert_alpha()
        numeros.append(img_num)

    sons = {
        "pulo": carregar_som(pasta_audio / "wing.wav"),
        "ponto": carregar_som(pasta_audio / "point.wav"),
        "batida": carregar_som(pasta_audio / "hit.wav"),
        "morte": carregar_som(pasta_audio / "die.wav"),
        "troca": carregar_som(pasta_audio / "swoosh.wav"),
    }

    largura_pipe, altura_pipe = pipe_verde_baixo.get_size()
    largura_player, altura_player = skins["amarelo"][0].get_size()
    largura_chao = chao.get_width()

    return {
        "bg_dia": bg_dia,
        "bg_noite": bg_noite,
        "pipe_verde_baixo": pipe_verde_baixo,
        "pipe_verde_cima": pipe_verde_cima,
        "pipe_vermelho_baixo": pipe_vermelho_baixo,
        "pipe_vermelho_cima": pipe_vermelho_cima,
        "skins": skins,
        "chao": chao,
        "img_inicio": img_inicio,
        "img_gameover": img_gameover,
        "numeros": numeros,
        "sons": sons,
        "largura_pipe": largura_pipe,
        "altura_pipe": altura_pipe,
        "largura_player": largura_player,
        "altura_player": altura_player,
        "largura_chao": largura_chao,
        "fonte_titulo": carregar_fonte(52),
        "fonte_texto": carregar_fonte(28),
        "fonte_pequena": carregar_fonte(24),
    }
