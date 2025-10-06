frase = input("Digite uma frase: ")
palavra = input("Digite uma palavra: ")

if palavra in frase:
    print(f"A palavra ({palavra}) está na frase.")
else:
    print(f"A palavra ({palavra}) não está na frase.")