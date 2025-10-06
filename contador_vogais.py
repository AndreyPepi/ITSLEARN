palavra = str(input("Digite uma palavra: "))

palavra_exploded = [ch for ch in palavra]

contador_vogal = 0

for i in palavra_exploded:
    if i == "a" or i == "e" or i == "i" or i == "o" or i == "u":
        contador_vogal += 1
    else:
        pass

print (f"Na palavra {palavra} há {contador_vogal} vogais")

# "a" "n" "d" "r" "e" "y"
#  0   1   2   3   4   6

# na linha 8 pode ser:     if letra in "aeiou":