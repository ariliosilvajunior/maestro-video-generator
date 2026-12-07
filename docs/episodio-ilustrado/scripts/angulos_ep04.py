"""Ep04: cada cena num ângulo do lugar (dono 07/12/2026: "nunca todas as cenas no mesmo cenário") + toda cena vira vídeo
("se tem vídeo usa o vídeo" — nada de imagem parada). Cria no Kit os ângulos que faltam. Uso: python3 angulos_ep04.py [enviar]"""
import json, re, sys, urllib.request
sys.path.insert(0, '/home/user/ecossistema-ia-recursos-cognitivos')
from base import H, U
from painel import conferidor_cenas as cc

B = U.rsplit('/producao-videos', 1)[0]


def get(p):
    return json.load(urllib.request.urlopen(urllib.request.Request(B + p, headers=H), timeout=120))


def post(d):
    r = urllib.request.Request(U, data=json.dumps(d).encode(), headers={**H, 'Content-Type': 'application/json'}, method='POST')
    return json.load(urllib.request.urlopen(r, timeout=180))


FIM_KIT = (" No people. No text. Handmade stop-motion miniature, the same materials, colors (cream and ochre plaster, deep navy-blue "
           "doors and window frames, terracotta, honey wood) and warm light. Doors clearly taller than an adult (about 2.1 m). The place "
           "fills the whole frame — no model base, no white background.")
NOVO = ("A NEW photograph of the SAME place shown in the attached image — the same walls, doors, windows, furniture, objects, colors "
        "and materials, nothing added or removed — but taken from a DIFFERENT camera position: ")
KIT_NOVOS = {
    "CE40-A": ("CE40", "Estação — da ponta da plataforma, ao longo do trem",
               "the camera stands at the far end of the wooden platform at adult eye height, looking ALONG the platform and the train: the "
               "navy-blue passenger car with its door in the foreground on one side, the small black-and-red steam locomotive further along, "
               "the station building with its clock at the end."),
    "CE40-B": ("CE40", "Estação — contraplano, do lado da locomotiva olhando a plataforma",
               "the REVERSE view: the camera stands beside the small black-and-red steam locomotive at adult eye height, looking back across "
               "the wooden platform at the station building wall, its bench and clock, and the town on the hill behind; the edge of the "
               "navy-blue car at one side of the frame."),
    "CE39-A": ("CE39", "Casa do Léo — da calçada, câmera baixa olhando o degrau e as janelas das vizinhas",
               "a LOW camera on the cobblestone sidewalk, at a child's eye height, a few steps down the sloping street, looking UP the street "
               "at the front step and blue door of Léo's small ochre house, with the neighbouring houses and their lace-curtained windows "
               "along the street."),
    "CE39-IB": ("CE39-I", "Sala de costura — contraplano, da máquina olhando o sofá e a porta",
                "the REVERSE side of the room: the camera stands beside the old black sewing machine by the big window, at adult eye "
                "height, looking back across the room at the worn blue sofa, the shelves with spools of thread and the door."),
    "CE02-QT": ("CE02-QS", "Pátio — do banco da árvore olhando a casinha e o bebedouro (sem trave)",
                "the camera stands LOW beside the round wooden bench of the big bare tree, at a child's eye height, looking across the "
                "cobblestone courtyard toward the low cream house with the clothesline and its ONE green drinking fountain. NO football "
                "goal anywhere (no goal, no net, no posts)."),
    "CE02-QU": ("CE02-QS", "Pátio — de cima, da janela do prédio, o pátio inteiro (sem trave)",
                "a HIGH camera, as if from an upper window of the tall cream building, looking DOWN over the whole cobblestone courtyard: "
                "the big bare tree with its round bench, the low cream house with the clothesline and its ONE green drinking fountain, "
                "the street beyond. NO football goal anywhere (no goal, no net, no posts)."),
}

LUGAR = {
    # estação
    "E002": "CE40-A", "E003": "CE40-B", "E004": "CE40-A", "E005": "CE40-B", "E007": "CE40-A", "E008": "CE40-B", "E009": "CE40-A",
    "E010": "CE40-B", "E011": "CE40-A", "E083": "CE40-A", "E084": "CE40-A", "E086": "CE40-B",
    # sala de costura / rua
    "E014": "CE39-IB", "E016": "CE39-IB", "E018": "CE39-IB", "E019": "CE39-IB", "E087": "CE39-IB", "E092": "CE39-IB",
    "E022": "CE39-A", "E023b": "CE39-A",
    # pátio
    "E039": "CE02-QU", "E040": "CE02-QT", "E041": "CE02-QT", "E043": "CE02-QT",
    # sala de recursos: geral só nos planos abertos (CE08 / CE08-G); closes em H (criança, mesa redonda), I (janelas), J (mesa de adulto)
    "E047": "CE08-G", "E051": "CE08-G", "E056": "CE08-G", "E064": "CE08-G", "E066": "CE08-G", "E071": "CE08-G", "E093": "CE08-G", "E088": "CE08-G",
    "E046": "CE08-J", "E049": "CE08-J", "E054": "CE08-J", "E055": "CE08-J", "E061": "CE08-J", "E094": "CE08-J",
    "E050": "CE08-H", "E058": "CE08-H", "E059": "CE08-H", "E067": "CE08-H", "E070": "CE08-H", "E089": "CE08-H",
    "E052": "CE08-I", "E057": "CE08-I", "E062": "CE08-I", "E069": "CE08-I", "E072": "CE08-I", "E095": "CE08-I",
}

