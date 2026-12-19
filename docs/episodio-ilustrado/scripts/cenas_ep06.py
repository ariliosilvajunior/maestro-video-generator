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
    "nose as Rosa; a wine-red knitted wool coat over a cream blouse, a long grey skirt, brown low boots, a small brown cloth travel bag with two handles in one hand and a "
    "round straw hat with a thin navy ribbon (sheet OB24) in the other. Handmade caricature stop-motion puppet, lifelike macro photograph of a real "
    "puppet (Gengu-like look the owner chose): a VERY long, narrow clay nose that droops down over the mouth (the strongest feature), small simple "
    "eyes set close together, thin expressive eyebrows, a long narrow face, a lanky elongated body with a very thin neck, long thin arms and large "
    "hands; smooth matte clay skin; needle-felted wool hair with loose stray fibers; clothes of muted felt and knitted wool (frayed cuffs, visible "
    "stitches); warm soft sepia light. Smooth youthful clay skin with NO wrinkles. Character reference sheet on a PURE WHITE seamless background "
    "(#FFFFFF), no props except the travel bag and the hat, no floor line, soft even studio light, faint shadow under the feet. Top row: front view, "
    "three-quarter view, side view and back view, standing. Bottom row: arms open for a hug, holding the travel bag handles with both hands, crying "
    "quietly with her hand over her mouth, laughing, seated on a bench. Same single woman in every panel. No text, no letters.")

ep4.NOVOS_OB = {
    "OB09": ("prancha de letras da Rosa", r"alphabet board", ob.OBJETOS["OB09"][2]),
    "OB10": ("envelope da Secretaria", r"(?:long white|official|sealed long) (?:\w+ )?envelope", ob.OBJETOS["OB10"][2]),
    "OB20": ("computador da sala de recursos", r"desktop computer|computer's screen|computer keyboard|the computer",
             "the resource room's NEW desktop computer: a simple modern flat monitor on a short stand, a thin keyboard and a mouse, all light grey; "
             "it always stands on the new desk, facing the teacher's chair; its screen shows only a plain soft-blue glow (never words, numbers or logos)"),
    "OB24": ("chapéu de palha da Lúcia", r"straw hat",
             "a round woven straw hat with a wide flat brim and a thin navy-blue ribbon around the crown, slightly worn at the edge"),
}
NOVOS_KIT = [("PE24", "Lúcia — mãe da Rosa (Ep06)", "PE22", FICHA_LUCIA),
             ("OB24", "chapéu de palha da Lúcia (Ep06)", "PE22", None)]

VAZ = {}
def vazia(cod, desc, lugar, cam, luz, txt, mov):
    VAZ[cod] = mov
    cena(cod, desc, lugar, cam, luz, [], False, txt, "")

TREM = "the dark-green steam locomotive with its navy-blue passenger cars stopped at the wooden platform"

# ---------------- abertura fria (A01/A02 reusam E029/E009 na montagem) ----------------
vazia("A03", "A estação vazia de manhã, a Maria-Fumaça parada (sem gente)", "CE40", "geral", "manha",
      f"The small station in the morning: {TREM}, the wooden platform empty.", "the soft morning light slowly grows warmer on the platform.")

# ---------------- 1 — sábado, a plataforma ----------------
cena("E001", "Rosa e Dona Sônia de mãos dadas esperando na plataforma", "CE40", "geral", "manha", [R, SO], False,
     "On the wooden platform Rosa and Dona Sônia stand hand in hand, waiting, looking along the rails; Rosa holds her alphabet board under one arm.",
     "they stand still, looking along the rails.")
cena("E002", "Close: Rosa aponta na prancha — 'Mãe. Hoje.'", "CE40", "close", "manha", [R], False,
     "Close-up of Rosa on the platform pointing with one finger at one square of her alphabet board, serious, hopeful.", "her finger moves to the next square of the board.")
cena("E003", "Close: Rosa aperta a prancha contra o peito, o trem chegando atrás", "CE40", "close", "manha", [R], False,
     f"Close-up of Rosa hugging her alphabet board against her chest; behind her, out of focus, {TREM}.", "she hugs the board a little tighter.")
