"""Cenas do rp-ep06 (A mãe da Rosa) + fichas PE24 (Lúcia) e OB24 (chapéu de palha) no Kit.

Narração APROVADA pelo dono no Estúdio RC em 19/12/2026 (narracoes id 1):
maestro-video-generator/docs/episodio-ilustrado/roteiros-estilo-novo/ep06_a-mae-da-rosa_narracao_v1.md
Rodar da pasta scratchpad/ep (onde ficam ep3.py/ep4.py): PYTHONPATH=<scripts> python3 <scripts>/cenas_ep06.py [enviar]
"""
import json, re, sys, urllib.request
sys.path.insert(0, '/home/user/ecossistema-ia-recursos-cognitivos')
import ep4
from ep4 import cena, H, U, post, cc, ob
from angulos_ep04 import ANIM_VAZIA
from guarda_roupa import bloco

ep4.S.clear()
ep4.ROUPA = bloco(6)
ep4.CAST["Lúcia"] = ("woman of about 30, Rosa's mother, dark-brown skin, black curly felted hair tied in a low bun, tired kind dark eyes", "PE24",
                     "two thirds of a door", "50%", True)
R, H_, SO, L, RO, LU = "Rosa", "Prof. Helena", "Dona Sônia", "Léo", "Rogério", "Lúcia"

FICHA_LUCIA = (
    "Use the attached sheet ONLY for the visual style and the board layout — do NOT copy the girl in it (not the face, hair, clothes or body); "
    "this is a DIFFERENT, NEW character described below. Lúcia, a slim woman of about 30, Rosa's mother, a seamstress who works in a factory in the "
    "big city: dark-brown skin (the same as her daughter Rosa), black curly felted hair tied in a low bun, tired but kind dark eyes, the same family "
    "nose as Rosa; a wine-red knitted wool coat over a cream blouse, a long grey skirt, brown low boots; her hands are empty in every panel. Handmade stop-motion puppet, lifelike macro photograph of a real "
    "puppet (Gengu-like look the owner chose): a VERY long, narrow clay nose that droops down over the mouth (the strongest feature), small simple "
    "eyes set close together, thin expressive eyebrows, a long narrow face, a lanky elongated body with a very thin neck, long thin arms and large "
    "hands; smooth matte clay skin; needle-felted wool hair with loose stray fibers; clothes of muted felt and knitted wool (frayed cuffs, visible "
    "stitches); warm soft sepia light. Smooth youthful clay skin with NO wrinkles. Character reference sheet on a PURE WHITE seamless background "
    "(#FFFFFF), no props, no floor line, soft even studio light, faint shadow under the feet. Top row: front view, "
    "three-quarter view, side view and back view, standing. Bottom row: arms open wide at her sides, hands clasped in front of her, crying "
    "quietly with her hand over her mouth, laughing, seated on a bench. Same single woman in every panel. No text, no letters.")

ep4.NOVOS_OB = {
    "OB09": ("prancha de letras da Rosa", r"alphabet board", ob.OBJETOS["OB09"][2]),
    "OB10": ("envelope da Secretaria", r"(?:long white|official|sealed long) (?:\w+ )?envelope", ob.OBJETOS["OB10"][2]),
    "OB20": ("computador da sala de recursos", r"desktop computer|computer's screen|computer keyboard|the computer",
             "the resource room's NEW desktop computer: a simple modern flat monitor on a short stand, a thin keyboard and a mouse, all light grey; "
             "it always stands on the new desk, facing the teacher's chair; its screen shows only a plain soft-blue glow (never words, numbers or logos)"),
    "OB25": ("sacola de pano da Lúcia", r"cloth travel bag|cloth bag",
             "a small soft brown cloth travel bag with two short cloth handles, a brass clasp, no wheels, worn corners, about as big as a child's school bag"),
    "OB26": ("mesa comprida da calçada", r"long rectangular wooden table|long wooden table",
             "ONE long rectangular wooden table covered with a red-and-cream checked tablecloth, with seven simple wooden chairs (one at each end, five along one side)"),
    "OB24": ("chapéu de palha da Lúcia", r"straw hat",
             "a round woven straw hat with a wide flat brim and a thin navy-blue ribbon around the crown, slightly worn at the edge"),
}
NOVOS_KIT = [("PE24", "Lúcia — mãe da Rosa (Ep06)", "PE22", FICHA_LUCIA),
             ("OB24", "chapéu de palha da Lúcia (Ep06)", "PE22", None),
             ("OB25", "sacola de pano da Lúcia (Ep06)", "PE22", None),
             ("OB26", "mesa comprida da calçada (Ep06)", "PE22", None)]

VAZ = {}
def vazia(cod, desc, lugar, cam, luz, txt, mov):
    VAZ[cod] = mov
    cena(cod, desc, lugar, cam, luz, [], False, txt, "")

TREM = "the small black steam locomotive with red trim and its single navy-blue passenger car stopped at the wooden platform"
import ep3 as _ep3
_ep3.LUZ["est_manha"] = "warm low morning sun from camera-right, long shadows falling toward camera-left"
_ep3.LUZ["est_tarde"] = "warm golden late-afternoon sun from camera-right, long shadows falling toward camera-left"
_ep3.LUZ["rua_manha"] = "soft morning sun from camera-left, gentle shadows"
_ep3.LUZ["rua_tarde"] = "warm golden afternoon sun from camera-left, long soft shadows"
ep4.CAST["Rosa"] = ("7-year-old girl, dark-brown skin, two long black felted braids tied with small white ribbons; her hands hold only what this "
                    "scene describes, nothing else",) + ep4.CAST["Rosa"][1:]
