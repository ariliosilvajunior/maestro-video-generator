"""Cenas do rp-ep04 (A menina da mala) + fichas OB09/OB10 no Kit. Uso: python3 ep4.py [enviar]"""
import json, sys, urllib.request
sys.path.insert(0, '/home/user/ecossistema-ia-recursos-cognitivos')
import ep3
from ep3 import H, U, CAST, ESTILO_CENA, ESCALA, LUZ, MANTER, CAM, NADA, post
from painel import conferidor_cenas as cc, objetos_rp as ob

CAST = dict(CAST)
CAST.pop("a menina do trem")
CAST["Rosa"] = ("7-year-old girl, dark-brown skin, two long black felted braids with small white ribbons, blue knitted dress with a white collar", "PE22", "less than half of a door", "35%", True)
CAST["a turma"] = None
CAST["Caio"] = ("11-year-old boy, light-tan skin, dark-brown felted hair, long nose",) + CAST["Caio"][1:]
CAST["Dona Sônia"] = CAST["Dona Sônia"][:4] + (True,)
CAST["Padre Antônio"] = CAST["Padre Antônio"][:4] + (True,)

ROUPA = ("WARDROBE — EPISODE 4 (change ONLY the clothes; faces, felted hair, body size and everything else exactly as in the character "
         "sheets): Rosa wears her blue knitted dress with a white collar, white socks and small brown shoes, two braids with white ribbons; "
         "Léo a RED knitted hoodie and worn blue jeans; Davi a mustard-yellow knitted sweater and brown shorts; Tomé his blue-and-white "
         "striped knitted sweater and grey shorts; Prof. Helena a navy-blue knitted cardigan over a cream blouse, keeping her teal scarf and "
         "round glasses; Prof. Regina a moss-green knitted cardigan over a cream blouse and her bead necklace; Rogério dark-blue work overalls "
         "stained with black grease over a grey shirt; Dona Sônia exactly as in her sheet PE19 (faded blue headscarf, yellow tape measure). "
         "Do NOT copy the clothes from the other character sheets.")
FILME = ("Handmade stop-motion film still — the SAME puppets and the SAME miniature set as the attached references: keep every face, long "
         "clay nose, felted hair and colors exactly as in the character sheets, and the set exactly as in the place image (now photographed "
         "as a real scene, not on a white background: fill the frame with the set and its surroundings). Macro photograph of a real handmade "
         "miniature, shallow depth of field, lighting: {luz}. 16:9, no text, no words, no logos.")
PATIO = ("FIXED LAYOUT OF THIS COURTYARD (most important — it never changes between pictures): there is NO football goal anywhere in this "
         "courtyard (no goal, no net, no posts). On the LEFT side stands the low cream house with the clothesline; on its front wall ONE "
         "green drinking fountain (only one). On the RIGHT side, the big bare tree with its round wooden bench in front of the tall cream "
         "building with two navy-blue doors. Keep everything exactly as in the attached place image — nothing moved, duplicated or added. "
         "The people of this scene are LARGE in the picture, close to the camera (from head to knees they fill about two thirds of the picture height).")
SALA = ("Keep this image EXACTLY: the same classroom, the same camera, the SAME children in the SAME seats with the SAME clothes, the "
        "blackboard visible on the front wall, every child seated facing the blackboard (nobody turns the head back). No other children "
        "besides the ones on the class sheet PE23 and the attached sheets exist in this classroom; nobody new, nobody duplicated. A small "
        "extra single wooden desk stands at the FRONT by the window: that is Rosa's desk. Davi sits in the middle row by the window with Tomé "
        "beside him. Change ONLY: ")
ANIM = ("DURATION: 4 seconds — the whole clip is exactly 4 seconds long. One single continuous shot, no cuts. Handmade stop-motion "
        "animation of felt and clay puppets with slightly stepped motion. Action: {acao} CAMERA: a clear, steady push-in during the whole "
        "clip toward the CENTRE of the start frame, ending a little closer (a real camera move, never a still shot). The framing always "
        "stays on the SAME people already in the start frame — never cut or jump to a close-up of anyone else. Never pan, never move "
        "sideways, never pull back, never reveal anything outside the start frame. Exactly the same characters as in the start frame — "
        "nobody new appears, nobody duplicates, nobody disappears, nobody leaves the frame. Keep faces, puppets, set and colors exactly as "
        "in the start frame; no mouths talking, no text. {extra}SCALE: nobody grows or changes size; every person stays clearly SHORTER "
        "than the doors.")

NOVOS_OB = {
    "OB09": ("prancha de letras da Rosa", r"alphabet board|alphabet board",
             "a flat rectangle of brown corrugated cardboard, the size of a school notebook opened flat, with the alphabet A to Z hand-drawn "
             "in thick black marker, each capital inside its own small square in a neat grid of 5 rows, slightly bent corners"),
    "OB10": ("envelope da Secretaria", r"\benvelope\b",
             "a long white official envelope with a small blue printed stamp mark in the corner (no readable words), sealed, slightly creased"),
}

