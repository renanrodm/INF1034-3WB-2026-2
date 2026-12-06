import pygame
import config


def carregar_assets():
    pasta_assets = config.DIRETORIO_BASE / "assets"
    
    bg = pygame.image.load(pasta_assets / "background-night.png").convert()
    pipe_cano_baixo = pygame.image.load(pasta_assets / "pipe-red.png").convert_alpha()
    pipe_cano_cima = pygame.transform.flip(pipe_cano_baixo, False, True)
    
    yellowbird_frames = [
        pygame.image.load(pasta_assets / "player" / "yellowbird-downflap.png").convert_alpha(),
        pygame.image.load(pasta_assets / "player" / "yellowbird-midflap.png").convert_alpha(),
        pygame.image.load(pasta_assets / "player" / "yellowbird-upflap.png").convert_alpha(),
    ]
    
    chao = pygame.image.load(pasta_assets / "base.png").convert()
    
    largura_pipe, altura_pipe = pipe_cano_baixo.get_size()
    largura_player, altura_player = yellowbird_frames[0].get_size()
    largura_chao, altura_chao = chao.get_size()
    
    #A ideia para retornar um dicionario é facilitar acesso e legibilidade na main
    return {
         "bg": bg,
            "pipe_baixo": pipe_cano_baixo,
            "pipe_cima": pipe_cano_cima,
            "yellowbird_frames": yellowbird_frames,
            "chao": chao,
            "largura_pipe": largura_pipe,
            "altura_pipe": altura_pipe,
            "largura_player": largura_player,
            "altura_player": altura_player,
            "largura_chao": largura_chao,
            "altura_chao": altura_chao,
    }
    
    