ep4.CAST["Dona Sônia"] = (ep4.CAST["Dona Sônia"][0].replace("faded blue headscarf", "sky-blue headscarf"),) + ep4.CAST["Dona Sônia"][1:]
MESA = ("TABLE LOCK: ONE long rectangular wooden table on the cobblestones in front of the yellow house, parallel to the house front, between the "
        "stone steps and the camera, covered with a red-and-cream checked tablecloth; SEVEN wooden chairs: one at the camera-left end, five along "
        "the far side (backs to the house, facing the camera), one at the camera-right end; nobody sits with the back to the camera.")
ABRIR_IMG = {}   # cena → imagem aprovada que ela EDITA (só depois dessa aprovada)
def de(cod, base):
    ABRIR_IMG[cod] = base

# ---------------- abertura fria (A01/A02 reusam E029/E009 na montagem) ----------------
vazia("A03", "A estação vazia de manhã, a Maria-Fumaça parada (sem gente)", "CE40", "geral", "est_manha",
      f"The small station in the morning: {TREM}, the wooden platform empty.", "the soft morning light slowly grows warmer on the platform.")

# ---------------- 1 — sábado, a plataforma ----------------
cena("E001", "Rosa e Dona Sônia de mãos dadas esperando na plataforma (trilhos vazios)", "CE40", "geral", "est_manha", [R, SO], False,
     "Change only this: the rails in front of the platform are EMPTY — the locomotive and its passenger car have not arrived yet. On the wooden "
     "platform at camera-left Rosa and Dona Sônia stand hand in hand, waiting, looking along the empty rails; Rosa holds her alphabet board under one arm.",
     "they stand still, looking along the rails.")
cena("E002", "Close: Rosa aponta na prancha — 'Mãe. Hoje.'", "CE40", "close", "est_manha", [R], False,
     "Close-up of Rosa on the platform pointing with one finger at one square of her alphabet board, serious, hopeful; the rails behind her are empty.",
     "her finger moves to the next square of the board.")
cena("E003", "Close: Rosa aperta a prancha contra o peito, o trem chegando atrás", "CE40", "close", "est_manha", [R], False,
     f"Close-up of Rosa hugging her alphabet board against her chest; behind her, out of focus, {TREM}.", "she hugs the board a little tighter.")
cena("E004", "Rogério desce do vagão e vai para a oficina; Rosa e Sônia olham o trem", "CE40", "geral", "est_manha", [RO, R, SO], False,
     "Rogério steps down from the single navy-blue passenger car onto the platform carrying a canvas tool bag over his shoulder, walking toward "
     "camera-right, toward the open wooden doors of the workshop shed. Rosa and Dona Sônia still stand hand in hand on the platform at camera-left, "
     "small, looking at the train. Two generic passengers seen from behind walk toward camera-left along the platform: an elderly man with a small "
     "birdcage and a young woman with a baby in her arms.",
     "Rogério takes one step toward camera-right.")
cena("E005", "Lúcia no degrau do vagão: casaco vinho, sacola de pano, chapéu de palha", "CE40", "geral", "est_manha", [LU, R, SO], False,
     "Lúcia stands on the last step of the single navy-blue passenger car at camera-right, holding her small brown cloth travel bag, wearing her round "
     "straw hat, looking down the platform. Rosa and Dona Sônia stand hand in hand at camera-left, small, looking at her.",
     "Lúcia stays on the step, looking along the platform.")
cena("E006", "Close: Rosa e Dona Sônia prendendo a respiração", "CE40", "close", "est_manha", [R, SO], False,
     "Close-up of Rosa and Dona Sônia side by side on the platform, both holding their breath, eyes wide; Dona Sônia's hand on her mouth.", "they stay very still.")
cena("E007", "Lúcia desce e para na frente da Rosa e da Sônia", "CE40", "media", "est_manha", [LU, R, SO], False,
     "On the platform: Rosa and Dona Sônia at camera-left; Lúcia at camera-right, two steps away, facing them, holding her small brown cloth travel bag "
     "and wearing her round straw hat.", "Lúcia takes one small step toward Rosa.")
cena("E008", "Close: Lúcia emocionada — 'minha filha'", "CE40", "close", "est_manha", [LU], False,
     "Close-up of Lúcia on the platform under her round straw hat, her eyes full of tears, a trembling smile.", "her chin trembles; she smiles.")
cena("E009", "Lúcia de braços abertos; a Rosa vira o rosto para os trilhos", "CE40", "media", "est_manha", [LU, R, SO], False,
     "On the platform: Rosa and Dona Sônia at camera-left; Lúcia at camera-right stands two steps away from Rosa with her arms opened wide at her sides, "
     "palms up, still wearing her round straw hat; a clear space stays between them. Rosa turns her face away, looking at the rails, her alphabet board "
     "under her arm. Lúcia's small brown cloth travel bag stands at her feet.",
     "Rosa turns her head toward the rails; Lúcia stays still with her arms open.")
cena("E009b", "Close: a fita branca na trança da Rosa", "CE40", "close", "est_manha", [R], False,
     "Extreme close-up of one of Rosa's braids tied with a small white ribbon.", "Rosa breathes in slowly; the braid rises a tiny bit with her breath.")
cena("E010", "Close: Lúcia põe o chapéu no banco e segura a sacola", "CE40-B", "close", "est_manha", [LU], False,
     "Close-up of Lúcia by the nearest wooden bench of the platform: she has put her round straw hat on the bench and holds the handles of her small "
     "brown cloth travel bag with both hands.", "her hands tighten on the bag handles.")
cena("E011", "Léo chega correndo, cadarço solto, Faísca atrás", "CE40", "patio", "est_manha", [L], True,
     "Medium shot framed on Léo and Faísca only: Léo runs along the platform from camera-right toward camera-left, one shoelace untied; Faísca runs "
     "right behind him in the same direction.", "Léo runs one step forward; the dog follows.")
