"""Cenas do rp-ep05 (A mesa nova) + fichas OB13–OB19 no Kit. Uso: python3 ep5.py [enviar]"""
import json, re, sys, urllib.request
sys.path.insert(0, '/home/user/ecossistema-ia-recursos-cognitivos')
import ep4
from ep4 import cena, H, U, post, cc, ob
from angulos_ep04 import ANIM_VAZIA

ep4.S.clear()
ep4.NOVOS_OB = {}
from guarda_roupa import bloco  # 14/12/2026, dono: cada episódio com roupa nova (antes copiava o Ep04)
ep4.ROUPA = bloco(5)
R, H_, SO, L, D, T, RG, RO, M = "Rosa", "Prof. Helena", "Dona Sônia", "Léo", "Davi", "Tomé", "Prof. Regina", "Rogério", "Marta"
VAZ = {}
ep4.NOVOS_OB = {
    "OB20": ("computador da sala de recursos", r"desktop computer|computer's screen|computer keyboard|the computer",
             "the resource room's NEW desktop computer: a simple modern flat monitor on a short stand, a thin keyboard and a mouse, all light grey; "
             "it always stands on the new desk, facing the teacher's chair; its screen shows only a plain soft-blue glow (never words, numbers or logos)"),
    "OB21": ("estante nova do fundo", r"new (?:long )?low shelf|NEW (?:long )?low shelf|new shelf",
             "the resource room's NEW low open shelf unit of light honey wood, waist-high to an adult and as long as three doors are wide, three straight shelves, "
             "always against the BACK wall beside the door"),
    "OB23": ("desenho 'nós' do Davi", r"drawing of everyone around the desk",
             "Davi's colored-pencil picture, a plan seen from above with everyone around the desk: ONE blue door on the top wall at the left, a long low shelf along the top wall, "
             "two windows on the RIGHT wall with the round little table, the rectangular desk against the LEFT wall on its four pencil X marks, five stick figures around the desk "
             "(a woman with glasses, a small boy, a boy with both hands up, a girl with two braids holding a small board, a boy with an open mouth), "
             "one short crooked handwritten word at the bottom (unreadable)"),
    "OB22": ("os 8 recursos de estimulação", r"cognitive stimulation materials",
             "the eight cognitive stimulation materials exactly as in the attached sheet OB22, each one whole and separate, plain, no brands, no text"),
}
def vazia(cod, desc, lugar, cam, luz, txt, mov):
    VAZ[cod] = mov
    cena(cod, desc, lugar, cam, luz, [], False, txt, "")

# 1 — segunda: o envelope (sala VELHA)
vazia("E001", "A sala de recursos vazia, o envelope na mesa velha (sem gente)", "CE08-I", "geral", "manha",
      "The empty resource room in the morning, the sealed official envelope lying on the old wooden table.",
      "the morning light slowly grows warmer on the wooden floor.")
vazia("E002", "Close: o envelope fechado ao lado do caderno marrom (sem gente)", "CE08-J", "close", "manha",
      "Close-up of the sealed official envelope lying on the old wooden table next to the brown notebook.",
      "the soft morning light slides slowly across the table.")
cena("E003", "Close: Helena olha o envelope, preocupada", "CE08-J", "close", "manha", [H_], False,
     "Close-up of Prof. Helena seated at the old wooden table, holding the sealed official envelope, a worried face.", "she sighs, her eyes on the envelope.")
cena("E004", "Léo põe o envelope contra a luz da janela", "CE08-I", "media", "manha", [L, H_], False,
     "By the big window of the resource room Léo holds the official envelope up against the window light, squinting at it; Prof. Helena stands beside him, hands on her hips.",
     "Léo squints at the envelope against the light; Helena waits.")
cena("E005", "Close: Léo de um olho fechado, sorrisão banguela", "CE08-I", "close", "manha", [L], False,
     "Close-up of Léo holding the official envelope up to the window light, one eye closed, a cheeky grin with a missing tooth.", "Léo squints with one eye, grinning.")
cena("E006", "Helena abre o envelope de olho fechado", "CE08-J", "media", "manha", [H_], False,
     "At the old wooden table Prof. Helena opens the official envelope with her eyes tightly closed, chin up, her fingers pulling the flap.",
     "she pulls the flap slowly with her eyes closed.")
cena("E007", "Close: os dedos da Helena levantando a aba", "CE08-J", "close", "manha", [H_], False,
     "Close-up of Prof. Helena's hands opening the flap of the official envelope.", "her fingers lift the flap a little.")
cena("E008", "Close: Helena abre um olho, depois o outro", "CE08-J", "close", "manha", [H_], False,
     "Close-up of Prof. Helena's face, one eye open and one eye shut, peeking at a typed sheet of paper in her hands.", "she opens the other eye slowly.")
