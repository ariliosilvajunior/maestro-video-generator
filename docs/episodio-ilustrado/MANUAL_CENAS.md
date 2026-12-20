# MANUAL DAS CENAS — episódios ilustrados (fonte única, obrigatória)

> Pedido do dono (31/10/2026): "fazer um manual para não cometer mais este tipo de erro… se não consegue,
> cria um especialista que consiga". Este manual junta as lições A–M (`LICOES_CENAS.md`, que vira histórico)
> num só lugar, por ETAPA, com um código por regra. Quem escreve texto de cena segue isto; o verificador
> automático (`scripts/validar_cenas.py`) e o especialista revisor (`.claude/agents/revisor-cenas.md`)
> barram o que não segue. **Nenhum texto vai para o Painel sem passar pelos dois.**
>
> Ordem fixa: **0 Família/época → 1 Kit → 2 Cenas largas → 3 Closes → 4 Animação → 5 Verificação → 6 Painel.**

---

## ★★ QUEM MANDA REFAZER É O DONO — e antes de refazer vídeo, olhe a narração (dono, 20/12/2026)
> "o revisor está rejeitando vídeos que não têm problemas… rejeitou 3 vídeos desnecessariamente… quem vai dizer se refaz
> ou não sou eu… analisar se não é mais fácil trocar a narração do que trocar o vídeo… o erro está em quem está fazendo a
> descrição do vídeo… isso precisa ser mais assertivo."
- **R70 Ninguém marca `refazer` sozinho.** Nem os revisores (revisor-escala, revisor-montagem, revisor-cenas) nem o Claude
  reprovam imagem ou vídeo no Painel por conta própria. O achado vira uma LISTA curta para o dono (cena · o que está
  errado · custo de refazer · alternativa sem custo), e só vai para `refazer` o que o DONO mandar. Exceção: o que o próprio
  dono já apontou como erro.
- **R71 Detalhe não derruba vídeo pronto.** Tom de pele um pouco diferente, luz, um objeto pequeno: aceita ou corrige na
  montagem (recorte, espelho, cortar o trecho). Refazer vídeo só para erro que o público vê de cara (pessoa gigante,
  personagem errado ou sumindo no meio da ação, lugar trocado).
- **R72 Antes de propor refazer, compare com mudar a NARRAÇÃO.** Para cada erro de vídeo, a lista diz as duas saídas:
  (a) refazer a cena (crédito + tempo) ou (b) ajustar a frase da narração / a ordem das cenas / cortar o trecho para bater
  com o que o vídeo mostra (sem custo). A narração aprovada só muda com o OK do dono, mas a opção (b) sempre é oferecida.
- **R73 O texto da cena nasce da narração, frase por frase.** Quem escreve as cenas lista, para cada frase da narração, o
  que precisa aparecer (quem está em quadro, onde, o que tem na mão) e só então escreve o texto. Contradição dentro do
  próprio texto (ex.: "EXACTLY 2 people" com 4 pessoas na ação) é erro de quem escreveu, não do Flow — o elenco é sempre
  gerado a partir de quem está na ação, nunca emendado à mão.

- **R74 Kit limpo, sempre (dono, 20/12/2026 — autorização permanente).** Peça do Kit que está ERRADA, ANTIGA (substituída
  por outra) ou DUPLICADA (dois arquivos com o mesmo código) vai para a lixeira do Drive NA HORA, sem perguntar — "se não
  usamos, ou é antiga ou está errada, era para você entender e deletar para não voltar a acontecer". Nunca renomear e
  deixar lá. Antes de apagar, ABRA as duas imagens e confira qual é a certa contra a planta (PLxx) — em 20/12 a CE08 certa
  era a MAIS ANTIGA (porta no fundo) e a mais nova estava errada (porta na parede lateral). O robô do Flow, ao achar dois
  arquivos com o mesmo código, para a cena e avisa no Painel.

## ★ Método: BÍBLIA + BLOCOS FIXOS (dono, 01/11 — "padrão descritivo e não no achômetro", modelo video-prompt-builder)
- Cada conta tem uma **Bíblia** (`scripts/prompts/biblia_conta<X>.py`): UM texto fixo para cada LUGAR (mapa do -A real), PESSOA
  (idade, rosto, roupa fixa), ROUPA A/B, OBJETO, CÂMERA do lugar e ESTADO (portão aberto/fechado).
- Cada cena é só uma linha de dados: base (abre o -A / abre outra cena / close com o fundo de outra / cópia), PLANO (geral,
  médio, close, insert), pessoas (código + roupa + ONDE), objetos, estado, AÇÃO e ação da animação. O texto do Flow é
  MONTADO pelo gerador copiando os blocos palavra por palavra — ninguém reescreve lugar/pessoa à mão.
- A câmera do close/insert/médio muda só o enquadramento; luz e paleta são sempre as do lugar.
- O gerador escreve nas notas o INVENTÁRIO MESTRE (quem/o quê aparece em quais cenas + plano de cada cena).
- Fluxo: gerador → validar_cenas.py → revisor-cenas (com as imagens reais) → Painel. Sem pular.

