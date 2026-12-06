import pygame
import config


def desenhar_painel(screen, recursos, titulo, cor_titulo, linhas):
    # Caixa escura semitransparente no centro da tela
    largura_box, altura_box = 420, 210
    box_x = (config.LARGURA_TELA - largura_box) // 2
    box_y = (config.ALTURA_TELA - altura_box) // 2

    painel = pygame.Surface((largura_box, altura_box), pygame.SRCALPHA)
    painel.fill((0, 0, 0, 185))
    screen.blit(painel, (box_x, box_y))
    pygame.draw.rect(screen, cor_titulo, (box_x, box_y, largura_box, altura_box), 2)

    centro_x = config.LARGURA_TELA // 2
    txt_titulo = recursos["fonte_titulo"].render(titulo, True, cor_titulo)
    screen.blit(txt_titulo, txt_titulo.get_rect(center=(centro_x, box_y + 50)))

    for i, texto in enumerate(linhas):
        txt = recursos["fonte_texto"].render(texto, True, config.COR_BRANCO)
        screen.blit(txt, txt.get_rect(center=(centro_x, box_y + 115 + i * 34)))


def desenhar_inicio(screen, recursos):
    desenhar_painel(
        screen,
        recursos,
        "FLAPPY BIRD",
        config.COR_AMARELO,
        [
            "ESPAÇO ou CLIQUE para voar",
            "Pressione ESPAÇO para começar",
        ],
    )


def desenhar_game_over(screen, recursos):
    desenhar_painel(
        screen,
        recursos,
        "GAME OVER",
        config.COR_VERMELHO,
        [
            "Você colidiu com um obstáculo!",
            "Pressione R ou ESPAÇO para reiniciar",
        ],
    )


def desenhar_vitoria(screen, recursos):
    desenhar_painel(
        screen,
        recursos,
        "VITÓRIA!",
        config.COR_VERDE,
        [
            "Parabéns, você completou a fase!",
            "Pressione R ou ESPAÇO para jogar de novo",
        ],
    )