cena("E012", "Léo se apresenta para a Lúcia como 'secretário da Rosa'", "CE40", "patio", "est_manha", [L, LU, R], True,
     "Medium shot on the wooden platform framed tightly on four figures, nobody else visible: Rosa at the camera-left edge, one step away from "
     "her mother, half turned away, her alphabet board under her arm; Lúcia, bare-headed, in the centre, holding the handles of her small brown "
     "cloth travel bag with both hands, surprised; Léo at camera-right facing Lúcia in three-quarter view, one hand on his chest, a big grin with "
     "a missing tooth; Faísca sits at Léo's feet.",
     "Léo nods proudly; Lúcia blinks.")
cena("E013", "O Faísca desfila pela plataforma com o chapéu de palha na boca", "CE40-B", "close", "est_manha", [], True,
     "Low close-up at dog height: Faísca trots toward camera-left along the platform planks next to the empty wooden bench, Lúcia's round straw hat "
     "held in his mouth, tail up.", "the dog trots one step, the hat in his mouth.")
cena("E014", "Close: o canto da boca da Rosa treme — quase um sorriso", "CE40", "close", "est_manha", [R], False,
     "Close-up of Rosa watching something to the side, the corner of her mouth just starting to curl into a tiny smile.", "the corner of her mouth lifts a little.")

# ---------------- 2 — a subida e a casa ----------------
cena("E015", "Todos subindo a Rua de Pedra, o Faísca com o chapéu", "CE39", "geral", "rua_manha", [SO, R, L], True,
     "On the cobblestone street in front of Dona Sônia's house Dona Sônia, Rosa and Léo walk toward camera-right, up the sloping street, faces in "
     "three-quarter view toward the camera: Dona Sônia in front, Rosa next to her aunt holding her hand, her alphabet board under her other arm; "
     "Léo beside them talking, one hand raised; Faísca trots behind them with the round straw hat in his mouth. Nobody walks toward the camera.", "they walk one slow step up the street.")
cena("E016", "Rosa sempre do lado da tia, nunca da mãe", "CE39", "patio", "rua_manha", [R, SO, LU], False,
     "Medium shot framed on Rosa holding Dona Sônia's hand, her alphabet board under her other arm, walking toward camera-right, and Lúcia, bare-headed, a few steps behind them carrying her "
     "small brown cloth travel bag; nobody else is in frame.", "Rosa holds her aunt's hand tighter; Lúcia looks at them.")
cena("E017", "Close: Lúcia subindo a rua com a sacola pesada", "CE39", "close", "rua_manha", [LU], False,
     "Close-up of Lúcia, bare-headed, walking toward camera-right up the street, the small brown cloth travel bag hanging heavy from one hand, almost "
     "touching the stones, her eyes down, worried.", "she takes one more step up the street.")
vazia("E018", "Close: a sacola de pano da Lúcia parada nas pedras", "CE39", "close", "rua_manha",
      "Close-up of a small brown cloth travel bag standing on the cobblestones of the street; beside it, the tips of Lúcia's brown low boots and the "
      "hem of her long grey skirt.", "the morning light slides slowly over the stones.")
cena("E019", "Close: Lúcia olha as janelas das casas", "CE39", "close", "rua_manha", [LU], False,
     "Close-up of Lúcia, bare-headed, on the cobblestone street looking up at the windows of the houses, uneasy.", "her eyes move slowly from window to window.")
cena("E020", "Na sala de costura: Lúcia na beirada do sofá, Sônia na máquina, Rosa na mesa de costura", "CE39-I", "media", "manha", [LU, SO, R], False,
     "Inside the sewing room Lúcia sits on the very edge of the blue sofa at camera-left holding a cup of coffee, like a visitor; Dona Sônia stands by "
     "the sewing table under the window; Rosa stands by the sewing table, her alphabet board under her arm.",
     "Lúcia holds the cup without drinking; Sônia smiles at her.")
cena("E021", "Close: a xícara de café nas mãos da Lúcia", "CE39-I", "close", "manha", [LU], False,
     "Close-up of Lúcia's hands holding a cup of coffee on her knees, not drinking.", "her thumbs move slowly around the cup.")
cena("E022", "Rosa atravessa a sala com a prancha debaixo do braço", "CE39-I", "media", "manha", [R, LU, SO], False,
     "Inside the sewing room Rosa walks toward the navy-blue door on the back wall at camera-right with her alphabet board under her arm. Lúcia stays "
     "on the edge of the blue sofa at camera-left with the cup; Dona Sônia stands by the sewing table under the window.",
     "Rosa takes one step toward the door.")
cena("E023", "Lúcia pergunta da prancha; Sônia responde", "CE39-I", "media", "manha", [LU, SO], False,
     "Inside the sewing room Lúcia, seated on the edge of the blue sofa at camera-left, leans forward, asking; Dona Sônia, standing by the sewing table "
     "under the window, turns toward Lúcia and nods warmly.", "Lúcia leans forward; Sônia nods.")
cena("E024", "Close: Sônia — 'ela entende tudo. Sempre entendeu.'", "CE39-I", "close", "manha", [SO], False,
     "Close-up of Dona Sônia speaking gently, a warm firm look.", "she nods slowly.")
cena("E025", "Close: Lúcia põe a mão na boca", "CE39-I", "close", "manha", [LU], False,
     "Close-up of Lúcia with one hand over her mouth, her eyes filling with tears.", "she presses her hand to her mouth.")
COLCHAO = ("a thin mattress with a blue-and-white checked cover lies on the floor in the foreground, in front of the small stool and the bed, "
           "exactly where it is in rp4-E024")
cena("E026", "Lúcia na porta do quarto; Rosa no colchão", "CE39-Q", "media", "tarde", [LU, R], False,
     f"In Léo's bedroom {COLCHAO}. The navy-blue door at camera-right is half open, swung into the room; Lúcia stands in the doorway, knocking softly "
     "on the door frame, speaking quietly. Rosa sits on the mattress, her alphabet board on her lap.", "Lúcia's knuckles tap the door frame softly.")
