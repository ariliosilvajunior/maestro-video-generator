"""Gera rp-ep03.json (roteiro da montagem) a partir da narração APROVADA do Ep03 (25/11/2026), texto sem mudança.

Cada linha da narração vira um bloco com as cenas do Painel que aparecem nele (na ordem do Painel). Falas da Helena, do
Rogério e da Marta vão com a voz do personagem; as da Sônia, da Regina e do Léo (sem voz criada) o narrador lê.
"""
import json, os
AQ = os.path.dirname(os.path.abspath(__file__))
ep1 = json.load(open(os.path.join(AQ, 'rp-ep01.json')))

R = [  # (cenas, tipo, texto) — tipo: N | P:<voz> | S:<efeito>:<seg> | MUSICA:<Mx>
    (['E001'], 'N', '[mysterious] Na pracinha, de noite, o Rogério ainda segurava a carta.'),
    (['E002', 'E003'], 'N', '[whispers] Leu de novo. Pela quarta vez. Como se as letras pudessem mudar de lugar.'),
    (['E003'], 'N', '[serious] "A oficina da estação será fechada no fim do mês. A Maria-Fumaça não tem conserto."'),
    (['E004'], 'N', '[whispers] Trinta anos. Trinta anos o Rogério tinha consertado aquele trem. Ele dobrou a carta em quatro… e guardou no bolso de dentro do paletó. Do lado do coração.'),
    (['E005'], 'N', '[sad] E decidiu não contar para a Marta. Ela já carregava coisa demais.'),
    (['E006'], 'N', '[mysterious] O que o Rogério não sabia… é que quem ia salvar aquele trem era um menino que levava bilhete da escola todo santo dia.'),
    (None, 'MUSICA:M1', ''),
    (['E007'], 'N', '[warmly] Esta é a Rua de Pedra. Meu nome é Arílio… e hoje eu vou contar a história do Léo. O menino que não parava.'),
    (None, 'MUSICA:M2', ''),
    (['E008'], 'N', '[amused] Bilhete número quarenta e sete.'),
    (['E008'], 'N', '[amused] "Senhora mãe. O Léo levantou da carteira vinte e duas vezes hoje. Apontou o lápis até sumir o lápis. E respondeu a pergunta antes de eu terminar de perguntar. Atenciosamente, professora Regina."'),
    (['E009', 'E010', 'E011'], 'N', '[warmly] O Léo tinha onze anos, um moletom vermelho e um joelho que não sabia ficar quieto. O pé batia. Tum, tum, tum. E os olhos estavam sempre na janela.'),
    (['E012'], 'N', '[whispers] Lá fora passava um passarinho. E o Léo ia junto.'),
    (['E013'], 'N', '[serious] — Léo! Página doze!'),
    (['E014', 'E015'], 'N', '[amused] Ele voltava. Procurava a página doze. Achava a página vinte. Contava os desenhos da página vinte. E quando levantava a cabeça… a turma já estava na página catorze.'),
    (None, 'MUSICA:M4', ''),
    (['E016', 'E017'], 'N', '[warmly] A casa do Léo era a última da rua de cima, com uma máquina de costura na janela. A mãe, a dona Sônia, costurava para fora. O pai dirigia caminhão. Aparecia de mês em mês. Às vezes nem isso.'),
    (['E018', 'E019', 'E020'], 'N', '[amused] E tinha o Faísca. Um vira-lata caramelo, de orelha torta, que também não parava. Corria atrás do rabo, latia para o vento, roubava meia do varal. O Faísca era o Léo de quatro patas.'),
    (['E021', 'E022'], 'N', '[sad] Naquela tarde, ela abriu o bilhete número quarenta e sete. Leu em pé, na porta. E não disse nada. Só apertou o papel até virar uma bolinha.'),
    (['E023'], 'N', '[whispers] O pensamento veio sozinho, cru, sem ela querer: "Ele vai ser igual ao pai. Não vai parar em emprego nenhum. Não vai parar em lugar nenhum."'),
    (['E024', 'E025'], 'N', '[serious] — Sem rua uma semana. E sem o Faísca no quarto.'),
    (['E026', 'E027', 'E028'], 'N', '[sad] O Léo sentou na cama. A mãe fechou a porta. E o Léo ficou ali… olhando para o teto. Contando as rachaduras. Uma. Duas. Dezessete.'),
    (['E029'], 'N', '[whispers] Quanto mais parado ele ficava… mais a cabeça dele gritava.'),
    (None, 'MUSICA:M2', ''),
    (['E030', 'E031', 'E032'], 'N', '[warmly] No dia seguinte, a professora Helena estava no pátio quando a bola do Caio voou por cima do muro de pedra e foi parar em cima do telhado do depósito.'),
    (['E033'], 'N', '[amused] Os meninos olharam para cima. Os meninos olharam uns para os outros. O Caio disse: "Já era."'),
    (['E034', 'E035', 'E036'], 'N', '[excited] O Léo não disse nada. Ele já estava andando. Pegou a vassoura do zelador, amarrou o cabo do rodo na ponta com o próprio cadarço, subiu no banco… e em menos de um minuto, a bola desceu quicando no paralelepípedo.'),
    (['E037'], 'N', '[sad] O Léo levou o bilhete número quarenta e oito. "Subiu no banco. Usou material da escola sem pedir."'),
    (['E038'], 'N', '[thoughtful] Mas a Helena ficou olhando. O menino tinha visto o problema, pensado na solução e construído a ferramenta. Tudo antes de os outros terminarem de reclamar.'),
    (['E038'], 'N', '[whispers] "Esse menino não é preguiçoso", ela pensou. "Esse menino está é morrendo de tédio."'),
    (None, 'MUSICA:M5', ''),
    (['E039'], 'N', '[warmly] Na sexta-feira, a Helena chamou o Léo para a sala de recursos. Na mesa redonda, um livro fininho, de letras grandes.'),
    (['E039'], 'P:Helena', '[serious] Lê para mim esta página, Léo?'),
    (['E040', 'E041'], 'N', '[amused] Ele sentou. Leu a primeira linha. Na segunda, o pé começou. Tum, tum. Na terceira, a mão pegou um lápis. Na quarta, ele estava olhando o globo na estante.'),
    (['E042'], 'N', '[sad] — Esqueci onde eu estava.'),
    (['E043', 'E044'], 'N', '[warmly] A Helena não brigou. Ela foi até a gaveta, pegou uma bolinha de borracha vermelha… e jogou para ele.'),
    (['E044'], 'P:Helena', '[serious] Agora lê andando. Dá uma volta na mesa a cada linha. E vai quicando a bolinha.'),
    (['E045', 'E046', 'E047'], 'N', '[excited] E começou. Uma volta. Uma linha. Quica. Outra volta. Outra linha. Quica. A voz foi ficando firme. As palavras foram ficando certas. Ele leu a página inteira. E virou para a próxima sozinho.'),
    (['E047'], 'N', '[whispers] Era a primeira vez que o Léo terminava uma página na vida.'),
    (['E048', 'E049'], 'N', '[amused] A bolinha, empolgada, quicou torto, saiu pela porta, atravessou o corredor… e parou debaixo da mesa da diretora. Ninguém foi buscar. Até hoje está lá.'),
    (['E050'], 'N', '[warmly] A Helena anotou no caderno marrom: "Mexer o corpo ajuda o Léo a prestar atenção. Ele não é contra a escola. A escola é que está parada demais para ele."'),
    (None, 'MUSICA:M3', ''),
    (['E051'], 'N', '[warmly] Naquela tarde, a Helena subiu a rua de cima e bateu na porta da casa com a máquina de costura na janela.'),
    (['E052'], 'N', '[serious] A dona Sônia abriu com uma agulha presa na boca. E já foi dizendo, antes de "boa tarde":'),
    (['E052'], 'N', '[serious] — Se é bilhete, pode deixar com os outros.'),
    (['E053'], 'P:Helena', '[warmly] Não é bilhete. Eu vim falar bem do seu filho.'),
    (['E054'], 'N', '[whispers] A dona Sônia tirou a agulha da boca. Devagar.'),
    (['E054'], 'N', '[sad] — Bem? Do Léo?'),
    (['E055'], 'N', '[warmly] A Helena contou da bola no telhado. Da página lida andando. Falou que existe nome para isso, que tem médico que avalia, que tem jeito de ajudar.'),
    (['E055'], 'N', '[serious] A dona Sônia cruzou os braços.'),
    (['E055'], 'N', '[serious] — Na minha época, professora, isso se resolvia com vara de marmelo.'),
    (['E056'], 'N', '[whispers] E então a voz dela quebrou no meio.'),
    (['E056'], 'N', '[sad] — Sabe quantas vezes alguém veio aqui falar uma coisa boa dele? Nenhuma. Onze anos. Nenhuma.'),
    (['E057'], 'N', '[whispers] — Eu tenho medo dele virar o pai.'),
    (['E058'], 'N', '[warmly] A Helena sentou do lado. Não disse nada por um tempo. Depois disse só:'),
    (['E059'], 'P:Helena', '[warmly] Ele não é o pai. Ele é o Léo. E a gente ainda nem sabe tudo o que o Léo sabe fazer.'),
    (None, 'MUSICA:M6', ''),
    (['E060'], 'N', '[mysterious] Mas o Léo estava de castigo. E menino de castigo, na Rua de Pedra, tem um costume antigo.'),
    (['E060'], 'N', '[amused] Foge pela janela.'),
    (['E061', 'E062', 'E063'], 'N', '[warmly] E correram até a estação velha. Lá, numa oficina escura, com cheiro de graxa e ferro, um homem estava sozinho, debruçado sobre uma caldeira enorme.'),
    (['E063', 'E064'], 'N', '[warmly] Era o Rogério. O pai do Davi. E do lado dele, sentado num caixote, estava o próprio Davi, que tinha ido junto naquela tarde.'),
    (['E065'], 'N', '[amused] O Davi tinha encontrado a coisa mais bonita do mundo: uma caixa cheia de parafusos, porcas e arruelas. E estava enfileirando tudo. Do menor para o maior. Perfeitamente reto.'),
    (['E066'], 'P:Rogerio', '[serious] Ô menino! Aqui não é lugar de criança!'),
    (['E067', 'E068'], 'N', '[amused] Mas o Léo já estava lá dentro. Já tinha tocado em três alavancas, olhado dentro de dois canos e perguntado onze coisas.'),
    (['E068'], 'N', '[whispers] O Rogério ia mandar ele embora. Ia mesmo.'),
    (['E069'], 'N', '[thoughtful] Mas aquela última pergunta… "por que esta peça está quente e esta está fria"… o Rogério nunca tinha pensado nela.'),
    (['E070', 'E071', 'E072'], 'N', '[excited] Os dois se abaixaram juntos. O Léo enfiou a mão miúda onde a mão grande do Rogério não cabia. Puxou um pedaço de pano velho, preto de carvão, entalado lá dentro havia sabe-se lá quantos anos.'),
    (['E072'], 'N', '[excited] O cano estava entupido. Era isso. Por isso a caldeira não esquentava por igual.'),
    (['E073'], 'N', '[warmly] E o Léo… o Léo acendeu. Como luzinha de Natal. Os olhos brilhando, o rosto sujo de graxa, falando sem parar. Mas pela primeira vez, todas as palavras estavam no mesmo lugar.'),
    (['E074', 'E075'], 'N', '[warmly] O Rogério olhou para aquele menino… e lembrou de outro menino, de trinta anos atrás, que também não sabia ficar sentado na escola. E que só aprendeu de verdade quando ganhou uma chave inglesa na mão.'),
    (None, 'MUSICA:M3', ''),
    (['E076'], 'N', '[serious] Na casa de cima, a dona Sônia abriu a porta do quarto. Cama vazia. Janela aberta. Faísca sumido.'),
    (['E077', 'E078'], 'N', '[serious] A dona Sônia chegou na porta da oficina já com a bronca pronta na língua.'),
    (['E078'], 'N', '[whispers] E parou.'),
    (['E079'], 'N', '[warmly] O filho dela estava em pé, sujo da cabeça aos pés, explicando para um homem adulto como funcionava uma válvula. E o homem adulto… estava ouvindo.'),
    (['E080'], 'N', '[warmly] O Rogério viu a dona Sônia. Limpou as mãos no pano. E disse, com as palavras exatas, sem enfeite:'),
    (['E080'], 'P:Rogerio', '[warmly] A senhora é a mãe? Esse menino tem mão de ouro.'),
    (['E081'], 'N', '[sad] A dona Sônia não respondeu. Pôs a mão na boca. E chorou ali mesmo, na porta, de chinelo.'),
    (['E082'], 'N', '[whispers] Era a primeira coisa boa que um adulto dizia do filho dela. Em onze anos.'),
    (None, 'MUSICA:M5', ''),
    (['E083', 'E084'], 'N', '[warmly] Naquela noite, na casa do Davi, o Rogério finalmente tirou a carta do bolso de dentro do paletó.'),
    (['E085'], 'N', '[sad] A Marta leu. Leu de novo.'),
    (['E086'], 'P:Marta', '[serious] Por que você não me contou?'),
    (['E086'], 'P:Rogerio', '[sad] Você já carregava coisa demais.'),
    (['E087'], 'N', '[warmly] A Marta dobrou a carta. E segurou a mão dele em cima da mesa.'),
    (['E087'], 'P:Marta', '[warmly] Rogério. A gente combinou. Peso, agora, a gente carrega junto.'),
    (['E088'], 'N', '[amused] O Davi, do outro lado da mesa, enfileirava as ervilhas. Do menor para o maior.'),
    (None, 'MUSICA:M6', ''),
    (['E089'], 'N', '[warmly] Por três semanas, toda tarde, depois da escola, o Léo descia para a oficina. Agora com permissão. A dona Sônia mesma levava a marmita.'),
    (['E090', 'E091'], 'N', '[amused] E o Davi ia junto, para organizar as peças. E o Tomé ia junto, porque onde o Davi ia, o Tomé ia. E o Faísca ia junto, porque ninguém conseguia impedir o Faísca.'),
    (['E092', 'E093'], 'N', '[warmly] Na escola, o Léo ganhou o lugar no fundo da sala, onde podia ler em pé. E uma bolinha vermelha nova… com a promessa solene de não deixar ela fugir para a diretoria.'),
    (['E094'], 'N', '[amused] Os bilhetes não acabaram. O Léo ainda era o Léo. Mas o bilhete número quarenta e nove foi diferente.'),
    (['E095'], 'N', '[warmly] "Senhora mãe. Hoje o Léo explicou para a turma inteira como funciona uma caldeira. Ninguém piscou. Nem eu. Atenciosamente, professora Regina."'),
    (['E096'], 'N', '[sad] A dona Sônia prendeu aquele bilhete na parede. Com um alfinete de costura. Do lado da máquina.'),
    (None, 'MUSICA:M7', ''),
    (['E097'], 'N', '[warmly] No sábado da festa da padroeira, a pracinha encheu. Bandeirinha, quentão, a banda desafinando de alegria e o sino da igrejinha tocando.'),
    (['E098'], 'N', '[mysterious] E todo mundo foi para a estação. Porque tinha corrido a notícia de que, naquela tarde, a Maria-Fumaça ia tentar andar.'),
    (['E099', 'E100'], 'N', '[whispers] O Rogério abriu a válvula. Nada. A turma prendeu a respiração. A dona Benedita fez o sinal da cruz.'),
    (['E101'], 'N', '[amused] E o apito tocou. Alto. Na hora errada. Bem quando o padre começava a bênção.'),
    (['E101'], 'S:apito:1.6', ''),
    (['E102'], 'N', '[amused] O padre parou. Olhou para o trem. Olhou para o céu. E disse: "Tá bom, Senhor. Entendi o recado."'),
    (['E103', 'E104'], 'N', '[excited] A roda girou. Uma vez. Duas. E a Maria-Fumaça andou. Devagar, soltando fumaça branca, pelos trilhos que ninguém via andar havia dez anos.'),
    (['E105', 'E106'], 'N', '[warmly] Lá na frente, do lado do Rogério, sujo de graxa, ia o Léo. Acenando para a rua inteira. E na plataforma, a dona Sônia acenava de volta. Com as duas mãos. A oficina não ia mais fechar.'),
    (None, 'MUSICA:M1', ''),
    (['E107'], 'N', '[warmly] Sabe, professor, professora… quase toda sala tem um Léo. Aquele que levanta vinte vezes. Que não termina a tarefa. Que vive com bilhete preso na mochila.'),
    (['E108'], 'N', '[thoughtful] Às vezes, o que muda tudo não é mais uma bronca. É uma pergunta diferente: "Em que esse menino é bom?"'),
    (['E108'], 'N', '[warmly] Deixar o corpo mexer para a cabeça aprender. Trocar o tédio pela dificuldade certa. E procurar o superpoder… antes de procurar o defeito.'),
    (None, 'MUSICA:M8', ''),
    (['E109', 'E110'], 'N', '[mysterious] Mas no domingo seguinte, no primeiro passeio da Maria-Fumaça… quando o trem parou na estação, desceu uma menina.'),
    (['E111', 'E113'], 'N', '[whispers] Tranças. Vestido azul. Uma mala maior que ela. Ninguém tinha avisado que ela vinha.'),
    (['E112'], 'N', '[mysterious] A Helena chegou perto e disse "bom dia". A menina olhou para ela… e não respondeu. Não respondeu naquele dia. Nem no outro. Nem no outro.'),
    (['E007'], 'G:1.5', ''),  # 14/12: fecha na Rua de Pedra (espelho da abertura), sem foto parada
    (None, 'MUSICA:M1', ''),
    (['E007'], 'N', '[warmly] Isso fica para o próximo episódio da Rua de Pedra. Meu nome é Arílio. Até lá.'),
]

