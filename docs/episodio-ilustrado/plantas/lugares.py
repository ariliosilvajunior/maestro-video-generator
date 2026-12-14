"""Plantas fixas de todos os lugares de "A Rua de Pedra" (dono, 14/12/2026: "faz uma maquete de todas as
construções em grafite como um engenheiro faz no papel, só da fundação de cada casa, escola, cada cômodo").

Cada planta foi tirada da imagem-mestre aprovada do lugar (CExx no Kit). Topo do desenho = parede do fundo
(a que a câmera da imagem-mestre vê de frente). A planta MANDA: cena nova segue a planta, nunca o contrário.

Uso: python3 lugares.py  → gera PLxx.json + PLxx.png nesta pasta.
"""
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))


def R(x, y, w, h, rot='', **k):
    return {'tipo': 'retangulo', 'x': x, 'y': y, 'w': w, 'h': h, 'rotulo': rot, **k}


def C(x, y, lado, pequena=False):
    return {'tipo': 'cadeira', 'x': x, 'y': y, 'lado': lado, 'pequena': pequena}


def porta(par, ini, larg=0.9, rot='PORTA'):
    return {'tipo': 'porta', 'parede': par, 'inicio': ini, 'largura': larg, 'rotulo': rot}


def jan(par, ini, larg=0.8, rot='JANELA'):
    return {'tipo': 'janela', 'parede': par, 'inicio': ini, 'largura': larg, 'rotulo': rot}


def cam(x, y, mx, my):
    return {'x': x, 'y': y, 'mira': [mx, my]}


def sala(titulo, L, P, aberturas, objetos, camera, **k):
    return {'titulo': titulo, 'largura': L, 'profundidade': P, 'frente_aberta': True,
            'aberturas': aberturas, 'objetos': objetos, 'camera': camera, **k}


def area(titulo, L, P, objetos, camera):
    return {'titulo': titulo, 'largura': L, 'profundidade': P, 'sem_paredes': True,
            'aberturas': [], 'objetos': objetos, 'camera': camera}


def carteiras(x0, y0, filas, colunas, dx=1.6, dy=1.3):
    o = []
    for f in range(filas):
        for c in range(colunas):
            x, y = x0 + c * dx, y0 + f * dy
            o += [R(x, y, 1.1, 0.5), C(x + 0.3, y + 0.75, 's', True), C(x + 0.8, y + 0.75, 's', True)]
    return o


