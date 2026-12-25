"""Cenas do rp-ep07 ("Os sete degraus" — o pai do Ícaro). Narração APROVADA pelo dono no chat em 25/12/2026 (Estúdio, chave rp-ep07):
maestro-video-generator/docs/episodio-ilustrado/roteiros-estilo-novo/ep07_o-pai-do-icaro_narracao_v1.md

Autocontido (os ep3.py/ep4.py do Ep06 ficaram num scratchpad que não existe mais). Os blocos fixos são os mesmos textos das cenas
aprovadas do Ep06; o Painel acrescenta na entrega ao robô (painel/aparencia_rp.py): pele e nariz, altura entre pessoas, rosto
visível, figurino só de quem está na cena, travas da mesa, "lugar sem ficha = sem gente".

    PYTHONPATH=<scripts> python3 <scripts>/cenas_ep07.py            # confere (Conferidor do Painel)
    PYTHONPATH=<scripts> python3 <scripts>/cenas_ep07.py enviar     # cria o rp-ep07 no Painel
"""
import json, os, re, sys, urllib.request
sys.path.insert(0, '/home/user/ecossistema-ia-recursos-cognitivos')
from painel import conferidor_cenas as cc, lugares_rp
from guarda_roupa import ROUPAS, SEMPRE

U = 'https://painel.recursoscognitivos.com.br/producao-videos/automacao'
H = {'Authorization': 'Bearer ' + os.environ.get('PAINEL_TOKEN', ''), 'Content-Type': 'application/json'}

# nome → (descrição, ficha, altura em pé, altura sentado)
CAST = {
    "Ícaro": ("11-year-old boy ALWAYS seated in his small metal wheelchair with big spoked wheels, light skin, short brown felted hair, bright green eyes", "PE03",
              "less than half of a door (seated in the wheelchair)", "46%"),
    "Bento": ("Ícaro's father, a lean wiry man of about 48, light sun-tanned skin, brown hair combed back to the collar with grey streaks, a thick brown moustache "
              "(no beard), a worn brown leather jacket over a cream t-shirt, no cap", "PE25", "two thirds of a door", "50%"),
    "Neide": ("Ícaro's mother, a SHORT ROUND woman of about 40, light skin, light-brown honey hair in a short straight bob with a fringe, sage-green hospital "
              "scrubs with a short white knitted cardigan, a small nurse's watch pinned on her chest", "PE27", "a bit less than two thirds of a door", "47%"),
    "Prof. Helena": ("woman of 35, medium-brown skin, dark curly felted hair in a low bun, round glasses, teal scarf", "PE11", "two thirds of a door", "50%"),
    "Prof. Marcos": ("man of about 40, light-tan skin, messy short dark felted hair, a short beard, rectangular glasses, a lanyard", "PE13", "two thirds of a door", "51%"),
    "Rogério": ("tall slim man of 40, light-brown skin, short dark felted hair, stubble beard", "PE14", "two thirds of a door", "53%"),
    "Padre Antônio": ("the priest, a man of about 65, white hair in a ring around a bald top, round spectacles, a long black cassock with a small white collar",
                      "PE21", "two thirds of a door", "50%"),
    "Léo": ("11-year-old boy, dark-brown skin, short black curly felted hair, wide grin with a missing tooth", "PE02", "a bit more than half of a door", "40%"),
    "Caio": ("11-year-old boy, dark-brown felted hair, a long family nose", "PE10", "a bit more than half of a door", "43%"),
    "Alice": ("10-year-old girl, long straight black felted hair with a pink headband, round glasses", "PE04", "a bit more than half of a door", "41%"),
    "Kenji": ("11-year-old Japanese-Brazilian boy, straight black felted hair with a fringe", "PE06", "a bit more than half of a door", "41%"),
    "Clara": ("10-year-old girl, long wavy chestnut-brown felted hair with a hair clip", "PE07", "a bit more than half of a door", "41%"),
    "Téo": ("10-year-old boy, freckles, bright orange-red messy felted hair", "PE05", "a bit more than half of a door", "40%"),
    "Davi": ("8-year-old boy, messy dark-brown felted hair with a cowlick, long nose", "PE01", "half of a door", "38%"),
    "Rosa": ("7-year-old girl, dark-brown skin, two long black felted braids tied with small white ribbons", "PE22", "less than half of a door", "35%"),
    "Dona Sônia": ("woman of 36, Léo's mother, dark-brown skin, short black curly felted hair under a headscarf, yellow tape measure around the neck", "PE19",
                   "two thirds of a door", "50%"),
    "Lúcia": ("woman of about 30, Rosa's mother and Dona Sônia's twin sister, dark-brown skin, black curly felted hair tied in a low bun", "PE24",
              "two thirds of a door", "50%"),
    "Marta": ("woman of 38, Davi's mother, light-brown skin, dark-brown wavy felted hair in a low messy bun", "PE09", "two thirds of a door", "50%"),
}
FAISCA = "PE20"  # o cachorro do Léo (ficha + PE20S)