cena("E009", "Helena ri de alívio: a mesa nova foi aprovada", "CE08-J", "media", "manha", [H_], False,
     "Prof. Helena stands by the old wooden table laughing with relief, one hand on her chest, holding a typed sheet of paper (unreadable) and the open official envelope.",
     "she laughs and presses the paper to her chest.")
cena("E010", "Léo comemora de braços para cima", "CE08-I", "media", "manha", [L, H_], False,
     "In the resource room Léo cheers with both arms up; Prof. Helena laughs beside the old wooden table holding a typed sheet of paper.",
     "Léo raises his arms; Helena laughs.")
cena("E011", "Close: Helena lê a segunda parte e fica séria", "CE08-J", "close", "manha", [H_], False,
     "Close-up of Prof. Helena reading the typed sheet of paper again, her smile fading, eyebrows up, serious.", "her eyebrows rise slowly.")
cena("E012", "Helena olha a sala: como pôr num papel o que uma criança aprendeu?", "CE08-I", "geral", "manha", [H_], False,
     "Prof. Helena stands alone in the middle of the resource room holding the typed sheet of paper, looking at the shelves, the round children's table and the old wooden table.",
     "her eyes move slowly across the room.")

# 2 — quarta: a caixa
cena("E013", "Rogério chega na escola com a caixa no carrinho de mão, Léo ajudando", "CE01-R", "geral", "manha", [RO, L], False,
     "In front of the school Rogério pushes the wheelbarrow carrying a flat cardboard box; Léo walks beside it steadying the box with both hands.",
     "Rogério pushes the wheelbarrow forward slowly; Léo steadies the box.")
vazia("E014", "Close: a caixa chata em cima do carrinho de mão (sem gente)", "CE01-R", "close", "manha",
      "Close-up of the flat cardboard box lying on the wheelbarrow in front of the school steps.", "the morning light slides slowly across the box.")
cena("E015", "A caixa entalada em pé na porta azul", "CE08-I", "media", "manha", [RO, L], False,
     "At the navy-blue door on the back wall of the resource room: the door is wide open, its leaf swung into the room flat against the back wall. Rogério stands inside the room in front of the doorway, his back to the camera; Léo is outside in the corridor, seen through the doorway; they hold the flat cardboard box upright, stuck crosswise in the doorway.",
     "they push the box toward the camera, into the room; it does not move.")
cena("E016", "A caixa entalada deitada", "CE08-I", "media", "manha", [RO, L], False,
     "At the navy-blue door on the back wall: the door is wide open, its leaf swung into the room flat against the back wall. Rogério stands inside the room in front of the doorway, his back to the camera; Léo is outside in the corridor, seen through the doorway; they hold the flat cardboard box lying flat across the doorway, stuck between the door frames; Léo strains with effort.",
     "they lift the box a little; it stays stuck.")
cena("E017", "Close: Rogério vermelho de força — 'gira, Léo!'", "CE08-I", "close", "manha", [RO], False,
     "Close-up of Rogério, red-faced with effort, holding the edge of the flat cardboard box, his mouth open shouting.", "he grits his teeth and pushes the box away from the camera, toward the doorway behind it.")
cena("E018", "Davi aponta: na diagonal", "CE08-I", "media", "manha", [D, RO, L], False,
     "Davi stands next to the flat cardboard box stuck in the doorway and points with one finger along a diagonal line; Rogério and Léo look at him.",
     "Davi points diagonally; the others look at him.")
cena("E019", "A caixa passa raspando, na diagonal", "CE08-I", "geral", "manha", [RO, L, D], False,
     "Inside the resource room Rogério and Léo carry the flat cardboard box tilted on a diagonal, just past the door frame; Davi watches.",
     "they carry the box one step toward the camera, into the room; nobody walks back toward the door.")
cena("E020", "A mesa velha saindo da sala", "CE08-I", "media", "manha", [RO, L], False,
     "Rogério and Léo carry the SAME old wooden table already in the place image away from the camera toward the open navy-blue door on the back wall, one at each end.", "they take one step away from the camera toward the door.")
vazia("E021", "Close: o tampo gasto da mesa velha (sem gente)", "CE08-J", "close", "manha",
      "Close-up of the old wooden table's worn top with scratches and ink stains.", "the light moves slowly over the worn wood.")
cena("E021b", "Close: Helena pendura um quadro onde era a porta emperrada", "CE08-I", "close", "manha", [H_], False,
     "Close-up of Prof. Helena's hands hanging the SAME small framed picture that hangs on the LEFT wall near the back corner in the renovated room, on a nail in the LEFT wall, over the faint plastered outline of an old closed-up doorway (only a faint line in the plaster, no door, no frame, no handle).",
     "her hands straighten the little frame on the wall.")
cena("E021c", "Close: Rogério assenta o piso novo de madeira clara", "CE08-I", "close", "manha", [RO], False,
     "Close-up of Rogério's hands, on his knees, laying smooth NEW light honey-coloured floorboards right next to the old dark, worn, cracked floorboards.",
     "his hands press one new board into place.")