S = []
def cena(cod, desc, lugar, cam, luz, nomes, cao, txt, acao, extra="", modo=None):
    S.append(dict(cod=cod, desc=desc, lugar=lugar, cam=cam, luz=luz, nomes=nomes, cao=cao, txt=txt, acao=acao, extra=extra, modo=modo))

R, H_, SO, L, D, T, RG, RO = "Rosa", "Prof. Helena", "Dona Sônia", "Léo", "Davi", "Tomé", "Prof. Regina", "Rogério"
BOARD = "alphabet board"

# 1 — estação (gancho do Ep03)
cena("E001", "Domingo: a Maria-Fumaça parada na estação, porta do vagão aberta (sem gente)", "CE40", "geral", "manha", [], False,
     "Sunday morning at the old station: the small black-and-red steam locomotive and its navy-blue passenger car stopped at the platform, the door of the car open.", "")
cena("E002", "Rosa desce do vagão com a mala maior que ela", "CE40", "media", "manha", [R], False,
     "Rosa, a small girl with two long braids and a blue dress, stands on the platform beside the open door of the navy-blue passenger car, holding with both hands a big old brown suitcase almost her size.",
     "Rosa takes one small careful step forward, the suitcase in both hands.")
cena("E003", "Helena chega perto e diz bom dia", "CE40", "media", "manha", [H_, R], False,
     "On the platform Prof. Helena stands one step away from Rosa, bending a little with a kind smile, her hands together in front of her; Rosa holds the suitcase and looks at the rails, not at Helena.",
     "Helena smiles and waits; Rosa turns her head slowly toward the rails.")
cena("E004", "Close: Rosa olha os trilhos, o relógio, a fumaça — menos a Helena", "CE40", "close", "manha", [R], False,
     "Close-up of Rosa's serious face looking up at the old round station clock, braids with white ribbons, eyes wide and attentive.",
     "her eyes move slowly from the clock to the side.")
cena("E005", "Close: Helena esperando a resposta que não vem", "CE40", "close", "manha", [H_], False,
     "Close-up of Prof. Helena's kind, patient face on the platform, waiting, a soft surprised look.", "Helena blinks and tilts her head a little.")
cena("E006", "Dona Sônia chega correndo pela plataforma, Léo e Faísca atrás", "CE40", "geral", "manha", [SO, L], True,
     "Dona Sônia hurries along the wooden platform out of breath, one hand on her headscarf; Léo runs behind her and Faísca the dog runs behind Léo.",
     "Sônia hurries forward; Léo and the dog run behind her.")
cena("E007", "Close: o Faísca chega abanando o rabo", "CE40", "close", "manha", [], True,
     "Close-up of Faísca the small caramel dog arriving on the wooden platform, tongue out, tail wagging.", "the dog wags his tail and pants happily.")
cena("E008", "Sônia ofegante apresenta a sobrinha: é a Rosa!", "CE40", "media", "manha", [SO, H_, R], False,
     "On the platform Dona Sônia, out of breath, one hand on her chest, talks to Prof. Helena; Rosa stands beside her aunt holding the big suitcase, looking at the rails.",
     "Sônia catches her breath and gestures toward the girl.")
cena("E009", "Sônia baixa a voz, conta à Helena como quem conta um segredo", "CE40", "media", "manha", [SO, H_], False,
     "Dona Sônia leans toward Prof. Helena and speaks softly, a sad face; Helena listens seriously.", "Sônia speaks softly; Helena listens.")
cena("E010", "Close: o rosto triste da Sônia — 'ela não entende nada'", "CE40", "close", "manha", [SO], False,
     "Close-up of Dona Sônia's tired, sad face on the platform.", "she sighs and lowers her eyes.")
cena("E011", "Close: as mãos da Rosa apertando a alça da mala", "CE40", "close", "manha", [R], False,
     "Close-up of Rosa's small hands holding tight the cracked leather handle of the big brown suitcase.", "her fingers tighten on the handle.")

# 2 — casa do Léo
cena("E012", "A casa do Léo no alto da rua, de tarde (sem gente)", "CE39", "geral", "tarde", [], False,
     "The small ochre house at the top of the sloping cobblestone street in the afternoon, the sewing machine at the open window.", "")
cena("E013", "Sala de costura: Rosa sentada no sofá, Léo falando sem parar", "CE39-I", "media", "tarde", [R, L], False,
     "Inside the sewing room Rosa sits very straight on the worn blue sofa, the suitcase at her feet; Léo stands in front of her talking excitedly, arms wide open.",
     "Léo gestures wildly while talking; Rosa stays still.")
cena("E014", "Close: Léo falando e gesticulando", "CE39-I", "close", "tarde", [L], False,
     "Close-up of Léo talking with huge enthusiasm, hands in the air, wide grin with a missing tooth.", "Léo waves his hands excitedly.")
