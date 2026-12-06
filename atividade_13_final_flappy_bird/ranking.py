import config


def pegar_pontos(item):
    return item[1]


def carregar_ranking():
    if not config.CAMINHO_RANKING.exists():
        return []

    pontuacoes = []
    with open(config.CAMINHO_RANKING, "r", encoding="utf-8") as arq:
        for linha in arq:
            linha = linha.strip()
            if ":" in linha:
                partes = linha.split(":", 1)
                nome = partes[0].strip()
                valor = partes[1].strip()
                if valor.isdigit():
                    pontuacoes.append((nome, int(valor)))

    pontuacoes.sort(key=pegar_pontos, reverse=True)
    return pontuacoes[: config.MAX_RANKING]


def obter_recorde(lista_ranking):
    if len(lista_ranking) > 0:
        return lista_ranking[0][1]
    return config.RECORDE_INICIAL


def pode_entrar_no_ranking(lista_ranking, pontos):
    if pontos <= 0:
        return False
    if len(lista_ranking) < config.MAX_RANKING:
        return True

    menor_pontuacao_top = lista_ranking[config.MAX_RANKING - 1][1]
    return pontos > menor_pontuacao_top


def salvar_pontuacao(nome, pontos):
    lista = carregar_ranking()
    nome_normalizado = nome.lower()
    indice_existente = -1

    for i in range(len(lista)):
        if lista[i][0].lower() == nome_normalizado:
            indice_existente = i
            break

    if indice_existente != -1:
        pontos_antigos = lista[indice_existente][1]
        if pontos > pontos_antigos:
            lista[indice_existente] = (nome, pontos)
            mensagem = "Recorde pessoal atualizado!"
        else:
            return lista, f"Seu recorde já é {pontos_antigos} pts!"
    else:
        lista.append((nome, pontos))
        mensagem = "Pontuação salva no ranking!"

    lista.sort(key=pegar_pontos, reverse=True)
    lista = lista[: config.MAX_RANKING]

    with open(config.CAMINHO_RANKING, "w", encoding="utf-8") as arq:
        for i in range(len(lista)):
            arq.write(f"{lista[i][0]}: {lista[i][1]}\n")

    return lista, mensagem