cena("E021d", "Close: o rolo pintando a parede de verde-água clarinho", "CE08-I", "close", "manha", [L], False,
     "Close-up of Léo, on tiptoe, rolling a paint roller of very light aqua-green paint over the old cracked yellow wall; half the wall already fresh light aqua-green, smooth; a navy-blue stripe runs along the wall at waist height.",
     "the roller goes up the wall leaving fresh light aqua-green paint.")
# 14/12 (dono): "add o pessoal trabalhando na sala, os pais ajudando a pintar, trocar o piso — tem que ser criativo"
cena("E021h", "Mutirão: Marta e Dona Sônia pintando, Helena com tinta no nariz", "CE08-I", "media", "manha", [M, SO, H_], False,
     "The resource room under renovation: the old furniture pushed together in the middle under old white sheets; Marta and Dona Sônia paint the old cracked yellow wall with rollers of very light aqua-green paint, laughing; "
     "Prof. Helena holds the paint tray, a small dot of aqua-green paint on the tip of her nose. Half of the wall is already fresh light aqua-green with a navy-blue stripe at waist height.",
     "they roll the paint up the wall; Helena laughs.")
cena("E021i", "Rogério troca o piso, Tomé passa as tábuas e Davi enfileira as que sobram", "CE08-I", "media", "manha", [RO, T, D], False,
     "The resource room under renovation: Rogério on his knees lays smooth NEW light honey-coloured floorboards over the old dark worn floor; Tomé hands him the next board; "
     "Davi kneels nearby lining up the remaining new boards on the floor in one perfect row, from the shortest to the longest.",
     "Rogério presses a board into place; Tomé hands the next one; Davi straightens his row.")
cena("E021j", "Close: o Faísca deixa pegadas verde-água no piso novo", "CE08-I", "close", "manha", [], True,
     "Close-up of a trail of small light aqua-green paw prints across the fresh new light floorboards; at the end of the trail Faísca the dog sits proudly with light aqua-green paws, tongue out, his tail up.",
     "the dog wags his tail, proud of his paw prints.")
cena("E021k", "Hora do lanche: todo mundo sentado no piso novo, sujo de tinta", "CE08-I", "media", "tarde", [M, SO, RO, L], False,
     "Break time in the half-renovated resource room: Marta, Dona Sônia, Rogério and Léo sit on the new light floor sharing bread and a thermos of coffee, light aqua-green paint spots on their clothes and hands, smiling and tired.",
     "they pass the bread around and smile.")
cena("E021e", "Rogério e Léo trazem a estante nova do fundo", "CE08-R", "media", "manha", [RO, L], False,
     "Rogério and Léo carry the NEW long low shelf unit of light honey wood (empty) across the new light wooden floor, one at each end, walking AWAY from the camera toward the back wall, seen from behind. "
     "REMOVE the shelf from the back wall and everything on it — the back wall is still empty; the ONLY shelf in the picture is the empty one they carry. "
     "REMOVE the new desk, its three chairs, the monitor and keyboard and the small lamp: the left side is empty floor.",
     "they take one step away from the camera toward the back wall.")
vazia("E021f", "Close: a estante nova com os recursos, cada um na sua caixa (sem gente)", "CE08-R", "close", "manha",
      "Close-up of the NEW low shelf of light honey wood at the back wall: the eight cognitive stimulation materials neatly in a row and lidded storage boxes in blue, green, yellow and red.",
      "the morning light slides slowly over the shelf.")
vazia("E021g", "A sala reformada, o lado esquerdo vazio esperando a mesa (sem gente)", "CE08-R", "geral", "manha",
      "The renovated resource room before the new desk arrives: REMOVE the new desk, its three chairs, the monitor and keyboard and the small lamp — the left side of the room is EMPTY new floor, no desk chairs on the left either. "
      "The new shelf at the back, the round children's table on the rug near the windows.",
      "the morning light slowly grows warmer on the new floor.")
cena("E022", "A mesa velha ganha lugar na oficina do trem", "CE40-O", "geral", "oficina", [RO], False,
     "Inside the train workshop Rogério sets the old wooden table down against the wall next to the workbench, one hand on its top.",
     "he pats the table top and smiles.")

# 3 — a montagem
cena("E023", "Rogério no chão com o manual, Davi do lado", "CE08-R", "media", "tarde", [RO, D], False,
     "On the floor of the resource room light-wood desk pieces lie on the open flat cardboard box; Rogério sits on the floor holding the instruction booklet; Davi stands beside him. The new desk is NOT standing yet: no desk, no desk chairs, no monitor, no lamp on the left side — only flat light honey-wood boards, four legs, a front panel and drawers lying on the new floor.",
     "Rogério turns a page of the booklet.")