cena("E015", "Close: Rosa só olha, séria", "CE39-I", "close", "tarde", [R], False,
     "Close-up of Rosa sitting on the blue sofa, serious, looking sideways, not at the camera.", "she blinks slowly.")
cena("E016", "O Faísca puxa a fita branca da trança da Rosa", "CE39-I", "media", "tarde", [R], True,
     "Inside the sewing room Faísca the dog stands on the floor beside the sofa with a small white ribbon in his mouth; Rosa sits on the sofa, one braid untied.",
     "the dog wags his tail holding the ribbon in his mouth.")
cena("E017", "O Faísca sai correndo pela sala com a fita na boca", "CE39-I", "geral", "tarde", [L], True,
     "Faísca runs across the sewing room with a white ribbon in his mouth; Léo laughs with his hands on his head.", "the dog runs across the room; Léo laughs.")
cena("E018", "Rosa arruma os carretéis de linha por cor na mesa da costura", "CE39-I", "media", "tarde", [R], False,
     "At the sewing table by the window Rosa stands and puts the thread spools in one perfect row by color, from the lightest to the darkest.",
     "Rosa places one more spool at the end of the row.")
cena("E019", "Close: os carretéis em fila, do claro ao escuro", "CE39-I", "close", "tarde", [R], False,
     "Extreme close-up of the wooden sewing table: thread spools lined up in one perfect row by color, from white to dark blue, Rosa's small hand placing the last one.",
     "the small hand places the last spool.")
cena("E020", "Sônia cansada na máquina de costura; a fita de volta na trança da Rosa", "CE39-I", "media", "tarde", [SO, R], False,
     "Dona Sônia sits at the sewing machine with a tired face, looking at Rosa; Rosa beside the table, both braids tied again with white ribbons.",
     "Sônia shakes her head slowly.")
cena("E021", "A rua da casa do Léo de tardinha (sem gente)", "CE39", "geral", "tarde", [], False,
     "The sloping street in front of Léo's house in the late afternoon, warm orange light, a thin white line of steam far away over the roofs.", "")
cena("E022", "Rosa pula na calçada e balança as mãos, como passarinho", "CE39", "media", "tarde", [R], False,
     "In front of Léo's house on the cobblestones Rosa jumps with both feet off the ground, her hands flapping beside her shoulders like little wings, braids flying, a concentrated face.",
     "Rosa jumps up and down, flapping her hands.")
cena("E023", "As janelas das vizinhas com a cortina mexida (sem gente)", "CE39", "geral", "tarde", [], False,
     "The neighbouring houses down the street: two windows with lace curtains pulled a little to the side, as if someone just looked out.", "")

# 3 — noite no quarto do Léo
cena("E023b", "Rosa sozinha no degrau da casa, abraçando os joelhos", "CE39", "media", "tarde", [R], False,
     "Rosa sits alone on the stone step in front of the navy-blue door of the house, hugging her knees, her chin on her knees, looking down the empty street.",
     "Rosa rocks very gently forward and back.")
cena("E024", "Quarto do Léo de noite: Léo dorme, Rosa no colchão acordada", "CE39-Q", "geral", "noite", [L, R], False,
     "Night in Léo's small bedroom: Léo asleep in his wooden bed under the patchwork blanket; Rosa lies awake on a thin mattress on the floor, eyes open, looking at the cracked ceiling.",
     "Léo breathes slowly asleep; Rosa stays still, eyes open.")
cena("E025", "Close: o teto rachado à luz da lua (sem gente)", "CE39-Q", "close", "noite", [], False,
     "Close-up of the old cream plaster ceiling with many thin cracks like a map, lit by soft blue moonlight.", "")
cena("E026", "Close: o dedo da Rosa seguindo as rachaduras no ar", "CE39-Q", "close", "noite", [R], False,
     "Close-up of Rosa lying on the mattress, one small finger raised in the air tracing a line, her eyes following the ceiling.",
     "her finger moves slowly in the air, following a line.")

# 4 — escola
cena("E027", "Segunda: Rosa chega à escola com a tia", "CE01-R", "geral", "manha", [SO, R], False,
     "Monday morning in front of the school gate: Dona Sônia and Rosa walk side by side toward the gate, Rosa with white ribbons in her braids.",
     "they walk slowly toward the gate.")
cena("E028", "Close: a fita branca na trança da Rosa", "CE01-R", "close", "manha", [R], False,
     "Close-up of Rosa's braid tied with a small white ribbon, the school gate soft in the background.", "the braid sways a little.")
cena("E029", "Sala: a Regina arruma a carteira nova na frente, perto da janela", "CE06-T", "sala", "manha", [RG, R, D, T], False,
     "Prof. Regina stands beside the small extra desk at the front by the window, smiling; Rosa sits at it.",
     "Regina smiles at the class; nobody turns the head.")
cena("E030", "A turma do Davi olha a menina nova", "CE06-T", "sala", "manha", [RG, R, D, T], False,
     "the whole class looks toward the small front desk by the window where Rosa sits; Regina stands at the blackboard.",
     "the children look toward the new girl; nobody turns the head back.")