PLANTAS = {
    # ---------------- ESCOLA ----------------
    'PL01': area('ESCOLA — FACHADA E TERRENO — esc. 1:100', 16, 11, [
        {'tipo': 'predio', 'x': 1.5, 'y': 1, 'w': 10.5, 'h': 5, 'rotulo': 'ESCOLA (1 andar)',
         'portas': [['frente', 5.0, 1.1]], 'janelas': [['frente', 0.8, 0.8], ['frente', 2.2, 0.8], ['frente', 3.5, 0.8],
                                                       ['frente', 6.8, 0.8], ['frente', 8.2, 0.8], ['frente', 9.4, 0.8],
                                                       ['esquerda', 1.2, 0.9], ['esquerda', 3.0, 0.9]]},
        {'tipo': 'cerca', 'pontos': [[12, 6.3], [15.5, 6.3]], 'rotulo': 'MURO + PORTÃO DE FERRO'},
        R(13.0, 6.1, 1.4, 0.4, ''),
        {'tipo': 'arvore', 'x': 0.6, 'y': 2.5, 'r': 1.0}, {'tipo': 'arvore', 'x': 14.6, 'y': 2.5, 'r': 1.0},
        R(4.3, 6.8, 1.6, 0.5, 'BANCO'), {'tipo': 'texto', 'x': 8, 'y': 8.3, 'rotulo': 'CALÇADA DE PEDRA'},
        {'tipo': 'texto', 'x': 9.8, 'y': 6.8, 'rotulo': '● poste'}], cam(4, 10.6, 7, 3)),
    'PL04': area('ESCOLA — CORREDOR COBERTO — esc. 1:100', 13, 8, [
        {'tipo': 'predio', 'x': 0.5, 'y': 0.5, 'w': 12, 'h': 3.5, 'rotulo': 'SALAS DE AULA',
         'portas': [['frente', 1.0, 0.9], ['frente', 4.2, 0.9], ['frente', 6.6, 0.9], ['frente', 8.4, 0.9]],
         'janelas': [['frente', 2.6, 0.7], ['frente', 10.0, 0.7]]},
        {'tipo': 'texto', 'x': 6.5, 'y': 4.9, 'rotulo': 'CORREDOR COBERTO (telhado sobre colunas)'},
        *[{'tipo': 'circulo', 'x': x, 'y': 5.8, 'r': 0.18} for x in (0.8, 3.4, 6.0, 8.6, 11.2, 12.3)],
        R(3.5, 4.2, 1.4, 0.4, 'BANCO'), R(2.4, 4.05, 0.9, 0.12, '')], cam(2, 7.7, 7, 2)),
    'PL05': area('ESCOLA — QUADRA ABERTA — esc. 1:100', 13, 11, [
        R(1, 2.2, 8, 7.5, ''), {'tipo': 'circulo', 'x': 5, 'y': 6, 'r': 1.0},
        {'tipo': 'texto', 'x': 5, 'y': 4.0, 'rotulo': 'QUADRA (piso de cimento)'},
        R(1.6, 2.3, 0.8, 0.15, 'tabela'), R(4.2, 9.4, 1.6, 0.4, 'GOL'),
        {'tipo': 'cerca', 'pontos': [[0.5, 9.8], [0.5, 1.8], [8.5, 1.8]], 'rotulo': 'MURETA'},
        {'tipo': 'predio', 'x': 8.5, 'y': 0.3, 'w': 4.2, 'h': 3.2, 'rotulo': 'SALA',
         'portas': [['frente', 2.6, 0.9]], 'janelas': [['frente', 0.6, 0.7], ['frente', 1.6, 0.7]]},
        R(2.0, 7.0, 0.4, 1.4, 'BANCO')], cam(1, 10.8, 7, 4)),
    'PL06': sala('SALA DE AULA — PLANTA BAIXA — esc. 1:50', 8, 7,
                 [jan('fundo', 0.9, 0.8, 'PORTA-JANELA'), jan('fundo', 2.0, 0.7), porta('fundo', 6.1, 0.9)], [
                     R(0, 1.5, 0.45, 2.5, 'MOCHILAS'), R(3.6, 0.0, 2.0, 0.12, ''),
                     {'tipo': 'texto', 'x': 4.6, 'y': 0.35, 'rotulo': 'QUADRO'},
                     R(3.9, 0.9, 1.5, 0.7, 'MESA PROF.'), *carteiras(1.4, 2.4, 3, 3)], cam(0.8, 7.6, 5, 0.5)),
    'PL10': sala('SALA DE REUNIÃO — PLANTA BAIXA — esc. 1:50', 6, 5,
                 [porta('fundo', 0.2, 0.9), jan('direita', 0.8, 1.5)], [
                     R(1.4, 0, 1.0, 0.45, 'ARMÁRIO'), R(1.3, 0, 1.4, 0.1, ''), R(5.6, 2.5, 0.4, 0.8, 'aquec.'),
                     R(1.8, 2.0, 2.6, 1.1, 'MESA'), C(2.3, 1.7, 'n'), C(3.3, 1.7, 'n'), C(4.1, 1.7, 'n'),
                     C(2.3, 3.4, 's'), C(3.3, 3.4, 's'), C(4.1, 3.4, 's'), C(4.9, 2.55, 'l'), C(5.0, 4.2, 's')], cam(3, 5.6, 3, 0)),
    'PL12': area('ESCOLA — PÁTIO COBERTO — esc. 1:100', 13, 8, [
        {'tipo': 'predio', 'x': 0.5, 'y': 0.5, 'w': 12, 'h': 2.5, 'rotulo': 'PRÉDIO',
         'portas': [['frente', 0.6, 0.9], ['frente', 9.0, 0.9]], 'janelas': [['frente', 10.5, 0.7]]},
        *[{'tipo': 'circulo', 'x': x, 'y': 6.0, 'r': 0.15} for x in (2, 4.5, 7, 9.5)],
        {'tipo': 'texto', 'x': 5.8, 'y': 3.3, 'rotulo': 'GANCHOS + MOCHILAS na parede'},
        R(2.5, 3.1, 1.6, 0.4, 'BANCO'), R(6.5, 3.1, 1.6, 0.4, 'BANCO'),
        R(5.0, 4.4, 2.6, 0.7, 'AMARELINHA'), R(11.4, 3.2, 0.6, 0.5, 'arm.')], cam(6.5, 7.8, 6.5, 1)),
    'PL14': sala('SALA DOS PROFESSORES — PLANTA BAIXA — esc. 1:50', 6.5, 5,
                 [porta('fundo', 4.5, 0.9), jan('fundo', 5.6, 0.7)], [
                     R(0.3, 0.1, 1.8, 0.9, 'SOFÁ'), R(2.3, 0, 1.2, 0.6, 'PIA/FOGÃO'), R(3.6, 0, 0.8, 0.5, 'ARMÁRIOS'),
                     R(2.6, 2.0, 1.4, 0.8, 'MESA'), C(2.9, 1.7, 'n'), C(3.7, 1.7, 'n'), C(2.3, 2.4, 'o'), C(4.3, 2.4, 'l'),
                     R(5.3, 1.0, 1.0, 0.5, 'mesinha')], cam(2.5, 5.6, 3.5, 0)),
    'PL15': sala('BIBLIOTECA — PLANTA BAIXA — esc. 1:50', 7, 5,
                 [jan('fundo', 0.8, 1.3)], [
                     R(2.6, 0, 1.0, 0.4, 'ESTANTE'), R(3.9, 0, 1.0, 0.4, 'ESTANTE'), R(5.6, 0, 1.2, 0.4, 'ESTANTE'),
                     {'tipo': 'tapete', 'x': 1.4, 'y': 2.2, 'w': 3.2, 'h': 1.8},
                     {'tipo': 'texto', 'x': 3.0, 'y': 3.1, 'rotulo': 'almofadas'},
                     R(4.6, 1.2, 1.2, 0.7, 'MESINHA'), C(4.3, 1.55, 'o', True), C(6.1, 1.55, 'l', True)], cam(3.5, 5.6, 3.5, 0)),
    'PL16': sala('SECRETARIA — PLANTA BAIXA — esc. 1:50', 6, 5,
                 [porta('esquerda', 2.6, 0.9), jan('esquerda', 1.2, 0.7), jan('fundo', 3.9, 0.7)], [
                     R(2.2, 0, 1.3, 0.5, 'ARQUIVOS'), R(0.8, 2.0, 1.8, 0.7, 'BALCÃO'),
                     R(2.8, 2.6, 1.2, 0.7, 'MESA'), C(3.4, 3.6, 's'), R(4.4, 2.8, 0.6, 0.5, 'caixas')], cam(3.5, 5.6, 2.5, 0)),
    'PL17': sala('COZINHA + REFEITÓRIO — PLANTA BAIXA — esc. 1:50', 10, 6,
                 [jan('fundo', 1.1, 0.7), porta('fundo', 4.7, 0.8), jan('fundo', 6.4, 0.6), jan('fundo', 8.3, 0.6)], [
                     {'tipo': 'parede', 'x': 4.0, 'y': 0, 'x2': 4.0, 'y2': 3.2, 'rotulo': 'janela de servir'},
                     R(0.3, 0.2, 1.6, 0.8, 'FOGÃO A LENHA'), R(2.0, 0, 1.2, 0.5, 'armário'), R(2.4, 1.6, 0.5, 0.5, 'arm.'),
                     {'tipo': 'texto', 'x': 2.0, 'y': 2.8, 'rotulo': 'COZINHA'},
                     R(5.2, 2.2, 3.6, 0.8, 'MESA COMPRIDA'), R(5.2, 1.7, 3.6, 0.3, ''), R(5.2, 3.2, 3.6, 0.3, ''),
                     R(5.2, 4.2, 3.6, 0.8, 'MESA COMPRIDA'), R(5.2, 5.2, 3.6, 0.3, '')], cam(5, 6.6, 5, 0)),
    'PL19': sala('ENTRADA DA ESCOLA — PLANTA BAIXA — esc. 1:50', 8, 4.5,
                 [porta('fundo', 1.4, 1.8, 'PORTA DUPLA (rua)'), jan('fundo', 3.3, 0.5, '')], [
                     R(3.9, 0.1, 1.2, 0.45, 'BANCO'), R(6.0, 0, 2.0, 2.0, 'ESCADA'),
                     R(7.4, 2.6, 0.6, 0.6, 'arm.'), {'tipo': 'texto', 'x': 7.0, 'y': 2.3, 'rotulo': 'ganchos'}], cam(3.5, 5.0, 3, 0)),
    'PL20': sala('AUDITÓRIO — PLANTA BAIXA — esc. 1:100', 11, 9,
                 [porta('fundo', 1.6, 1.0), jan('fundo', 3.4, 0.7), jan('fundo', 4.4, 0.7)], [
                     R(6.4, 0, 4.6, 3.2, 'PALCO'), R(9.6, 3.3, 1.2, 0.6, 'PIANO'),
                     *[C(x, y, 's', True) for y in (3.6, 4.6, 5.6, 6.6) for x in (1.2, 1.8, 2.4, 3.0, 3.6, 4.2, 4.8)],
                     *[C(0.4, y, 'o', True) for y in (3, 3.8, 4.6, 5.4)]], cam(2, 9.6, 6, 1)),
    'PL21': sala('SALA DE ARTES — PLANTA BAIXA — esc. 1:50', 7, 5,
                 [porta('fundo', 0.3, 0.9), jan('fundo', 2.2, 0.7), jan('fundo', 4.3, 0.7)], [
                     R(1.7, 0.1, 1.6, 0.6, 'MESA'), R(3.9, 0.1, 1.6, 0.6, 'MESA'), R(5.8, 0, 1.0, 0.5, 'ARMÁRIO'),
                     {'tipo': 'texto', 'x': 3.0, 'y': 2.1, 'rotulo': '△ CAVALETE'},
                     {'tipo': 'circulo', 'x': 2.4, 'y': 1.4, 'r': 0.18}, {'tipo': 'circulo', 'x': 4.4, 'y': 2.6, 'r': 0.18}], cam(3.5, 5.6, 3.5, 0)),
    'PL22': sala('DEPÓSITO — PLANTA BAIXA — esc. 1:50', 5, 4,
                 [jan('fundo', 2.9, 0.6), porta('fundo', 3.7, 0.9)], [
                     R(0.6, 0.1, 2.0, 0.5, 'PRATELEIRAS'), R(2.6, 0.6, 0.8, 0.5, 'caixotes'),
                     {'tipo': 'texto', 'x': 0.5, 'y': 1.6, 'rotulo': 'vassoura, balde'}], cam(2.5, 4.6, 2.5, 0)),
    'PL23': sala('BANHEIRO — PLANTA BAIXA — esc. 1:50', 6, 5,
                 [porta('esquerda', 0.4, 0.9)], [
                     R(1.8, 0, 2.6, 0.5, 'PIAS (4)'), R(1.8, 0, 2.6, 0.08, ''),
                     {'tipo': 'parede', 'x': 4.9, 'y': 0.5, 'x2': 4.9, 'y2': 4.0, 'rotulo': ''},
                     R(5.0, 0.5, 1.0, 1.6, 'BOX'), R(5.0, 2.2, 1.0, 1.6, 'BOX')], cam(2.5, 5.6, 3, 0)),
    'PL24': sala('VESTIÁRIO — PLANTA BAIXA — esc. 1:50', 7, 5,
                 [porta('fundo', 3.4, 0.9, 'PASSAGEM')], [
                     R(0.9, 0, 1.6, 0.5, 'ARMÁRIOS'), R(4.6, 0, 0.8, 0.4, 'prat.'),
                     R(2.0, 1.8, 1.5, 0.4, 'BANCO'), R(3.2, 2.3, 1.5, 0.4, 'BANCO'), R(4.0, 2.8, 1.5, 0.4, 'BANCO'),
                     R(0.3, 2.2, 1.0, 0.35, 'banco'), R(5.6, 2.0, 1.0, 0.35, 'banco')], cam(3.5, 5.6, 3.5, 0)),
    'PL25': sala('COPA DOS PROFESSORES — PLANTA BAIXA — esc. 1:50', 6, 4.5,
                 [jan('esquerda', 1.0, 0.6), porta('fundo', 4.9, 0.8)], [
                     R(0.8, 0, 2.4, 0.6, 'BALCÃO + FOGÃO'), R(3.4, 0, 0.9, 0.5, 'ARMÁRIOS'),
                     R(2.4, 1.6, 1.0, 0.8, 'MESA'), {'tipo': 'circulo', 'x': 2.1, 'y': 2.7, 'r': 0.18},
                     {'tipo': 'circulo', 'x': 3.6, 'y': 2.7, 'r': 0.18}], cam(3, 5.1, 3, 0)),
    'PL26': sala('SALA DE APOIO — PLANTA BAIXA — esc. 1:50', 5, 4,
                 [jan('fundo', 2.5, 0.7), porta('fundo', 3.5, 0.9)], [
                     R(1.6, 0.3, 1.1, 0.8, 'MESINHA'), C(1.3, 0.7, 'o'), C(3.0, 0.9, 'l'),
                     {'tipo': 'tapete', 'x': 1.2, 'y': 1.3, 'w': 2.2, 'h': 1.0}, R(0.4, 1.4, 0.7, 0.5, 'caixa'),
                     {'tipo': 'circulo', 'x': 2.3, 'y': 3.3, 'r': 0.4, 'rotulo': 'pufe'}], cam(2.5, 4.6, 2.5, 0)),
    'PL36': sala('SECRETARIA DE EDUCAÇÃO — PLANTA BAIXA — esc. 1:50', 6.5, 5,
                 [jan('fundo', 1.5, 0.7), porta('fundo', 4.6, 1.0)], [
                     R(2.5, 0, 0.8, 0.4, 'ESTANTE'), R(1.5, 1.7, 2.8, 0.8, 'BALCÃO'), C(2.9, 1.3, 'n'),
                     R(0.2, 3.0, 0.5, 1.4, 'BANCO')], cam(3.5, 5.6, 3, 0)),
    # ---------------- FAMÍLIA DO DAVI ----------------
    'PL28': area('CASA DA FAMÍLIA — TERRENO — esc. 1:100', 16, 11, [
        {'tipo': 'predio', 'x': 2, 'y': 1, 'w': 10.5, 'h': 4.5, 'rotulo': 'CASA (1 andar)',
         'portas': [['frente', 4.9, 1.0]], 'janelas': [['frente', 1.0, 0.9], ['frente', 2.8, 0.9], ['frente', 6.8, 0.9], ['frente', 8.6, 0.9]]},
        R(2, 5.5, 10.5, 1.4, ''), {'tipo': 'texto', 'x': 4, 'y': 6.2, 'rotulo': 'VARANDA'},
        *[{'tipo': 'circulo', 'x': x, 'y': 6.9, 'r': 0.12} for x in (2.2, 4.8, 8.0, 10.6, 12.3)],
        R(6.9, 6.9, 0.9, 2.4, 'cam.'),
        {'tipo': 'cerca', 'pontos': [[0.5, 9.3], [6.8, 9.3]], 'rotulo': 'CERCA'}, {'tipo': 'cerca', 'pontos': [[7.9, 9.3], [15.5, 9.3]]},
        {'tipo': 'arvore', 'x': 14, 'y': 3, 'r': 1.3, 'rotulo': 'MANGUEIRA'},
        {'tipo': 'texto', 'x': 13.8, 'y': 6.0, 'rotulo': 'varal'}], cam(7.3, 10.8, 7.3, 2)),
    'PL29': sala('COZINHA DA FAMÍLIA — PLANTA BAIXA — esc. 1:50', 5, 4,
                 [porta('esquerda', 0.6, 1.0), jan('direita', 0.3, 0.7)], [
                     R(1.2, 0.3, 1.0, 0.7, 'MESA'), C(0.9, 0.65, 'o'), C(2.5, 0.65, 'l'),
                     R(2.6, 0, 0.6, 0.6, 'GELAD.'), R(3.3, 0, 0.8, 0.6, 'FOGÃO'), R(4.4, 0.4, 0.6, 1.6, 'PIA'),
                     R(4.4, 2.1, 0.6, 1.2, 'ARMÁRIO')], cam(2.5, 4.6, 2.5, 0)),
    'PL30': sala('QUARTO DOS MENINOS — PLANTA BAIXA — esc. 1:50', 5, 4,
                 [porta('fundo', 0.4, 0.8, 'PASSAGEM'), jan('fundo', 2.8, 0.7)], [
                     R(1.4, 0.2, 1.0, 1.9, 'CAMA'), R(3.4, 0.2, 1.0, 1.9, 'CAMA'), R(4.5, 0.1, 0.45, 0.45, 'cri.'),
                     R(3.3, 2.3, 0.7, 0.5, 'BAÚ'), {'tipo': 'tapete', 'x': 1.2, 'y': 2.2, 'w': 1.6, 'h': 0.8}], cam(2.5, 4.6, 2.5, 0)),
    'PL31': sala('SALA DA FESTA — PLANTA BAIXA — esc. 1:50', 8, 6,
                 [porta('fundo', 0.5, 0.9), jan('fundo', 2.2, 0.7), jan('fundo', 5.0, 0.7), porta('fundo', 6.4, 0.9)], [
                     R(3.4, 0, 1.0, 0.4, 'ESTANTE'), R(4.4, 0.2, 1.8, 0.8, 'SOFÁ'), R(7.4, 0.3, 0.5, 0.5, 'cri.'),
                     R(2.0, 1.6, 3.2, 1.1, 'MESA DO BOLO'), C(2.4, 1.3, 'n'), C(3.4, 1.3, 'n'), C(4.6, 1.3, 'n'),
                     C(2.4, 3.0, 's'), C(3.4, 3.0, 's'), C(4.6, 3.0, 's'), C(5.5, 2.15, 'l')], cam(3.5, 6.6, 3.5, 0)),
    # ---------------- CIDADE ----------------
    'PL32': sala('CONSULTÓRIO DO PEDIATRA — PLANTA BAIXA — esc. 1:50', 6, 5,
                 [jan('fundo', 3.1, 0.7), porta('fundo', 4.5, 0.9)], [
                     R(0.3, 0.3, 0.9, 0.3, 'BIOMBO'), R(1.6, 0, 0.9, 0.45, 'ARMÁRIO'), R(2.8, 0.3, 1.5, 0.6, 'MACA'),
                     R(1.0, 1.3, 1.4, 0.7, 'MESA'), C(1.7, 1.0, 'n'), C(1.3, 2.4, 's'), C(2.1, 2.4, 's')], cam(3, 5.6, 3, 0)),
    'PL33': sala('ÔNIBUS — PLANTA BAIXA — esc. 1:50', 2.6, 10,
                 [jan('esquerda', 1.0, 7.5, 'JANELAS'), porta('direita', 6.5, 1.0, 'PORTA'), jan('direita', 1.0, 5.0, 'JANELAS')], [
                     R(0.2, 0.2, 0.8, 0.8, 'MOTOR.'),
                     *[C(0.45, y, 's') for y in (2.2, 3.2, 4.2, 5.2, 6.2, 7.2, 8.2)],
                     *[C(1.05, y, 's') for y in (2.2, 3.2, 4.2, 5.2, 6.2, 7.2, 8.2)],
                     *[C(2.15, y, 's') for y in (2.2, 3.2, 4.2, 5.2)]], cam(1.6, 10.6, 1.3, 0)),
    'PL34': sala('CORREDOR DO HOSPITAL — PLANTA BAIXA — esc. 1:100', 3.2, 14,
                 [porta('esquerda', 11.0, 1.0), porta('direita', 4.0, 0.9), porta('direita', 7.0, 0.9), porta('fundo', 1.0, 1.2, 'PORTA DO FIM')], [
                     *[C(0.45, y, 'o') for y in (7.4, 7.9, 8.4, 9.4, 9.9, 10.4)],
                     R(0, 6.2, 0.45, 0.45, 'bebed.')], cam(1.6, 14.6, 1.6, 0)),
    'PL35': area('PRACINHA — esc. 1:100', 14, 10, [
        {'tipo': 'predio', 'x': 2, 'y': 0.3, 'w': 4.2, 'h': 3, 'rotulo': 'CASA', 'portas': [['frente', 2.0, 0.9]]},
        {'tipo': 'predio', 'x': 7.4, 'y': 0.3, 'w': 4.8, 'h': 3, 'rotulo': 'CASA ALTA', 'portas': [['frente', 1.0, 0.9], ['frente', 3.4, 0.9]]},
        {'tipo': 'arvore', 'x': 4.4, 'y': 5.0, 'r': 1.6, 'rotulo': 'ÁRVORE VELHA'}, R(5.6, 5.4, 1.8, 0.5, 'BANCO'),
        {'tipo': 'circulo', 'x': 9.2, 'y': 5.6, 'r': 0.7, 'rotulo': 'POÇO'}, {'tipo': 'texto', 'x': 11, 'y': 4.4, 'rotulo': '● poste'},
        {'tipo': 'texto', 'x': 7.0, 'y': 3.9, 'rotulo': 'rua de pedra'}], cam(6, 9.8, 6.5, 3)),
    'PL37': area('CASINHA DA PORTA VERDE-ÁGUA — RUA — esc. 1:100', 16, 10, [
        {'tipo': 'predio', 'x': 0.3, 'y': 0.3, 'w': 4.0, 'h': 4.0, 'rotulo': 'VIZINHO', 'portas': [['frente', 0.6, 0.9]]},
        {'tipo': 'predio', 'x': 5.0, 'y': 1.0, 'w': 5.2, 'h': 3.6, 'rotulo': 'CASINHA', 'portas': [['frente', 1.0, 1.0]], 'janelas': [['frente', 3.0, 0.9]]},
        {'tipo': 'predio', 'x': 10.8, 'y': 0.3, 'w': 4.9, 'h': 4.0, 'rotulo': 'VIZINHO', 'portas': [['frente', 3.4, 0.9]]},
        R(7.4, 4.8, 1.4, 0.4, 'BANCO'), {'tipo': 'cerca', 'pontos': [[10.8, 5.0], [13.6, 5.0]], 'rotulo': 'hortinha'},
        {'tipo': 'texto', 'x': 4.6, 'y': 5.0, 'rotulo': '● poste'}, {'tipo': 'texto', 'x': 8, 'y': 7.5, 'rotulo': 'RUA DE PEDRA'}], cam(8, 9.8, 7.6, 2.5)),
    'PL38': area('CASA DA PROF.ª HELENA — RUA — esc. 1:100', 16, 10, [
        {'tipo': 'predio', 'x': 0.3, 'y': 0.5, 'w': 2.8, 'h': 4, 'rotulo': 'viz.', 'portas': [['frente', 0.9, 0.9]]},
        {'tipo': 'predio', 'x': 3.1, 'y': 0.5, 'w': 3.0, 'h': 4, 'rotulo': 'viz.', 'portas': [['frente', 1.0, 0.9]]},
        {'tipo': 'predio', 'x': 6.1, 'y': 0.5, 'w': 3.0, 'h': 4, 'rotulo': 'HELENA', 'portas': [['frente', 1.0, 0.9]]},
        {'tipo': 'predio', 'x': 9.1, 'y': 0.5, 'w': 3.0, 'h': 4, 'rotulo': 'viz.', 'portas': [['frente', 1.0, 0.9]]},
        {'tipo': 'predio', 'x': 12.1, 'y': 0.5, 'w': 3.6, 'h': 4, 'rotulo': 'viz.', 'portas': [['frente', 1.2, 0.9]]},
        {'tipo': 'texto', 'x': 7.6, 'y': 5.0, 'rotulo': 'degrau + samambaia + lanterna'},
        {'tipo': 'texto', 'x': 8, 'y': 7.5, 'rotulo': 'RUA DE PEDRA'}], cam(7.6, 9.8, 7.6, 2.5)),
    'PL39': area('CASA DO LÉO E DONA SÔNIA — RUA — esc. 1:100', 16, 10, [
        {'tipo': 'predio', 'x': 1.5, 'y': 0.8, 'w': 6.0, 'h': 4.0, 'rotulo': 'CASA DO LÉO',
         'portas': [['frente', 4.0, 0.9]], 'janelas': [['frente', 1.4, 1.2]]},
        {'tipo': 'texto', 'x': 3.5, 'y': 5.4, 'rotulo': 'máquina de costura na janela'}, R(5.6, 5.0, 1.3, 0.4, 'BANCO'),
        {'tipo': 'cerca', 'pontos': [[0.2, 0.8], [0.2, 4.8]], 'rotulo': 'varal'},
        {'tipo': 'predio', 'x': 9.0, 'y': 0.3, 'w': 3.2, 'h': 3.6, 'rotulo': 'viz.', 'portas': [['frente', 1.2, 0.9]]},
        {'tipo': 'predio', 'x': 12.4, 'y': 0.3, 'w': 3.3, 'h': 3.6, 'rotulo': 'viz.', 'portas': [['frente', 1.2, 0.9]]},
        {'tipo': 'texto', 'x': 9, 'y': 7.2, 'rotulo': 'RUA DE PEDRA (sobe para a direita)'}], cam(4, 9.8, 6, 2)),
    'PL40': area('ESTAÇÃO DE TREM — esc. 1:100', 16, 10, [
        {'tipo': 'predio', 'x': 0.5, 'y': 0.8, 'w': 6.5, 'h': 3.5, 'rotulo': 'ESTAÇÃO',
         'portas': [['frente', 0.6, 0.9], ['frente', 3.2, 0.9]], 'janelas': [['frente', 1.9, 0.7]]},
        R(0.5, 4.3, 7.5, 1.4, ''), {'tipo': 'texto', 'x': 4.2, 'y': 5.0, 'rotulo': 'PLATAFORMA (bancos + relógio)'},
        R(0, 6.1, 16, 0.08, ''), R(0, 6.8, 16, 0.08, ''), R(6.2, 6.0, 3.6, 1.0, 'MARIA-FUMAÇA + vagão'),
        {'tipo': 'predio', 'x': 10.5, 'y': 1.2, 'w': 3.6, 'h': 4.4, 'rotulo': 'GALPÃO', 'portas': [['frente', 0.8, 2.0]]}], cam(3, 9.8, 7, 3)),
}

# CE07 é a mesma sala de aula de PL06 (vista do quadro); CE18 quadra coberta e CE03 ficam sem planta
# até terem imagem-mestre certa (o arquivo CE03 no Drive é a casa da família, não a cantina).
MESMA = {'PL07': 'PL06'}


if __name__ == '__main__':
    so = set(sys.argv[1:])
    for nome, p in PLANTAS.items():
        if so and nome not in so:
            continue
        js = os.path.join(AQUI, nome + '.json')
        json.dump(p, open(js, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        subprocess.run([sys.executable, os.path.join(AQUI, 'desenhar_planta.py'), js, os.path.join(AQUI, nome + '.png')], check=True)
        print(nome)