cena("E004", "Rogério desce do vagão com o saco de ferramentas e vai para a oficina", "CE40", "media", "manha", [RO], False,
     "Rogério steps down from the navy-blue passenger car onto the platform carrying a canvas tool bag over his shoulder, walking away from the camera toward the workshop.",
     "he takes one step down onto the platform.")
cena("E005", "Lúcia no último degrau do último vagão: casaco vinho, mala pequena, chapéu de palha", "CE40", "media", "manha", [LU], False,
     "Lúcia stands on the last step of the last navy-blue passenger car, holding a small brown cloth travel bag, wearing her round straw hat, looking down the platform.",
     "she stays on the step, looking along the platform.")
cena("E006", "Close: Rosa e Dona Sônia prendendo a respiração", "CE40", "close", "manha", [R, SO], False,
     "Close-up of Rosa and Dona Sônia side by side on the platform, both holding their breath, eyes wide; Dona Sônia's hand on her mouth.", "they stay very still.")
cena("E007", "Lúcia desce e para na frente da Rosa e da Sônia", "CE40", "media", "manha", [LU, R, SO], False,
     "On the platform Lúcia, holding her small brown cloth travel bag and wearing her straw hat, stands facing Rosa and Dona Sônia, a few steps away.",
     "Lúcia takes one small step toward Rosa.")
cena("E008", "Close: Lúcia emocionada — 'minha filha'", "CE40", "close", "manha", [LU], False,
     "Close-up of Lúcia on the platform under her straw hat, her eyes full of tears, a trembling smile.", "her chin trembles; she smiles.")
cena("E009", "Lúcia abre os braços; a Rosa vira o rosto para os trilhos", "CE40", "media", "manha", [LU, R], False,
     "On the platform Lúcia opens her arms toward Rosa; Rosa turns her face away, looking at the rails, her alphabet board under her arm. Lúcia's small brown cloth travel bag stands at her feet.",
     "Rosa turns her head toward the rails; Lúcia keeps her arms open.")
cena("E009b", "Close: a fita branca na trança da Rosa", "CE40", "close", "manha", [R], False,
     "Extreme close-up of one of Rosa's braids tied with a small white ribbon.", "the white ribbon stirs a little.")
cena("E010", "Close: Lúcia baixa os braços, põe o chapéu no banco e segura a mala", "CE40-B", "close", "manha", [LU], False,
     "Close-up of Lúcia by the wooden bench of the platform: she has put her straw hat on the bench and holds the handles of her small brown cloth travel bag with both hands.",
     "her hands tighten on the bag handles.")
cena("E011", "Léo chega correndo, cadarço solto, Faísca atrás", "CE40", "geral", "manha", [L], True,
     "Léo runs along the wooden platform with one shoelace untied; Faísca the dog runs right behind him.", "Léo runs one step forward; the dog follows.")
cena("E012", "Léo se apresenta para a Lúcia como 'secretário da Rosa'", "CE40", "media", "manha", [L, LU], False,
     "On the platform Léo stands in front of Lúcia with one hand on his chest, talking proudly, a big grin with a missing tooth; Lúcia looks at him, surprised.",
     "Léo nods proudly; Lúcia blinks.")
cena("E013", "O Faísca desfila pela plataforma com o chapéu de palha na boca", "CE40-B", "media", "manha", [], True,
     "On the wooden platform next to the bench, Faísca the dog trots proudly with Lúcia's round straw hat held in his mouth, his tail up.",
     "the dog trots one step, the hat in his mouth.")
cena("E014", "Close: o canto da boca da Rosa treme — quase um sorriso", "CE40", "close", "manha", [R], False,
     "Close-up of Rosa watching something to the side, the corner of her mouth just starting to curl into a tiny smile.", "the corner of her mouth lifts a little.")

# ---------------- 2 — a subida e a casa ----------------
cena("E015", "Todos subindo a Rua de Pedra, o Faísca com o chapéu", "CE39", "geral", "manha", [SO, L, R, LU], True,
     "On the cobblestone street in front of Dona Sônia's house: Dona Sônia walks in front, Léo beside her talking, Rosa next to her aunt, and Lúcia a few steps behind carrying her small brown cloth travel bag; Faísca carries the round straw hat in his mouth.",
     "they walk one slow step up the street.")