cena("E027", "Rosa olha a mãe e vira a prancha para baixo no colchão", "CE39-Q", "media", "tarde", [R, LU], False,
     f"In Léo's bedroom {COLCHAO}. Rosa sits on the mattress, looks at her mother and turns her alphabet board face down against the mattress. Lúcia "
     "stands in the half-open doorway at camera-right.", "Rosa presses the board face down on the mattress.")

# ---------------- 3 — o banco da estação ----------------
BANCO = "Lúcia sits at the camera-left end of the nearest wooden bench"
cena("E028", "A plataforma vazia no fim da tarde, Lúcia sozinha no banco", "CE40-B", "geral", "est_tarde", [LU], False,
     f"The empty wooden platform at the end of the afternoon: {BANCO}, alone, bare-headed, her shoulders bent, her cloth travel bag at her feet.",
     "her shoulders shake gently.")
cena("E029", "Close: Lúcia chorando sem barulho no banco", "CE40-B", "close", "est_tarde", [LU], False,
     "Close-up of Lúcia sitting on the wooden bench of the platform, crying silently, one hand pressed to her mouth, her shoulders shaking.",
     "her shoulders shake; she does not make a sound.")
cena("E030", "Close: Lúcia olhando os trilhos — 'onde foi que eu errei?'", "CE40-B", "close", "est_tarde", [LU], False,
     "Close-up of Lúcia on the bench staring at the empty rails, lost in thought.", "she stares at the rails, very still.")
cena("E031", "Lúcia de costas no banco, ao pôr do sol, o lugar ao lado vazio — pergunta para comentar", "CE40-B", "patio", "est_tarde", [LU], False,
     "Medium shot of Lúcia at the camera-left end of the nearest bench, seen three-quarter from the front, small in the frame, shoulders bent, "
     "looking down at the rails; the camera-right half of the bench beside her is empty; her small brown cloth travel bag stands at her feet.",
     "she lowers her head a little.")
cena("E032", "Helena senta do lado da Lúcia, o caderno marrom debaixo do braço", "CE40-B", "media", "est_tarde", [H_, LU], False,
     f"{BANCO}; Prof. Helena sits down at her camera-right, the brown notebook under her arm, not saying anything. Lúcia's cloth travel bag "
     "stays at her feet exactly as in rp6-E028.",
     "Helena settles on the bench; Lúcia wipes her eyes.")
de("E032", "E028")   # revisor 20/12: a sacola fica aos pés dela, no mesmo ângulo
cena("E033", "Close: Helena em silêncio, só sentada", "CE40-B", "close", "est_tarde", [H_], False,
     "Close-up of Prof. Helena sitting on the bench, quiet and calm, looking ahead; the brown notebook lies closed on her lap.", "she breathes in slowly.")
cena("E034", "Close: Lúcia desabafa, chorando — 'eu fui embora'", "CE40-B", "close", "est_tarde", [LU], False,
     "Close-up of Lúcia talking through tears, her hands open in front of her.", "she lowers her open hands.")
cena("E035", "Helena fala baixinho: 'ninguém errou'", "CE40-B", "media", "est_tarde", [H_, LU], False,
     "Keep this image EXACTLY (the same bench, the same two women in the same places); change only: Prof. Helena turns to Lúcia and speaks gently, one "
     "hand resting on the bench near Lúcia's hand; the brown notebook lies closed on Helena's lap.", "Helena speaks softly; Lúcia listens.")
de("E035", "E032")
cena("E036", "Close: Helena — 'não é culpa de ninguém'", "CE40-B", "close", "est_tarde", [H_], False,
     "Close-up of Prof. Helena speaking softly and firmly, a kind look behind her round glasses; the brown notebook lies closed on her lap.", "she nods slowly.")
cena("E037", "Close: Lúcia olha para a Helena, surpresa", "CE40-B", "close", "est_tarde", [LU], False,
     "Close-up of Lúcia looking up at someone at her camera-right, surprised, her tears stopping.", "she looks up slowly.")
cena("E038", "Helena explica: para a Rosa, o mundo mudou de lugar", "CE40-B", "media", "est_tarde", [H_, LU], False,
     "Keep this image EXACTLY (the same bench, the same two women in the same places); change only: Prof. Helena explains something with a small gesture "
     "of her hands; the brown notebook lies closed on her lap; Lúcia listens, holding her own hands.", "Helena moves her hands gently; Lúcia listens.")
de("E038", "E032")
cena("E039", "Close: Helena abre o caderno marrom", "CE40-B", "close", "est_tarde", [H_], False,
     "Close-up of Prof. Helena's hands opening the brown notebook on her lap.", "her hands open the notebook.")
cena("E040", "Helena pergunta: 'o que a Rosa faz bem?'", "CE40-B", "media", "est_tarde", [H_, LU], False,
     "Keep this image EXACTLY (the same bench, the same two women in the same places); change only: the brown notebook is now open on Prof. Helena's "
     "lap and she turns to Lúcia with a question.", "Helena turns toward Lúcia, waiting.")
de("E040", "E032")
cena("E041", "Close: Lúcia abre a boca e fecha — não sabe responder", "CE40-B", "close", "est_tarde", [LU], False,
     "Close-up of Lúcia with her mouth slightly open, searching for an answer, confused.", "she opens her mouth and closes it.")

# ---------------- 4 — segunda, a sala de recursos ----------------
vazia("E042", "Segunda de manhã: a escola (sem gente)", "CE01-R", "geral", "manha",
      "The school building on Monday morning, exactly as in the attached place image but with NO people: the woman and the small boy standing "
      "at camera-left in front of the low wall are removed and the cobblestones there are empty; the iron gate stays open, both leaves swung "
      "inward. Soft cool morning light from camera-left.",
      "the morning light slowly grows warmer on the school front.")
LADO = ("Helena sits on the single chair at the camera-left side of the attendance desk, facing camera-right toward the windows; Lúcia "
        "stands beside Helena's chair on that same teacher's side of the desk")
