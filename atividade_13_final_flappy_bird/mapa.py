import random
import pygame 
import config

def config_mapa(recursos):
    return{
        "mapa_x": 0,
        "coordenada_x_prox_elem": config.LARGURA_TELA,
        "gap_chao_background": recursos["largura_chao"] - config.LARGURA_TELA,
        "obstaculos": [],
        "colliders": [],
    }

def gerar_par_canos(estado_mapa, recursos):
    x = estado_mapa["coordenada_x_prox_elem"]
    y_topo_buraco = random.randint(config.Y_GAP_MIN_ENTRE_CANOS, config.Y_GAP_MAX_ENTRE_CANOS)
    
    rect_cima = pygame.Rect(
        x,
        y_topo_buraco - recursos["altura_pipe"],
        recursos["largura_pipe"],
        recursos["altura_pipe"],
    )
    
    estado_mapa["obstaculos"].append((recursos["pipe_cima"], rect_cima))
    estado_mapa["colliders"].append(rect_cima)
    
    rect_baixo = pygame.Rect(
        x,
        y_topo_buraco + config.GAP_ENTRE_CANOS,
        recursos["largura_pipe"],
        recursos["altura_pipe"],
    )
    estado_mapa["obstaculos"].append((recursos["pipe_baixo"], rect_baixo))
    estado_mapa["colliders"].append(rect_baixo)

    estado_mapa["coordenada_x_prox_elem"] += config.TAM_PASSO_GERAR_NOVO_ELEM
    

def atualizar(estado_mapa, delta_time, recursos):
    old_mapa_x = estado_mapa["mapa_x"]
    estado_mapa["mapa_x"] = estado_mapa["mapa_x"] - config.VEL_MAPA * delta_time #Velocidade do mapa andando
    
    limite_direito_mapa = config.LARGURA_TELA - estado_mapa["mapa_x"]
    if limite_direito_mapa >= estado_mapa["coordenada_x_prox_elem"]:
            gerar_par_canos(estado_mapa, recursos)
            
    #Remover canos fora da tela
    while estado_mapa["colliders"] and (estado_mapa["colliders"][0].right +  estado_mapa["mapa_x"] < 0):
            estado_mapa["obstaculos"].pop(0)
            estado_mapa["colliders"].pop(0)
    
    return old_mapa_x

def desenhar(screen, estado_mapa, recursos):
    screen.blit(recursos["bg"], (0,0))

    for img_pipe, rect in estado_mapa["obstaculos"]:
        screen.blit(img_pipe, (rect.x + estado_mapa["mapa_x"], rect.y))

    # Desenho do chão
    chao_x = -((-estado_mapa["mapa_x"]) % estado_mapa["gap_chao_background"])
    screen.blit(recursos["chao"], (chao_x, config.CHAO_Y))
    
    
    
    
    