cena("E016", "Rosa sempre do lado da tia, nunca da mãe", "CE39", "media", "manha", [R, SO, LU], False,
     "On the cobblestone street Rosa walks holding Dona Sônia's hand; Lúcia walks behind them alone, carrying her small brown cloth travel bag.",
     "Rosa holds her aunt's hand tighter; Lúcia looks at them.")
cena("E017", "Close: Lúcia puxando a mala nas pedras", "CE39", "close", "manha", [LU], False,
     "Close-up of Lúcia carrying her small brown cloth travel bag over the cobblestones, her eyes down, worried.", "she carries the bag over one more stone.")
vazia("E018", "Close: as rodinhas da mala nas pedras (sem gente)", "CE39", "close", "manha",
      "Close-up of a small brown cloth travel bag standing on the cobblestones of the street.", "the morning light slides slowly over the stones.")
cena("E019", "Close: Lúcia olha as janelas das casas", "CE39", "close", "manha", [LU], False,
     "Close-up of Lúcia on the cobblestone street looking up at the windows of the houses, uneasy.", "her eyes move slowly from window to window.")
cena("E020", "Na sala de costura: Lúcia na beirada do sofá, Sônia ao lado da máquina", "CE39-I", "media", "manha", [LU, SO], False,
     "Inside the sewing room Lúcia sits on the very edge of the sofa holding a cup of coffee, like a visitor; Dona Sônia stands beside the sewing machine by the window.",
     "Lúcia holds the cup without drinking; Sônia smiles at her.")
cena("E021", "Close: a xícara de café nas mãos da Lúcia", "CE39-I", "close", "manha", [LU], False,
     "Close-up of Lúcia's hands holding a cup of coffee on her knees, not drinking.", "her thumbs move slowly around the cup.")
cena("E022", "Rosa atravessa a sala com a prancha debaixo do braço", "CE39-I", "media", "manha", [R], False,
     "Inside the sewing room Rosa walks away from the camera across the room with her alphabet board under her arm.", "she takes one step away from the camera.")
cena("E023", "Lúcia pergunta da prancha; Sônia responde", "CE39-I", "media", "manha", [LU, SO], False,
     "Inside the sewing room Lúcia, seated on the edge of the sofa, leans toward Dona Sônia, asking; Dona Sônia sits on the arm of the sofa beside her, nodding warmly.",
     "Lúcia leans forward; Sônia nods.")
cena("E024", "Close: Sônia — 'ela entende tudo. Sempre entendeu.'", "CE39-I", "close", "manha", [SO], False,
     "Close-up of Dona Sônia speaking gently, a warm firm look.", "she nods slowly.")
cena("E025", "Close: Lúcia põe a mão na boca", "CE39-I", "close", "manha", [LU], False,
     "Close-up of Lúcia with one hand over her mouth, her eyes filling with tears.", "she presses her hand to her mouth.")
cena("E026", "Lúcia bate de leve na porta do quarto", "CE39-Q", "media", "tarde", [LU], False,
     "In Léo's bedroom doorway Lúcia knocks softly on the open door frame, leaning in, speaking quietly.", "her knuckles tap the door frame softly.")
cena("E027", "Rosa no colchão vira a prancha para baixo", "CE39-Q", "media", "tarde", [R], False,
     "In Léo's bedroom Rosa sits on the mattress on the floor and turns her alphabet board face down against the mattress, looking away.",
     "she presses the board face down on the mattress.")

# ---------------- 3 — o banco da estação ----------------
cena("E028", "A plataforma vazia no fim da tarde, Lúcia sozinha no banco", "CE40-B", "geral", "tarde", [LU], False,
     "The empty wooden platform at the end of the afternoon: Lúcia sits alone on the wooden bench, her shoulders bent.", "her shoulders shake gently.")
cena("E029", "Close: Lúcia chorando sem barulho no banco", "CE40-B", "close", "tarde", [LU], False,
     "Close-up of Lúcia sitting on the wooden bench of the platform, crying silently, one hand pressed to her mouth, her shoulders shaking.",
     "her shoulders shake; she does not make a sound.")