cena("E043", "Lúcia entra na sala de recursos reformada com a Helena", "CE08-R", "geral", "manha", [H_, LU], False,
     "In the renovated resource room Prof. Helena and Lúcia both stand just inside the doorway on the back wall, facing the camera, Lúcia looking "
     "around at the attendance desk and the desk lamp.", "Lúcia looks around the room slowly.")
cena("E044", "Helena mostra no computador o que a Rosa fez em duas semanas", "CE08-R", "media", "manha", [H_, LU], False,
     f"At the attendance desk: {LADO}, pointing at the screen of the desktop computer; Lúcia bends to look. A printed sheet of paper lies next to the keyboard.",
     "Helena points at the screen; Lúcia leans closer.")
cena("E045", "Close: o dedo da Helena na folha de contas de hoje, todas certas", "CE08-R", "close", "manha", [H_], False,
     "Close-up of Prof. Helena's finger on a printed sheet of paper with rows of small sums, each one ticked (no readable numbers).", "her finger slides down the ticked sums.")
cena("E046", "Léo espia na porta — 'mais rápido que a calculadora da cantina!'", "CE08-R", "media", "manha", [L, H_, LU], False,
     f"The door is open, swung into the room on its camera-left hinge; behind Léo only the pale school corridor is seen. Léo leans in through the doorway, grinning, one hand raised; at the attendance desk {LADO}; both turn to look at him.",
     "Léo grins in the doorway; Helena and Lúcia turn their heads.")
cena("E047", "Close: os desenhos de trem da Rosa nas mãos da Helena", "CE08-R", "close", "manha", [H_], False,
     "Close-up of Prof. Helena's hands holding a few pencil drawings of a steam locomotive, every wheel and bolt carefully drawn (no words).", "her hands turn to the next drawing.")
cena("E048", "Lúcia segura um desenho de trem, a Helena ao lado", "CE08-R", "media", "manha", [LU, H_], False,
     f"At the attendance desk: {LADO}, smiling; Lúcia holds one pencil drawing of a steam locomotive with both hands, looking at it closely.",
     "Lúcia looks at the drawing; Helena smiles.")
cena("E049", "Close: Lúcia passa a mão na tela como num retrato", "CE08-R", "close", "manha", [LU], False,
     "Close-up of Lúcia, standing, gently touching the screen of the desktop computer with her fingertips, tender, her eyes wet.", "her fingertips slide slowly over the screen.")
cena("E050", "Helena dá a ideia: uma tarefa só, em pedaços pequenos", "CE08-R", "media", "manha", [H_, LU], False,
     f"At the attendance desk: {LADO}, talking to Lúcia and holding up one finger; Lúcia listens carefully.", "Helena raises one finger; Lúcia nods.")
cena("E051", "Close: Helena segura um guardanapo de papel", "CE08-R", "close", "manha", [H_], False,
     "Close-up of Prof. Helena holding up one folded white paper napkin, smiling.", "she lifts the napkin a little.")

# ---------------- 5 — sexta, o almoço na calçada ----------------
cena("E052", "Sexta: a mesa comprida na calçada, Sônia estende a toalha, Léo ajuda", "CE39", "geral", "rua_tarde", [SO, L], False,
     f"{MESA} Dona Sônia spreads the checked tablecloth over the table from the camera-left end while Léo pulls the camera-right end.",
     "they spread the tablecloth over the table.")
cena("E053", "Sônia traz a pilha de pratos; Lúcia e Rosa ao lado da mesa", "CE39", "patio", "rua_tarde", [SO, LU, R], False,
     f"{MESA} Medium shot at the camera-left end of the table: Dona Sônia puts down a stack of plates; Lúcia and Rosa stand beside the table; nobody else is in frame.",
     "Sônia sets the plates down.")
cena("E054", "Close: Rosa olha a pilha de pratos, parada", "CE39", "close", "rua_tarde", [R], False,
     "Close-up of Rosa looking at a tall stack of plates on the checked tablecloth, not moving.", "she stays still, looking at the plates.")
cena("E055", "Lúcia põe só os guardanapos na frente da Rosa", "CE39", "patio", "rua_tarde", [LU, R], False,
     f"{MESA} Medium shot at the corner of the table: Lúcia, standing upright at the corner of the table, slides a small pile of folded white paper "
     "napkins along the tablecloth toward Rosa; an arm's length stays between them; nobody else is in frame.", "Lúcia slides the napkins toward Rosa.")
cena("E056", "Close: Lúcia — 'quantos guardanapos a gente precisa?'", "CE39", "close", "rua_tarde", [LU], False,
     "Close-up of Lúcia standing upright at the corner of the table, asking a gentle question with a soft smile.", "she tilts her head and waits.")
cena("E057", "Sônia conta errado de propósito nos dedos; Léo segura o riso", "CE39", "patio", "rua_tarde", [SO, L], False,
     f"{MESA} Medium shot: Dona Sônia holds up FOUR fingers of one hand with an exaggerated serious face; Léo beside her covers his mouth, holding back a laugh.",
     "Sônia counts on her fingers; Léo holds back a laugh.")
cena("E058", "Close: Rosa aponta na prancha com cara de professora brava", "CE39", "close", "rua_tarde", [R], False,
     "Close-up of Rosa pointing firmly at one square of her alphabet board with a stern little teacher's face.", "her finger taps the board firmly.")
cena("E059", "Close: Léo rindo — 'ela conta até o Faísca!'", "CE39", "close", "rua_tarde", [L], False,
     "Close-up of Léo laughing out loud, a big grin with a missing tooth.", "he laughs.")
cena("E060", "Rosa põe um guardanapo em cada lugar", "CE39", "patio", "rua_tarde", [R, LU], False,
     f"{MESA} Medium shot: Rosa places one folded paper napkin at each place along the table; Lúcia watches beside her.", "Rosa puts down one more napkin.")