cena("E031", "Close: Rosa olha a janela, não o quadro", "CE06-T", "close", "manha", [R], False,
     "Close-up of Rosa at her small desk by the classroom window, looking out of the window with calm wide eyes, the blackboard soft behind.",
     "her eyes follow something outside the window.")
cena("E032", "Close: Regina suspira — 'ela não está prestando atenção'", "CE06-T", "close", "manha", [RG], False,
     "Close-up of Prof. Regina at the blackboard, a little sad sigh, chalk in her hand.", "Regina sighs and lowers the chalk.")
cena("E033", "Regina pergunta 'quanto é 7 mais 5?' — a turma conta nos dedos", "CE06-T", "sala", "manha", [RG, R, D, T], False,
     "Regina at the blackboard points at a simple sum drawn with chalk dots; the children count on their fingers, facing the blackboard.",
     "the children count on their fingers.")
cena("E034", "Close: Davi e Tomé contando nos dedos", "CE06-T", "close", "manha", [D, T], False,
     "Close-up of Davi and Tomé side by side at their double desk, both counting on their fingers with concentrated faces.",
     "they fold their fingers one by one.")
cena("E035", "Close: o lápis da Rosa batendo na carteira — toc, toc, toc", "CE06-T", "close", "manha", [R], False,
     "Extreme close-up of Rosa's small hand tapping a yellow pencil on her wooden desk.", "the pencil taps the desk again and again.")
cena("E036", "Close: Regina conta junto, de boca aberta — doze", "CE06-T", "close", "manha", [RG], False,
     "Close-up of Prof. Regina with surprised wide eyes and her mouth open, looking toward the front desk by the window.",
     "Regina's eyebrows rise slowly in surprise.")

# 5 — pátio
cena("E037", "Recreio: a turma no pátio, Rosa parada perto da árvore", "CE02-QS", "patio", "manha", ["Rosa", "Caio", "Clara", "Kenji"], False,
     "Break time in the school courtyard: Caio, Clara and Kenji stand in a small group in front, looking back at Rosa, who stands alone near the big tree, hands at her sides.",
     "the children look at Rosa; Rosa stays still.")
cena("E038", "Close: Rosa sozinha perto da árvore", "CE02-QS", "close", "manha", [R], False,
     "Close-up of Rosa standing alone near the big bare tree of the courtyard, looking up at the branches.", "she looks up at the branches.")
cena("E039", "O trem apita longe; Rosa pula e balança as mãos no pátio", "CE02-QS", "patio", "manha", [R], False,
     "In the school courtyard Rosa jumps with both feet off the ground, hands flapping beside her shoulders like little wings, braids flying.",
     "Rosa jumps and flaps her hands.")
cena("E040", "A turma ri", "CE02-QS", "patio", "manha", ["Caio", "Clara", "Kenji", "Téo"], False,
     "In the school courtyard Caio, Clara, Kenji and Téo laugh together, pointing toward the tree.", "the children laugh.")
cena("E041", "Close: Tomé não ri", "CE02-QS", "close", "manha", [T], False,
     "Close-up of Tomé in the courtyard, serious, not laughing, looking toward the tree with understanding eyes.", "Tomé looks seriously.")
cena("E042", "Tomé faz o sinal de trem para a Rosa", "CE02-QS", "patio", "manha", [T, R], False,
     "In the courtyard Tomé stands near Rosa and makes a sign with his hand moving in a circle like a train wheel; Rosa watches his hand.",
     "Tomé moves his hand in a circle like a wheel.")
cena("E043", "Davi mostra o cartão do trenzinho", "CE02-QS", "patio", "manha", [D, R], False,
     "In the courtyard Davi holds out a little card with a crayon drawing of a small train toward Rosa, his arm straight, looking at the ground.",
     "Davi holds the card still; Rosa looks at it.")
cena("E044", "Close: o dedo da Rosa toca o desenho do trem no cartão", "CE02-QS", "close", "manha", [R], False,
     "Extreme close-up: Rosa's small finger touching lightly a crayon drawing of a train on a little card held in a boy's hand.",
     "the finger touches the drawing very gently.")

# 6 — sala de recursos
cena("E045", "Sala de recursos à tarde: Helena e Rosa", "CE08", "geral", "tarde", [H_, R], False,
     "Afternoon in the resource room with the blue door: Prof. Helena sits on an adult chair at the round table; Rosa sits on a small chair across the table.",
     "Helena opens her hands on the table; Rosa looks at the window.")
cena("E046", "Close: Helena escreve no caderno marrom", "CE08", "close", "tarde", [H_], False,
     "Close-up of Prof. Helena writing in her brown notebook with a pencil, thoughtful.", "she writes slowly.")
cena("E047", "Rosa empurra os cartões para o lado", "CE08", "media", "tarde", [H_, R], False,
     "At the round table Rosa pushes a pile of little cards to the side with one hand; Helena watches calmly.",
     "Rosa slides the cards away.")