cena("E030", "Close: Lúcia olhando os trilhos — 'onde foi que eu errei?'", "CE40-B", "close", "tarde", [LU], False,
     "Close-up of Lúcia on the bench staring at the empty rails, lost in thought.", "she stares at the rails, very still.")
vazia("E031", "O banco vazio da estação no pôr do sol (sem gente) — pergunta para comentar", "CE40-B", "media", "tarde",
      "The wooden bench of the empty platform at sunset, nobody on it.", "the golden sunset light slowly fades on the bench.")
cena("E032", "Helena senta do lado da Lúcia, o caderno marrom debaixo do braço", "CE40-B", "media", "tarde", [H_, LU], False,
     "On the wooden bench of the platform Prof. Helena sits down beside Lúcia, the brown notebook under her arm, not saying anything.",
     "Helena settles on the bench; Lúcia wipes her eyes.")
cena("E033", "Close: Helena em silêncio, só sentada", "CE40-B", "close", "tarde", [H_], False,
     "Close-up of Prof. Helena sitting on the bench, quiet and calm, looking ahead.", "she breathes in slowly.")
cena("E034", "Close: Lúcia desabafa, chorando — 'eu fui embora'", "CE40-B", "close", "tarde", [LU], False,
     "Close-up of Lúcia talking through tears, her hands open in front of her.", "she lowers her open hands.")
cena("E035", "Helena fala baixinho: 'ninguém errou'", "CE40-B", "media", "tarde", [H_, LU], False,
     "On the bench Prof. Helena turns to Lúcia and speaks gently, one hand resting near Lúcia's hand on the bench.", "Helena speaks softly; Lúcia listens.")
cena("E036", "Close: Helena — 'não é culpa de ninguém'", "CE40-B", "close", "tarde", [H_], False,
     "Close-up of Prof. Helena speaking softly and firmly, a kind look behind her round glasses.", "she nods slowly.")
cena("E037", "Close: Lúcia olha para a Helena, surpresa", "CE40-B", "close", "tarde", [LU], False,
     "Close-up of Lúcia looking up at someone beside her, surprised, her tears stopping.", "she looks up slowly.")
cena("E038", "Helena explica: para a Rosa, o mundo mudou de lugar", "CE40-B", "media", "tarde", [H_, LU], False,
     "On the bench Prof. Helena explains something with a small gesture of her hands; Lúcia listens, holding her own hands.", "Helena moves her hands gently; Lúcia listens.")
cena("E039", "Close: Helena abre o caderno marrom", "CE40-B", "close", "tarde", [H_], False,
     "Close-up of Prof. Helena's hands opening the brown notebook on her lap.", "her hands open the notebook.")
cena("E040", "Helena pergunta: 'o que a Rosa faz bem?'", "CE40-B", "media", "tarde", [H_, LU], False,
     "On the bench Prof. Helena, the brown notebook open on her lap, turns to Lúcia with a question.", "Helena turns toward Lúcia, waiting.")
cena("E041", "Close: Lúcia abre a boca e fecha — não sabe responder", "CE40-B", "close", "tarde", [LU], False,
     "Close-up of Lúcia with her mouth slightly open, searching for an answer, confused.", "she opens her mouth and closes it.")

# ---------------- 4 — segunda, a sala de recursos ----------------
vazia("E042", "Segunda de manhã: a escola (sem gente)", "CE01-R", "geral", "manha",
      "The school building on Monday morning, the front steps and the ramp empty.", "the morning light slowly grows warmer on the school front.")
cena("E043", "Lúcia entra na sala de recursos reformada com a Helena", "CE08-R", "geral", "manha", [H_, LU], False,
     "In the renovated resource room Prof. Helena walks in with Lúcia, both just inside the room near the door, Lúcia looking around at the new desk and the lamp.",
     "Lúcia looks around the room slowly.")
cena("E044", "Helena mostra no computador o que a Rosa fez em duas semanas", "CE08-R", "media", "manha", [H_, LU], False,
     "At the new desk Prof. Helena sits in front of the desktop computer pointing at the screen; Lúcia stands beside her chair, bending to look. A printed sheet of paper lies next to the keyboard.",
     "Helena points at the screen; Lúcia leans closer.")