cena("E061", "Lúcia comemora sacudindo as mãos no ar, como o Léo ensinou", "CE39", "patio", "rua_tarde", [LU, R, L], False,
     f"{MESA} Medium shot: Lúcia celebrates by shaking both hands in the air above her head, the way Léo shows her beside her; Rosa puts down a plate.",
     "Lúcia and Léo shake their hands in the air; Rosa sets the plate down.")
cena("E062", "Rogério chega de graxa até o cotovelo, estende a mão e recolhe; Lúcia ri", "CE39", "patio", "rua_tarde", [RO, LU], False,
     f"{MESA} Medium shot by the table: Rogério, with black grease up to his elbows, holds out his greasy hand toward Lúcia and looks down at it, surprised; Lúcia laughs.",
     "Rogério pulls his greasy hand back; Lúcia laughs.")
cena("E063a", "A mesa quase pronta: Sônia, Léo, Rogério e Helena já sentados (base da E063)", "CE39", "geral", "rua_tarde", [SO, L, RO, H_], False,
     f"{MESA} Seated on the far side of the table, from camera-left to camera-right: Dona Sônia, Léo, Rogério and Prof. Helena. Three chairs are "
     "EMPTY: the camera-left END chair, the chair right after Prof. Helena, and the camera-right END chair. Six places are set with napkins; the "
     "camera-right END place has no napkin and no plate.",
     "they settle on their chairs, waiting.")
cena("E063", "Todos sentados; Lúcia na ponta da esquerda, a cadeira do lado da Rosa vazia", "CE39", "geral", "rua_tarde", [LU, R], False,
     "Keep this image EXACTLY (the same table, the same people in the same seats, the same camera); change only: Lúcia now sits on the camera-left "
     "END chair and Rosa sits on the empty chair next to the camera-right END chair; that END chair beside Rosa stays EMPTY, with no napkin and no plate. "
     "Rosa's alphabet board lies FACE DOWN on the table beside her plate.",
     "Rosa turns her head a little toward the far camera-left end where Lúcia sits.")
de("E063", "E063a")
vazia("E064", "Close: a cadeira vazia do lado da Rosa (sem gente)", "CE39", "close", "rua_tarde",
      "Close-up of the empty wooden chair at the camera-right end of the long table, the SAME wooden chair and red-and-cream checked tablecloth as OB26, no plate in front of it.",
      "the warm light slides slowly over the empty chair.")
cena("E065", "Rosa leva o prato da mãe até a cadeira vazia do lado dela", "CE39", "geral", "rua_tarde", [LU, R], False,
     "Keep this image EXACTLY (the same table, the same people in the same seats, the same camera); change only: Rosa stands at the near side of the "
     "table carrying Lúcia's plate toward camera-right, to the empty end chair; Rosa's own chair is empty; there is no plate in front of Lúcia now.",
     "Rosa carries the plate one step toward camera-right.")
de("E065", "E063")
cena("E066a", "Close: a mão da Rosa bate duas vezes na cadeira", "CE39", "close", "rua_tarde", [R], False,
     "Close-up of Rosa's hand patting the seat of the camera-right end chair (the SAME wooden chair and red-and-cream checked tablecloth as OB26), with Lúcia's plate, glass and napkin now in front of it.", "her hand pats the chair twice.")
cena("E066", "Lúcia senta do lado da filha", "CE39", "geral", "rua_tarde", [LU, R], False,
     "Keep this image EXACTLY (the same table, the same people in the same seats, the same camera); change only: Rosa sits again in her own chair and "
     "Lúcia now sits on the camera-right end chair beside Rosa; the camera-left end chair is EMPTY, with no plate.",
     "Lúcia settles on the chair beside Rosa.")
de("E066", "E063")
cena("E067", "Close: o dedo da Rosa na prancha — F, I, C, A", "CE39", "close", "rua_tarde", [R], False,
     "Close-up of Rosa's finger slowly moving across her alphabet board, now turned face up on the table, pointing at one square.",
     "her finger moves slowly to the next square.")
cena("E068", "A mesa inteira em silêncio, até o Faísca", "CE39", "geral", "rua_tarde", [LU, R], True,
     "Keep this image EXACTLY (the same table, the same people in the same seats, Rosa and Lúcia together at the camera-right end, the same camera); "
     "change only: everybody sits very still, watching Rosa in silence; Faísca the dog now sits on the cobblestones under the table, looking up.", "they stay still, watching.")
de("E068", "E066")
cena("E069", "Close: Rosa encosta a cabeça no braço da mãe", "CE39", "close", "rua_tarde", [R, LU], False,
     "Close-up of Rosa leaning her head against her mother's arm; Lúcia nods again and again, tears on her cheeks, her hands resting in her own lap. "
     "Rosa's braid with its white ribbon is clearly visible.", "Lúcia nods slowly once; Rosa stays still, her head resting on her mother's arm.")
cena("E069b", "Close: Lúcia vê a fita branca na trança", "CE39", "close", "rua_tarde", [LU, R], False,
     "Close-up: Rosa's braid with the small white ribbon sharp in the foreground; behind it, slightly out of focus, Lúcia's face looking at the ribbon, "
     "eyes wet, her hands together at her own chest.", "Lúcia's eyes fill with tears.")

# ---------------- 6 — sábado, a oficina ----------------
cena("E070", "Sábado: Lúcia conversa com o Rogério na oficina, a Rosa junto", "CE40-O", "geral", "oficina", [LU, RO, R], False,
     "Inside the train workshop Lúcia talks with Rogério by the workbench; Rosa stands beside her mother.", "Rogério nods; Lúcia talks.")
cena("E071", "Rogério aponta o vagão; Lúcia faz que sim", "CE40-O", "media", "oficina", [RO, LU, R], False,
     "In the train workshop Rogério points toward the open double doors at camera-right, through which the station is seen; Lúcia nods, smiling; Rosa "
     "stands beside her mother.", "Rogério points; Lúcia nods.")
