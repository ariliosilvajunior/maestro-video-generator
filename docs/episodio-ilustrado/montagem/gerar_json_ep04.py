"""Gera rp-ep04.json (roteiro da montagem) a partir da narração APROVADA do Ep04 (07/12/2026), texto sem mudança.
Formato @ / N: / P: / S: / G: / MUSICA (igual ao Ep02). Falas da Sônia, da Regina e do Léo (sem voz criada) o narrador lê."""
import json, os
AQ = os.path.dirname(os.path.abspath(__file__))
TXT = open(os.path.join(AQ, '..', 'roteiros-estilo-novo', 'ep04_a-menina-da-mala_narracao_v1.md')).read().split('\n---\n', 1)[1]
ep1 = json.load(open(os.path.join(AQ, 'rp-ep01.json')))
VOZES = json.load(open(os.path.join(AQ, '..', 'roteiros-estilo-novo', 'vozes_personagens.json')))
blocos, cenas, marcas_musica = [], [], []
for l in TXT.splitlines():
    l = l.strip()
    if l.startswith('@'):
        cenas = l[1:].split()
    elif l.startswith('N:'):
        blocos.append({'tipo': 'N', 'cenas': list(cenas), 'texto': l[2:].strip()})
    elif l.startswith('P:'):
        n, _, t = l[2:].partition(':'); n = n.strip(); t = t.strip()
        if n in VOZES:
            blocos.append({'tipo': 'P:' + n, 'cenas': list(cenas), 'texto': t})
        else:  # sem voz criada: o narrador lê a fala, como no Ep03
            tag, _, resto = t.partition('] ')
            blocos.append({'tipo': 'N', 'cenas': list(cenas), 'texto': f'{tag}] — {resto}' if resto else '— ' + t})
    elif l.startswith('S:'):
        _, n, s = l.split(':'); blocos.append({'tipo': f'S:{n}:{s}', 'cenas': list(cenas)})
    elif l.startswith('G:'):
        blocos.append({'tipo': l, 'cenas': list(cenas)})
    elif l.startswith('MUSICA'):
        marcas_musica.append((len(blocos), l.split(':', 1)[1] if ':' in l else ''))
sfx = dict(ep1['sfx'])
sfx.update({'trem': {'texto': 'An old steam train arriving at a small station, hissing steam, bell', 'seg': 2.0},
            'apito': {'texto': 'A loud old steam train whistle blowing twice, small town', 'seg': 1.6},
            'noite': {'texto': 'Quiet small town night, crickets, a distant dog', 'seg': 2.0}})
TRILHAS = ['M2.wav', 'M7.wav', 'M6.wav', 'M5.wav', 'M1.wav', 'M4.wav', 'M3.wav', 'M8.wav']
musica = [{'arquivo': 'mus:M8.wav', 'de': {'bloco': 0, 'pos': 0.0}, 'ate': {'bloco': marcas_musica[0][0], 'pos': 0.0}, 'vol': 0.22, 'cama_fundo': True}]
for j, (b, nome) in enumerate(marcas_musica):
    fim = {'bloco': marcas_musica[j + 1][0], 'pos': 0.0} if j + 1 < len(marcas_musica) else 'fim'
    musica.append({'arquivo': 'mus:' + (nome + '.wav' if nome else TRILHAS[j % len(TRILHAS)]), 'de': {'bloco': b, 'pos': 0.0}, 'ate': fim, 'vol': 0.24, 'cama_fundo': True})