cena("E045", "Close: o dedo da Helena na folha de contas de hoje, todas certas", "CE08-R", "close", "manha", [H_], False,
     "Close-up of Prof. Helena's finger on a printed sheet of paper with rows of small sums, each one ticked (no readable numbers).", "her finger slides down the ticked sums.")
cena("E046", "Léo espia na porta — 'mais rápido que a calculadora da cantina!'", "CE08-R", "media", "manha", [L, H_, LU], False,
     "At the open navy-blue door of the resource room Léo leans in through the doorway, grinning, one hand raised; Prof. Helena and Lúcia at the new desk turn to look at him.",
     "Léo grins in the doorway; Helena and Lúcia turn their heads.")
cena("E047", "Close: os desenhos de trem da Rosa nas mãos da Helena", "CE08-R", "close", "manha", [H_], False,
     "Close-up of Prof. Helena's hands holding a few pencil drawings of a steam locomotive, every wheel and bolt carefully drawn (no words).", "her hands turn to the next drawing.")
cena("E048", "Lúcia segura um desenho de trem, a Helena ao lado", "CE08-R", "media", "manha", [LU, H_], False,
     "At the new desk Lúcia holds one pencil drawing of a steam locomotive with both hands, looking at it closely; Prof. Helena sits beside her, smiling.",
     "Lúcia looks at the drawing; Helena smiles.")
cena("E049", "Close: Lúcia passa a mão na tela como num retrato", "CE08-R", "close", "manha", [LU], False,
     "Close-up of Lúcia gently touching the screen of the desktop computer with her fingertips, tender, her eyes wet.", "her fingertips slide slowly over the screen.")
cena("E050", "Helena dá a ideia: uma tarefa só, em pedaços pequenos", "CE08-R", "media", "manha", [H_, LU], False,
     "At the new desk Prof. Helena talks to Lúcia, holding up one finger; Lúcia listens carefully.", "Helena raises one finger; Lúcia nods.")
cena("E051", "Close: Helena segura um guardanapo de papel", "CE08-R", "close", "manha", [H_], False,
     "Close-up of Prof. Helena holding up one folded white paper napkin, smiling.", "she lifts the napkin a little.")

# ---------------- 5 — sexta, o almoço na calçada ----------------
cena("E052", "Sexta: a mesa comprida na calçada, Sônia estende a toalha, Léo ajuda", "CE39", "geral", "tarde", [SO, L], False,
     "In front of Dona Sônia's house a long wooden table stands on the pavement with chairs around it; Dona Sônia spreads a checked tablecloth over it while Léo pulls the other end.",
     "they spread the tablecloth over the table.")
cena("E053", "Sônia traz a pilha de pratos; Lúcia e Rosa ao lado da mesa", "CE39", "media", "tarde", [SO, LU, R], False,
     "By the long table on the pavement Dona Sônia puts down a stack of plates; Lúcia and Rosa stand beside the table.", "Sônia sets the plates down.")
cena("E054", "Close: Rosa olha a pilha de pratos, parada", "CE39", "close", "tarde", [R], False,
     "Close-up of Rosa looking at a tall stack of plates on the table, not moving.", "she stays still, looking at the plates.")
cena("E055", "Lúcia põe só os guardanapos na frente da Rosa", "CE39", "media", "tarde", [LU, R], False,
     "At the long table Lúcia places a small pile of folded white paper napkins in front of Rosa, bending down to her.", "Lúcia slides the napkins toward Rosa.")
cena("E056", "Close: Lúcia — 'quantos guardanapos a gente precisa?'", "CE39", "close", "tarde", [LU], False,
     "Close-up of Lúcia bending down, asking a gentle question with a soft smile.", "she tilts her head and waits.")
cena("E057", "Sônia conta errado de propósito nos dedos; Léo segura o riso", "CE39", "media", "tarde", [SO, L], False,
     "By the long table Dona Sônia counts on her fingers with an exaggerated serious face; Léo beside her covers his mouth, holding back a laugh.",
     "Sônia counts on her fingers; Léo holds back a laugh.")
cena("E058", "Close: Rosa aponta na prancha com cara de professora brava", "CE39", "close", "tarde", [R], False,
     "Close-up of Rosa pointing firmly at one square of her alphabet board with a stern little teacher's face.", "her finger taps the board firmly.")