cena("E072", "Rosa conta de cabeça na frente do vagão; Rogério confere; Lúcia olha", "CE40", "media", "est_manha", [R, RO, LU], False,
     f"On the platform beside {TREM}: Rosa points along the single navy-blue passenger car, counting in her head; Rogério beside her checks a small "
     "notebook and raises his eyebrows; Lúcia stands just behind Rosa at camera-left, watching.",
     "Rosa's finger moves along the car; Rogério raises his eyebrows.")

# ---------------- 7 — lição + chamada para ação + gancho ----------------
vazia("E073", "A sala de recursos tranquila, o abajur aceso (sem gente)", "CE08-R", "geral", "tarde",
      "The renovated resource room in the late afternoon, the desk lamp lit on the attendance desk.", "the warm light of the lamp glows steadily as the afternoon fades.")
vazia("E074", "Close: o caderno marrom na mesa nova, debaixo do abajur (sem gente)", "CE08-R", "close", "tarde",
      "Close-up of the brown notebook lying closed on the attendance desk under the desk lamp.", "the warm lamp light rests on the notebook.")
vazia("E075", "Close: guardanapos dobrados na mesa da calçada (sem gente)", "CE39", "close", "rua_tarde",
      "Close-up of folded white paper napkins in a neat row on the red-and-cream checked tablecloth of the long wooden table.", "the warm light slides slowly over the napkins.")
cena("E076", "Helena no computador da sala, sorrindo", "CE08-R", "media", "tarde", [H_], False,
     "At the attendance desk Prof. Helena, seated, types on the keyboard of the desktop computer, smiling; the desk lamp is lit.", "her fingers type; she smiles.")
vazia("E077", "Segunda de manhã: um envelope novo debaixo da porta (sem gente)", "CE08-R", "close", "manha",
      "Close-up of a long white official envelope lying on the new light floor just inside the door.", "the morning light slides slowly over the envelope.")
cena("E078", "Close: Helena pega o envelope do chão", "CE08-R", "close", "manha", [H_], False,
     "Close-up of Prof. Helena bending down to pick up the long white official envelope from the floor.", "she picks up the envelope.")
cena("E079", "Close: Helena lê a primeira linha e senta devagar", "CE08-R", "close", "manha", [H_], False,
     "Close-up of Prof. Helena reading a typed sheet of paper (unreadable) from the opened official envelope, sitting down slowly on the chair at the "
     "attendance desk, her mouth open in surprise.", "she sits down slowly, eyes on the paper.")

PLANTA = {"CE08-R": "PL08", "CE39": "PL39", "CE40": "PL40", "CE01-R": "PL01"}
FRASE_PLANTA = (" The LAST attached image is a pencil floor plan of this place seen from above (the top of the drawing is the wall the camera faces, the "
                "CÂMERA mark shows where the camera stands): use it ONLY to put the walls, the door, the windows and every piece of furniture in exactly "
                "those positions and sizes; never draw pencil lines, paper, labels or the plan itself in the picture.")

NOTAS = ("A RUA DE PEDRA · Episódio 06 — A mãe da Rosa. Narração APROVADA pelo dono no Estúdio RC (19/12/2026): maestro-video-generator/docs/"
         "episodio-ilustrado/roteiros-estilo-novo/ep06_a-mae-da-rosa_narracao_v1.md. Ideia do livro 'Mundo Singular' cap. 4 (só a ideia). HISTÓRIA: "
         "a mãe da Rosa (Lúcia, PE24) desce do trem; a Rosa vira o rosto; a Lúcia chora no banco ('onde foi que eu errei?'); a Helena: 'ninguém "
         "errou' e 'o que a Rosa faz bem?'; no computador da sala, o que a Rosa faz; o almoço na calçada: pôr a mesa em pedaços pequenos; a Rosa "
         "leva o prato da mãe para o lado dela e aponta FICA; a fita branca era presente da mãe; a Lúcia fica e vai costurar os bancos do trem. "
         "Gancho do Ep07: envelope novo da Secretaria. FICHAS NOVAS no Kit: PE24 Lúcia, OB24 chapéu de palha — as cenas com elas esperam a ficha "
         "ser aprovada. Abertura fria A01/A02 reaproveita E029/E009 na montagem. Roupa: guarda_roupa.bloco(6), a mesma o episódio inteiro (R67).")


# ---------------- correções da 2ª revisão (revisor-cenas 20/12) ----------------
MANTEM = {"E063": 4, "E065": 4, "E066": 4, "E068": 4}
FIGURANTES = {"E004": "Plus the TWO generic passengers described above (an elderly man with a small birdcage and a young woman carrying a baby), "
                      "seen from behind, with no character sheet."}
SEM_PLANTA = {"E012"}
COM_OB26 = {"E054", "E064", "E066a", "E067"}
_L = {"costura": "soft cool morning daylight through the open window on the back wall, behind the sewing table",
      "quarto": "warm golden afternoon light through the open window at camera-left",
      "escola": "soft cool morning daylight from the tall windows on the right wall (camera-right)",
      "escola_tarde": "warm golden late-afternoon light from the tall windows at camera-right",
      "oficina": "warm beams through the dusty windows on the back wall at camera-left, plus an oil lamp"}
LUZ_CENA = {**{f"E0{n}": _L["costura"] for n in range(20, 26)}, "E026": _L["quarto"], "E027": _L["quarto"],
            **{f"E0{n}": _L["escola"] for n in list(range(43, 52)) + [77, 78, 79]},
            "E073": _L["escola_tarde"], "E074": _L["escola_tarde"], "E076": _L["escola_tarde"], "E070": _L["oficina"], "E071": _L["oficina"]}