achar = lambda cod: next(i for i, b in enumerate(blocos) if cod in b['cenas'])
ep = {
    'chave': 'rp-ep04', 'titulo': 'A Rua de Pedra — Episódio 4: A menina da mala', 'prefixo': 'rp4-',
    'pasta_cenas': '1JMAp2j92TckvnitrUoBhe9fklW3eqmQV', 'pasta_entrega': '11fgoxyHLP780WNwyTZpgZlQfuiIGWTpD',
    'voz_narrador': ep1['voz_narrador'], 'sfx': sfx, 'blocos': blocos, 'musica': musica,
    'titulo_card': {'titulo': 'A Rua de Pedra', 'subtitulo': 'Episódio 4  ·  A menina da mala', 'dur': 3.7},  # sai no corte do E012
    'cartoes': {'nome_Rosa': ['Rosa', 'a menina do trem', 'Rosa'], 'nome_Sonia': ['Dona Sônia', 'a tia da Rosa', 'Sonia'],
                'nome_Helena': ['Helena', 'sala de recursos', 'Helena'], 'nome_Regina': ['Prof.ª Regina', 'professora da turma', 'Regina']},
    'frases': {'frase_entendo': ['"Eu entendo tudo."', [250, 240, 220], 2.6, 104, True]},  # maior, creme sobre faixa azul
    'recortes': {  # revisor 14/12: quem sumiu na emenda fica fora do quadro
        'E017': 'crop=iw*0.55:ih*0.55:iw*0.45:ih*0.42',   # só o Faísca com a fita e a porta (sofá vazio fora)
        'E023': 'crop=iw*0.4:ih*0.4:iw*0.6:ih*0.25',      # as janelas das vizinhas (rua vazia fora)
        'E044': 'crop=iw*0.7:ih*0.7:iw*0.15:ih*0.04',     # sem a manga vermelha
        'E065': 'crop=iw*0.4:ih*0.4:iw*0.12:ih*0.3',      # só a Dona Sônia sentada no chão
        'E092': 'crop=iw*0.6:ih*0.6:iw*0.35:ih*0.2',      # revisor 19/12: o rosto inteiro até o fim (nariz e boca)
        'E033': 'crop=iw*0.72:ih*0.72:iw*0.28:ih*0.14',   # revisor 19/12: sem a Rosa contando (a revelação é no E035)
        'E043': 'crop=iw*0.5:ih*0.5:iw*0.44:ih*0.12',     # revisor 19/12: só o cartão + Rosa (o menino não troca de lugar)
        'E047': 'hflip',                                  # revisor 19/12: Helena à esquerda e Rosa à direita, como no E045/E048
        'E060': 'crop=iw*0.3:ih*0.3:iw*0.64:ih*0.5',      # revisor 19/12: só as mãos, a prancha e o caderno
        'E064': 'crop=iw*0.6:ih*0.6:iw*0.4:ih*0.12',      # revisor 19/12: Sônia + Rosa (a Helena saiu)
        'E066': 'crop=iw*0.6:ih*0.6:iw*0.4:ih*0.28',      # revisor 19/12: Léo + Rosa (sem a porta vazia)
        'E080': 'crop=iw*0.55:ih*0.55:iw*0.22:ih*0.38',   # revisor 19/12: Rosa + prancha + frente da locomotiva
        'E018': 'crop=iw*0.55:ih*0.55:iw*0.05:ih*0.3',    # revisor 20/12: Rosa e os carretéis (o sofá vazio fora)
        'E082': 'crop=iw*0.6:ih*0.6:iw*0.1:ih*0.2',       # revisor 20/12: Rogério e Léo (a locomotiva diferente fora)
        'E068': 'crop=iw*0.68:ih*0.68:iw*0.2:ih*0.12'},   # revisor 20/12: Helena e Rosa na mesa (a sala vazia fora)  # revisor 19/12: Rosa + prancha + frente da locomotiva
    'como_imagem': [],
    'motion': [], 'luz': [], 'transicoes': {c: 'fadeblack' for c in ('E012', 'E021', 'E035', 'E050', 'E068', 'E080')},  # 20/12: E092 sem preto (mesma conversa do E091)
    'abertura': {'depois_do_bloco': achar('E012') - 1, 'arquivo_drive': '1czfpunTmrrMm5vtdvkOYE1yr7XNc9WmC'},
    'teaser_proximo': {'episodio': 'rp-ep05', 'prefixo': 'rp5-', 'cenas': ['E002', 'E003', 'E013', 'E014', 'E058'], 'pasta': '1wvF151C_CV8GMTcd4rj2hO3E-HG8jA2k'},
    'creditos': ['A RUA DE PEDRA', 'Episódio 4 — A menina da mala', '', 'Criado e narrado por', 'PROF. ARILIO', '', 'Uma produção', 'RECURSOS COGNITIVOS', '',
                 'Personagens', 'Rosa', 'Dona Sônia', 'Léo', 'Faísca', 'Prof.ª Helena', 'Prof.ª Regina', 'Davi', 'Tomé', 'Rogério',
                 'Caio e a turma', '', 'Música original', 'Trilhas da Rua de Pedra', '', 'Imagens e animação',
                 'Bonecos de feltro em stop-motion digital', '', 'Montagem', 'Recursos Cognitivos', '', 'Até o próximo episódio.'],
}
ab = ep['abertura']['depois_do_bloco'] + 1
ep['motion'] += [{'arquivo': 'titulo', 'bloco': ab, 'pos': 0.0},
                 {'arquivo': 'nome_Rosa', 'bloco': achar('E002') + 1, 'pos': 0.49},  # ~7,3 s: entra com a Rosa na tela (E002)
                 {'arquivo': 'nome_Helena', 'bloco': achar('E003'), 'pos': 0.1},
                 {'arquivo': 'nome_Sonia', 'bloco': achar('E006'), 'pos': 0.2},
                 {'arquivo': 'frase_entendo', 'bloco': next(i for i, b in enumerate(blocos) if 'Eu entendo tudo' in b.get('texto', '')), 'pos': 0.1}]  # junto com a fala
ep['luz'] = [{'bloco': b, 'pos': 0.0} for b in range(ab, len(blocos), 12)]
# 14/12/2026: trechos longos com UMA cena só passam de 12 s (vira foto parada). Dividem o tempo com a cena vizinha, na ordem.
MESCLAR = [('E009', 'E010', 'E011'), ('E016', 'E017', 'E018'), ('E023', 'E023b'), ('E093', 'E094', 'E095')]
for t in MESCLAR:
    for b in blocos:
        if b['cenas'] and set(b['cenas']) <= set(t):
            b['cenas'] = list(t)
# 14/12 (revisor): E030 tirada — a Regina pulava da porta para o quadro-negro no mesmo ângulo (e era imagem parada)
for b in blocos:
    b['cenas'] = [c for c in b['cenas'] if c != 'E030']
json.dump(ep, open(os.path.join(AQ, 'rp-ep04.json'), 'w'), ensure_ascii=False, indent=1)
cen = [c for b in blocos for c in b['cenas']]
print(len(blocos), 'blocos', len(dict.fromkeys(cen)), 'cenas | abertura depois do bloco', ep['abertura']['depois_do_bloco'],
      '| falas lidas pelo narrador:', sum(1 for b in blocos if b.get('texto', '').startswith('[') and '] — ' in b['texto']))