cena("E048", "Helena pega um livro de histórias", "CE08", "media", "tarde", [H_, R], False,
     "At the round table Prof. Helena opens a big picture storybook with a girl in a red hood on the cover; Rosa looks at the book.",
     "Helena opens the book.")
cena("E049", "Close: Helena lê bem séria", "CE08", "close", "tarde", [H_], False,
     "Close-up of Prof. Helena reading aloud from the picture storybook, very serious face, one eyebrow up.", "Helena reads with a serious face.")
cena("E050", "Close: a mão da Rosa bate no capuz vermelho", "CE08", "close", "tarde", [R], False,
     "Extreme close-up of the open picture storybook: Rosa's small hand pressed flat on the picture of the RED hood of the girl.",
     "the small hand pats the picture of the red hood.")
cena("E051", "Helena lê de novo; Rosa bate de novo", "CE08", "media", "tarde", [H_, R], False,
     "At the round table Helena reads again from the open book; Rosa has her hand on the page, eyes on the pictures.",
     "Rosa pats the page again.")
cena("E052", "Close: Helena paralisada, entendendo", "CE08", "close", "tarde", [H_], False,
     "Close-up of Prof. Helena holding the book, stopped, her eyes wide behind the round glasses, understanding something.",
     "Helena slowly lowers the book.")
cena("E053", "Noite: a sala de recursos com uma luz acesa, Helena desenhando", "CE08", "geral", "noite", [H_], False,
     "Night in the resource room: only one lamp lit over the adult table; Prof. Helena sits there with a flat piece of cardboard, a ruler and a black marker.",
     "Helena draws a line with the ruler.")
cena("E054", "Close: a caneta desenha os quadradinhos", "CE08", "close", "noite", [H_], False,
     "Extreme close-up of Helena's hand drawing small squares with a black marker and a ruler on brown cardboard, lamp light.",
     "the marker draws a straight line.")
cena("E055", "Close: a prancha de letras pronta, de A a Z", "CE08", "close", "noite", [], False,
     "Close-up of the finished alphabet board lying on the table under the lamp.", "")

# 7 — a prancha
cena("E056", "Helena põe a prancha na mesinha, na frente da Rosa", "CE08", "media", "manha", [H_, R], False,
     "Morning in the resource room: Prof. Helena places the alphabet board flat on the round table in front of Rosa, then rests her hands in her lap.",
     "Helena puts her hands in her lap and waits.")
cena("E057", "Close: Helena esperando, sem pressa", "CE08", "close", "manha", [H_], False,
     "Close-up of Prof. Helena waiting calmly, a patient soft smile.", "Helena breathes slowly and waits.")
cena("E058", "Close: o dedo da Rosa anda devagar pela prancha", "CE08", "close", "manha", [R], False,
     "Extreme close-up: Rosa's small finger moving slowly over the alphabet board on the table, about to stop on one square.",
     "the finger moves slowly and stops on one square.")
cena("E059", "Close: o dedo para em outra letra", "CE08", "close", "manha", [R], False,
     "Extreme close-up: Rosa's small finger resting on another square of the alphabet board, the other letters softly out of focus.",
     "the finger presses gently on the square.")
cena("E060", "Helena escreve letra por letra, a mão tremendo", "CE08", "media", "manha", [H_, R], False,
     "At the round table Rosa points at the alphabet board; beside her Prof. Helena writes in her brown notebook, her hand trembling a little.",
     "Rosa points; Helena writes.")
cena("E061", "Close: o caderno marrom com as letras sendo escritas", "CE08", "close", "manha", [H_], False,
     "Extreme close-up of the brown notebook open on the table, Helena's pencil writing small unreadable letters.", "the pencil writes.")
cena("E062", "Close: Helena emocionada — 'Eu entendo tudo'", "CE08", "close", "manha", [H_], False,
     "Close-up of Prof. Helena moved, eyes shining behind her round glasses, a hand over her mouth.", "her eyes fill and she smiles.")
cena("E063", "Sônia chega na porta azul", "CE08", "geral", "manha", [SO, H_, R], False,
     "Dona Sônia stands in the open blue door of the resource room; Prof. Helena stands near the round table; Rosa sits with the alphabet board.",
     "Sônia steps into the room.")
cena("E064", "Rosa aponta para a tia: 'a boca não obedece, a cabeça sim'", "CE08", "media", "manha", [SO, R], False,
     "At the round table Rosa points at the alphabet board; Dona Sônia stands across the table watching her finger, astonished.",
     "Rosa points; Sônia watches.")
cena("E065", "Sônia sentada no chão, o lenço na boca", "CE08", "media", "manha", [SO], False,
     "Dona Sônia sits on the wooden floor of the resource room, her back against the wall, a handkerchief pressed to her mouth, crying with relief.",
     "her shoulders shake gently.")