KEEP = ("Keep the first attached image (the place) EXACTLY as it is — the same buildings, walls, doors, windows, furniture, trees, ground, camera and light; "
        "do not add, remove or move any wall, door or building. Only place the people of this scene into it.")
STYLE = ("STYLE LOCK — HAIR (most important): every puppet's hair is NEEDLE-FELTED WOOL with soft loose stray fibers, exactly like the attached character sheets — "
         "NEVER sculpted clay, plasticine or play-dough hair, never smooth shiny modelled hair. Clothes are knitted wool and felt with visible stitches.")
SCALE = ("TRUE SCALE between puppets and buildings: the buildings are MUCH bigger than the people — a door is clearly taller than any adult (an adult's head reaches "
         "only about two thirds of the door), windows start above a child's head, a one-storey house roof is about twice an adult's height, furniture has normal "
         "human size. Nobody is as tall as a house. ADULTS ON ADULT CHAIRS: an adult never sits on a small children's chair.")
FILM = ("Handmade stop-motion film still — the SAME puppets and the SAME miniature set as the attached references: keep every face, long clay nose, felted hair and "
        "colors exactly as in the character sheets, and the set exactly as in the place image (now photographed as a real scene, not on a white background: fill the "
        "frame with the set and its surroundings). Macro photograph of a real handmade miniature, shallow depth of field, lighting: {luz}. 16:9, no text, no words, no logos.")
SALA_OBJ = ("DESK LOCK (most important): on the attendance desk of the resource room keep EXACTLY what the place image shows — the teacher's computer (monitor and "
            "keyboard, as in the attached OB20) and the desk lamp (abajur, as in the attached OB12) — and keep the ceiling light; never remove them, never move them, "
            "never replace the desk by another table. OBJECT OB11 (most important — always the SAME object in every scene, copy it EXACTLY from the attached sheet OB11, "
            "same shape, color and size): the resource room's NEW professional attendance desk: a RECTANGULAR desk of honey-coloured wood, ADULT height (it reaches an "
            "adult's waist), about as long as two doors are wide; a solid wooden FRONT PANEL faces the two visitor chairs; exactly THREE wooden chairs: ONE adult chair on "
            "the teacher's side and TWO chairs side by side on the opposite side, facing her. It always stands against the LEFT wall. Never round, never a different desk. "
            "The LAST attached image is a pencil floor plan of this place seen from above (the top of the drawing is the wall the camera faces, the CÂMERA mark shows "
            "where the camera stands): use it ONLY to put the walls, the door, the windows and every piece of furniture in exactly those positions and sizes; never draw "
            "pencil lines, paper, labels or the plan itself in the picture.")
OBJ = {
    "OB27": "OBJECT OB27 (copy it EXACTLY from the attached sheet OB27): Bento's OLD truck — a rounded faded CREAM cab with rust spots and a dark-brown stripe, round headlights, a wooden cargo bed under a brown canvas tarp; the cab door is HIGH (its step at an adult's knee).",
    "OB28": "OBJECT OB28 (copy it EXACTLY from the attached sheet OB28): the provisional adapted desk of dark reused planks, a wide top with a curved cut-out in the front edge, no crossbar underneath, at the height of a seated boy's elbows in a wheelchair.",
    "OB29": "OBJECT OB29 (copy it EXACTLY from the attached sheet OB29): Ícaro's small wooden toy truck, about as long as a child's hand, all its paint worn off, bare smooth darkened wood.",
    "OB10": "OBJECT OB10 (copy it EXACTLY from the attached sheet OB10): the long white official envelope of the Education Department.",
    "OB20": "",
    "OB07": "OBJECT OB07 (copy it EXACTLY from the attached sheet OB07): the old brown leather suitcase tied with a belt.",
    "OB08": "OBJECT OB08 (copy it EXACTLY from the attached sheet OB08): Prof. Helena's brown hardcover notebook.",
}
LUZ = {"noite": "warm string lamps and candlelight at night, deep blue sky", "noite_rua": "a single warm street lamp at night, deep blue sky",
       "manha": "soft cool morning daylight from the tall windows on the right wall (camera-right)", "dia": "soft morning sun from camera-left, gentle shadows",
       "tarde": "warm golden late-afternoon sun from camera-left, long soft shadows", "madrugada": "cold blue light before dawn, a faint glow on the horizon",
       "sala6": "soft morning daylight from the classroom windows", "oficina": "warm morning light through the big open workshop doors and dusty sun rays",
       "igreja": "bright Sunday morning sun from camera-left", "dentro_igreja": "warm sunlight through the tall arched windows of the church nave",
       "hospital": "the warm lit windows and entrance lamps of the hospital at night"}

def roupa(ep, nomes):
    r = ROUPAS[ep]
    it = [f"{n} wears {r[n]}" + (f", keeping {SEMPRE[n]}" if n in SEMPRE else "") for n in nomes if n in r]
    if not it:
        return ""
    return (f"WARDROBE — EPISODE {ep} (change ONLY the clothes; faces, felted hair, body size and everything else exactly as in the character sheets): "
            + "; ".join(it) + ". Do NOT copy the clothes from the character sheets.")