cena("E024", "Close: o manual de cabeça para baixo", "CE08-R", "close", "tarde", [RO], False,
     "Close-up of Rogério's big hands holding the instruction booklet upside down.", "his hands turn the booklet around.")
cena("E025", "Close: Rogério coçando a cabeça — 'qual é a perna A?'", "CE08-R", "close", "tarde", [RO], False,
     "Close-up of Rogério frowning at the instruction booklet, scratching his head.", "he scratches his head.")
cena("E026", "Davi olha o desenho impresso na caixa", "CE08-R", "media", "tarde", [D], False,
     "Davi kneels by the flat cardboard box lying flat on the new light floor, its OTHER large face turned up: a printed step-by-step picture diagram in thin black lines — four legs, a solid front panel, a column of drawers, small arrows — no words, no letters, no numbers; he looks at it closely.", "Davi stays still, looking at the drawing.")
cena("E027", "Close: os olhos do Davi, parado, concentrado", "CE08-R", "close", "tarde", [D], False,
     "Close-up of Davi's face, very still, eyes fixed down on something, concentrated.", "his eyes move slowly from left to right.")
cena("E028", "Davi entrega uma perna da mesa para o pai", "CE08-R", "media", "tarde", [D, RO], False,
     "Davi hands a light-wood desk leg to Rogério, who kneels on the floor beside the desk pieces. The new desk is NOT standing yet: no desk, no desk chairs, no monitor, no lamp on the left side — only flat light honey-wood boards, four legs, a front panel and drawers lying on the new floor.", "Davi passes the leg; Rogério takes it.")
cena("E029", "Close: a gaveta passando das mãos pequenas para as grandes", "CE08-R", "close", "tarde", [D, RO], False,
     "Close-up of Davi's small hands giving a wooden drawer to Rogério's big hands.", "the drawer passes from the small hands to the big hands.")
cena("E030", "Rogério obedece o filho; o manual esquecido no chão", "CE08-R", "media", "tarde", [RO, D], False,
     "Rogério screws a desk leg while Davi points to the next piece; the instruction booklet lies forgotten on the floor. The new desk is NOT standing yet: no desk, no desk chairs, no monitor, no lamp on the left side — only flat light honey-wood boards, four legs, a front panel and drawers lying on the new floor.", "Rogério turns the screwdriver; Davi points.")
cena("E031", "A mesa nova de pé no lugar dela", "CE08-R", "geral", "tarde", [RO, D, H_], False,
     "The resource room with the NEW attendance desk standing in its place against the left wall, the new desktop computer on it; Rogério wipes his forehead, Davi stands beside the desk, Prof. Helena claps her hands.",
     "Helena claps softly; Rogério wipes his forehead.")
vazia("E032", "Close: a mesa nova — a tábua da frente e as gavetas (sem gente)", "CE08-R", "close", "tarde",
      "Close-up of the new attendance desk: its wooden front panel and the column of drawers, honey wood.",
      "the warm light moves slowly over the honey wood.")
cena("E033", "Helena anota no caderno marrom na mesa nova", "CE08-R", "media", "tarde", [H_], False,
     "Prof. Helena sits at the new attendance desk writing in her brown notebook, smiling, the desk lamp beside her.", "she writes a line in the notebook.")
vazia("E034", "Close: o caderno marrom com o rascunho de uma cabeça cheia de figuras (sem gente)", "CE08-R", "close", "tarde",
      "Close-up of the open brown notebook on the new attendance desk: a small pencil sketch of a head full of little pictures (no words).",
      "the warm light slowly grows on the page.")
cena("E034b", "Helena passa o rastreio do papel para o computador", "CE08-R", "media", "tarde", [H_], False,
     "Prof. Helena sits on her chair at the new attendance desk typing on the keyboard of the new desktop computer, a paper screening sheet beside the keyboard, looking at the screen.",
     "she types and looks at the screen.")
vazia("E034c", "Close: a tela do computador com o gráfico colorido (sem gente)", "CE08-R", "close", "tarde",
      "Close-up of the new desktop computer's screen seen straight from the front, the screen filling most of the picture: only a plain soft-blue glow with a simple colored bar chart, no words, no numbers.",
      "the colored bars of the chart grow slowly on the screen.")
cena("E034d", "Close: Helena ri sozinha, o caderno marrom ao lado do teclado", "CE08-R", "close", "tarde", [H_], False,
     "Close-up of Prof. Helena laughing to herself at the new attendance desk, the open brown notebook beside the computer keyboard.",
     "she laughs softly and shakes her head.")

# 4 — quinta: a sala mudou
cena("E035", "Marta leva o Davi para a escola", "CE01-R", "geral", "manha", [M, D], False,
     "In the morning Marta walks Davi to the school door, holding his hand.", "they walk slowly toward the door.")
cena("E036", "Davi entra na sala de recursos", "CE08-R", "geral", "manha", [D], False,
     "Davi stands just inside the navy-blue door on the back wall of the renovated resource room, his small backpack on.", "Davi takes one small step and stops.")
