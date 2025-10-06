import os, random
def limpar_terminal():
    os.system("cls")

palavras_com_dicas = {
    "abacaxi": "Fruta tropical com coroa de folhas verdes.",
    "banana": "Fruta amarela, muito consumida no café da manhã.",
    "cachorro": "Melhor amigo do homem.",
    "dinossauro": "Animal pré-histórico que já dominou a Terra.",
    "elefante": "Animal grande com tromba.",
    "foguete": "Usado para viajar ao espaço.",
    "girassol": "Flor que acompanha o movimento do sol.",
    "hipopotamo": "Animal enorme que vive em rios da África.",
    "iguana": "Réptil que adora sol.",
    "jacare": "Réptil com dentes afiados, vive em rios.",
    "kiwi": "Fruta marrom por fora e verde por dentro.",
    "lobo": "Parente selvagem do cachorro.",
    "morango": "Fruta vermelha pequena e doce.",
    "navio": "Meio de transporte marítimo.",
    "oceano": "Grande massa de água salgada.",
    "pipoca": "Petisco feito de milho estourado.",
    "quimica": "Ciência que estuda a matéria e suas transformações.",
    "rosa": "Flor símbolo do amor.",
    "sol": "Estrela que ilumina nosso planeta.",
    "tigre": "Grande felino listrado.",
    "urso": "Animal que hiberna no inverno.",
    "violao": "Instrumento de cordas usado em serenatas.",
    "wafle": "Doce feito com massa em forma quadriculada.",
    "xadrez": "Jogo de tabuleiro com peças como rei e rainha.",
    "yoga": "Prática de exercícios e meditação.",
    "zebra": "Animal listrado, parente do cavalo.",
    "abelha": "Inseto que produz mel.",
    "barco": "Usado para navegar em rios e mares.",
    "cavalo": "Animal usado para montaria.",
    "diamante": "Pedra preciosa muito valiosa.",
    "estrela": "Corpo celeste que brilha no céu.",
    "flauta": "Instrumento de sopro.",
    "golfinho": "Animal marinho muito inteligente.",
    "harpa": "Instrumento de cordas, usado em orquestras.",
    "ilha": "Porção de terra cercada por água.",
    "janela": "Abertura na parede para entrada de luz.",
    "kart": "Pequeno carro usado em corridas.",
    "leao": "Chamado de rei da selva.",
    "montanha": "Grande elevação de terra.",
    "neve": "Água congelada que cai do céu.",
    "ovelha": "Animal que fornece lã.",
    "piano": "Instrumento musical de teclas.",
    "quadro": "Pode ser uma pintura ou moldura.",
    "rio": "Curso natural de água.",
    "sapo": "Anfíbio que pula e coaxá.",
    "trompete": "Instrumento musical de sopro.",
    "uva": "Fruta usada para fazer vinho.",
    "vento": "Ar em movimento.",
    "whisky": "Bebida alcoólica feita de cereais.",
    "xadrezista": "Pessoa que joga xadrez.",
    "yamaha": "Marca famosa de motos e instrumentos.",
    "zangao": "Inseto macho que não produz mel.",
    "amora": "Fruta pequena e roxa.",
    "bola": "Objeto usado em vários esportes.",
    "carro": "Veículo de quatro rodas.",
    "dragao": "Criatura mitológica que solta fogo.",
    "escada": "Usada para subir em lugares altos.",
    "foca": "Animal que vive no gelo e sabe bater palmas.",
    "guitarra": "Instrumento de cordas elétrico.",
    "hotel": "Lugar onde viajantes se hospedam.",
    "igreja": "Local de prática religiosa.",
    "joaninha": "Inseto vermelho com pintas pretas.",
    "ketchup": "Molho feito de tomate.",
    "lua": "Satélite natural da Terra.",
    "mala": "Usada para carregar roupas em viagens.",
    "noite": "Período depois do pôr do sol.",
    "olho": "Órgão da visão.",
    "peixe": "Animal aquático com guelras.",
    "queijo": "Derivado do leite, ótimo com vinho.",
    "raio": "Descarga elétrica durante uma tempestade.",
    "sapato": "Usado para proteger os pés.",
    "tartaruga": "Animal de casco resistente.",
    "umbigo": "Marca no corpo, lembrança do cordão umbilical.",
    "vela": "Usada para iluminação ou em bolos de aniversário.",
    "wifi": "Tecnologia de internet sem fio.",
    "xilofone": "Instrumento musical de percussão.",
    "yeti": "Criatura lendária conhecida como o abominável homem das neves.",
    "zoologico": "Lugar onde animais são exibidos ao público.",
    "arvore": "Planta com tronco, galhos e folhas.",
    "borboleta": "Inseto com asas coloridas.",
    "copo": "Recipiente para beber líquidos.",
    "dedo": "Parte da mão ou do pé.",
    "espada": "Arma branca usada em batalhas antigas.",
    "floresta": "Grande área com muitas árvores.",
    "galo": "Ave que canta ao amanhecer.",
    "hamburguer": "Sanduíche famoso no mundo todo.",
    "internet": "Rede mundial de computadores.",
    "jabuti": "Réptil parecido com tartaruga, mas terrestre.",
    "kilograma": "Unidade de medida de massa.",
    "luz": "Permite enxergar no escuro.",
    "mochila": "Usada para carregar objetos nas costas.",
    "nuvem": "Acúmulo de gotículas de água no céu.",
    "ouro": "Metal precioso de cor amarela.",
    "polvo": "Animal marinho com oito braços.",
    "quati": "Animal de focinho longo, parente do guaxinim.",
    "relampago": "Luz que acompanha o trovão.",
    "som": "O que escutamos com os ouvidos.",
    "telefone": "Usado para fazer ligações.",
    "unicornio": "Cavalo mitológico com chifre na testa.",
    "viagem": "Deslocamento de uma pessoa de um lugar a outro."
}


palavra_secreta, dica = random.choice(list(palavras_com_dicas.items()))


lista_preview = []

for i in palavra_secreta:
    lista_preview.append("*")

while "*" in lista_preview:
    limpar_terminal()
    print("".join(lista_preview))
    print("A palavra secreta tem", len(palavra_secreta), "letras.")
    print("Dica:", dica)
    chute = input("Digite uma letra para o chute: ")
    for i in range(len(palavra_secreta)):
        if palavra_secreta[i] == chute:
            lista_preview[i] = chute

limpar_terminal()
print(f"Parabéns! Você acertou a palavra secreta!")
print(palavra_secreta)