def elenco(nomes):
    if not nomes:
        return ""
    partes = [f"{n} ({CAST[n][0]}) — copy him/her EXACTLY from the attached sheet {CAST[n][1]}S" for n in nomes]
    em_pe = "; ".join(f"{n}'s head reaches {CAST[n][2]}" for n in nomes)
    sent = "; ".join(f"{n}'s head at {CAST[n][3]} of a door" for n in nomes)
    return (f"CAST (most important): EXACTLY {len(nomes)} {'person' if len(nomes) == 1 else 'people'} in this image, all of them our existing puppets — "
            + "; ".join(partes) + ". Each door sheet (PExxS) shows that puppet STANDING (left) and SEATED (right) next to the same blue door: keep EXACTLY those "
            f"proportions — STANDING: {em_pe}; SEATED: {sent}. Seated people are LOW — a seated adult's head is only about half-way up a door. Never invent anyone "
            "else, never change a face or hair. Never draw the red dashed line, the labels or the white background of the sheets. FACE (most important): for each "
            "person, copy the FACE, nose, hair and clothes from the big character sheet (PExx) and the HEIGHT from the door sheet (PExxS) when there is one.")

ANIM = ("DURATION: {dur} seconds — the whole clip is exactly {dur} seconds long. One single continuous shot, no cuts. Handmade stop-motion animation of felt and clay "
        "puppets with slightly stepped motion. Action: {acao} CAMERA: a clear, steady push-in during the whole clip toward the CENTRE of the start frame, ending a "
        "little closer (a real camera move, never a still shot). The framing always stays on the SAME people already in the start frame — never cut or jump to a "
        "close-up of anyone else. Never pan, never move sideways, never pull back, never reveal anything outside the start frame. Exactly the same characters as in "
        "the start frame — nobody new appears, nobody duplicates, nobody disappears, nobody leaves the frame. Keep faces, puppets, set and colors exactly as in the "
        "start frame; no mouths talking, no text. NOTHING ELSE MOVES OR APPEARS: no smoke, no steam, no water, no sparks, no particles coming out of any object; light "
        "stays steady. SCALE: nobody grows or changes size; every person stays clearly SHORTER than the doors.")

CENAS = []
def cena(cod, desc, lugar, luz, nomes, acao_img, acao_vid, ep_roupa=7, objs=(), dog=False, cam="medium shot", dur=4, sem_video=False, abrir_cena=None):
    """lugar = código do Kit (CE..) aberto e editado; abrir_cena = outra cena do rp7 aprovada que esta edita."""
    anexos = []
    for n in nomes:
        anexos += [CAST[n][1], CAST[n][1] + "S"]
    if dog:
        anexos += [FAISCA, FAISCA + "S"]
    sala = lugar == "CE08-R"
    if sala:
        anexos += ["OB11", "PL08", "OB20", "OB12"]
    anexos += [o for o in objs if o not in anexos]
    base = f"rp7-{abrir_cena} (SOMENTE depois da rp7-{abrir_cena} aprovada)" if abrir_cena else lugar
    obs = f"ABRIR {base} · EDITAR (clicar na imagem → 'O que você quer mudar?')" + (f" · ANEXAR {' + '.join(anexos)}" if anexos else "") + f" · salvar como rp7-{cod}"
    if sem_video:
        obs += " · sem vídeo: imagem parada com zoom lento na montagem"
    geo_ch = lugares_rp.lugar_da_cena(f"ABRIR {lugar}")
    partes = []
    if abrir_cena:
        partes.append(f"The first attached image is the approved scene rp7-{abrir_cena}: keep it EXACTLY (the same place, the same people in the same places, the same camera); change only what this scene describes.")
    else:
        partes.append(KEEP)
    if geo_ch:
        partes.append(lugares_rp.GEOGRAFIA[geo_ch][1].strip())
    if sala:
        partes.append(SALA_OBJ)
    partes += [STYLE, acao_img + f" Camera: {cam}.", SCALE, FILM.format(luz=LUZ[luz])]
    r = roupa(ep_roupa, nomes)
    if r:
        partes.append(r)
    partes += [OBJ[o] for o in objs if OBJ.get(o)]
    if dog:
        partes.append("Faísca, Léo's small scruffy brown dog — copy him EXACTLY from the attached sheet PE20 (height from PE20S).")
    partes.append(elenco(nomes))
    CENAS.append({"codigo": cod, "descricao": desc, "situacao": "falta", "obs": obs, "imagem": " ".join(p for p in partes if p),
                  "animacao": "" if sem_video else ANIM.format(dur=dur, acao=acao_vid), "duracao": f"{dur}s", "tempo": "", "conta_flow": ""})

MN, CASA, CASAR, SALA, S6, BAN, PRACA, EST, HOSP, OFI, ESC, IGR, IGRR, IGRI = ("CE41-MN", "CE43", "CE43-R", "CE08-R", "CE44", "CE23", "CE35-R", "CE45", "CE42",
                                                                                "CE40-O", "CE01-R", "CE41", "CE41-R", "CE41-I")