cena("E037", "Close: Davi para na porta, olhos arregalados", "CE08-R", "close", "manha", [D], False,
     "Close-up of Davi's face, eyes wide, frozen; behind him only the smooth light aqua-green back wall, soft and out of focus.", "he blinks once, frozen.")
vazia("E038", "A sala reformada inteira, tudo diferente (sem gente)", "CE08-R", "geral", "manha",
      "The renovated resource room, empty, exactly as in the place image: the new desk on the left with its monitor and small lamp, the small framed picture on the left wall where the corner door used to be, the new shelf at the back, the round children's table on the rug by the windows.", "the light stays steady over the room.")
vazia("E039", "Close: as cadeiras novas em volta da mesa nova (sem gente)", "CE08-R", "close", "manha",
      "Close-up of the new wooden chairs around the new attendance desk.", "the soft morning light slides slowly across the chairs.")
cena("E040", "Davi no canto, tampando os ouvidos", "CE08-R", "media", "manha", [D], False,
     "Davi sits on the floor on the floor in the empty space under the window nearer the back wall, between the end of the back shelf and the rug, covering his ears with both hands, knees up.",
     "Davi rocks gently forward and back, hands on his ears.")
cena("E041", "Close: Davi de olhos fechados, mãos nos ouvidos", "CE08-R", "close", "manha", [D], False,
     "Close-up of Davi with both hands pressed on his ears, eyes shut tight, sad.", "he rocks gently.")
cena("E042", "A mesa nova na frente, o Davi pequenininho no canto", "CE08-R", "geral", "manha", [D], False,
     "On the left the new attendance desk; far on the right, small on the floor in the empty space under the window nearer the back wall, between the end of the back shelf and the rug, Davi sits on the floor with his hands on his ears.",
     "Davi rocks gently in the corner.")
cena("E043", "Marta na porta, a mão na boca; Helena do lado", "CE08-R", "media", "manha", [M, H_], False,
     "At the navy-blue door of the resource room Marta stands with a worried face, one hand on her mouth; Prof. Helena stands beside her.",
     "Marta lowers her hand slowly.")
cena("E044", "Close: Marta com os olhos cheios d'água", "CE08-R", "close", "manha", [M], False,
     "Close-up of Marta's worried, sad face.", "she blinks back tears.")
vazia("E045", "Close: a mochila do Davi largada no chão (sem gente)", "CE08-R", "close", "manha",
      "Close-up of a small child's backpack lying on the wooden floor near the window.", "the morning light slides slowly over the backpack.")
cena("E046", "Helena senta no chão, longe, e espera", "CE08-R", "geral", "manha", [H_, D], False,
     "Prof. Helena sits on the floor in the middle of the resource room, far from Davi, who sits on the floor in the empty space under the window nearer the back wall, between the end of the back shelf and the rug; she waits quietly.",
     "Helena sits still and waits; Davi rocks a little.")
cena("E047", "Close: Helena esperando, calma", "CE08-R", "close", "manha", [H_], False,
     "Close-up of Prof. Helena sitting on the floor, calm, patient, looking down at her hands.", "she breathes slowly.")
cena("E048", "Helena desenha os dois cartões no joelho", "CE08-R", "media", "manha", [H_], False,
     "Prof. Helena sits on the floor drawing with a pencil on two white cards resting on her knee.", "her pencil moves on the card.")
vazia("E049", "Close: os cartões 'antes' e 'agora' no chão (sem gente)", "CE08-R", "close", "manha",
      "Close-up of the two white cards side by side on the wooden floor.", "the light slowly grows warmer on the cards.")
cena("E050", "Davi segura os cartões, as mãos fora dos ouvidos", "CE08-R", "media", "manha", [D], False,
     "Davi sits on the floor in the empty space under the window nearer the back wall, between the end of the back shelf and the rug, holding the two white cards, looking at them, his hands no longer on his ears.",
     "his eyes move from one card to the other.")
cena("E051", "Davi de barriga no chão, desenhando a sala", "CE08-R", "media", "manha", [D, H_], False,
     "Davi lies on his belly on the floor drawing with a pencil on a sheet of paper; Prof. Helena sits nearby watching.", "Davi draws; Helena watches.")
cena("E052", "Close: a mão do Davi desenhando a sala vista de cima", "CE08-R", "close", "manha", [D], False,
     "Close-up of Davi's hand drawing with a pencil the drawing of the resource room seen from above.", "the pencil draws a small line.")
vazia("E053", "Close: os quatro X embaixo das pernas da mesa (sem gente)", "CE08-R", "close", "manha",
      "Close-up of the drawing of the resource room on the wooden floor: four small pencil X marks under the legs of the rectangular desk.",
      "the light slowly grows warmer on the paper.")