cena("E059", "Close: Léo rindo — 'ela conta até o Faísca!'", "CE39", "close", "tarde", [L], False,
     "Close-up of Léo laughing out loud, a big grin with a missing tooth.", "he laughs.")
cena("E060", "Rosa põe um guardanapo em cada lugar", "CE39", "media", "tarde", [R, LU], False,
     "At the long table Rosa places one folded paper napkin at each place along the table; Lúcia watches beside her.", "Rosa puts down one more napkin.")
cena("E061", "Lúcia comemora sacudindo as mãos no ar, como o Léo ensinou", "CE39", "media", "tarde", [LU, R, L], False,
     "At the long table Lúcia celebrates by shaking both hands in the air above her head, the way Léo shows her beside her; Rosa puts down a plate.",
     "Lúcia and Léo shake their hands in the air; Rosa sets the plate down.")
cena("E062", "Rogério chega de graxa até o cotovelo, estende a mão e recolhe; Lúcia ri", "CE39", "media", "tarde", [RO, LU], False,
     "By the long table Rogério, with black grease up to his elbows, holds out his hand to Lúcia, then looks at it and pulls it back; Lúcia laughs.",
     "Rogério pulls his greasy hand back; Lúcia laughs.")
cena("E063", "Todos sentados; Lúcia na outra ponta, uma cadeira vazia do lado da Rosa", "CE39", "geral", "tarde", [SO, L, RO, H_, LU, R], False,
     "Everybody seated at the long table on the pavement: at one end Lúcia sits next to Dona Sônia; at the other end Rosa sits with ONE empty chair beside her; Léo, Rogério and Prof. Helena in the middle. Six people.",
     "they pass a bowl along the table.")
vazia("E064", "Close: a cadeira vazia do lado da Rosa (sem gente)", "CE39", "close", "tarde",
      "Close-up of one empty wooden chair at the long table on the pavement.", "the warm light slides slowly over the empty chair.")
cena("E065", "Rosa leva o prato, o copo e o guardanapo da mãe até o lado dela", "CE39", "media", "tarde", [R, LU, SO], False,
     "At the long table Rosa walks along the table carrying a plate toward the empty chair; Lúcia and Dona Sônia, seated at the other end, watch her.",
     "Rosa carries the plate one step along the table.")
cena("E066a", "Close: a mão da Rosa bate duas vezes na cadeira", "CE39", "close", "tarde", [R], False,
     "Close-up of Rosa's hand patting the seat of the wooden chair beside her.", "her hand pats the chair twice.")
cena("E066", "Lúcia dá a volta na mesa e senta do lado da filha", "CE39", "media", "tarde", [LU, R], False,
     "At the long table Lúcia sits down on the chair beside Rosa, looking at her daughter.", "Lúcia settles on the chair beside Rosa.")
cena("E067", "Close: o dedo da Rosa na prancha — F, I, C, A", "CE39", "close", "tarde", [R], False,
     "Close-up of Rosa's finger slowly moving across her alphabet board, pointing at one square.", "her finger moves slowly to the next square.")
cena("E068", "A mesa inteira em silêncio, até o Faísca", "CE39", "media", "tarde", [SO, L, RO, H_], True,
     "At the long table Dona Sônia, Léo, Rogério and Prof. Helena sit very still, watching in silence; Faísca the dog sits under the table looking up.",
     "they stay still, watching.")
cena("E069", "Close: Rosa encosta a cabeça no braço da mãe", "CE39", "close", "tarde", [R, LU], False,
     "Close-up of Rosa leaning her head against her mother's arm; Lúcia nods again and again, tears on her cheeks. Rosa's braid with its white ribbon is clearly visible.",
     "Lúcia nods; Rosa keeps her head on her mother's arm.")
cena("E069b", "Close: Lúcia vê a fita branca na trança e toca nela", "CE39", "close", "tarde", [LU, R], False,
     "Close-up of Lúcia's fingers gently touching the small white ribbon on Rosa's braid.", "her fingers touch the ribbon softly.")