I, B, N, HE, MA, RO, PA, L, CA, AL, KE, CL, TE, DA, RS, SO, LU, MT = ("Ícaro", "Bento", "Neide", "Prof. Helena", "Prof. Marcos", "Rogério", "Padre Antônio", "Léo",
    "Caio", "Alice", "Kenji", "Clara", "Téo", "Davi", "Rosa", "Dona Sônia", "Lúcia", "Marta")

# ---------------- abertura fria ----------------
cena("A01", "Ícaro sozinho na frente dos sete degraus, olhando a porta azul fechada", IGR, "igreja", [I],
     "Ícaro sits alone in his wheelchair on the square at the foot of the seven stone steps, seen in three-quarter view from the side, looking up at the big closed blue door.",
     "he looks up at the door and stays still.", cam="wide shot")
cena("A02", "Domingo: Ícaro dá a volta pela lateral da igreja", IGR, "igreja", [I],
     "Ícaro rolls his wheelchair along the side wall of the church toward camera-right, away from the steps, seen in profile, small in the frame.",
     "he rolls slowly along the wall toward camera-right.", cam="wide shot")
cena("A03", "A igreja e os sete degraus vazios de manhã (sem gente)", IGR, "igreja", [], "The big church and its seven stone steps on a quiet morning, the blue door closed.",
     "", sem_video=True, cam="wide shot")
# ---------------- 1 — a noite da virada (roupa do Ep06) ----------------
cena("E001", "Meia-noite: o Bento na beira da luz, mala amarrada com cinto", MN, "noite", [B],
     "At the far right edge of the lamplight, beside the end of the long table, Bento stands holding his old brown leather suitcase tied with a belt, seen in three-quarter view.",
     "he stands still, the suitcase in his hand.", ep_roupa=6, objs=("OB07",))
cena("E002", "Close: o Ícaro reconhece o pai — 'Pai?'", MN, "noite", [I],
     "Close-up of Ícaro in his wheelchair at the end of the long table, turned toward camera-right, eyes wide, lips just parted.", "his eyes widen a little.", ep_roupa=6, cam="close-up")
cena("E003", "Close: o rosto cansado do Bento", MN, "noite", [B], "Close-up of Bento at the edge of the light, a tired, quiet face, his moustache, his eyes wet.",
     "he swallows and blinks slowly.", ep_roupa=6, cam="close-up")
cena("E004", "O Bento dá um passo; o Ícaro gira a cadeira para o outro lado da mesa", MN, "noite", [B, I],
     "Bento takes one step toward the table from camera-right; at the other end of the long table, Ícaro turns his wheelchair away toward camera-left, his back half turned but his face in profile.",
     "Ícaro turns the wheels and rolls a little toward camera-left; Bento stops.", ep_roupa=6, cam="wide shot")
cena("E005", "A mesa inteira em silêncio; o Faísca com a rabanada na boca, parado", MN, "noite", [SO, LU, RS, L], 
     "Everybody at the long table sits completely still, looking toward camera-right; Faísca sits beside Léo's chair with a slice of rabanada in his mouth, frozen.",
     "nobody moves; the dog's ears go down.", ep_roupa=6, dog=True, cam="wide shot")
cena("E006", "O Padre Antônio de pé, a mão estendida: 'Senta, tem lugar'", MN, "noite", [PA, B],
     "Padre Antônio stands beside the table, one hand pointing to an empty chair, smiling warmly at Bento, who stands at the edge of the light.",
     "the priest opens his hand toward the chair.", ep_roupa=6)
cena("E007", "O Bento na pontinha da cadeira, mãos no colo; o Ícaro com o caminhãozinho", MN, "noite", [B, I],
     "Bento sits on the very edge of the chair at one end of the long table, hands in his lap, like a visitor; at the far end, Ícaro in his wheelchair holds a small bare wooden toy truck.",
     "Bento rubs his hands slowly; Ícaro grips the toy truck.", ep_roupa=6, objs=("OB29",), cam="wide shot")
cena("E008", "Close: o caminhãozinho de madeira sem tinta nas mãos do Ícaro", MN, "noite", [I],
     "Close-up of Ícaro's hands holding the small bare wooden toy truck on his lap, his thumb rubbing the worn wood.", "his thumb moves slowly over the toy.",
     ep_roupa=6, objs=("OB29",), cam="close-up")
cena("E009", "Humor: o Bento pede desculpa à Lúcia achando que é a Sônia; as gêmeas riem", MN, "noite", [B, SO, LU],
     "Beside the table Bento stands with his hand on his chest, apologising to Lúcia; Dona Sônia, right beside her twin sister, laughs; Lúcia laughs too, both with the same face.",
     "the two sisters laugh; Bento scratches his head.", ep_roupa=6)
cena("E010", "Noite: o Bento empurra a cadeira do Ícaro até a porta da casa da rua de baixo", CASA, "noite_rua", [B, I],
     "On the sidewalk in front of the small house, Bento stands behind Ícaro's wheelchair, both stopped right in front of the HIGH stone step of the closed door, seen from the side.",
     "they stop in front of the step.", ep_roupa=6, cam="wide shot")