## ★ Ofício do prompt (dono, 03/11 — guia reel-lab.com/craft, aprovado: "pode sim")
- **R56** **Luz com fonte e lado.** Toda cena diz de onde vem a luz e de que lado da câmera ("luz da janela à
  esquerda, quente, fim de tarde"). Nunca "luz bonita"/"cinematic lighting".
- **R57** **Lugar da pessoa no quadro.** Toda pessoa tem posição no quadro (terço esquerdo/direito, primeiro plano,
  fundo). Sem isso o Flow põe no meio.
- **R58** **Nomes e coisas físicas, não adjetivos.** "Cortina amarela parada, mesa de madeira gasta" — nunca
  "ambiente aconchegante", "clima acolhedor". Adjetivo de sentimento sai do texto.
- **R59** **Grão leve de filme na montagem** (junto com a cor do episódio, ficha ShotDeck). Imagem limpa demais tem
  cara de IA. No texto de imagem não: o estilo é o ES01 ilustrado.
- **R46** **Saiu errado: gere de novo antes de reescrever.** Mesmo texto, 1 nova tentativa. Errou de novo: reescreve
  UMA vez, firme, no ponto que errou.
- **R47** **Uma mudança por correção.** Ao refazer, muda só o que errou e mantém o resto do texto igual, palavra por
  palavra — assim se sabe o que resolveu.

- **R25** **No máximo 3 pessoas descritas por cena** (reel-lab #scene, 03/11). Passou de 3, o Flow troca rosto e
  roupa entre elas. As outras ficam genéricas e sem nome ("outros alunos ao fundo, de costas"). Turma grande = 3 em
  destaque + grupo genérico.
- **R29** **Espelho não carrega a cena.** Nunca filmar dentro do espelho; se houver, fica de lado, em ângulo raso.
- **R36** **Lados repetidos a cada cena.** Depois de cada corte, o texto diz de novo quem está à esquerda/direita da
  câmera e para onde olha. A câmera fica sempre do mesmo lado da conversa (não cruzar o eixo).
- **R37** **Emoção é corpo, não rótulo.** Nada de "triste", "preocupada": "ombros caídos, olhar no chão, mãos
  apertadas no colo". (Complementa R58.)
- **R38** **Sem letreiro gerado.** O Flow erra texto escrito. Se precisar de texto, o prompt reserva um espaço limpo
  ("o terço direito fica livre, parede lisa") e o texto entra na montagem.
- **R49** **Continuidade entre cenas seguidas no MESMO lugar e ângulo** (Notícias 04, 04/11: 3 alunos e uma
  professora "somem do nada" entre S06b→S07a e S09→S10a). Quem estava na cena anterior continua na seguinte (mesmo
  lugar, roupa e rosto) ou a seguinte troca de ângulo/plano (close, insert) — nunca o mesmo ângulo com gente a menos.
- **R48** **Animação: quem sai do quadro sumiu.** Ninguém sai e volta no mesmo vídeo. O que se mexe = 1 ação e
  1 movimento por vídeo, sem redescrever o lugar (a imagem já diz). O bloco fixo de integridade (R44) continua.

- **R00** **Ordem do Reel Lab (#order), sem pular passo** — cada passo custa ~10× o anterior: 1 história numa frase →
  2 visual (ES01 + ficha) → 3 Kit → 4 explorar 3×3 → 5 imagens das cenas → 6 animação → 7 finalização.
- **R01b** **História numa frase** no topo de cada episódio (o que muda, para quem), antes do roteiro de cenas. Sem
  ela, o episódio não começa. Trava com a skill `intention-builder` (modo QUICK).
- **R13b** **Explorar antes de gerar:** cena nova ou que errou 2 vezes → primeiro UMA imagem com grade 3×3 de ângulos
  daquela cena (mesmo Kit anexado). O dono escolhe o quadro; só ele vira a imagem de verdade. Não vale para cena
  que só copia outra.
- **R64** **Finalização na montagem:** igualar a luz entre as cenas, UMA cor para o episódio inteiro, grão leve
  (R59) e som. Nunca corrigir cena por cena na cor.

## 0. Antes de tudo: família, época, personagens
- **R01** A notícia é a MESMA história de um episódio já feito? → mesma família, mesmos lugares, mesmas folhas.
  Assunto diferente → personagens NOVOS (pode reaproveitar lugar).
- **R02** Toda cena tem etiqueta de época na descrição: `[ANOS 80 · livro]`, `[HOJE · sala do AEE]`, etc.
- **R03** Cena de uma época só usa personagens daquela época. Personagem de outra época/família tem que ser
  **visualmente diferente** (cabelo, roupa, cor) — senão o dono lê como a mesma pessoa.
- **R04** Toda pessoa citada na narração (bebê, irmão, médico, avó) tem folha no Kit antes da 1ª cena.
- **R05** Idades coerentes entre si (casal, pais × filhos, hoje × antes). Folha diz idade e "sem cabelo branco /
  sem rugas fundas" quando é jovem.

## 1. Kit (nada de cena antes do Kit inteiro pronto e salvo no Drive)
- **R10** Folha de personagem = UMA pessoa, idade, altura, condição física, roupa exata, close das MÃOS da idade.
  Mesma pessoa em outra idade: anexar a folha original como identidade; muda só idade e roupa da idade.
- **R11** Lugar que se repete = MAPA FIXO contado: cada móvel com quantidade, cor e posição (parede do fundo /
  esquerda / direita), lado da porta e da janela ("NO window on the back wall"), porta SEMPRE no batente,
  nº de plantas, nº e cor de cadeiras. Rua: casa por casa.
- **R11b** No plano `-A`, porta e portão ficam **FECHADOS** (estado neutro). Só a cena que precisa abre, e diz isso no
  texto ("the gate is open, both leaves swung inward"). Erro do 01/11: o plano da fachada copiou o portão aberto da
  imagem de origem.
- **R12** Cada lugar tem UM plano fixo `CEnn` (antes `cNN-…-A`; "plano -A" neste manual = esse `CEnn`), estilo ES01 (nunca desenho limpo). Sem plano -B.
- **R13** Realismo: sala do AEE/consultório com mesa e cadeiras de ADULTO para os pais; adulto nunca em
  cadeira de criança; bebê nunca perto do fogão; turma especial pequena (≤ 2 professoras, ≤ 3 alunos).
- **R14** Estado do lugar explícito: novo/de hoje = pintura lisa; velho = gasto.
- **R15** O mapa descreve a IMAGEM -A que existe (abrir e conferir), não o que eu imaginei.
- **R16** **Ficha de OBJETO** para todo objeto que aparece em 2+ cenas (livro, berço, lamparina, brinquedo, ficha):
  `obj-NN-nome`, layout de painéis (frente, lado, trás, close, de cima com régua, detalhes, paleta) — o mesmo do
  `obj-08-portao`. A ficha descreve o objeto COMO ELE JÁ APARECE nas imagens existentes (R15 — abrir e olhar).
  ANEXAR a ficha só na cena em que o objeto ENTRA; se ele já está na imagem aberta, o texto diz "the same … already
  in <imagem>" e NÃO anexa (anexar de novo faz o Flow redesenhar/duplicar). Objeto que já existe só nas imagens
  (berço do c08-quarto-A, lamparina da n3-E13) não precisa de ficha nova. (O piloto tinha fichas; os episódios
  novos ficaram sem — dono, 31/10.)
- **R17** **Ficha de ROUPAS** (`fNN-…-roupas`) para todo personagem que aparece em DIAS diferentes: roupa A = em
  casa, B = sair (médico, rua, escola), C… se a história pedir. Cada cena diz qual (bloco `OUTFITS`) e anexa a ficha
  de roupas no lugar da folha base. Mesmo dia = mesma roupa em todas as cenas desse dia. Personagem de um dia só
  usa a roupa da folha.
- **R18** Tabela "roupa por cena" no topo das notas do episódio, para o dono conferir de uma vez.
- **R19** Cena que o dono já aprovou (imagem_ok / video_ok) NUNCA é alterada por correção em massa.
- **R26** Linha **CAMERA & COLOR** em toda cena nova, tirada das fichas ShotDeck da pasta `05-referencia cores-lentes`
  (frame size, lente, composição, luz, paleta — nunca nome de filme), escolhida por grupo de cenas (rua de dia, casa de
  noite, casa de dia, clínica, sala de hoje). Ver `scripts/prompts/n3_camera.py`.
- **R27** A linha CAMERA & COLOR nunca briga com a imagem que a cena ABRE: o tamanho do quadro, o lado e a temperatura
  da luz vêm do `-A`/cena aberta (ex.: rua do -A é sol baixo dourado da direita, não "sol duro"; corredor é perspectiva
  aberta, não "plano médio"). A ficha ShotDeck dá lente, textura e paleta; a imagem aberta manda no resto.
- **R28** Decupagem: o episódio alterna plano geral → médio → close/insert na emoção. Close barato = recorte na
  montagem (anotar nas notas do episódio: "RECORTES NA MONTAGEM"). Animação nunca faz fade para preto (é na montagem).

## 2. Cena larga (ABRIR o plano -A ou a cena anterior)
- **R20** Só NOMES DE IMAGENS QUE EXISTEM no Drive DAQUELA CONTA nos ABRIR/ANEXAR (`PE08`, `CE04`,
  `n3-E02`). Nunca apelido ("Mãe", "Professor") e nunca nome inventado de referência (`ref-layout-personagem`,
  `ref-layout-cenario`, `ref-escola-nova-p29` — erro grave repetido, dono 01/11). Formato de folha se DESCREVE no texto
  ("laid out as follows: …"), não se anexa. A imagem de estilo fica em `Kit › 01-estilo` de cada conta
  (`ES01` em todas as contas, ver R55). O verificador barra qualquer nome que não exista.
  **Existir no Drive não basta: tem que existir no FLOW daquela conta** (dono, 01/11: "vc pede para abrir no flow
  p29-portao-escola, mas isso não existe" — foi gerada no Flow da Conta A). Imagem que veio de outra conta ou de fora
  (cópia no Drive, foto, ficha ShotDeck) leva no obs o passo "SUBIR no Flow: baixar do Drive (link) → + / Enviar imagem →
  conferir o nome" ANTES do ABRIR/ANEXAR.
- **R21** Cena de lugar fixo ABRE o -A e termina com o PLACE LOCK (mapa). Nunca CRIAR o lugar de novo.
- **R22** Cada personagem citado com idade e roupa no texto ("about 38 years old", "exactly 2 years old").
- **R23** Diz onde cada pessoa está (qual cadeira, de que lado), e o que NÃO pode acontecer ("nobody on the
  children's chairs").
- **R24** Canto inferior direito vazio (avatar). Escala de adulto.
- **R24b** **Escala e direção de quem se move** (erro grave, dono 01/11, n5-S04: "os funcionários da obra parecem
  pequeninos e o portão parece de gigante… e em vez de irem para o lado da construção estão vindo para fora do
  portão"). (1) Todo lugar com portão/porta/muro em primeiro plano tem no PLACE LOCK uma linha **SCALE** com tamanho real
  MEDIDA NO `-A` REAL (onde fica a travessa em relação à altura dos olhos da câmera, onde o portão termina; ex. c04 da
  Conta B: portão de 2 m, travessa na cintura do adulto). Se o `-A` tem portão/porta fora de escala humana ("portão de
  gigante"), o erro está no `-A`: corrigir o PLANO primeiro (R43), nunca compensar no texto da cena, criança em relação ao adulto, adulto junto ao
  prédio da altura das portas; mais longe = menor só pela distância. Nunca número genérico que contradiz a imagem (R15). (2) Pessoa que anda/carrega/corre leva
  **DIREÇÃO em relação à câmera e ao destino** ("walking AWAY from the camera toward the building, seen from behind") e
  o que NÃO pode ("nobody walks toward the gate"), na imagem E na animação. Nunca "carry bricks a few steps" sem direção.

## 3. Close-up / detalhe (o erro da n3-E03)
- **R30** Close de cena que já existe: **abrir a imagem larga GERADA** e escrever `BACKGROUND EXACTLY AS IN <código>`
  descrevendo o que está atrás de CADA pessoa como aparece nela (o quê, de que lado, acima de qual ombro).
- **R31** Proibido descrever fundo por exclusão ("only the wall", "nothing behind") — dizer o que existe.
- **R32** Se dá para aproximar sem gerar (rosto, bebê no berço): copiar a imagem e usar `"recorte"` na montagem.
- **R33** Objetos repetidos (livro, ficha) ficam no MESMO lugar da cena larga ("exactly where it is in n3-E02").
- **R34** Ordem de geração: cena que ABRE outra cena (`ABRIR n3-E04`) só é gerada DEPOIS que essa outra estiver refeita
  e aprovada — senão herda o erro da antiga. O obs diz isso ("SOMENTE depois que a nova n3-E04…").
- **R35** Lado sempre do ponto de vista da CÂMERA: "camera-left / camera-right". Nunca "ombro direito dela" (pessoa de
  frente inverte o lado — erro da 1ª correção da n3-E03).

## 4. Animação (Omni 1.1 Flash, Frames, 360p)
- **R45** **Vídeo em 720p daqui para frente** (dono, 03/11): o 720p gasta ~2x crédito (720p 10 s = 15 créditos), mas uma
  conta faz ~1 episódio por semana e as 4 contas fazem 4 — a meta é 1 por semana. Piloto, Notícias 02 e Notícias 04
  terminam em 360p (já estavam quase prontos; não misturar dentro do episódio). Não usar IA de ampliar (Real-ESRGAN
  deformou e deixou com cara de desenho no teste da n5-S07a). Refazer em 720p = animar de novo a MESMA imagem.
  **Onde publica** (dono, 03/11): os episódios em 360p (Notícias 02 e Notícias 04) vão SÓ para Instagram/Facebook, no
  vertical com o vídeo 16:9 inteiro no meio e a marca em volta (nunca cortar para tela cheia). O YouTube começa com os
  episódios em 720p.
- **R40** Toda cena tem os DOIS textos (imagem e animação). Cena sem imagem nova diz de onde copiar.
- **R41** Formato: bloco fixo + CAMERA (uma só, parada ou push-in 2–4%) + ACTION (início → ação → pose final) +
  ACTING (1–2 sinais físicos) + LIGHT + INTEGRITY (rosto, 5 dedos, objetos que NÃO se mexem).
- **R42** Nada de pan, ninguém atravessa porta/portão/objeto, porta/portão parados salvo se a cena é abrir.
- **R43** Problema que já está na IMAGEM não se conserta na animação: refazer a imagem primeiro.
- **R44** Animação sempre trava IDADE, rosto, cor e penteado do cabelo e óculos de cada pessoa do 1º ao último quadro
  (n5-S05, 02/11: a educadora ficou de cabelo branco no fim). E nunca pede objeto que não está na imagem (n5-S08a: o
  texto pedia ursinho que a imagem não tinha e ele apareceu do nada) — a ação usa só o que já está no 1º quadro.

- **R46 (25/11/2026 — aprendido do projeto flow-mcp, que testou o Google Flow gastando crédito; o Painel confere
  sozinho com o "Conferidor de cenas")**:
  - **Uma ação com começo e fim** por clipe (um gesto, um passo, um olhar). Ação contínua ("keeps", "continues",
    "round and round") faz o boneco repetir gesto à toa o clipe inteiro.
  - **O vídeo estraga:** objeto jogado, pego ou quicando (bola!), coisa passando de mão em mão, muitas peças
    pequenas se mexendo (confete, faísca, respingo), multidão reagindo, veículo fazendo curva, escrita. Nessas cenas:
    imagem parada ("NÃO GERAR vídeo") ou ação simples com o objeto já na mão.
  - **Não nomear o que NÃO quer** no texto de animação: "she is never holding the phone" pôs um celular na cena. Em
    vez de "no smoke, no steam", descrever o que existe: "only the puppets of the action move; every object stays
    still; the air is clear and calm".
  - **Mudança de lugar com tempo marcado no meio do clipe** ("at 5 s the street opens") volta como corte seco.
  - **Uma câmera só por clipe** (dois movimentos brigam).
  - **Conferir o vídeo no MEIO do movimento**, não só no 1º e no último quadro: a deformação acontece no meio
    (folha de quadros a 8 por segundo no revisor).
  - **Clipe gerado que não apareceu no Drive:** ele já foi pago e está no projeto do Flow. Baixar de lá, nunca gerar
    de novo (o robô já procura o vídeo sem nome antes de gastar).
  - **Junção invisível entre dois clipes (abertura/encerramento):** o último quadro do clipe A vira a imagem de INÍCIO
    do clipe B (o Claude tira o quadro com ffmpeg e põe no Drive). Para câmera em volta: "The camera orbits a full 360
    degrees around the subject at constant height while the subject stays frozen in place". Para transformar uma
    imagem na outra (início + fim): "The first frame transforms smoothly and continuously into the final frame,
    camera static". Logo no fim do episódio: "The elements of the scene break apart, swirl together and assemble into
    the logo shown in the final frame".

- **R47 (dono, 25/11/2026 — "isso tem que ser regra"): personagem NOVO (gente ou bicho) só entra em cena depois da
  folha de altura com porta (PExxS) no Kit.** A Dona Sônia saiu sentada maior que a porta e o Faísca maior que a janela
  porque o Claude criou as fichas PE19–PE22 sem a PExxS. Agora: ficha nova = ficha grande (PExx) + folha PExxS feita
  pelo `scripts/folha_altura/montar.py` (gente: em pé e sentada no banco) ou `cao.py` (bicho, ao lado do Davi), salva em
  03-cenarios. Toda cena anexa PExx + PExxS. O Conferidor do Painel BARRA a cena que anexa PExx sem a PExxS.
  Medidas: adulto em pé 65% da porta, sentado 50%; criança de 7–8 em pé ~46–50%, sentada ~35–38%; Faísca 22% (orelha).

- **R48 (25/11/2026, rp3-E022 recusada várias vezes — "Esta geração talvez viole nossas políticas"):** o texto da CENA
  nunca junta "caricature" com cor de pele. A cor de pele vem da ficha anexada; o texto diz só cabelo, roupa e
  acessório, e o estilo é "Handmade stop-motion film still". O Conferidor do Painel barra a cena que juntar os dois.

- **R49 (dono, 28/11/2026 — "este muro só de um ângulo já está me incomodando… é o que dá vida ao vídeo e à câmera"):**
  - **Lugar grande tem 3–4 ângulos no Kit e as cenas se revezam entre eles** (nunca o mesmo ângulo em cenas seguidas):
    sala de aula CE06-N (do fundo, de frente para o quadro) / CE06-NF (da frente, rostos) / CE06-NL (das janelas);
    sala de recursos CE08 / CE08-G / CE08-H / CE08-I / CE08-J; pátio por DENTRO da quadra CE02-QA / CE02-QB / CE02-QC
    (o CE02-M, do muro, só para a cena de chegada).
  - **Sala de aula:** carteiras em fileiras (≈ 20), TODAS de frente para o quadro; aluno nunca de costas para o quadro, nunca
    sentado de lado na carteira (só se o dono pedir); todas as crianças do mesmo tamanho.

## 5. Arquivos e nomes
- **R55** **Códigos por categoria** (dono, 02/11: "um cód para cada coisa ... fica fácil de saber quando está em um
  lugar errado"). Nome do arquivo = código, igual no Drive e no Flow da conta: `AV01…` avatar (00-avatar-narrador),
  `ES01` estilo (01-estilo), `PE04` personagem e `PE04-R` roupas (02-personagens), `CE03` plano fixo do lugar e
  `CE03-F` folha-base (03-cenarios), `OB15` objeto (04-objetos), `CL01…` cores e lentes (05-referencia cores-lentes).
  Cenas: `n5-S08b`, `n3-E04`. Código fora da pasta da sua categoria = lugar errado; o que não tem código = lixo.
  O número é por conta (PE01 da Conta A é outra pessoa que PE01 da Conta B). Os textos citam o código, e a
  descrição da pessoa vem no próprio texto ("THE LITTLE BOY (PE04): …").
- **R50** Refazer = apagar o errado e salvar o novo com o MESMO nome. Nunca -v2, nunca "renomear a antiga".
- **R51** Cada item diz onde salvar (conta › pasta) com o nome = código.
- **R53** A linha de instrução da cena (obs) é CURTA e só diz o que o dono faz (dono, 02/11: "só o que é para ser
  feito"): `ABRIR x · ANEXAR y + z`, `CRIAR (Imagem · 16:9) · ANEXAR …`, `NÃO GERAR IMAGEM · copiar x · animar`, e
  `(SOMENTE depois de x)` quando depende. Nada de explicação, motivo, recorte de montagem ou "salvar como" (o Painel já
  mostra onde salvar).
- **R54** Criança em cena (o Flow bloqueia "conteúdo prejudicial a menores", dono 02/11, n5-S08a): nunca
  "malnutrition", "very thin", "thin legs", "barefoot" com camisola, criança deitada sem roupa dita. Dizer o
  cuidado ("rests peacefully, tucked under the sheet up to his chest, calm and safe"), roupa completa (pijama de manga
  longa) e adulto ao lado de forma cuidadora. Se bloquear: trocar as palavras de corpo/doença por cuidado e roupa. Bloqueou de novo com criança DEITADA sozinha na
  cama + "cerebral palsy": criança SENTADA, segurando um brinquedo, olhando a janela; sem nome de doença no texto.
  **Animação também é bloqueada** (dono, 02/11, n5-S08a): com criança deitada ou em cama de hospital, o texto do VÍDEO
  não descreve corpo, rosto nem gesto da criança (piscar, virar a cabeça, mãos, peito). Só movimento do AMBIENTE:
  cortina, luz, poeira no sol; "everything else stays calm and still".
  **Animação de cena com criança (deitada, hospital, cuidado) — o que o Flow aceita** (dono via ChatGPT, 02/11, n5-S08a
  e n5-S08b; os meus textos foram recusados 4 vezes). Meus ERROS: texto longo; citar qualquer pessoa (até o adulto:
  "the man in the white coat turns a page" foi recusado); dizer o lugar ("hospital", "bed", "room"); lista de
  proibições ("Do not…", "No…", "nobody grows older", faces, hands, age); bloco fixo de integridade. O que PASSA:
  UM parágrafo curto (~70 palavras), "peaceful interior scene" sem dizer que lugar é, ZERO pessoas, só cortina + luz
  + partículas, frases suaves e positivas, "The camera stays fixed", termina em "ending in a peaceful still frame".
  Texto exato em `scripts/prompts/anim_ambiente.txt` — usar como está, sem acrescentar o bloco fixo. Só se esse
  também falhar: sem vídeo no Flow (`sem_video_flow`) e zoom lento na montagem.
- **R52** Quando o dono avisa que uma cena saiu errada (dono, 01/11: "é só excluir a errada e colocar em refazer que o
  restante eu faço"): Claude (1) olha a imagem no Drive para confirmar que é a errada, (2) manda o arquivo errado para a
  lixeira do Drive (imagem e vídeo daquela cena), (3) põe a cena em **refazer** no Painel, (4) corrige o texto se o erro
  for de texto (revisor + verificador antes de gravar). Resposta ao dono em UMA linha: "apagada e em refazer".

## 6. Montagem e publicação (resumo — detalhes em `ROTEIRO_MONTAGEM_EPISODIO.md`)
- **R60** Duração do clipe pela trilha de VÍDEO; corte do fim com `-ss/-t` antes do `-i`; conferir brilho dos últimos 5 s.
- **R61** Saída do avatar começa no último quadro real da fala; conferir a troca quadro a quadro.
- **R62** Vídeo e capa passam pela aprovação do dono no Painel antes do YouTube.
- **R63** Capa e qualquer peça gráfica: skill `designer-recursos-cognitivos` (azul 80%, verde-água, Goodly, ícone).
- **R65** (08/11/2026, n8-E06/E07 recusadas pelo Flow: "política de menor") Cena com menor: nenhum adulto encosta, segura, puxa, se inclina ou estende a mão para ele; o menor de rosto calmo. Escrever em frase POSITIVA o espaço entre as pessoas e as mãos junto ao próprio corpo — nunca negar palavras de choro, lágrima ou toque (a palavra negada ainda dispara o filtro) e não citar idade no INTEGRITY. Na animação, só o adulto se mexe, ou o menor num gesto neutro mínimo. Imagem com menor em sofrimento ou contido fisicamente = refazer a IMAGEM antes do vídeo.
- **R66** (10/11/2026, n2-E11: mesa das crianças saiu retangular, na E07/CE04 é quadrada; uma cadeira saiu azul) Close/insert com CRIAR não vê o lugar inteiro: todo móvel ou objeto do lugar que aparece no quadro leva o FORMATO, o tamanho, o material e a cor escritos (ex.: "TABLE LOCK: the SAME small low SQUARE table… 60 × 60 cm, light honey wood"), iguais em todas as cenas, e o PLACE LOCK do lugar diz o formato de cada mesa. O revisor confere o formato/cor de cada móvel citado contra a imagem do lugar e da cena anterior.
- **R67** (12/11/2026, n2-E10 "o garoto saiu flutuando junto com a classe" e n2-E18 "a bola duplica de tamanho") Animação: pessoa pequena no fundo nunca recebe ação só de olhos (o Flow aproxima a pessoa para mostrar) — gesto mínimo de cabeça + INTEGRITY prendendo onde ela está, o tamanho e a distância da câmera; objeto na mão nunca "levanta/mostra" (vira arremesso) — o objeto fica nas mãos, com tamanho físico escrito ("do tamanho de uma laranja").

---

## Checklist por cena (o especialista preenche antes de liberar)
| # | Pergunta | Regra |
|---|---|---|
| 1 | A etiqueta de época está na descrição e os personagens são dessa época? | R02 R03 |
| 2 | Todo código do ABRIR/ANEXAR existe no Drive? | R20 |
| 3 | Lugar fixo: abre o -A e tem PLACE LOCK? | R21 |
| 4 | Cada pessoa tem idade e roupa no texto, e lugar exato na cena? A roupa é a do dia (A casa / B sair)? | R17 R22 R23 |
| 4b | Todo objeto que se repete anexa a ficha obj-NN? | R16 |
| 5 | Close: abri a imagem larga e o fundo de cada pessoa está descrito como NELA (lado pela câmera)? | R30 R31 R33 R35 |
| 5b | A cena que ela abre já foi refeita/aprovada? | R34 |
| 6 | O que o texto afirma sobre a imagem aberta bate com a imagem (olhei)? | R15 R30 |
| 7 | Tem os dois textos, animação no formato, sem pan, sem atravessar? | R40 R41 R42 |
| 8 | Diz onde salvar com o mesmo nome? | R50 R51 |
| 9 | Luz com fonte e lado, pessoa com lugar no quadro, sem adjetivo de sentimento? Refazer mudou só o que errou? | R56 R57 R58 R46 R47 |
| 0 | O episódio tem a frase da história? Cena nova/difícil passou pela grade 3×3? | R01b R13b |
| 10b | Cena seguinte no mesmo lugar e ângulo mantém as mesmas pessoas (ou muda o plano)? | R49 |
| 10 | No máximo 3 pessoas descritas, lados ditos de novo, emoção em corpo, sem letreiro, ninguém sai e volta? | R25 R36 R37 R38 R48 |

## R50 — Pátio da escola SEM muro (dono, 29/11/2026)
"Esta merda deste muro só está dando erro… retira de todas as cenas, fui claro." O pátio é ABERTO: as pedras do chão
seguem até a rua, sem murinho, cerca, grade nem pilares. Base do pátio = CE02-QC (a CE02-QA foi descartada em 30/11: gol solto no meio) — CE02 é MAQUETE (bloco solto, nada em volta), proibida. CE02-M e
CE02-Mbase (com muro) estão proibidas no Conferidor. Tomé fica "na beira do pátio, do lado da rua".

## R51 — Nunca maquete: lugar sempre de verdade (dono, 29/11/2026)
"Disse para não usar cenas com maquete… precisa ter casa em volta e não um nada… resolva na raiz." Raiz: um lugar do Kit
feito a partir de maquete (CE27 → CE39, CE02) passa a maquete para TODAS as cenas que abrem nele. Regras:
- todo lugar novo do Kit (CExx) leva no texto "A REAL place, never a model or maquette: … houses all around fill the
  background edge to edge — no empty ground, no curved ground, no sky at ground level, no model base" — o Conferidor
  barra o que não tiver;
- proibidos como base: CE02 (use CE02-QS), CE27, CE02-M/CE02-Mbase (muro), CE35-M;
- toda rodada de imagens passa pela folha de revisão (contato de todas as cenas) antes de virar vídeo.

## R52 — Mapa fixo do pátio (dono, 29/11/2026)
"Cada cena a rede do gol está em um lugar diferente." Toda cena e todo ângulo do pátio (CE02-Q*) levam o bloco
"FIXED LAYOUT OF THIS COURTYARD": casa baixa com varal à esquerda, UM bebedouro verde na parede dela, o gol encostado na
mesma parede logo à ESQUERDA do bebedouro; à direita a árvore com banco redondo na frente do prédio com duas portas azuis.
O Conferidor barra cena no pátio sem o bloco.

## R53 — Pátio SEM trave (dono, 30/11/2026)
A trave mudava de lugar em toda imagem (rp2-E011b, várias vezes). A trave saiu do pátio: toda cena no pátio abre na
CE02-QS (CE02-QC sem a trave) e o texto diz "NO football goal anywhere". Os ângulos com trave (CE02-QA…QG) não são base de cena.

## R54 — Cor da pele e nariz comprido sempre escritos (dono, 30/11/2026)
"O Flow gera o personagem moreno mais claro quando não está próximo… e faz nariz pequeno." Personagem moreno ou negro
leva SEMPRE a cor da pele no texto (Léo, Regina, Sônia, a menina quieta = dark-brown; Helena, Tomé = medium-brown;
Benedita = brown; Marta, Rogério, Padre Antônio = light-brown), e todo personagem leva o nariz COMPRIDO de argila caindo sobre
a boca. O Painel acrescenta isso sozinho em todo texto de imagem e de vídeo (painel/aparencia_rp.py) e tira a palavra
"caricature" (com cor de pele o Flow recusa — R48).

## R55 — Objeto repetido tem ficha no Kit (dono, 30/11/2026)
"Se for usar um objeto em mais de uma cena tem que gerar uma imagem para o Kit — a bola já tem 4 modelos diferentes."
Fichas OB01 bola vermelha · OB02 vassoura-rodo do Léo · OB03 carrinho verde do Davi · OB04 cartão desenhado do Davi ·
OB05 carta do Rogério · OB06 bilhete · OB07 mala · OB08 caderno marrom da Helena (painel/objetos_rp.py). Toda cena que cita o
objeto ANEXA a ficha e leva o bloco "OBJECT OBxx". O Conferidor barra cena sem a ficha. Objeto novo que vai se repetir: ficha
no Kit ANTES da primeira cena.

## R56 — Sala de aula: quadro visível, alunos de frente para ele (dono, 01/12/2026)
Base da sala de aula = CE06-N (quadro verde na parede do fundo, carteiras viradas para ele). CE06-NF e CE06-NQ não mostram o
quadro e os alunos saem de costas para ele — proibidas no Conferidor. Lugar novo do Kit: o Claude OLHA a imagem antes de
mandar o dono aprovar.

## R57 — Capa do episódio nas cores da marca (dono, 01/12/2026)
Capa 1280x720: painel azul #2B4872 (degradê leve até #3E69B7) com borda diagonal e filete verde-água #56CAC9; título em
Goodly Bold branco com a palavra-chave em verde-água; selo "A RUA DE PEDRA · EP N" em verde-água; logo horizontal para fundo azul
embaixo; quadro forte do episódio à direita. Modelo: capas/capa_ep01.png.

## R58 — A casa do Léo é a CE39 e nunca muda (dono, 01/12/2026)
A casa amarela do Léo/Dona Sônia fica na CURVA da rua de pedra que SOBE o morro, com os degraus de pedra na porta, o banco
ao lado e a janela da máquina de costura. Toda cena da casa abre na CE39 e leva o bloco "LÉO'S HOUSE". (A CE39-R, rua reta,
foi um erro do Claude e foi apagada.)

## R59 — Montagem: frase × imagem conferida antes de entregar (dono, 01/12/2026)
"Tem muitos erros… vc tem que fazer as coisas terem sentido… vc disse que tem um revisor, pelo jeito não tem."
1. **Nenhuma cena congelada:** a montagem divide cada trecho da narração em pedaços de no máximo 6 s e alterna as cenas do
   trecho; se alguma cena ficar mais de 8 s na tela a montagem PARA com erro (montar_episodio.py). Cena "sem vídeo" só para
   lugar sem gente (abertura de cena).
2. **Folha de conferência obrigatória:** toda montagem gera `folha/paginaNN.jpg` (cada frase + os quadros que tocam junto).
   O Claude olha TODAS as páginas e roda o agente **revisor-montagem** com a folha e a narração. Só sobe para o Drive com o
   revisor APROVADO — e a resposta ao dono diz que o revisor aprovou (ou lista o que ficou).
3. **A imagem manda, não a descrição:** a narração é conferida contra o que a IMAGEM mostra (quem está, onde, objeto), nunca
   contra o texto da cena. Imagem que não bate = refazer a imagem (grátis) antes de montar.
4. **Mesmo momento = mesma imagem de partida:** cenas seguidas do mesmo momento (mesma sala, mesma conversa) abrem na imagem
   APROVADA da cena anterior (ABRIR rp2-Exxx · EDITAR "mantenha tudo, mude só…") — a turma não muda de lugar, a avó não
   vira outra pessoa, a árvore não some.
5. **Personagem falando = o outro também aparece:** se a narração diz que duas pessoas conversam/estão juntas, as duas
   aparecem; "do lado" = a pessoa do lado está na imagem.

## R60 — Sala de aula organizada: turma fixa + sala-mestre (dono, 02/12/2026)
"Tem que ter ficha de todos os alunos que vão aparecer… a sala muda toda hora a quantidade de classes, os alunos sempre
diferentes, roupa muda, aluno vira a cabeça para trás." Regras:
- **Ficha da turma** (PE23 = turma do Davi): os 10 colegas, sempre os mesmos, mesma roupa no episódio inteiro.
- **Sala-mestre** (CE06-T): 6 carteiras duplas em 3 fileiras, cada aluno SEMPRE no mesmo lugar (Davi na fileira do meio,
  lado da janela, com o lugar do Tomé ao lado), Regina no quadro. Todo plano de sala = ABRIR CE06-T · EDITAR "mantenha tudo,
  mude só…"; close = CRIAR com CE06-T anexado.
- **Figurino da sala no Ep02:** Davi suéter mostarda, Tomé suéter listrado azul e branco, Regina cardigã verde-musgo.
- **Vídeo de sala:** os outros alunos ficam parados olhando o quadro; ninguém vira a cabeça para trás.
- Turma nova (Ep03, turma do Léo) = ficha de turma + sala-mestre próprias ANTES da primeira cena.

## R61 — Cada cena num ângulo do lugar; nunca todas no mesmo cenário (dono, 07/12/2026)
- Dono: "no campo de futebol tem interação com vários personagens simulando que cada um estava em um lugar diferente da quadra,
  porém vc add todas as cenas exatamente no mesmo cenário, isso nunca era para acontecer… pegar ângulos diferentes sempre que
  der, mesmo que para isso tenha que criar outros ângulos de cenários".
- Antes de mandar as cenas de um episódio: conte as cenas por lugar. Lugar com mais de 3 cenas tem que usar 2 ou mais ângulos
  do Kit (ex.: pátio CE02-QS / QT / QU; sala de recursos CE08 / G / H / I / J; estação CE40 / A / B). Cenas seguidas no mesmo
  lugar trocam de ângulo; personagem que "está do outro lado" ganha o ângulo de onde ele está (contraplano).
- Falta ângulo → cria no Kit ("A NEW photograph of the SAME place… from a DIFFERENT camera position", ANEXAR o lugar-base,
  "A REAL place, never a model or maquette…") ANTES das cenas; as cenas esperam a ficha ser aprovada.
- Plano aberto (ABRIR · EDITAR) só em ângulo que mostra o lugar inteiro; close (CRIAR) pode usar qualquer ângulo.
- Ângulo que mostra o lugar de outro lado precisa do mapa do lugar dito sem "esquerda/direita" (ex.: pátio CE02-QT/QU).

## R62 — Toda cena vira vídeo e todo vídeo entra na montagem (dono, 07/12/2026)
- Dono: "vc manda eu gerar vários vídeos e não usa todos… muita imagem parada… se tem vídeo usa o vídeo, simples assim".
- Cena SEM gente também ganha vídeo (fumaça, cortina, luz andando, poeira na luz, folhas) — nada de "NÃO GERAR vídeo: imagem
  parada com zoom". Proibido vento/brisa (regra antiga): o movimento vem da luz, da fumaça, da cortina já aberta.
- `montar_episodio.py` PARA se algum vídeo de cena do Drive ficar fora da montagem (fora a abertura E9xx). Só fica de fora o
  que estiver em `ep['descartados']` com o motivo, e o motivo é dito ao dono na entrega. Cena com vídeo usada como imagem
  (`como_imagem`) também é avisada.

## R63 — Vídeo de plano aberto nunca vira close (dono, 08/12/2026)
- Dono: "já é o 4º vídeo que perco por causa da porra do nariz". Causa vista quadro a quadro (rp3-E105/E110/E112): a imagem
  de início era plano ABERTO e a animação mandava "push-in… ending in a close-up of her face" — o Flow inventa o rosto de
  perto com nariz de gente e a pessoa cresce.
- Regra: só faz close no vídeo quem já começa em close. Plano aberto/médio = câmera chega no máximo 15% mais perto. O Painel
  troca a CAMERA sozinho na entrega ao robô (painel/aparencia_rp.py) e descreve o nariz da ficha também no vídeo.
- Close de rosto = cena própria com imagem em close (CRIAR), nunca zoom de um plano aberto.

## R64 — Todo objeto novo de cena nasce no Kit (dono, 13/12/2026)
"Se for criar algum objeto para adicionar numa cena, tem que fazer o modelo no Kit — isso é regra." Exemplo: o abajur da sala
de recursos saiu de dois jeitos. Antes de qualquer cena com um objeto novo, cria a ficha OBxx (objetos_rp.py + item no Kit) e
anexa em toda cena que o usa. Fichas atuais da sala de recursos: OB11 mesa NOVA de atendimento (retangular de madeira, painel na frente tapando as pernas da professora, 1 cadeira do lado dela e 2 do outro; lugar fixo na
frente à esquerda — a "compra da mesa nova" entra na história do Ep05), OB12 abajur único (o da rp4-E053), OB10 envelope com
tamanho medido pela mão (do tamanho do rosto de quem segura, nunca maior). Sala com a mesa nova: CE08-M, CE08-MA, CE08-MB, CE08-MC.
Do Ep05 em diante a sala de recursos usa só CE08-M*.

## R65 — A porta da folha de altura é só régua (dono, 13/12/2026)
As folhas PExxS tinham porta com vidro e o Flow copiava para a sala de recursos (portas com e sem vidro). As 21 folhas foram
refeitas com porta inteira de madeira, e o Painel avisa na entrega que a porta da folha nunca entra na cena.

## R66 — Vídeo: o rosto não vira de perfil e o nariz não é descrito (dono, 13/12/2026 — "nariz enorme")
De perfil o Flow estica o nariz (Pinóquio) — rp4-E006/E063/E080/E083. No texto de vídeo: nada de "nariz comprido/cenoura";
a cabeça só acena ou inclina um pouco, nunca vira de lado; ação de "olhar para cima/para o lado" vira olhar com os olhos.

## Planta a lápis de cada lugar (dono, 14/12/2026 — OBRIGATÓRIO em "A Rua de Pedra")
Cada lugar tem uma planta baixa fixa desenhada a lápis (`docs/episodio-ilustrado/plantas/PLxx.png`, gerada por
`plantas/lugares.py`, no Drive na pasta do Kit com o mesmo nome). PLxx = o número do CExx (PL06 serve CE06 e CE07;
PL08 é a sala de recursos NOVA — CE08-M; a sala antiga CE08-H não usa).
- Toda cena de imagem num lugar com planta põe o **PLxx por ÚLTIMO no ANEXAR** e termina o texto com a frase
  "The LAST attached image is a pencil floor plan of this place seen from above … never draw pencil lines, paper,
  labels or the plan itself in the picture."
- A planta MANDA: se a cena pede um móvel/porta num lugar diferente da planta, a cena está errada.
- Mudou algo de lugar de verdade (reforma)? Muda primeiro em `plantas/lugares.py`, gera de novo e sobe o PNG.

## Peças da cena — conferir ANTES de escrever (dono, 14/12/2026)
rp3-E043: a professora tirou a bola de uma GAVETA numa sala que não tinha móvel com gaveta — "erro gravíssimo de cena".
Antes de escrever as cenas de um episódio:
1. Liste cada peça que a ação de cada cena usa (móvel, objeto que alguém pega, abre, senta, guarda).
2. Confira na planta do lugar (`plantas/lugares.py`) e nas fichas do Kit (OBxx) se ela existe.
3. Não existe → **diga ao dono: "precisa fazer a peça X e pôr no cenário Y"**, crie a ficha OBxx no Kit, ponha a peça
   na planta do lugar (gere e suba o PLxx de novo) e anexe a ficha nas cenas. A cena só gera depois da peça pronta.
4. **A peça nova entra pela HISTÓRIA** (dono, 14/12: "estamos criando uma série… se vai usar um móvel com gaveta que não
   tem, faz uma cena comprando o móvel, simples assim"): no mesmo episódio, ANTES da cena que usa a peça, uma cena
   mostra ela chegando — alguém compra, ganha, conserta, constrói ou a escola recebe — com uma linha de narração.
   O mundo da série cresce assim, episódio a episódio; nada aparece do nada.
O conferidor do Painel barra a cena com a regra "falta fazer a peça" (painel/inventario_lugares.py) — ao criar a peça,
acrescente-a ao inventário daquela planta lá também.

## Guarda-roupa — roupa NOVA a cada episódio (dono, 14/12/2026)
"Já vamos montar 5 episódios e a maioria dos personagens não troca de roupa, isso não pode acontecer."
- As roupas de cada episódio ficam em `scripts/guarda_roupa.py` (ROUPAS[ep]); o bloco "WARDROBE — EPISODE N" das cenas sai de `bloco(N)`. Nunca copiar o bloco do episódio anterior.
- Nenhum personagem repete a roupa dos 2 episódios anteriores (`python3 scripts/guarda_roupa.py N` mostra "repetidas: []").
- Ficam sempre (marca, não roupa): óculos redondos e lenço verde-água da Helena, fita métrica da Sônia, colar de contas da Regina, macacão do Rogério na oficina (a camisa muda).
- Episódio com vários dias pode trocar de roupa no dia seguinte; nunca no meio do mesmo dia.

## R67 — Continuidade entre cenas vizinhas: quem está fica, o que muda é dito (dono, 14/12/2026 — "aprenda com os erros")
O revisor da montagem do Ep04 reprovou 13 cenas pelos MESMOS tipos de erro. Antes de escrever o texto de uma cena, leia a
cena ANTERIOR e a PRÓXIMA do mesmo lugar e confira cada item. Vale para quem escreve e para o revisor-cenas (bloqueia).
1. **Ninguém some no corte.** Quem estava na cena anterior do mesmo lugar e ângulo continua no quadro, no mesmo lugar
   (Ep04: a Rosa sumia do sofá no E017, da rua no E023, da mesa no E065, do lado da Sônia no E092; a Rosa e a Helena
   sumiam da plataforma no E006). Para tirar alguém, o texto diz para onde a pessoa foi, ou o plano fecha em outra pessoa.
2. **Quem chegou fica.** Personagem ou bicho que entra numa cena (Léo e Faísca no E006/E007) está nas cenas seguintes da
   mesma conversa (E008–E011), mesmo calado, até o texto dizer que saiu.
3. **A pessoa não troca de lado.** No mesmo ângulo, quem estava na porta não aparece no quadro-negro no corte seguinte
   (Regina, E029→E030). Mudou de lugar: uma cena mostra o caminho.
4. **Roupa igual o episódio inteiro.** Cada cena repete a roupa do guarda-roupa do episódio para TODA pessoa do elenco,
   inclusive nas mãos que aparecem sozinhas (manga vermelha no lugar do suéter amarelo do Davi, E044; Tomé de suéter liso, E042).
5. **O texto não contradiz a narração.** Antes de enviar, leia a fala narrada daquela cena:
   - objeto que a narração tira (a mala "ficou em casa", E027/E037) é proibido por escrito no texto, sem usar a palavra do objeto;
   - número, palavra ou conta que a narração fala é o que aparece escrito (quadro com "2+3=5" quando a pergunta é "7 + 5", E033);
   - gesto narrado é o gesto desenhado ("sinal com a mão", e não um aro, E042);
   - "de mãos dadas" na narração = de mãos dadas no texto.
6. **Mesma conversa, mesmo lugar e mesma mesa.** Cenas seguidas da mesma conversa usam a MESMA imagem de lugar (ou um
   ângulo do Kit que mostre a mesma mesa). Nunca outro ângulo com móvel diferente (mesa redonda virou retangular, E071;
   paredes brancas no lugar da sala amarela, E093).
7. **Veículo e lugar certos.** "Subir na Maria-Fumaça" = cabine da locomotiva preta e vermelha, nunca o vagão de
   passageiros azul (E083). O texto nomeia a peça e diz o que ela NÃO é.
8. **Cena seguinte em outro lugar?** Se a narração não diz que mudou de lugar, a cena fica no mesmo lugar da anterior
   (E083 pulava da oficina para a plataforma).

## R68 — Montagem: texto na tela no segundo certo (dono, 14/12/2026)
- **Cartão de nome** só entra com a pessoa visível na imagem. O bloco 0 da cena pode ser só efeito sonoro: conferir o
  segundo no quadro, não só o número do bloco (o cartão "Rosa" caiu sobre a estação vazia, Ep04).
- **Frase em destaque** entra junto com a fala (não depois), sai antes do corte da cena e é legível: letra grande, creme
  sobre faixa azul, nunca azul-claro sobre fundo claro.
- **Título do episódio** termina no corte da cena em que entra; nunca cai sobre a cena seguinte.
- **Fim do vídeo:** fade de ~1 s na imagem e no som, nunca corte seco.
- **Cena com gente sumindo e sem crédito para refazer:** recorte fechado em quem ficou (`recortes`), olhando o quadro.