blocos, marcas_musica = [], []
for cenas, tipo, texto in R:
    if tipo.startswith('MUSICA:'):
        marcas_musica.append((len(blocos), tipo.split(':', 1)[1]))
        continue
    b = {'tipo': tipo, 'cenas': list(cenas)}
    if texto:
        b['texto'] = texto
    blocos.append(b)

sfx = dict(ep1['sfx'])
sfx.update({'apito': {'texto': 'A loud old steam train whistle blowing twice, small town, crowd gasps', 'seg': 1.6}})
musica = [{'arquivo': 'mus:M8.wav', 'de': {'bloco': 0, 'pos': 0.0}, 'ate': {'bloco': marcas_musica[0][0], 'pos': 0.0}, 'vol': 0.22, 'cama_fundo': True}]
for j, (b, nome) in enumerate(marcas_musica):
    fim = {'bloco': marcas_musica[j + 1][0], 'pos': 0.0} if j + 1 < len(marcas_musica) else 'fim'
    musica.append({'arquivo': f'mus:{nome}.wav', 'de': {'bloco': b, 'pos': 0.0}, 'ate': fim, 'vol': 0.24, 'cama_fundo': True})
achar = lambda cod: next(i for i, b in enumerate(blocos) if cod in b['cenas'])
ep = {
    'chave': 'rp-ep03', 'titulo': 'A Rua de Pedra — Episódio 3: O menino que não parava', 'prefixo': 'rp3-',
    'pasta_cenas': '1h6JjZh3v-jhDz-Bf2Mu_2NeOLRisAnHI', 'pasta_entrega': '1RN9FhSai8JAMyHlIEFFyiUKiFvIwQFC_',
    'voz_narrador': ep1['voz_narrador'], 'sfx': sfx, 'blocos': blocos, 'musica': musica,
    'titulo_card': {'titulo': 'A Rua de Pedra', 'subtitulo': 'Episódio 3  ·  O menino que não parava'},
    'cartoes': {'nome_Rogerio': ['Rogério', 'o pai do Davi', 'Rogerio'], 'nome_Leo': ['Léo', 'o menino que não parava', 'Leo'],
                'nome_Regina': ['Prof.ª Regina', 'professora da turma', 'Regina'], 'nome_Helena': ['Helena', 'sala de recursos', 'Helena'],
                'nome_Marta': ['Marta', 'a mãe do Davi', 'Marta']},
    'frases': {'frase_tedio': ['Esse menino está é morrendo de tédio.', [250, 240, 220], 2.6],
               'frase_primeira': ['A primeira página inteira.', [86, 202, 201], 2.4],
               'frase_bom': ['"Em que esse menino é bom?"', [140, 180, 255], 2.8]},
    'recortes': {'E067': 'crop=iw*0.62:ih*0.62:iw*0.36:ih*0.30', 'E080': 'crop=iw*0.42:ih*0.56:iw*0.57:ih*0.22'},  # revisor 14/12: quem sumiu na emenda fica fora do quadro
    'como_imagem': ['E048'],  # E048 sem vídeo (escolha do dono): imagem parada + câmera
    'motion': [], 'luz': [], 'transicoes': {c: 'fadeblack' for c in ('E008', 'E016', 'E030', 'E039', 'E051', 'E060', 'E076', 'E083', 'E089', 'E097', 'E107', 'E109')},
    'abertura': {'depois_do_bloco': achar('E007') - 1, 'arquivo_drive': '1czfpunTmrrMm5vtdvkOYE1yr7XNc9WmC'},
    'teaser_proximo': {'episodio': 'rp-ep04', 'prefixo': 'rp4-', 'cenas': ['E002', 'E004', 'E011', 'E013'], 'pasta': '1JMAp2j92TckvnitrUoBhe9fklW3eqmQV'},
    'creditos': ['A RUA DE PEDRA', 'Episódio 3 — O menino que não parava', '', 'Criado e narrado por', 'PROF. ARILIO', '', 'Uma produção', 'RECURSOS COGNITIVOS', '',
                 'Personagens', 'Léo', 'Dona Sônia', 'Faísca', 'Rogério', 'Marta', 'Davi', 'Prof.ª Helena', 'Prof.ª Regina', 'Dona Benedita',
                 'Caio, Tomé e a turma', '', 'Música original', 'Trilhas da Rua de Pedra', '', 'Imagens e animação',
                 'Bonecos de feltro em stop-motion digital', '', 'Montagem', 'Recursos Cognitivos', '', 'Até o próximo episódio.'],
}
ab = ep['abertura']['depois_do_bloco'] + 1
ep['motion'] += [{'arquivo': 'titulo', 'bloco': ab, 'pos': 0.1},
                 {'arquivo': 'nome_Regina', 'bloco': achar('E008'), 'pos': 0.2},
                 {'arquivo': 'nome_Leo', 'bloco': achar('E009'), 'pos': 0.1},
                 {'arquivo': 'nome_Helena', 'bloco': achar('E038'), 'pos': 0.62},
                 {'arquivo': 'frase_tedio', 'bloco': achar('E038') + 1, 'pos': 0.5},
                 {'arquivo': 'frase_primeira', 'bloco': achar('E047') + 1, 'pos': 0.3},
                 {'arquivo': 'nome_Rogerio', 'bloco': achar('E064'), 'pos': 0.1},
                 {'arquivo': 'nome_Marta', 'bloco': achar('E085'), 'pos': 0.1},
                 {'arquivo': 'frase_bom', 'bloco': achar('E108'), 'pos': 0.6}]