cena("E011", "Close: o degrau alto de pedra e as rodas da cadeira paradas", CASA, "noite_rua", [I],
     "Low close-up of the HIGH stone step at the door, as high as an adult's knee, and the front wheels of Ícaro's wheelchair stopped against it.",
     "the wheels touch the step and stop.", ep_roupa=6, cam="close-up")
cena("E012", "A porta se abre: a Neide de uniforme verde", CASA, "noite_rua", [N, B, I],
     "The door is open; Neide stands on the threshold in her sage-green scrubs and short white cardigan, tired; Bento and Ícaro on the sidewalk below the high step.",
     "Neide holds the door open, looking at Bento.", ep_roupa=6)
cena("E013", "A Neide inclina a cadeira e sobe o Ícaro no degrau, de um tranco", CASA, "noite_rua", [N, I, B],
     "Neide stands behind Ícaro's wheelchair, tilting it back on its big wheels, lifting the front wheels onto the high step with practised strength; Bento watches from the side, frozen.",
     "Neide tilts the chair back and lifts the front wheels onto the step.", ep_roupa=6)
cena("E014", "Close: a Neide cansada — 'faz onze anos'", CASA, "noite_rua", [N], "Close-up of Neide in the doorway, tired eyes with dark circles, a calm, firm face.",
     "she breathes out slowly.", ep_roupa=6, cam="close-up")
cena("E015", "Close: o Ícaro na sala de casa, sorrindo para a mãe (de nascença)", CASA, "noite_rua", [I, N],
     "Through the open door, inside the small lit house: Ícaro in his wheelchair smiles up at his mother, who rests a hand on his shoulder.",
     "Ícaro smiles; Neide's hand stays on his shoulder.", ep_roupa=6)
cena("E016", "O Bento sozinho na calçada, olhando o degrau", CASA, "noite_rua", [B],
     "Bento stands alone on the dark sidewalk in front of the high step, the door now closed, his hands hanging at his sides, looking down at the step.",
     "he stays still, looking at the step.", ep_roupa=6, cam="wide shot")
# ---------------- 2 — a Helena ----------------
cena("E017", "Manhã: a Helena bate na porta da casa do Ícaro; o Bento atende", CASA, "dia", [HE, B],
     "Morning: Prof. Helena stands on the sidewalk below the high step holding her brown notebook; Bento stands in the open doorway above the step.", "Helena smiles and nods.", objs=("OB08",))
cena("E018", "Close: a Helena — 'posso te mostrar uma coisa?'", CASA, "dia", [HE], "Close-up of Prof. Helena on the sidewalk, warm, her notebook held against her chest.",
     "she tilts her head kindly.", cam="close-up", objs=("OB08",))
cena("E019", "Na sala de recursos vazia: a Helena mostra no computador; o Bento sentado na frente", SALA, "manha", [HE, B],
     "At the attendance desk: Prof. Helena sits on the single chair behind the desk turning the computer screen a little toward Bento, who sits on one of the two visitor chairs facing her.",
     "Helena turns the screen a little; Bento leans in.")
cena("E020", "Close: o Bento confuso — 'ele é o melhor da turma'", SALA, "manha", [B], "Close-up of Bento on the visitor chair, puzzled, one hand open.", "he opens his hand.", cam="close-up")
cena("E021", "Close: a Helena admite — 'fui eu que errei também'", SALA, "manha", [HE], "Close-up of Prof. Helena behind the desk, looking down, honest and sorry.",
     "she lowers her eyes and nods.", cam="close-up")
cena("E022", "Sala do 6º ano: o degrau na porta; a Helena mostra ao Bento a carteira baixa", S6, "sala6", [HE, B],
     "Inside the empty 6th-grade classroom near the door with its concrete step: Prof. Helena points at one of the pre-teen desks; Bento stands beside her looking at it.",
     "Helena points at the desk; Bento looks.")
cena("E022b", "Close: o degrau de cimento na porta da sala do 6º ano", S6, "sala6", [], "Low close-up of the concrete step at the threshold of the navy-blue classroom door.",
     "", sem_video=True, cam="close-up")
cena("E023", "A porta estreita do banheiro da escola (sem gente)", BAN, "manha", [], "The school bathroom seen from its doorway: a NARROW door, not wide enough for a wheelchair.",
     "", sem_video=True, cam="medium shot")
cena("E024", "A Helena firme: o que impede o Ícaro está na escola", S6, "sala6", [HE, B],
     "In the empty 6th-grade classroom Prof. Helena stands facing Bento, firm, one hand open toward the door step; Bento listens.", "Helena speaks with one hand open; Bento nods.")
cena("E025", "Close: a Helena escreve o pedido à Secretaria no caderno", SALA, "manha", [HE],
     "Close-up of Prof. Helena behind the attendance desk writing in her brown notebook, the computer beside her.", "her pen moves across the page.", cam="close-up", objs=("OB08",))
