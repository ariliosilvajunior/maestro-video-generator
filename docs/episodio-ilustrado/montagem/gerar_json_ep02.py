"""Gera rp-ep02.json (o roteiro da montagem) a partir da narração ep02_..._v1.md (formato @ / N: / P: / S: / G: / MUSICA)."""
import json, os, re
AQ = os.path.dirname(os.path.abspath(__file__))
TXT = open(os.path.join(AQ, '..', 'roteiros-estilo-novo', 'ep02_o-menino-do-portao_narracao_v1.md')).read().split('\n---\n', 1)[1]
ep1 = json.load(open(os.path.join(AQ, 'rp-ep01.json')))
blocos, cenas, marcas_musica = [], [], []
for l in TXT.splitlines():
    l = l.strip()
    if l.startswith('@'):
        cenas = l[1:].split()
    elif l.startswith('N:'):
        blocos.append({'tipo': 'N', 'cenas': list(cenas), 'texto': l[2:].strip()})
    elif l.startswith('P:'):
        n, _, t = l[2:].partition(':'); blocos.append({'tipo': 'P:' + n.strip(), 'cenas': list(cenas), 'texto': t.strip()})
    elif l.startswith('S:'):
        _, n, s = l.split(':'); blocos.append({'tipo': f'S:{n}:{s}', 'cenas': list(cenas)})
    elif l.startswith('G:'):
        blocos.append({'tipo': l, 'cenas': list(cenas)})
    elif l.startswith('MUSICA'):
        marcas_musica.append((len(blocos), l.split(':', 1)[1] if ':' in l else ''))
# cenas sem texto próprio entram no bloco seguinte (todas aparecem)
sfx = dict(ep1['sfx'])
sfx.update({'passos': {'texto': 'Small bare feet running fast on cobblestones, fading away', 'seg': 1.6},
            'sinal_escola': {'texto': 'An old school bell ringing for the end of recess, kids running', 'seg': 1.6},
            'palmas': {'texto': 'Two loud hand claps in a quiet small square, birds', 'seg': 1.2},
            'chaves': {'texto': 'A bunch of metal keys dropping on cobblestones', 'seg': 1.0}})
# música de fundo durante toda a narração, trocando conforme o clima (as marcas MUSICA do texto)
TRILHAS = ['M2.wav', 'M7.wav', 'M6.wav', 'M5.wav', 'M1.wav', 'M7.wav', 'M6.wav', 'M8.wav']
musica = [{'arquivo': 'sfx:festa', 'de': {'bloco': 0, 'pos': 0.0}, 'ate': {'bloco': 3, 'pos': 0.0}, 'vol': 0.4, 'filtro': ',lowpass=f=2500'},
          {'arquivo': 'mus:M3.wav', 'de': {'bloco': 0, 'pos': 0.0}, 'ate': {'bloco': marcas_musica[0][0], 'pos': 0.0}, 'vol': 0.24, 'cama_fundo': True}]
for j, (b, nome) in enumerate(marcas_musica):
    fim = {'bloco': marcas_musica[j + 1][0], 'pos': 0.0} if j + 1 < len(marcas_musica) else 'fim'
    musica.append({'arquivo': 'mus:' + (nome + '.wav' if nome else TRILHAS[j % len(TRILHAS)]), 'de': {'bloco': b, 'pos': 0.0}, 'ate': fim, 'vol': 0.24, 'cama_fundo': True})