cena("E066", "Léo coça a cabeça — 'ela ouviu eu falar três horas?'", "CE08", "media", "manha", [L, R], False,
     "In the resource room Léo stands beside the round table scratching his head with a funny worried face; Rosa sits with the alphabet board.",
     "Léo scratches his head.")
cena("E067", "Close: Rosa aponta S-I-M, quase sorrindo", "CE08", "close", "manha", [R], False,
     "Close-up of Rosa with the hint of a tiny smile, pointing at the alphabet board.", "the corner of her mouth lifts a little.")

# 8 — por que pula
cena("E068", "Helena pergunta: por que você pula quando o trem apita?", "CE08", "media", "tarde", [H_, R], False,
     "At the round table Prof. Helena leans slightly forward on her adult chair, asking gently; Rosa looks at the alphabet board.",
     "Helena asks gently; Rosa looks at the board.")
cena("E069", "Close: Rosa pensando, olhando a janela", "CE08", "close", "tarde", [R], False,
     "Close-up of Rosa thinking, looking at the window of the resource room.", "she looks at the window.")
cena("E070", "Close: o dedo andando muito pela prancha", "CE08", "close", "tarde", [R], False,
     "Extreme close-up: Rosa's finger moving across many squares of the alphabet board.", "the finger moves from square to square.")
cena("E071", "Helena lê no caderno o que a Rosa disse", "CE08", "media", "tarde", [H_, R], False,
     "Prof. Helena reads her brown notebook with a moved face; Rosa beside her, both hands flat on the alphabet board.",
     "Helena reads and nods slowly.")
cena("E072", "Close: Helena fecha o caderno", "CE08", "close", "tarde", [H_], False,
     "Close-up of Prof. Helena closing her brown notebook slowly, thoughtful, a small understanding smile.", "she closes the notebook.")

# 9 — sala da Regina com a prancha
cena("E073", "A prancha na carteira da Rosa; a turma olha o quadro", "CE06-T", "sala", "manha", [RG, R, D, T], False,
     "the alphabet board now lies on Rosa's small front desk by the window; Regina stands at the blackboard.",
     "the children look at the blackboard.")
cena("E074", "Close: Regina pergunta 'quanto é 8 mais 6?'", "CE06-T", "close", "manha", [RG], False,
     "Close-up of Prof. Regina at the blackboard, smiling warmly, asking a question.", "Regina smiles and waits.")
cena("E075", "Close: Rosa aponta um, quatro", "CE06-T", "close", "manha", [R], False,
     "Close-up of Rosa at her small desk pointing at the alphabet board, calm and sure.", "she points twice.")
cena("E076", "A turma aplaude sacudindo as mãos no ar", "CE06-T", "sala", "manha", [RG, R, D, T], False,
     "every child raises both hands and shakes them in the air (the Libras applause), smiling, still seated facing the blackboard; Regina does it too.",
     "everyone shakes their raised hands in the air.")
cena("E077", "Close: Rosa balança as mãos junto — o mesmo gesto", "CE06-T", "close", "manha", [R], False,
     "Close-up of Rosa at her desk shaking her small raised hands in the air like the class, a real smile.", "she shakes her hands and smiles.")

# 10 — oficina e o apito
cena("E078", "Sábado: Rosa e Léo chegam na oficina do trem", "CE40-O", "geral", "tarde", [R, L, RO], False,
     "Saturday in the train workshop: Rosa and Léo stand at the open doors; Rogério in greasy overalls stands by the locomotive with a wrench.",
     "Rogério waves the wrench in greeting.")
cena("E079", "Close: Rogério sujo de graxa até o cotovelo", "CE40-O", "close", "tarde", [RO], False,
     "Close-up of Rogério smiling, black grease up to his elbows, a rag in his hand.", "he wipes his hands on the rag.")
cena("E080", "Rosa parada na frente da Maria-Fumaça, tira a prancha do bolso", "CE40-O", "media", "tarde", [R], False,
     "Rosa stands in front of the black-and-red locomotive in the workshop, holding her alphabet board, a bit bent at the corners.",
     "Rosa looks up at the locomotive.")
cena("E081", "Close: Rosa aponta 'quero apitar'", "CE40-O", "close", "tarde", [R], False,
     "Close-up of Rosa pointing at the alphabet board with determination, the locomotive behind her.", "she points firmly.")
cena("E082", "Rogério e Léo se olham", "CE40-O", "media", "tarde", [RO, L], False,
     "In the workshop Rogério and Léo look at each other with surprised funny faces.", "they look at each other and grin.")
cena("E083", "Rogério abre a portinha; Rosa sobe sozinha degrau por degrau", "CE40", "media", "tarde", [RO, R], False,
     "At the station Rogério holds the small cabin door of the locomotive open; Rosa climbs the iron steps by herself, one hand on the rail.",
     "Rosa climbs one step.")
cena("E084", "Close: a mão da Rosa puxa a cordinha do apito", "CE40", "close", "tarde", [R], False,
     "Close-up inside the locomotive cabin: Rosa's small hand pulling the cord of the brass whistle.",
     "the small hand pulls the cord down.")