cena("E026", "Close: o Bento pergunta — 'isso demora?'", SALA, "manha", [B], "Close-up of Bento on the visitor chair, quiet, worried.", "he looks up.", cam="close-up")
cena("E027", "A Helena sorri: 'pedir é o primeiro tijolo'", SALA, "manha", [HE, B],
     "At the attendance desk: Prof. Helena, behind the desk, smiles at Bento across it, closing her notebook; Bento on the visitor chair.", "Helena closes the notebook and smiles.", objs=("OB08",))
# ---------------- 3 — a praça e o caminhão ----------------
cena("E028", "Praça: o Ícaro troca figurinhas com a turma do 6º ano; o Bento chega", PRACA, "tarde", [I, CA, L, AL, KE, CL, TE, B],
     "In the little square the 6th-grade friends sit and stand in a half circle around Ícaro's wheelchair trading sticker cards: Caio, Léo, Alice, Kenji, Clara and Téo; Bento walks in from camera-right, a few steps away.",
     "the children trade cards; Bento stops.", cam="wide shot")
cena("E029", "Léo de braços cruzados: 'a taxa: três figurinhas repetidas'", PRACA, "tarde", [L, B],
     "Léo stands in front of Bento with his arms crossed, very serious, chin up; Bento looks down at him, surprised.", "Léo nods once, very serious.")
cena("E030", "O Bento mostra o que achou nos bolsos; o Ícaro ri", PRACA, "tarde", [B, L, TE, I],
     "Bento holds out his open hand with a sweet, a screw and a crumpled paper receipt; Léo takes the screw, Téo reaches for the sweet; behind them Ícaro, in his wheelchair, laughs.",
     "Léo takes the screw; Ícaro laughs.")
cena("E031", "Close: o Bento — 'quer ver o caminhão do pai?'", PRACA, "tarde", [B], "Close-up of Bento crouching a little, hopeful, a small smile under his moustache.",
     "he smiles a little.", cam="close-up")
cena("E032", "Na beira da estrada: o Bento tenta erguer o Ícaro até a cabine alta", EST, "tarde", [B, I],
     "Beside the high cab door of the old cream truck, Bento bends over Ícaro's wheelchair, his arms under his son, trying to lift him; the wheelchair slides a little back on the gravel.",
     "Bento tries to lift; the chair slides a little and he stops.", objs=("OB27",))
cena("E033", "Close: o Ícaro segura o braço do pai — 'Eu sempre fico'", EST, "tarde", [I], 
     "Close-up of Ícaro in his wheelchair beside the truck, holding his father's sleeve, a small sad smile.", "he holds the sleeve and lowers his eyes.", cam="close-up")
cena("E034", "O caminhão alto e o menino embaixo (para a pergunta do meio)", EST, "tarde", [I],
     "Wide shot: the tall old cream truck on the shoulder and, beside it, small, Ícaro alone in his wheelchair looking up at the high cab.", "he looks up at the cab.", objs=("OB27",), cam="wide shot")
# ---------------- 4 — o hospital, a madrugada ----------------
cena("E035", "Noite: o Bento na entrada do hospital, olhando a rampa", HOSP, "hospital", [B],
     "Night at the hospital entrance: Bento stands on the sidewalk in profile, looking at the gentle concrete ramp with its handrail beside the entrance steps.", "he looks at the ramp.", cam="wide shot")
cena("E036", "A Neide na porta do hospital: 'alguém do outro lado da cadeira'", HOSP, "hospital", [N, B],
     "Under the hospital porch Neide in her sage-green scrubs faces Bento, calm and sad; Bento stands a step below.", "Neide speaks softly; Bento looks down.")
cena("E037", "Madrugada: o Bento sobe no caminhão com a mala", EST, "madrugada", [B],
     "Before dawn, Bento climbs the high step into the cab of the old cream truck, his tied suitcase in one hand, seen in profile.", "he climbs into the cab.", objs=("OB27", "OB07"), cam="wide shot")
cena("E038", "Close: as mãos do Bento no volante, dentro da cabine escura", EST, "madrugada", [B],
     "Close-up inside the dark truck cab: Bento sits behind the big steering wheel, both hands on it, staring ahead through the windscreen.", "his hands tighten on the wheel.",
     objs=("OB27",), cam="close-up")
cena("E039", "Close: o desenho do Ícaro preso com fita no painel do caminhão", EST, "madrugada", [], 
     "Extreme close-up of an old child's crayon drawing taped to the truck's dashboard: a truck and, in its cab window, a boy in a wheelchair smiling. No words on the drawing.",
     "", objs=("OB27",), sem_video=True, cam="close-up")
cena("E040", "Close: o Bento desliga o motor", EST, "madrugada", [B], "Close-up of Bento's hand turning the ignition key off in the dark cab, his face lit by the first blue light.",
     "his hand turns the key; he breathes out.", objs=("OB27",), cam="close-up")
# ---------------- 5 — a oficina ----------------
cena("E041", "Manhã: o Rogério abre a oficina; o Bento sentado na porta com um caderno", OFI, "oficina", [RO, B],
     "Morning: Rogério pushes open the big workshop door; Bento sits on a crate right beside the door, holding a notebook full of sketches.", "Rogério stops, surprised; Bento stands up.")
