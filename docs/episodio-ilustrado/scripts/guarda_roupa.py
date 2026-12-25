"""Guarda-roupa de "A Rua de Pedra" — uma roupa NOVA por episódio para cada personagem.

14/12/2026, dono: "já vamos montar 5 episódios e a maioria dos personagens não troca de roupa, isso não pode acontecer".
Ep03 e Ep04 repetiram quase tudo (Léo de moletom vermelho, Helena de cardigã azul-marinho, Tomé listrado, Sônia igual à
ficha) e o Ep05 copiava o Ep04.

Regras:
- Cada episódio tem o seu bloco WARDROBE, e nenhum personagem repete a roupa dos 2 episódios anteriores.
- Ficam sempre (marca do personagem, não é roupa): óculos redondos e lenço verde-água da Helena; fita métrica amarela da
  Sônia; as tranças com fita BRANCA da Rosa (a narração do Ep05 cita a fita branca); colar de contas da Regina; macacão de trabalho do Rogério na oficina (só a camisa por baixo muda).
- Episódio com mais de um dia pode trocar a roupa no dia seguinte (bloco DIA 2), nunca no meio da mesma cena/dia.
- O texto termina com "Do NOT copy the clothes from the character sheets" — a ficha dá o rosto, não a roupa.

Uso: from guarda_roupa import bloco; bloco(5)  → texto pronto para o campo imagem das cenas.
"""

ROUPAS = {
    3: {"Léo": "a RED knitted hoodie, worn blue jeans and old white canvas sneakers",
        "Davi": "a moss-green knitted sweater and brown shorts",
        "Tomé": "a blue-and-white striped knitted sweater, grey shorts and sandals",
        "Prof. Helena": "a navy-blue knitted cardigan over a cream blouse",
        "Prof. Regina": "a mustard-yellow cardigan",
        "Rogério": "dark-blue work overalls stained with black grease over a grey shirt",
        "Marta": "a grey knitted cardigan over a navy top, a cream apron and a brown skirt",
        "Caio": "an orange knitted sweater"},
    4: {"Rosa": "a blue knitted dress with a white collar, white socks and small brown shoes, two braids with white ribbons",
        "Léo": "a RED knitted hoodie and worn blue jeans",
        "Davi": "a mustard-yellow knitted sweater and brown shorts",
        "Tomé": "a blue-and-white striped knitted sweater and grey shorts",
        "Prof. Helena": "a navy-blue knitted cardigan over a cream blouse",
        "Prof. Regina": "a moss-green knitted cardigan over a cream blouse",
        "Rogério": "dark-blue work overalls stained with black grease over a grey shirt"},
    5: {"Davi": "a sky-blue knitted polo shirt with a white collar and khaki shorts",
        "Léo": "a dark-green knitted zip jacket over a white t-shirt and grey trousers",
        "Tomé": "a brown knitted vest over a cream shirt and navy-blue shorts",
        "Rosa": "a red knitted pinafore dress over a white blouse and white socks",
        "Prof. Helena": "a terracotta-orange knitted cardigan over a white blouse and a long brown skirt",
        "Prof. Regina": "a plum-purple knitted cardigan over a cream blouse",
        "Rogério": "dark-blue work overalls over a red-and-black checked flannel shirt (away from the workshop: the flannel shirt with jeans)",
        "Marta": "a rose-pink knitted cardigan over a navy top and a brown skirt",
        "Caio": "a teal knitted sweater and jeans",
        "Dona Sônia": "a mustard-yellow headscarf and a green knitted cardigan over a small-flowered dress"},
    # 19/12/2026 — Ep06 "A mãe da Rosa": a mesma roupa o episódio inteiro (R67), do sábado da chegada ao sábado seguinte
    6: {"Rosa": "a yellow knitted dress with a cream knitted cardigan, white socks and small brown shoes",
        "Léo": "an orange knitted sweater and brown corduroy trousers",
        "Prof. Helena": "a mustard-yellow knitted cardigan over a light-blue blouse and a long grey skirt",
        "Dona Sônia": "a sky-blue headscarf and a brown knitted cardigan over a small-checked cream dress",
        "Rogério": "dark-blue work overalls stained with black grease up to the elbows over a mustard-yellow shirt",
        "Lúcia": "a wine-red knitted wool coat over a cream blouse, a long grey skirt and brown low boots"},
    # 25/12/2026 — Ep07 "Os sete degraus": do 1º dia do ano ao domingo de Reis (a noite da virada, E001–E016, continua com a roupa
    # do Ep06 — é a mesma festa). Bento, Neide e o Padre usam a roupa da própria ficha.
    7: {"Ícaro": "a mustard-yellow knitted polo shirt and grey corduroy trousers",
        "Léo": "a yellow-and-navy knitted football-style jersey and navy shorts",
        "Caio": "a red knitted sweater and jeans",
        "Davi": "a green-and-white striped knitted t-shirt and brown shorts",
        "Rosa": "a pale-pink knitted dress with a white knitted cardigan, white socks and small brown shoes",
        "Alice": "a lilac knitted sweater and a grey skirt", "Kenji": "a navy-and-white striped knitted sweater and khaki trousers",
        "Clara": "a red knitted cardigan over a white dress", "Téo": "a green knitted t-shirt and brown shorts",
        "Prof. Helena": "a plum-purple knitted cardigan over a cream blouse and a long brown skirt",
        "Prof. Marcos": "a brown knitted cardigan over a white shirt and grey trousers",
        "Rogério": "dark-blue work overalls stained with black grease over a light-blue shirt (away from the workshop: the light-blue shirt with brown trousers)",
        "Marta": "a mustard-yellow knitted cardigan over a cream top and a brown skirt",
        "Dona Sônia": "a green headscarf and a lilac knitted cardigan over a striped dress",
        "Lúcia": "a dark-green knitted cardigan over a cream blouse and a long grey skirt",
        "Tomé": "a brown knitted sweater and grey shorts", "Dona Benedita": "a lavender knitted shawl over a dark-grey dress"},
}

SEMPRE = {"Prof. Helena": "her teal scarf and round glasses", "Dona Sônia": "her yellow tape measure around her neck",
          "Alice": "her pink headband and round glasses", "Clara": "her hair clip", "Prof. Marcos": "his rectangular glasses and lanyard",
          "Prof. Regina": "her bead necklace", "Rosa": "her two braids tied with white ribbons"}


def bloco(ep: int) -> str:
    r = ROUPAS[ep]
    partes = []
    for nome, roupa in r.items():
        extra = f", keeping {SEMPRE[nome]}" if nome in SEMPRE else ""
        partes.append(f"{nome} wears {roupa}{extra}")
    return (f"WARDROBE — EPISODE {ep} (change ONLY the clothes; faces, felted hair, body size and everything else exactly as in the "
            "character sheets): " + "; ".join(partes) + ". Do NOT copy the clothes from the character sheets.")


def repetidas(ep: int) -> list[str]:
    """Personagem com a mesma roupa de um dos 2 episódios anteriores (deve dar lista vazia)."""
    return [n for n, roupa in ROUPAS[ep].items() for a in (ep - 1, ep - 2) if ROUPAS.get(a, {}).get(n) == roupa]


if __name__ == "__main__":
    import sys
    ep = int(sys.argv[1]) if len(sys.argv) > 1 else max(ROUPAS)
    print(bloco(ep)); print("repetidas:", repetidas(ep))