ep['luz'] = [{'bloco': b, 'pos': 0.0} for b in range(ab, len(blocos), 12)]
# 14/12/2026: a montagem travou — 9 trechos longos com UMA cena só (clipe de 4 s vai no máximo a 12 s na tela). Sem cena
# nova no Flow, o trecho longo divide o tempo com a cena vizinha, sempre na ordem da história (nada repete, nada volta).
MESCLAR = [('E008', 'E009', 'E010', 'E011'), ('E034', 'E035', 'E036', 'E037', 'E038'), ('E053', 'E054', 'E055'),
           ('E063', 'E064', 'E065'), ('E073', 'E074', 'E075'), ('E080', 'E081'), ('E087', 'E088'),
           ('E106', 'E105', 'E107'), ('E108', 'E109', 'E110'), ('E111', 'E113', 'E112')]
for t in MESCLAR:
    for b in blocos:
        if b['cenas'] and set(b['cenas']) <= set(t):
            b['cenas'] = list(t)
# 14/12/2026 (revisor): cortes a dedo onde a divisão por igual punha a imagem antes/depois da fala (segundos do áudio aprovado)
ep['cortes'] = {'E008': 51.5, 'E009': 56.5, 'E010': 61.0, 'E011': 72.5,
                'E034': 190.0, 'E035': 196.5, 'E036': 202.0, 'E037': 206.5, 'E038': 218.5,
                'E053': 329.09, 'E054': 334.29, 'E055': 345.99, 'E073': 471.66, 'E074': 483.59, 'E075': 490.69,
                'E080': 523.99, 'E081': 535.89, 'E087': 564.09, 'E088': 575.99,
                'E106': 700.15, 'E105': 706.11, 'E107': 713.66, 'E108': 725.61, 'E109': 737.61, 'E110': 749.31,
                'E111': 752.38, 'E113': 754.41, 'E112': 760.61}  # 14/12: -0,31 s depois do bloco 31 e -0,19 s depois do 81 (áudio refeito: bolinha vermelha)
ep['inicio_clipe'] = {'E025': 1.8, 'E064': 1.8}
ep['fim_clipe'] = {'E067': 3.1}  # 14/12 (revisor rodada 4): o clipe muda para um close do Léo com outro rosto aos 3,2 s  # 14/12 (revisor): pula o começo em que a sala/oficina aparece sem quem estava nela
ep['transicoes'].pop('E109', None)  # E109 entra no fim da lição (falta cena nova) — fusão simples, não escurece no meio da frase
json.dump(ep, open(os.path.join(AQ, 'rp-ep03.json'), 'w'), ensure_ascii=False, indent=1)
cen = [c for b in blocos for c in b['cenas']]
falta = [f'E{i:03d}' for i in range(1, 114) if f'E{i:03d}' not in cen]
print(len(blocos), 'blocos', len(dict.fromkeys(cen)), 'cenas', '| fora:', falta, '| abertura depois do bloco', ep['abertura']['depois_do_bloco'])