def montar():
    cs = ep4.montar()
    lugar = {s["cod"]: s["lugar"] for s in ep4.S}
    luz_de = {s["cod"]: s["luz"] for s in ep4.S}
    for c in cs:
        c["obs"] = c["obs"].replace("rp4-", "rp6-")
        if c["codigo"] in VAZ:
            c["obs"] = re.sub(r"^NÃO GERAR vídeo — [^.]*\.\s*", "", c["obs"])
            c["animacao"] = ANIM_VAZIA.format(acao=VAZ[c["codigo"]])
        lg = lugar[c["codigo"]]
        pl = PLANTA.get(lg)   # revisor 19/12: só o lugar exato (PL39 é a rua, não a sala de costura; PL40 não é a oficina nem o banco)
        if c["codigo"] in ABRIR_IMG:
            base = "rp6-" + ABRIR_IMG[c["codigo"]]
            c["obs"] = re.sub(r"^ABRIR \S+ ·", f"ABRIR {base} (SOMENTE depois da {base} aprovada) ·", c["obs"])
            c["imagem"] = c["imagem"].replace(ep4.MANTER, f"The first attached image is the approved scene {base}: keep it EXACTLY.")
            pl = None
            # a imagem aprovada já tem a altura de todo mundo: sai a folha de altura (S), menos a da Lúcia (limite de anexos do Flow, revisor 19/12)
            m = re.search(r"ANEXAR (.*?) · salvar", c["obs"])
            fica = m.group(1).split(" + ")  # conferidor exige ficha + folha de altura de cada um
            c["obs"] = c["obs"].replace(m.group(1), " + ".join(fica))
        if c["codigo"] in SEM_PLANTA:
            pl = None
        if pl:
            c["obs"] = c["obs"].replace(" · salvar como", f" + {pl} · salvar como")
            c["imagem"] = c["imagem"].rstrip() + FRASE_PLANTA
        # revisor 20/12: quem já está sentado na imagem aberta conta no elenco (senão o Flow apaga os outros)
        if c["codigo"] in MANTEM:
            n = MANTEM[c["codigo"]]
            m = re.search(r"CAST \(most important\): EXACTLY (\d+) (?:person|people) in this image, all of them our existing puppets — ", c["imagem"])
            k = int(m.group(1))
            c["imagem"] = c["imagem"].replace(m.group(0), f"CAST (most important): EXACTLY {k + n} people in this image: the {n} people already "
                                              "seated in the opened image stay exactly as they are (same faces, clothes and chairs), plus "
                                              f"these {k} puppets — ")
        if c["codigo"] in FIGURANTES:
            m = re.search(r"CAST \(most important\): EXACTLY (\d+) (?:person|people) in this image, all of them our existing puppets — ", c["imagem"])
            c["imagem"] = c["imagem"].replace(m.group(0), f"CAST (most important): EXACTLY {m.group(1)} named puppets — ")
            c["imagem"] = c["imagem"].replace("Never invent anyone else,", FIGURANTES[c["codigo"]] + " Never invent anyone else beyond them,")
        if c["codigo"] in COM_OB26 and "OB26" not in c["obs"]:
            c["obs"] = c["obs"].replace(" · salvar como", " + OB26 · salvar como")
        # OB26 por aprovar no Kit: o robô já segura sozinho as cenas que anexam peça do Kit pendente (_kit_pendente)
        if c["codigo"] in LUZ_CENA:
            velha = _ep3.LUZ[luz_de[c["codigo"]]]
            assert velha in c["imagem"], c["codigo"]
            c["imagem"] = c["imagem"].replace(velha, LUZ_CENA[c["codigo"]])
    return cs


def enviar(cs):
    ls = json.load(urllib.request.urlopen(urllib.request.Request(U, headers=H), timeout=60))
    kit = next(e for e in ls if e["chave"] == "kit-mundo")
    ja = {c["descricao"].split(" ")[0] for c in kit["cenas"]}
    n = max(int(c["codigo"][1:]) for c in kit["cenas"] if c["codigo"][1:].isdigit())
    novos = []
    for cod, nome, ref, texto in NOVOS_KIT:
        if cod in ja:
            continue
        n += 1
        img = texto or ob.texto_ficha("OB01").replace(ob.OBJETOS["OB01"][2], ep4.NOVOS_OB[cod][2])
        novos.append({"codigo": f"K{n}", "descricao": f"{cod} [{nome}]", "situacao": "falta",
                      "obs": f"CRIAR (Imagem · 16:9 · x2) · ANEXAR {ref} · salvar como {cod}", "imagem": img, "conta_flow": "M"})
    if novos:
        cenas_kit = [{k: v for k, v in c.items() if not k.startswith(("drive_", "salvar_")) and k != "alertas"} for c in kit["cenas"]] + novos
        post({"chave": "kit-mundo", "cenas": cenas_kit, "notas": kit["notas"]})
        print("kit +", [c["codigo"] + " " + c["descricao"] for c in novos])
    if not any(e["chave"] == "rp-ep06" for e in ls):
        post({"chave": "rp-ep06", "titulo": "A Rua de Pedra · Ep06 — A mãe da Rosa", "conta_flow": "M", "ordem": 1, "cenas": cs, "notas": NOTAS})
        print("rp-ep06 criado")


if __name__ == "__main__":
    cs = montar()
    ruins = 0
    for c in cs:
        for t in ("imagem", "video"):
            b = cc.bloqueios(c, False, t)
            if b:
                ruins += 1; print(c["codigo"], t, [x["texto"][:120] for x in b])
    from collections import Counter
    print(len(cs), "cenas;", ruins, "barradas;", Counter((re.search(r"(?:ABRIR|ANEXAR) (CE[\w-]+|rp6-\w+)", c["obs"]) or re.search("", "")).group(1) for c in cs))
    print("objetos:", Counter(o for c in cs for o in re.findall(r"\bOB\d\d\b", c["obs"])))
    print("PE24:", sum("PE24" in c["obs"] for c in cs))
    if sys.argv[1:] == ["enviar"]:
        enviar(cs)
