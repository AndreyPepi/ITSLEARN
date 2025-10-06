import os

diretorio_raiz = "C:\diretorio"
diretorio_frw = "C:\diretorio\FRW"
diretorio_jpg = "C:\diretorio\JPG"
diretorio_mkv = "C:\diretorio\MKV"
diretorio_mp4 = "C:\diretorio\MP4"
diretorio_txt = "C:\diretorio\TXT"

if diretorio_raiz:
    conteudo = os.listdir(diretorio_raiz)

substring_frw = ".frw"
substring_jpg = ".jpg"
substring_mkv = ".mkv"
substring_mp4 = ".mp4"
substring_txt = ".txt"

for i in conteudo:
    caminho_origem = os.path.join(diretorio_raiz, i)

    if os.path.isfile(caminho_origem):  # Garante que não é pasta
        if substring_frw in i:
            os.rename(caminho_origem, os.path.join(diretorio_frw, i))
        elif substring_jpg in i:
            os.rename(caminho_origem, os.path.join(diretorio_jpg, i))
        elif substring_mkv in i:
            os.rename(caminho_origem, os.path.join(diretorio_mkv, i))
        elif substring_mp4 in i:
            os.rename(caminho_origem, os.path.join(diretorio_mp4, i))
        elif substring_txt in i:
            os.rename(caminho_origem, os.path.join(diretorio_txt, i))

print(conteudo)