cena("E054", "Helena marca no chão com fita crepe os pés da mesa", "CE08-R", "media", "manha", [H_, D], False,
     "Prof. Helena kneels by the new attendance desk sticking masking tape on the floor next to one desk leg; Davi watches, holding the drawing of the resource room.",
     "Helena presses the tape down.")
vazia("E055", "Close: as tiras de fita crepe nos pés da mesa (sem gente)", "CE08-R", "close", "manha",
      "Close-up of short beige strips of masking tape on the wooden floor around the foot of a desk leg.", "the soft light slides slowly over the floor.")
cena("E056", "Davi sentado na cadeira dele, a mão na mesa nova", "CE08-R", "media", "manha", [D], False,
     "Davi sits on his chair on the children's side of the new attendance desk, one hand flat on the honey wood top.", "his hand rests on the desk; he breathes calmly.")
cena("E057", "Helena e Davi na mesa nova, calmos", "CE08-R", "geral", "manha", [H_, D], False,
     "Prof. Helena on the adult chair behind the new attendance desk and Davi on the other side, both calm.",
     "Helena smiles; Davi touches the desk.")

# 5 — sexta: a rua inteira
cena("E058", "Rogério e Davi descem a rua com o carrinho de mão vazio", "CE39", "geral", "manha", [RO, D], False,
     "Rogério and Davi walk down the sloping cobblestone street from the top, Rogério pushing the empty wheelbarrow.", "they walk slowly downhill.")
cena("E059", "Passando na casa do Léo, o Davi olhando as janelas", "CE39-A", "media", "manha", [RO, D], False,
     "Rogério and Davi walk past the front step of Léo's house with the empty wheelbarrow, Davi looking up at the windows.", "they walk downhill, away from the camera, past Léo's front step; nobody walks up the street; Davi looks up.")
cena("E060", "Close: Davi olhando os telhados", "CE39-A", "close", "manha", [D], False,
     "Close-up of Davi on the street looking up, eyes wide, attentive, roofs behind him.", "his eyes move slowly over the roofs.")
vazia("E061", "Close: janelas com cortina de renda, telhados e antenas (sem gente)", "CE39-A", "close", "manha",
      "Close-up of the lace-curtained windows of the neighbouring houses, roofs and antennas behind.", "a lace curtain moves a little in one window.")
cena("E062", "Na sala da Regina, o Davi desenha enquanto a turma copia", "CE06-T", "sala", "manha", [D, T, R], False,
     "Davi at his desk in the middle row by the window draws with a pencil on a sheet of paper while the other children copy from the blackboard.", "Davi draws; the others write.")
cena("E063", "Close: a mão do Davi desenhando janelinhas", "CE06-T", "close", "manha", [D], False,
     "Close-up of Davi's hand drawing a tiny window with a pencil on the drawing of the whole street.", "the pencil draws a tiny window.")
cena("E064", "Regina no quadro: 'Davi, de novo desenhando?'", "CE06-T", "sala", "manha", [RG, D, T], False,
     "Prof. Regina stands by the blackboard looking at Davi, one hand on her hip, sighing.", "Regina sighs; nobody turns the head.")
cena("E065", "Regina chega perto e para", "CE06-T", "sala", "manha", [RG, D, T], False,
     "Prof. Regina stands beside Davi's desk, bending to look at his paper, surprised.", "Regina bends a little closer.")
cena("E066", "Close: Regina de boca aberta", "CE06-T", "close", "manha", [RG], False,
     "Close-up of Prof. Regina's surprised face, eyebrows raised, mouth open.", "her eyebrows rise.")
vazia("E067", "Close: o desenho da rua inteira na carteira (sem gente)", "CE06-T", "close", "manha",
      "Close-up of the drawing of the whole street lying on a school desk.", "the morning light slowly grows warmer on the paper.")
vazia("E068", "Close: no desenho, a casinha com a máquina de costura na janela (sem gente)", "CE06-T", "close", "manha",
      "Extreme close-up of a detail of the drawing of the whole street: a tiny house with a sewing machine in its window.", "the light slides slowly across the paper.")
cena("E069", "Regina na janela contando as janelas de verdade", "CE06-T", "sala", "manha", [RG, D, T], False,
     "Prof. Regina stands at the classroom window holding the drawing of the whole street, counting with one finger toward the houses outside.", "her finger counts in the air.")
cena("E070", "Close: Tomé faz o sinal de 'lindo'", "CE06-T", "close", "manha", [T], False,
     "Close-up of Tomé making a sign: one open hand in front of his face, smiling.", "his open hand moves gently in front of his face.")
cena("E071", "A turma sacode as mãos para o Davi", "CE06-T", "sala", "manha", [D, T, R], False,
     "All the children raise their hands and shake them in the air, smiling at Davi; Rosa at the front desk shakes her hands too.", "the children shake their hands in the air.")
