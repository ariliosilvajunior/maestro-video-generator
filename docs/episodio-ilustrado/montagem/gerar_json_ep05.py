"""Gera rp-ep05.json (roteiro da montagem) a partir da narração APROVADA do Ep05 (v3, 14/12/2026), texto sem mudança.
Formato @ / N: / P: / S: / G: / MUSICA (igual ao Ep02). Falas da Sônia, da Regina e do Léo (sem voz criada) o narrador lê."""
import json, os
AQ = os.path.dirname(os.path.abspath(__file__))
TXT = open(os.path.join(AQ, '..', 'roteiros-estilo-novo', 'ep05_a-mesa-nova_narracao_v3.md')).read().split('\n---\n', 1)[1]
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
    'chave': 'rp-ep05', 'titulo': 'A Rua de Pedra — Episódio 5: A mesa nova', 'prefixo': 'rp5-',
    'pasta_cenas': '1wvF151C_CV8GMTcd4rj2hO3E-HG8jA2k', 'pasta_entrega': '1RSVVty1BcW70fsiUkYlMzu3KvrSQJ6Cj',
    'voz_narrador': ep1['voz_narrador'], 'sfx': sfx, 'blocos': blocos, 'musica': musica,
    'titulo_card': {'titulo': 'A Rua de Pedra', 'subtitulo': 'Episódio 5  ·  A mesa nova', 'dur': 3.7},
    'cartoes': {'nome_Helena': ['Helena', 'sala de recursos', 'Helena'], 'nome_Rogerio': ['Rogério', 'o mecânico do trem', 'Rogerio'],
                'nome_Davi': ['Davi', 'o aluno da Helena', 'Davi'], 'nome_Marta': ['Marta', 'a mãe do Davi', 'Marta']},
    'frases': {},
    'descartados': {'E003': 'Helena de casaco azul (na cena seguinte está de cardigã laranja) — entrou o close do envelope',
                    'E013': 'Léo e Rogério com roupas de outra cor que no resto do episódio — ficou a caixa no carrinho (E014)'},
    'recortes': {  # revisor 20/12: tudo resolvido na montagem, sem refazer no Flow
        'E002': 'crop=iw*0.6:ih*0.6:iw*0.29:ih*0.35',     # só o envelope e o caderno (entra no lugar da E003: casaco diferente)
        'E009': 'crop=iw*0.65:ih*0.65:iw*0.35:0',         # meio-corpo da Helena: o Léo da E010 entra noutro ângulo
        'E026': 'crop=iw*0.7:ih*0.7:iw*0.3:ih*0.3',       # sem a mesa nova (ainda não montada)
        'E071': 'crop=iw*0.733:ih*0.733:0:ih*0.267',      # só as crianças acenando (Regina com a roupa da Helena fora)
        'E081': 'crop=iw*0.68:ih*0.68:iw*0.16:0'},        # sem o rabisco comprido (a narração diz "nós")
    'como_imagem': [],
    'motion': [], 'luz': [], 'transicoes': {},
    'abertura': {'depois_do_bloco': achar('E013') - 1, 'arquivo_drive': '1czfpunTmrrMm5vtdvkOYE1yr7XNc9WmC'},
    # 20/12: o Ep06 ainda não tem cenas prontas — o teaser entra numa remontagem quando tiver (montar_completo pula se vazio)
    'teaser_proximo': {'episodio': 'rp-ep06', 'prefixo': 'rp6-', 'cenas': ['E005', 'E009', 'E029', 'E063', 'E066'], 'pasta': '15JO01BnFO1UM9xHWY-rNOpYB4u0PdAJA'},
    'creditos': ['A RUA DE PEDRA', 'Episódio 5 — A mesa nova', '', 'Criado e narrado por', 'PROF. ARILIO', '', 'Uma produção', 'RECURSOS COGNITIVOS', '',
                 'Personagens', 'Prof.ª Helena', 'Léo', 'Rogério', 'Davi', 'Marta', 'Tomé', 'Rosa', 'Dona Sônia', 'Prof.ª Regina', 'Faísca',
                 '', 'Música original', 'Trilhas da Rua de Pedra', '', 'Imagens e animação',
                 'Bonecos de feltro em stop-motion digital', '', 'Montagem', 'Recursos Cognitivos', '', 'Até o próximo episódio.'],
}
ab = ep['abertura']['depois_do_bloco'] + 1
ep['motion'] += [{'arquivo': 'titulo', 'bloco': ab, 'pos': 0.0},
                 {'arquivo': 'nome_Helena', 'bloco': achar('E004'), 'pos': 0.1},
                 {'arquivo': 'nome_Rogerio', 'bloco': achar('E015'), 'pos': 0.2},
                 {'arquivo': 'nome_Marta', 'bloco': achar('E043'), 'pos': 0.1},
                 {'arquivo': 'nome_Davi', 'bloco': achar('E018'), 'pos': 0.2}]
ep['luz'] = [{'bloco': b, 'pos': 0.0} for b in range(ab, len(blocos), 12)]
# 20/12/2026: trechos com uma cena só por tempo demais (a montagem trava). Sem refazer nada: só ajusto onde cada cena
# entra (segundo da linha do tempo) e, no fim, uso a tela do gráfico (E034c) e o lanche do mutirão (E021k, imagem).
blocos[79]['cenas'] = ['E089b', 'E034c']
# revisor 20/12: E003 (Helena de casaco azul) e E013 (roupas de outra cor) saem; E032 (mesa vazia) antes da E031
for b in blocos:
    b['cenas'] = ['E001'] if b['cenas'] == ['E001', 'E002'] else ['E002'] if b['cenas'] == ['E003'] else b['cenas']
    b['cenas'] = ['E014'] if b['cenas'] == ['E013', 'E014'] else ['E032', 'E031'] if b['cenas'] == ['E031', 'E032'] else b['cenas']
blocos[80]['cenas'] = ['E021k']
ep['cortes'] = {'E009': 51.0, 'E010': 60.3, 'E044': 352.0, 'E045': 363.5, 'E086': 596.0}
json.dump(ep, open(os.path.join(AQ, 'rp-ep05.json'), 'w'), ensure_ascii=False, indent=1)
cen = [c for b in blocos for c in b['cenas']]
print(len(blocos), 'blocos', len(dict.fromkeys(cen)), 'cenas | abertura depois do bloco', ep['abertura']['depois_do_bloco'],
      '| falas lidas pelo narrador:', sum(1 for b in blocos if b.get('texto', '').startswith('[') and '] — ' in b['texto']))