PATIO_NEUTRO = ("FIXED LAYOUT OF THIS COURTYARD (most important — it never changes between pictures): there is NO football goal anywhere "
                "in this courtyard (no goal, no net, no posts); ONE green drinking fountain (only one) on the wall of the low cream house "
                "with the clothesline; the big bare tree with its round wooden bench in front of the tall cream building with two "
                "navy-blue doors. Keep everything exactly as in the attached place image, seen from ITS camera — nothing moved, "
                "duplicated or added.")

ANIM_VAZIA = ("DURATION: 4 seconds — the whole clip is exactly 4 seconds long. One single continuous shot, no cuts. Handmade stop-motion "
              "animation with slightly stepped motion. Action: {acao} CAMERA: a slow, steady push-in toward the CENTRE of the start frame "
              "(a real camera move, never a still shot). Never pan, never move sideways, never pull back, never reveal anything outside "
              "the start frame. NO people and NO animals appear at any moment. Keep the set, every object and the colors exactly as in "
              "the start frame — nothing changes color or size; no text.")
VAZIAS = {
    "E001": "white steam puffs slowly from the chimney of the small locomotive and drifts away; the open door of the car sways a little.",
    "E012": "the afternoon light slowly turns warmer on the walls; the shadows of the roofs stretch a little along the cobblestones.",
    "E021": "the thin line of steam far away drifts slowly over the roofs; a curtain moves a little in one window.",
    "E023": "the lace curtains of the two windows move a little and slowly fall back into place, as if someone just stopped peeking.",
    "E025": "the soft blue moonlight moves slowly across the cracked ceiling; the shadow of a branch sways gently over the cracks.",
    "E055": "the warm lamp light flickers softly over the board; tiny specks of dust float slowly in the light.",
    "E088": "the golden afternoon light fades slowly across the empty room; the leaves of the plants by the window move slightly.",
    "E089": "a soft warm light moves slowly across the objects on the table; tiny specks of dust float in the light.",
    "E090": "the lit window flickers softly with warm light; far away a thin line of smoke drifts across the night sky.",
}


def lugar_atual(obs):
    m = re.search(r"(?:ABRIR|ANEXAR) (CE[\w-]+)", obs)
    return m.group(1)


def main(enviar):
    ls = get('/producao-videos/automacao')
    ep = next(e for e in ls if e['chave'] == 'rp-ep04')
    kit = next(e for e in ls if e['chave'] == 'kit-mundo')
    limpa = lambda c: {k: v for k, v in c.items() if not k.startswith(('drive_', 'salvar_')) and k != 'alertas'}
    cenas = [limpa(c) for c in ep['cenas']]
    for c in cenas:
        cod = c['codigo']
        if cod in VAZIAS:
            c['obs'] = re.sub(r"^NÃO GERAR vídeo — [^.]*\.[^.]*\. ", "", c['obs'])
            c['animacao'] = ANIM_VAZIA.format(acao=VAZIAS[cod])
        if cod == 'E016' and 'wagging' not in c['imagem']:
            c['imagem'] = c['imagem'].replace("with a small white ribbon in his mouth;", "with a small white ribbon in his mouth, his tail up;")
        if cod in LUGAR and c['situacao'] == 'falta':
            velho, novo = lugar_atual(c['obs']), LUGAR[cod]
            c['obs'] = c['obs'].replace(velho, novo, 1)
            if novo in ('CE02-QT', 'CE02-QU'):
                c['imagem'] = re.sub(r"FIXED LAYOUT OF THIS COURTYARD.*?nothing moved, duplicated or added\.", PATIO_NEUTRO, c['imagem'])
    ruins = []
    for c in cenas:
        for tipo in ('imagem', 'video'):
            b = cc.bloqueios(c, False, tipo)
            if b:
                ruins.append((c['codigo'], tipo, [x['texto'][:100] for x in b]))
    print('barradas:', ruins or 'nenhuma')
    from collections import Counter
    print(Counter(lugar_atual(c['obs']) for c in cenas))
    print('sem vídeo:', [c['codigo'] for c in cenas if not c.get('animacao')])
    if not enviar:
        return
    ja = {c['descricao'].split(' ')[0] for c in kit['cenas']}
    n = max(int(c['codigo'][1:]) for c in kit['cenas'] if c['codigo'][1:].isdigit())
    novos = []
    for cod, (base, nome, cam) in KIT_NOVOS.items():
        if cod in ja:
            continue
        n += 1
        novos.append({"codigo": f"K{n}", "descricao": cod, "situacao": "falta", "conta_flow": "M",
                      "obs": f"CRIAR (Imagem · 16:9 · x2) · ANEXAR {base} · salvar como {cod} (SOMENTE depois de {base}) [{nome} (Ep04)]",
                      "imagem": NOVO + cam + FIM_KIT})
    if novos:
        post({"chave": "kit-mundo", "cenas": [limpa(c) for c in kit['cenas']] + novos, "notas": kit['notas']})
        print('kit +', [c['codigo'] + ' ' + c['descricao'] for c in novos])
    r = post({"chave": "rp-ep04", "cenas": cenas})
    print('rp-ep04 salvo', r.get('cenas_total'))


if __name__ == '__main__':
    main('enviar' in sys.argv)