cena("E072", "Close: Davi com um sorriso pequenininho", "CE06-T", "close", "manha", [D], False,
     "Close-up of Davi at his desk, a tiny smile, looking down at his drawing.", "he smiles a little.")
vazia("E073", "A escola na luz da tarde (sem gente)", "CE01-R", "geral", "tarde",
      "The school front in the golden afternoon light.", "the afternoon light slowly turns warmer on the walls.")

# 6 — sexta à noite: o relatório
vazia("E074", "A escola de noite, uma janela acesa (sem gente)", "CE01-R", "geral", "noite",
      "The school at night, one window glowing warm yellow.", "the lit window glows softly and steadily.")
cena("E075", "Helena sozinha na mesa nova, debaixo do abajur", "CE08-R", "media", "noite", [H_], False,
     "Night in the resource room: Prof. Helena sits alone at the new attendance desk under the desk lamp, the computer switched off beside her, a blank sheet of paper in front of her and a pencil in her hand.",
     "she taps her pencil on the paper.")
cena("E076", "Close: Helena apaga a linha que escreveu", "CE08-R", "close", "noite", [H_], False,
     "Close-up of Prof. Helena's hand erasing a line on a sheet of paper with a pencil eraser, under the warm desk lamp light.", "the eraser rubs the paper.")
cena("E077", "Helena abre o caderno marrom e acha uma folha", "CE08-R", "media", "noite", [H_], False,
     "Prof. Helena opens her brown notebook at the new attendance desk and finds a folded sheet of drawing paper inside.", "she unfolds the paper slowly.")
vazia("E078", "Close: a folha dobrada dentro do caderno (sem gente)", "CE08-R", "close", "noite",
      "Close-up of the open brown notebook with a folded sheet of white drawing paper tucked inside, under the warm lamp light.", "the warm lamp light glows steadily.")
vazia("E079", "Close: o desenho da sala com todo mundo (sem gente)", "CE08-R", "close", "noite",
      "Close-up of the drawing of everyone around the desk lying on the new attendance desk under the desk lamp.", "the warm lamp light glows steadily on the paper.")
cena("E080", "Close: Helena emocionada com o desenho", "CE08-R", "close", "noite", [H_], False,
     "Close-up of Prof. Helena holding the drawing of everyone around the desk, her eyes shining with tears, smiling.", "she smiles and blinks slowly.")
vazia("E081", "Close: a palavra torta embaixo do desenho (sem gente)", "CE08-R", "close", "noite",
      "Extreme close-up of the bottom of the drawing of everyone around the desk: one short crooked handwritten pencil word (unreadable).", "the warm light glows steadily.")
cena("E082", "Helena põe o desenho dentro do envelope", "CE08-R", "media", "noite", [H_], False,
     "Prof. Helena slides the drawing of everyone around the desk into an official envelope at the new attendance desk.", "she slides the paper into the envelope.")
vazia("E083", "Close: o envelope fechado ao lado do abajur (sem gente)", "CE08-R", "close", "noite",
      "Close-up of the sealed official envelope lying on the new attendance desk next to the desk lamp.", "the lamp light glows steadily.")
vazia("E084", "A sala de recursos de noite, só o abajur aceso (sem gente)", "CE08-R", "geral", "noite",
      "The resource room at night, exactly as in the place image: the windows dark blue, only the desk lamp lit, a warm pool of light on the new attendance desk.", "the lamp light glows softly and steadily.")

# 7 — mensagem
cena("E085", "Davi, Tomé e Rosa desenhando na mesinha redonda", "CE08-R", "media", "tarde", [D, T, R], False,
     "In the resource room Davi, Tomé and Rosa sit at the round children's table drawing with colored pencils.",
     "they draw.")
cena("E086", "Close: duas mãos de criança desenhando lado a lado", "CE08-R", "close", "tarde", [D, R], False,
     "Close-up of two children's hands drawing side by side on white paper with colored pencils.", "the pencils move on the paper.")

# 8 — sábado: gancho do Ep06
vazia("E087", "Sábado: a Maria-Fumaça chegando na estação (sem gente)", "CE40", "geral", "manha",
      "Saturday morning at the old station: the small black-and-red steam locomotive arriving at the platform.",
      "white steam puffs slowly from the chimney of the small locomotive and drifts away.")
cena("E088", "Rosa de mão dada com a Sônia na plataforma, a prancha debaixo do braço", "CE40-B", "media", "manha", [R, SO], False,
     "On the wooden platform Rosa holds Dona Sônia's hand, the alphabet board under her other arm, both looking toward the train.",
     "they wait; Rosa squeezes her aunt's hand.")
cena("E089", "Close: o dedo da Rosa apontando as letras — 'Mãe. Hoje.'", "CE40-B", "close", "manha", [R], False,
     "Close-up of Rosa's small finger pointing at one square of the alphabet board.", "her finger moves to another square.")