cena("E085", "Rosa pula na plataforma balançando as mãos; Léo pula junto", "CE40", "media", "tarde", [R, L], True,
     "On the platform Rosa and Léo jump together with both feet off the ground, flapping their hands, laughing; Faísca jumps beside them.",
     "they jump and flap their hands; the dog jumps.")
cena("E086", "Rogério pula também, rindo", "CE40", "media", "tarde", [RO, R], False,
     "On the platform Rogério jumps clumsily, laughing, his big hands in the air, next to Rosa who jumps too.", "they jump and laugh.")

# 11 — mensagem
cena("E087", "Close: Rosa com a prancha no colo, olhando a câmera de leve", "CE39-I", "close", "tarde", [R], False,
     "Close-up of Rosa sitting on the blue sofa with the alphabet board on her lap, calm, a tiny smile.", "she looks down at the board and smiles.")
cena("E088", "A sala de recursos vazia, a prancha na mesinha (sem gente)", "CE08", "geral", "tarde", [], False,
     "The empty resource room in the golden afternoon light, the alphabet board lying on the round table.", "")
cena("E089", "Close: o cartão do Davi, o sinal do Tomé e a prancha juntos na mesa", "CE08", "close", "tarde", [], False,
     "Close-up on the round table: a little card with a crayon drawing of a train lying beside the alphabet board, warm light.", "")

# 12 — noite e gancho
cena("E090", "A casa do Léo à noite, janela acesa (sem gente)", "CE39", "geral", "noite", [], False,
     "Léo's house at night, the front window glowing warm yellow, the street empty.", "")
cena("E091", "Rosa e Sônia na janela olhando os trilhos lá embaixo", "CE39-I", "media", "noite", [SO, R], False,
     "At night inside the sewing room Rosa and Dona Sônia sit side by side at the open window, looking out; Rosa holds the alphabet board.",
     "Rosa points at the board; Sônia looks.")
cena("E092", "Close: Sônia sem resposta, sentando mais pertinho", "CE39-I", "close", "noite", [SO], False,
     "Close-up of Dona Sônia at night by the window, a sad, tender face without words.", "she lowers her eyes.")
cena("E093", "Segunda: Helena recebe um envelope na sala de recursos", "CE08", "media", "manha", [H_], False,
     "Morning in the resource room: Prof. Helena stands by the adult table holding a long white official envelope with both hands.",
     "Helena looks at the envelope.")
cena("E094", "Close: o envelope da Secretaria nas mãos da Helena", "CE08", "close", "manha", [H_], False,
     "Extreme close-up of Helena's hands holding the sealed long white envelope.", "her thumbs press the edge of the envelope.")
cena("E095", "Close: Helena olhando o envelope fechado, muito tempo", "CE08", "close", "manha", [H_], False,
     "Close-up of Prof. Helena staring at the closed envelope, worried, not opening it.", "she stays still, then breathes in.")

NOMES_PE = {"Caio": "PE10", "Clara": "PE07", "Kenji": "PE06", "Téo": "PE05"}


def elenco(nomes, cao):
    ep3.CAST.clear(); ep3.CAST.update({k: v for k, v in CAST.items() if v})
    t, f = ep3.elenco(nomes, cao)
    return t, f + (["PE20S"] if cao else [])