cena("E042", "Close: o Bento — 'me ensina a fazer uma rampa?'", OFI, "oficina", [B], "Close-up of Bento holding up his notebook of sketches, determined.", "he holds up the notebook.", cam="close-up")
cena("E043", "O Rogério sorri e abre a porta inteira", OFI, "oficina", [RO, B], "Rogério, smiling, opens the workshop door wide and waves Bento in.", "Rogério waves him in.")
cena("E044", "Os dois serrando as tábuas de vagão: a carteira adaptada provisória", OFI, "oficina", [RO, B],
     "At the workbench Rogério and Bento saw and nail dark old wagon planks, building the provisional adapted desk, half finished on the bench.", "they saw and hammer together.", objs=("OB28",))
cena("E044b", "Close: o Ícaro escreve o nome na carteira nova, sem curvar as costas", OFI, "oficina", [I],
     "Close-up of Ícaro in his wheelchair rolled in under the provisional adapted desk, sitting straight, writing his name in a notebook on its top.", "he writes, sitting straight.", objs=("OB28",), cam="close-up")
cena("E045", "Humor: o Padre mede a rampa com o terço; os dois discutem quem martela melhor", OFI, "oficina", [PA, RO, B],
     "In the workshop a long wooden ramp of dark planks lies on trestles; Padre Antônio holds his rosary stretched along it, measuring, very serious; Rogério and Bento, hammers in hand, argue beside it.",
     "the priest moves the rosary along the plank; the two men argue.")
cena("E045b", "Close: os dois com o dedo amassado", OFI, "oficina", [RO, B], "Close-up of Rogério and Bento side by side, each holding up a bandaged thumb, making a face.",
     "they shake their sore thumbs.", cam="close-up")
cena("E046", "Escola: a Helena abre o envelope da Secretaria com todo mundo em volta", ESC, "dia", [HE, MA, CA, L, I],
     "In front of the school entrance Prof. Helena opens the long white envelope; Prof. Marcos, Caio, Léo and Ícaro in his wheelchair gather around her, leaning in.", "Helena opens the envelope; the others lean in.", objs=("OB10",))
cena("E047", "Close: a Helena sorrindo — 'uma porta de cada vez'", ESC, "dia", [HE], "Close-up of Prof. Helena holding the open envelope, smiling with relief.", "she smiles and lowers the envelope.", objs=("OB10",), cam="close-up")
# ---------------- 6 — a rampa e o dia de Reis ----------------
cena("E048", "A rampa pronta ao lado da escadaria; o Faísca deitado no meio, barriga para cima", IGRR, "igreja", [],
     "On the new wooden ramp beside the stone steps, Faísca lies on his back in the middle of the ramp, paws in the air.", "the dog wiggles on his back.", dog=True, cam="wide shot")
cena("E049", "Close: a rampa vazia e a porta azul lá em cima", IGRR, "igreja", [], "Close view along the empty wooden ramp climbing to the big blue door.", "", sem_video=True, cam="medium shot")
cena("E050", "Dia de Reis: as famílias subindo os degraus; o Ícaro gira a cadeira para a lateral", IGRR, "igreja", [MT, DA, SO, LU, RS, I],
     "Sunday morning: Marta and Davi, Dona Sônia, Lúcia and Rosa climb the stone steps toward the open blue door; at the foot of the steps Ícaro turns his wheelchair toward the side of the church.",
     "the families climb one step; Ícaro turns his wheels.", cam="wide shot")
cena("E051", "O Bento segura a cadeira: 'Hoje não, filho. Hoje é pela frente.'", IGRR, "igreja", [B, I],
     "At the foot of the wooden ramp Bento stands behind Ícaro's wheelchair, his hands on the handles, bending to speak to his son.", "Bento bends toward his son.")
cena("E052", "O Ícaro olha a rampa, o pai e a mãe sorrindo; solta as mãos das rodas", IGRR, "igreja", [I, B, N],
     "At the foot of the ramp Ícaro looks up the ramp; Bento behind the wheelchair; Neide beside them, tired eyes, smiling; Ícaro lifts his hands off the wheels.", "Ícaro lifts his hands off the wheels.")
cena("E053", "O Bento empurra a cadeira rampa acima; a Rosa conta as tábuas, o Davi tampa os ouvidos, o Léo cobra 'taxa'", IGRR, "igreja", [B, I, RS, DA, L],
     "Bento pushes Ícaro's wheelchair up the wooden ramp; beside the ramp Rosa counts the planks on her fingers, Davi covers his ears smiling, Léo holds out his hand to collect a 'fee'.",
     "Bento pushes the chair one slow step up the ramp.", cam="wide shot")
cena("E054", "O Ícaro passa pela porta da frente, junto com todo mundo", IGRI, "dentro_igreja", [I, B, N],
     "Inside the church right behind the big open blue door: Bento pushes Ícaro's wheelchair into the nave down the central aisle, Neide walking beside them.", "they roll one step into the nave.")