achar = lambda cod: next(i for i, b in enumerate(blocos) if cod in b['cenas'])
ep = {
    'chave': 'rp-ep02', 'titulo': 'A Rua de Pedra — Episódio 2: O menino do portão', 'prefixo': 'rp2-',
    'pasta_cenas': '14u7_TeN4g7mtF6jq6MYnVK8PxI42qGyE', 'pasta_entrega': '1-sh7JsnZ24yI8tOykxlFrIGegDaXCiXI',
    'voz_narrador': ep1['voz_narrador'], 'sfx': sfx, 'blocos': blocos, 'musica': musica,
    'titulo_card': {'titulo': 'A Rua de Pedra', 'subtitulo': 'Episódio 2  ·  O menino do portão'},
    'cartoes': {'nome_Tome': ['Tomé', 'o menino do portão', 'Tome'], 'nome_Benedita': ['Dona Benedita', 'a avó do Tomé', 'Benedita'],
                'nome_Regina': ['Prof.ª Regina', 'professora da turma', 'Regina'], 'nome_Helena': ['Helena', 'sala de recursos', 'Helena']},
    'frases': {'frase_eutambem': ['"Eu também?"', [140, 180, 255], 2.4], 'frase_naoouve': ['Ele não ouvia ninguém chamar.', [250, 240, 220], 2.6],
               'frase_nome': ['A primeira vez que ele "ouviu" o próprio nome.', [86, 202, 201], 2.8]},
    # 06/12/2026 (revisor: gente some/troca de lado entre planos do mesmo lugar): plano FECHADO só em quem está na cena
    'recortes': {'E009b': 'crop=iw*0.42:ih*0.42:iw*0.12:ih*0.44', 'E030b': 'crop=iw*0.42:ih*0.42:iw*0.46:ih*0.12',
                 'E030c': 'crop=iw*0.42:ih*0.42:iw*0.54:ih*0.04', 'E033c': 'crop=iw*0.46:ih*0.46:iw*0.0:ih*0.36',
                 'E033': 'crop=iw*0.45:ih*0.45:iw*0.47:ih*0.36'},
    'como_imagem': ['E033c'],  # 06/12 revisor: o clipe desliza e tira a Helena do recorte — usa a imagem (parada + câmera)
    'motion': [], 'luz': [], 'transicoes': {c: 'fadeblack' for c in ('E006', 'E016', 'E026', 'E030', 'E039c')},
    'abertura': {'depois_do_bloco': achar('E005') - 1 if achar('E005') > 0 else 4, 'arquivo_drive': '1czfpunTmrrMm5vtdvkOYE1yr7XNc9WmC'},
    'teaser_proximo': {'episodio': 'rp-ep03', 'prefixo': 'rp3-', 'cenas': [], 'pasta': '1h6JjZh3v-jhDz-Bf2Mu_2NeOLRisAnHI'},
    'creditos': ['A RUA DE PEDRA', 'Episódio 2 — O menino do portão', '', 'Criado e narrado por', 'PROF. ARILIO', '', 'Uma produção', 'RECURSOS COGNITIVOS', '',
                 'Personagens', 'Tomé', 'Dona Benedita', 'Prof.ª Helena', 'Prof.ª Regina', 'Davi', 'Marta', 'Rogério', 'Caio',
                 'Léo, Kenji, Téo, Alice, Clara e Ícaro', '', 'Música original', 'Trilhas da Rua de Pedra', '', 'Imagens e animação',
                 'Bonecos de feltro em stop-motion digital', '', 'Montagem', 'Recursos Cognitivos', '', 'Até o próximo episódio.'],
}
# títulos e cartões: título no começo da história depois da abertura; nome do personagem na 1ª fala/aparição
ab = ep['abertura']['depois_do_bloco'] + 1
ep['motion'] += [{'arquivo': 'titulo', 'bloco': ab, 'pos': 0.1},
                 {'arquivo': 'nome_Helena', 'bloco': achar('E002'), 'pos': 0.1},
                 {'arquivo': 'frase_eutambem', 'bloco': achar('E003c'), 'pos': 0.5},
                 {'arquivo': 'nome_Regina', 'bloco': achar('E010'), 'pos': 0.2},
                 {'arquivo': 'frase_naoouve', 'bloco': achar('E018') + 2, 'pos': 0.6},
                 {'arquivo': 'nome_Benedita', 'bloco': achar('E021'), 'pos': 0.3},
                 {'arquivo': 'nome_Tome', 'bloco': achar('E023c'), 'pos': 0.1},
                 {'arquivo': 'frase_nome', 'bloco': achar('E037'), 'pos': 0.5}]
ep['luz'] = [{'bloco': b, 'pos': 0.0} for b in range(ab, len(blocos), 12)]
json.dump(ep, open(os.path.join(AQ, 'rp-ep02.json'), 'w'), ensure_ascii=False, indent=1)
cen = [c for b in blocos for c in b['cenas']]
print(len(blocos), 'blocos', len(dict.fromkeys(cen)), 'cenas', 'abertura depois do bloco', ep['abertura']['depois_do_bloco'])