vazia("E089b", "Close: o computador na mesa nova, tela acesa (sem gente)", "CE08-R", "close", "tarde",
      "Close-up of the new desktop computer on the new attendance desk seen straight from the front, the screen filling most of the picture: only a plain soft-blue glow, no words, no numbers.",
      "the soft glow of the screen stays steady.")
vazia("E090", "Close: a porta do vagão começando a abrir (sem gente)", "CE40-A", "close", "manha",
      "Close-up of the door of the navy-blue passenger car beginning to open, steam drifting along the platform.",
      "the door of the car slowly opens a little; white steam drifts.")

NOTAS = ("A RUA DE PEDRA · Episódio 05 — A mesa nova (rascunho do Claude, 13/12/2026 — narração v1 ESPERA aprovação do dono; cenas "
         "adiantadas pela regra 'nunca deixar o Flow sem nada para gerar'). Narração: maestro-video-generator/docs/episodio-ilustrado/"
         "roteiros-estilo-novo/ep05_a-mesa-nova_narracao_v1.md. Ideia do livro 'Um Antropólogo em Marte' (só a ideia). HISTÓRIA: o "
         "envelope da Secretaria era a MESA NOVA aprovada + 'relatório até sexta'; a caixa não passa na porta; o Davi monta a mesa pelo "
         "desenho da caixa (pensa em figuras); a sala mudou sem aviso e o Davi desaba; cartões 'antes/agora' e fita crepe nos pés: a mesa "
         "NUNCA mais sai do lugar; o Davi desenha a rua inteira de cabeça; o relatório é o desenho dele ('nós'). Gancho do Ep06: a Rosa na "
         "estação esperando a mãe. Sala de recursos: CE08-I/J/G antes da mesa nova (E001–E030), CE08-M/MA/MB/MC depois (E031 em diante) — "
         "essas cenas esperam a CE08-M ser aprovada no Kit. FICHAS NOVAS no Kit: OB13 caixa, OB14 manual, OB15 desenho da rua, OB16 desenho "
         "da sala, OB17 cartões antes/agora, OB18 fita crepe, OB19 carrinho de mão.")
NOVOS = ["OB13", "OB14", "OB15", "OB16", "OB17", "OB18", "OB19"]


def montar():
    cs = ep4.montar()
    for c in cs:
        c["obs"] = c["obs"].replace("rp4-", "rp5-")
        if c["codigo"] in VAZ:
            c["obs"] = re.sub(r"^NÃO GERAR vídeo — [^.]*\.\s*", "", c["obs"])
            c["animacao"] = ANIM_VAZIA.format(acao=VAZ[c["codigo"]])
    return cs


def enviar(cs):
    ls = json.load(urllib.request.urlopen(urllib.request.Request(U, headers=H), timeout=60))
    kit = next(e for e in ls if e["chave"] == "kit-mundo")
    ja = {c["descricao"].split(" ")[0] for c in kit["cenas"]}
    n = max(int(c["codigo"][1:]) for c in kit["cenas"] if c["codigo"][1:].isdigit())
    novos = []
    for cod in NOVOS:
        if cod in ja:
            continue
        n += 1
        novos.append({"codigo": f"K{n}", "descricao": f"{cod} [{ob.OBJETOS[cod][0]} (Ep05)]", "situacao": "falta",
                      "obs": f"CRIAR (Imagem · 16:9 · x2) · ANEXAR PE01 · salvar como {cod}", "imagem": ob.texto_ficha(cod), "conta_flow": "M"})
    if novos:
        cenas_kit = [{k: v for k, v in c.items() if not k.startswith(("drive_", "salvar_")) and k != "alertas"} for c in kit["cenas"]] + novos
        post({"chave": "kit-mundo", "cenas": cenas_kit, "notas": kit["notas"]})
        print("kit +", [c["codigo"] + " " + c["descricao"] for c in novos])
    if not any(e["chave"] == "rp-ep05" for e in ls):
        post({"chave": "rp-ep05", "titulo": "A Rua de Pedra · Ep05 — A mesa nova", "conta_flow": "M", "ordem": 1, "cenas": cs, "notas": NOTAS})
        print("rp-ep05 criado")


if __name__ == "__main__":
    cs = montar()
    ruins = 0
    for c in cs:
        for t in ("imagem", "video"):
            b = cc.bloqueios(c, False, t)
            if b:
                ruins += 1; print(c["codigo"], t, [x["texto"][:110] for x in b])
    from collections import Counter
    print(len(cs), "cenas;", ruins, "barradas;", Counter(re.search(r"(?:ABRIR|ANEXAR) (CE[\w-]+)", c["obs"]).group(1) for c in cs))
    print("objetos:", Counter(o for c in cs for o in re.findall(r"\bOB\d\d\b", c["obs"])))
    print("sem vídeo:", [c["codigo"] for c in cs if not c["animacao"]])
    if sys.argv[1:] == ["enviar"]:
        enviar(cs)