def montar():
    cenas = []
    for s in S:
        cast, fichas = elenco(s["nomes"], s["cao"])
        lugar, sem = s["lugar"], not s["nomes"] and not s["cao"]
        texto_obj = s["txt"].replace("alphabet board", BOARD) if "alphabet board" in s["txt"] else s["txt"]
        objs = sorted(set(ob.citados(texto_obj)) | {c for c, (_, rx, _) in NOVOS_OB.items() if __import__('re').search(rx, texto_obj, 2)})
        if sem:
            obs = f"NÃO GERAR vídeo — cena sem gente: imagem parada com zoom na montagem. CRIAR (Imagem · 16:9 · x2) · ANEXAR {' + '.join([lugar] + objs)} · salvar como rp4-{s['cod']}"
        elif s["cam"] == "sala":
            obs = f"ABRIR {lugar} · EDITAR (clicar na imagem → 'O que você quer mudar?') · ANEXAR {' + '.join(['PE23'] + fichas + objs)} · salvar como rp4-{s['cod']}"
        elif s["cam"] in ("close", "patio"):
            obs = f"CRIAR (Imagem · 16:9 · x2) · ANEXAR {' + '.join([lugar] + fichas + objs)} · salvar como rp4-{s['cod']}"
        else:
            obs = f"ABRIR {lugar} · EDITAR (clicar na imagem → 'O que você quer mudar?') · ANEXAR {' + '.join(fichas + objs)} · salvar como rp4-{s['cod']}"
        partes = []
        if s["cam"] == "sala":
            partes += [SALA + texto_obj + " All the other children stay seated, still, facing the blackboard.", ROUPA, ESTILO_CENA,
                       FILME.format(luz="warm morning light from the windows")]
        else:
            if s["cam"] == "geral" and not sem:
                partes.append("CAMERA (most important): EXACTLY the camera of the place image — the whole place visible; the people stay in the middle of the scene, never close to the camera.")
            if s["cam"] in ("close", "patio"):
                partes.append("The first attached image is the PLACE of this scene: the background must be that same place (same walls, colors, furniture), seen from where the people are.")
            else:
                partes.append(MANTER)
            if lugar.startswith("CE02-Q"):
                partes.append(PATIO if s["cam"] == "patio" else PATIO.split(" The people of this scene")[0])
            partes += [ESTILO_CENA, texto_obj, CAM["media" if s["cam"] == "patio" else s["cam"]], ESCALA, FILME.format(luz=LUZ[s["luz"]])]
            if s["nomes"]:
                partes.append(ROUPA)
        for o in objs:
            partes.append(ob.bloco(o) if o in ob.OBJETOS else
                          f"OBJECT {o} (most important — always the SAME object in every scene, copy it EXACTLY from the attached sheet {o}, same shape, color and size): {NOVOS_OB[o][2]}.")
        partes.append(cast)
        if sem:
            partes.append("No people, no animals.")
        img = " ".join(partes)
        anim = "" if sem else ANIM.format(acao=s["acao"], extra=NADA.replace("no smoke, no steam, ", "") if "steam" in s["txt"] else NADA)
        c = {"codigo": s["cod"], "descricao": s["desc"], "situacao": "falta", "obs": obs, "imagem": img, "duracao": "4s",
             "animacao": anim, "tempo": "", "conta_flow": "", "historico": []}
        cenas.append(c)
    return cenas


NOTAS = ("A RUA DE PEDRA · Episódio 04 — A menina da mala (rascunho do Claude, 07/12/2026 — narração v1 AINDA SEM aprovação do dono; "
         "cenas adiantadas a pedido do dono: 'tenho créditos para gastar e sem vídeos para gerar'). Narração: maestro-video-generator/docs/"
         "episodio-ilustrado/roteiros-estilo-novo/ep04_a-menina-da-mala_narracao_v1.md. Ideia do livro 'O Que Me Faz Pular' (só a ideia). "
         "HISTÓRIA: a menina do trem é a ROSA (PE22), sobrinha da Dona Sônia; não fala e todos dizem que 'não entende nada'; a Helena "
         "descobre que ela entende tudo (a Chapeuzinho 'Azul') e faz uma prancha de letras (OB09); 'Eu entendo tudo'; pular esvazia o corpo "
         "cheio; ela apita a Maria-Fumaça. Gancho do Ep05: um envelope da Secretaria (OB10) para a Helena. FICHAS NOVAS no Kit: OB09 prancha "
         "de letras e OB10 envelope — as cenas que usam esperam a ficha ser aprovada. Sala de aula = turma do Davi (PE23 + CE06-T) com uma "
         "carteira a mais na frente, perto da janela, para a Rosa.")


def enviar():
    ls = json.load(urllib.request.urlopen(urllib.request.Request(U, headers=H), timeout=60))
    kit = next(e for e in ls if e["chave"] == "kit-mundo")
    ja = {c["descricao"].split(" ")[0] for c in kit["cenas"]}
    n = max(int(c["codigo"][1:]) for c in kit["cenas"] if c["codigo"][1:].isdigit())
    novos = []
    for cod, (nome, _, desc) in NOVOS_OB.items():
        if cod in ja:
            continue
        n += 1
        novos.append({"codigo": f"K{n}", "descricao": f"{cod} [{nome} (Ep04)]", "situacao": "falta",
                      "obs": f"CRIAR (Imagem · 16:9 · x2) · ANEXAR PE22 · salvar como {cod}",
                      "imagem": ob.texto_ficha("OB01").replace(ob.OBJETOS["OB01"][2], desc), "conta_flow": "M"})
    if novos:
        cenas_kit = [{k: v for k, v in c.items() if not k.startswith(("drive_", "salvar_")) and k != "alertas"} for c in kit["cenas"]] + novos
        post({"chave": "kit-mundo", "cenas": cenas_kit, "notas": kit["notas"]})
        print("kit +", [c["codigo"] + " " + c["descricao"] for c in novos])
    if not any(e["chave"] == "rp-ep04" for e in ls):
        post({"chave": "rp-ep04", "titulo": "A Rua de Pedra · Ep04 — A menina da mala", "conta_flow": "M", "ordem": 1,
              "cenas": montar(), "notas": NOTAS})
        print("rp-ep04 criado")


if __name__ == "__main__":
    cs = montar()
    ruins = 0
    for c in cs:
        b = cc.bloqueios(c, False, "imagem")
        if b:
            ruins += 1; print(c["codigo"], [x["texto"][:110] for x in b])
    print(len(cs), "cenas;", ruins, "barradas")
    if sys.argv[1:] == ["enviar"]:
        enviar()