cena("E055", "Close: o Padre Antônio no altar — 'a casa está aberta para todos'", IGRI, "dentro_igreja", [PA], "Close-up of Padre Antônio at the altar, opening his arms, smiling.",
     "he opens his arms.", cam="close-up")
cena("E056", "Na hora da paz: o Ícaro põe o caminhãozinho na mão do pai", IGRI, "dentro_igreja", [I, B],
     "In the aisle beside a pew, Ícaro in his wheelchair places the small bare wooden toy truck in Bento's open hand; Bento kneels beside him.", "Ícaro puts the toy in his father's hand.", objs=("OB29",))
cena("E057", "Close: o Ícaro — 'Fica, pai.'", IGRI, "dentro_igreja", [I], "Close-up of Ícaro looking up at his father, eyes shining.", "he looks up and smiles a little.", cam="close-up")
cena("E058", "Close: o Bento com o caminhãozinho na mão, chorando", IGRI, "dentro_igreja", [B], "Close-up of Bento kneeling, holding the small wooden toy truck against his chest, tears on his cheeks.",
     "he presses the toy to his chest.", objs=("OB29",), cam="close-up")
cena("E058b", "Segunda de manhã: a Neide, voltando do plantão, passa pela rampinha da casa", CASAR, "dia", [N, B],
     "Morning on the sidewalk: Neide in her scrubs walks up the small new wooden ramp over the high step toward the door; Bento stands at the door holding it open.", "Neide walks up the ramp.")
cena("E058c", "Close: a Neide chora, a mão na boca", CASAR, "dia", [N], "Close-up of Neide on the little ramp, one hand over her mouth, crying and smiling.", "she cries and smiles.", cam="close-up")
cena("E059", "Os três na porta da casa, à tarde (para o fecho)", CASAR, "tarde", [N, B, I],
     "In front of the small house with its new little ramp: Neide, Bento and Ícaro in his wheelchair together at the door, looking at each other.", "they look at each other and smile.", cam="wide shot")
# ---------------- fim e gancho ----------------
cena("E070", "A sala de recursos vazia, o computador aceso (sistema)", SALA, "manha", [], "The empty resource room in the morning, the computer on the attendance desk glowing soft blue.",
     "", sem_video=True, cam="wide shot")
cena("E071", "A mesa comprida da igreja vazia ao entardecer (manda para um pai)", MN, "noite", [], "The long table under the fig tree at dusk, empty chairs, the lamps just lit.",
     "", sem_video=True, cam="wide shot")
cena("E072", "Close: a ponta de uma bengala branca batendo nas pedras, ao lado da roda do ônibus", PRACA, "dia", [],
     "Extreme low close-up of the cobblestones of the square: the white tip of a thin white cane touches the stones next to the big black front wheel of an old bus; nothing else of the person is visible.",
     "", sem_video=True, cam="close-up")
cena("E073", "A praça e o ônibus parado (gancho do Ep08, sem gente)", PRACA, "dia", [], "The little square in the morning with an old bus stopped at its edge, its door open.",
     "", sem_video=True, cam="wide shot")

NOTAS = ("A RUA DE PEDRA · Episódio 07 — Os sete degraus (o pai do Ícaro). Narração APROVADA pelo dono no chat em 25/12/2026 (Estúdio, chave rp-ep07): "
         "maestro-video-generator/docs/episodio-ilustrado/roteiros-estilo-novo/ep07_o-pai-do-icaro_narracao_v1.md. Cenas: scripts/cenas_ep07.py. "
         "Kit novo: PE25 Bento (refazer), PE27 Neide, CE42 hospital, CE43/CE43-R casa do Ícaro, CE44 sala do 6º ano, CE45 beira da estrada, CE41-R igreja com rampa, "
         "OB27 caminhão, OB28 carteira adaptada provisória, OB29 caminhãozinho. As cenas com peça do Kit pendente esperam sozinhas (robô: _kit_pendente). "
         "PE25S e PE27S: o Claude faz com folha_altura/montar.py depois que o dono aprovar PE25 e PE27. Noite da virada (E001–E016) com a roupa do Ep06.")

if __name__ == "__main__":
    ruins = 0
    for c in CENAS:
        for t in ("imagem", "video"):
            if t == "video" and not c["animacao"]:
                continue
            b = cc.bloqueios(c, False, t)
            if b:
                ruins += 1; print(c["codigo"], t, [x["texto"][:140] for x in b])
    print(len(CENAS), "cenas;", ruins, "barradas")
    if sys.argv[1:] == ["enviar"]:
        ls = json.load(urllib.request.urlopen(urllib.request.Request(U, headers=H), timeout=60))
        assert not any(e["chave"] == "rp-ep07" for e in ls), "rp-ep07 já existe"
        corpo = {"chave": "rp-ep07", "titulo": "A Rua de Pedra · Ep07 — Os sete degraus", "conta_flow": "M", "ordem": 1, "cenas": CENAS, "notas": NOTAS}
        r = urllib.request.urlopen(urllib.request.Request(U, data=json.dumps(corpo).encode(), headers=H, method="POST"), timeout=60)
        print("rp-ep07 criado", r.status)
