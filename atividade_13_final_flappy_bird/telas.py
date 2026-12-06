import pygame
import config


def desenhar_hud(screen, recursos, pontos, recorde):
    txt_pontos = recursos["fonte_texto"].render(
        f"Pontos: {pontos}", True, config.COR_BRANCO
    )
    txt_recorde = recursos["fonte_texto"].render(
        f"Recorde: {recorde}", True, config.COR_AMARELO
    )
    screen.blit(txt_pontos, (16, 14))
    screen.blit(txt_recorde, (config.LARGURA_TELA - txt_recorde.get_width() - 16, 14))

    if pontos > recorde:
        txt_novo = recursos["fonte_pequena"].render(
            "NOVO RECORDE!", True, config.COR_VERDE
        )
        screen.blit(txt_novo, txt_novo.get_rect(center=(config.LARGURA_TELA // 2, 24)))


def desenhar_painel(screen, recursos, titulo, cor_titulo, linhas):
    largura_box = 420
    altura_box = 220
    box_x = (config.LARGURA_TELA - largura_box) // 2
    box_y = (config.ALTURA_TELA - altura_box) // 2

    painel = pygame.Surface((largura_box, altura_box), pygame.SRCALPHA)
    painel.fill((0, 0, 0, 185))
    screen.blit(painel, (box_x, box_y))
    pygame.draw.rect(screen, cor_titulo, (box_x, box_y, largura_box, altura_box), 2)

    centro_x = config.LARGURA_TELA // 2
    txt_titulo = recursos["fonte_titulo"].render(titulo, True, cor_titulo)
    screen.blit(txt_titulo, txt_titulo.get_rect(center=(centro_x, box_y + 46)))

    for i in range(len(linhas)):
        texto = linhas[i]
        txt = recursos["fonte_texto"].render(texto, True, config.COR_BRANCO)
        screen.blit(txt, txt.get_rect(center=(centro_x, box_y + 108 + i * 32)))


def desenhar_inicio(screen, recursos, recorde):
    desenhar_painel(
        screen,
        recursos,
        "FLAPPY BIRD",
        config.COR_AMARELO,
        [
            f"Meta para vencer: bater {recorde} pontos",
            "ESPAÇO ou CLIQUE para voar",
            "Pressione ESPAÇO para começar",
        ],
    )


def desenhar_fim(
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
):
    largura_box = 460
    altura_box = 380
    box_x = (config.LARGURA_TELA - largura_box) // 2
    box_y = (config.ALTURA_TELA - altura_box) // 2
    centro_x = config.LARGURA_TELA // 2

    if vitoria:
        cor_titulo = config.COR_VERDE
        titulo = "NOVO RECORDE!"
        subtitulo = f"VITÓRIA! {pontos} pts (bateu o recorde de {recorde})"
    else:
        cor_titulo = config.COR_VERMELHO
        titulo = "GAME OVER"
        subtitulo = f"Sua pontuação: {pontos}  |  Recorde: {recorde}"

    painel = pygame.Surface((largura_box, altura_box), pygame.SRCALPHA)
    painel.fill((0, 0, 0, 200))
    screen.blit(painel, (box_x, box_y))
    pygame.draw.rect(screen, cor_titulo, (box_x, box_y, largura_box, altura_box), 2)

    txt_titulo = recursos["fonte_titulo"].render(titulo, True, cor_titulo)
    screen.blit(txt_titulo, txt_titulo.get_rect(center=(centro_x, box_y + 38)))

    txt_sub = recursos["fonte_pequena"].render(subtitulo, True, config.COR_BRANCO)
    screen.blit(txt_sub, txt_sub.get_rect(center=(centro_x, box_y + 78)))

    if pode_salvar and not salvou:
        txt_pedir = recursos["fonte_texto"].render(
            "Digite seu nome:", True, config.COR_BRANCO
        )
        txt_nome = recursos["fonte_texto"].render(
            nome_jogador + "_", True, config.COR_AMARELO
        )
        txt_acao = recursos["fonte_pequena"].render(
            "ENTER: salvar  |  ESC: reiniciar sem salvar", True, config.COR_CINZA
        )
        screen.blit(txt_pedir, txt_pedir.get_rect(center=(centro_x, box_y + 114)))
        screen.blit(txt_nome, txt_nome.get_rect(center=(centro_x, box_y + 144)))
        screen.blit(txt_acao, txt_acao.get_rect(center=(centro_x, box_y + 174)))
    else:
        if salvou:
            cor_msg = config.COR_VERDE
        else:
            cor_msg = config.COR_CINZA
        txt_msg = recursos["fonte_pequena"].render(mensagem_ranking, True, cor_msg)
        txt_acao = recursos["fonte_pequena"].render(
            "R ou ESPAÇO para jogar de novo", True, config.COR_BRANCO
        )
        screen.blit(txt_msg, txt_msg.get_rect(center=(centro_x, box_y + 126)))
        screen.blit(txt_acao, txt_acao.get_rect(center=(centro_x, box_y + 160)))

    # Top 5 do ranking
    txt_rank_titulo = recursos["fonte_texto"].render(
        "TOP 5 RANKING", True, config.COR_AMARELO
    )
    screen.blit(txt_rank_titulo, txt_rank_titulo.get_rect(center=(centro_x, box_y + 212)))

    top_5 = lista_ranking[:5]
    if len(top_5) == 0:
        txt_vazio = recursos["fonte_pequena"].render(
            "Nenhuma pontuação salva ainda", True, config.COR_CINZA
        )
        screen.blit(txt_vazio, txt_vazio.get_rect(center=(centro_x, box_y + 248)))
    else:
        for i in range(len(top_5)):
            nome = top_5[i][0]
            pts = top_5[i][1]
            linha = f"{i + 1}. {nome} - {pts} pts"
            txt_item = recursos["fonte_pequena"].render(linha, True, config.COR_BRANCO)
            screen.blit(
                txt_item, txt_item.get_rect(center=(centro_x, box_y + 244 + i * 24))
            )