# ---------------- 6 — sábado, a oficina ----------------
cena("E070", "Sábado: Lúcia conversa com o Rogério na oficina, a Rosa junto", "CE40-O", "geral", "oficina", [LU, RO, R], False,
     "Inside the train workshop Lúcia talks with Rogério by the workbench; Rosa stands beside her mother.", "Rogério nods; Lúcia talks.")
cena("E071", "Rogério aponta o vagão; Lúcia faz que sim", "CE40-O", "media", "oficina", [RO, LU], False,
     "In the train workshop Rogério points toward the open doors at the back; Lúcia nods, smiling.", "Rogério points; Lúcia nods.")
cena("E072", "Rosa conta de cabeça na frente do vagão; Rogério confere no caderninho", "CE40", "media", "manha", [R, RO], False,
     f"On the platform beside {TREM} Rosa points along the passenger cars, counting in her head; Rogério beside her checks a small notebook and raises his eyebrows.",
     "Rosa's finger moves along the cars; Rogério raises his eyebrows.")

# ---------------- 7 — lição + chamada para ação + gancho ----------------
vazia("E073", "A sala de recursos tranquila, o abajur aceso (sem gente)", "CE08-R", "geral", "tarde",
      "The renovated resource room in the late afternoon, the small lamp lit on the new desk.", "the warm light of the lamp glows steadily as the afternoon fades.")
vazia("E074", "Close: o caderno marrom na mesa nova, debaixo do abajur (sem gente)", "CE08-R", "close", "tarde",
      "Close-up of the brown notebook lying closed on the new desk under the small lamp.", "the warm lamp light rests on the notebook.")
vazia("E075", "Close: guardanapos dobrados na mesa da calçada (sem gente)", "CE39", "close", "tarde",
      "Close-up of folded white paper napkins in a neat row on a checked tablecloth.", "the warm light slides slowly over the napkins.")
cena("E076", "Helena no computador da sala, sorrindo", "CE08-R", "media", "tarde", [H_], False,
     "At the new desk Prof. Helena types on the keyboard of the desktop computer, smiling.", "her fingers type; she smiles.")
vazia("E077", "Segunda de manhã: um envelope novo debaixo da porta (sem gente)", "CE08-R", "close", "manha",
      "Close-up of a long white official envelope lying on the new light floor just inside the navy-blue door.", "the morning light slides slowly over the envelope.")
cena("E078", "Close: Helena pega o envelope do chão", "CE08-R", "close", "manha", [H_], False,
     "Close-up of Prof. Helena bending down to pick up the long white official envelope from the floor.", "she picks up the envelope.")
cena("E079", "Close: Helena lê a primeira linha e senta devagar", "CE08-R", "close", "manha", [H_], False,
     "Close-up of Prof. Helena reading a typed sheet of paper (unreadable) from the opened official envelope, sitting down slowly, her mouth open in surprise.",
     "she sits down slowly, eyes on the paper.")

PLANTA = {"CE08-R": "PL08", "CE39": "PL39", "CE40": "PL40"}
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


def montar():
    cs = ep4.montar()
    lugar = {s["cod"]: s["lugar"] for s in ep4.S}
    for c in cs:
        c["obs"] = c["obs"].replace("rp4-", "rp6-")
        if c["codigo"] in VAZ:
            c["obs"] = re.sub(r"^NÃO GERAR vídeo — [^.]*\.\s*", "", c["obs"])
            c["animacao"] = ANIM_VAZIA.format(acao=VAZ[c["codigo"]])
        lg = lugar[c["codigo"]]
        pl = next((v for k, v in PLANTA.items() if lg == k or lg.startswith(k + "-")), None)
        if pl:
            c["obs"] = c["obs"].replace(" · salvar como", f" + {pl} · salvar como")
            c["imagem"] = c["imagem"].rstrip() + FRASE_PLANTA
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
    print(len(cs), "cenas;", ruins, "barradas;", Counter(re.search(r"(?:ABRIR|ANEXAR) (CE[\w-]+)", c["obs"]).group(1) for c in cs))
    print("objetos:", Counter(o for c in cs for o in re.findall(r"\bOB\d\d\b", c["obs"])))
    print("PE24:", sum("PE24" in c["obs"] for c in cs))
    if sys.argv[1:] == ["enviar"]:
        enviar(cs)
