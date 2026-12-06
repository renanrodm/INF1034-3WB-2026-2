import pygame
import config


def desenhar_placar_numeros(screen, recursos, pontos, y_topo):
    texto_pontos = str(pontos)
    espaco = 2
    largura_total = 0

    for caractere in texto_pontos:
        img = recursos["numeros"][int(caractere)]
        largura_total += img.get_width() + espaco
    largura_total -= espaco

    x_atual = (config.LARGURA_TELA - largura_total) // 2
    for caractere in texto_pontos:
        img = recursos["numeros"][int(caractere)]
        screen.blit(img, (x_atual, y_topo))
        x_atual += img.get_width() + espaco


def desenhar_hud(screen, recursos, pontos, recorde):
    desenhar_placar_numeros(screen, recursos, pontos, 18)

    txt_recorde = recursos["fonte_pequena"].render(
        f"Recorde: {recorde}", True, config.COR_AMARELO
    )
    screen.blit(txt_recorde, (config.LARGURA_TELA - txt_recorde.get_width() - 16, 16))

    if pontos > recorde:
        txt_novo = recursos["fonte_pequena"].render(
            "NOVO RECORDE!", True, config.COR_VERDE
        )
        screen.blit(txt_novo, txt_novo.get_rect(center=(config.LARGURA_TELA // 2, 66)))


def desenhar_inicio(screen, recursos, recorde, skin_atual):
    centro_x = config.LARGURA_TELA // 2

    img_inicio = recursos["img_inicio"]
    screen.blit(img_inicio, img_inicio.get_rect(center=(centro_x, 185)))

    # Faixa inferior com meta e seletor de cor do pássaro
    largura_box = 440
    altura_box = 96
    box_x = (config.LARGURA_TELA - largura_box) // 2
    box_y = 345

    painel = pygame.Surface((largura_box, altura_box), pygame.SRCALPHA)
    painel.fill((0, 0, 0, 170))
    screen.blit(painel, (box_x, box_y))
    pygame.draw.rect(
        screen, config.COR_AMARELO, (box_x, box_y, largura_box, altura_box), 2
    )

    txt_meta = recursos["fonte_texto"].render(
        f"Recorde a bater: {recorde} pontos", True, config.COR_BRANCO
    )
    screen.blit(txt_meta, txt_meta.get_rect(center=(centro_x, box_y + 26)))

    txt_skin = recursos["fonte_pequena"].render(
        f"Pássaro ({skin_atual}): [1] Amarelo  [2] Azul  [3] Vermelho",
        True,
        config.COR_AMARELO,
    )
    screen.blit(txt_skin, txt_skin.get_rect(center=(centro_x, box_y + 64)))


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
        cor_borda = config.COR_VERDE
        subtitulo = f"VITÓRIA! {pontos} pts (bateu o recorde de {recorde})"
    else:
        cor_borda = config.COR_VERMELHO
        subtitulo = f"Sua pontuação: {pontos}  |  Recorde: {recorde}"

    painel = pygame.Surface((largura_box, altura_box), pygame.SRCALPHA)
    painel.fill((0, 0, 0, 200))
    screen.blit(painel, (box_x, box_y))
    pygame.draw.rect(screen, cor_borda, (box_x, box_y, largura_box, altura_box), 2)

    if vitoria:
        txt_titulo = recursos["fonte_titulo"].render(
            "NOVO RECORDE!", True, config.COR_VERDE
        )
        screen.blit(txt_titulo, txt_titulo.get_rect(center=(centro_x, box_y + 38)))
    else:
        img_go = recursos["img_gameover"]
        screen.blit(img_go, img_go.get_rect(center=(centro_x, box_y + 38)))

    txt_sub = recursos["fonte_pequena"].render(subtitulo, True, config.COR_BRANCO)
    screen.blit(txt_sub, txt_sub.get_rect(center=(centro_x, box_y + 80)))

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

    top_5 = lista_ranking[: config.MAX_RANKING]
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
