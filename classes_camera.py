import os
def limpar_terminal():
    os.system("cls")

class camera:
    def __init__(self, nome, filming=False):
        self.nome = nome
        self.filming = filming
    
    def start_filming(self):
        if self.filming == True:
            print(f"A câmera {self.nome} já está filmando!")
        else:
            self.filming = True
            print(f"A câmera {self.nome} agora está filmando!")

    def stop_filming(self):
        if self.filming == False:
            print(f"A câmera {self.nome} já não está filmando!")
        else:
            self.filming = False
            print(f"A câmera {self.nome} não está mais filmando!")

    def take_photo(self):
        if self.filming == True:
            print(f"A câmera {self.nome} está filmando, pare a gravação para poder tirar fotos.")
        else:
            print("Foto registrada!")

camera_selected = None
list_cameras = []

while True:
    if len(list_cameras) != 0:
        print("Lista de câmeras:")
        for i in list_cameras:
            print(f"- {i.nome}")
    else:
        print("Nenhuma câmera cadastrada!")

    escolha = input("Escolha uma câmera acima ou digite (criar) para criar uma nova: ")

    if escolha == "criar":
        camera_created = (input("Digite o nome da câmera: "))
        list_cameras.append(camera(camera_created))
        
    elif escolha in list_cameras:
        limpar_terminal()
        print("1 - Iniciar gravação\n2 - Parar gravação\n3 - Fotografar")
        action = input("Digite uma ação: ")

        if action == 1:
            escolha.start_filming()
        elif action == 2:
            escolha.stop_filming()
        elif action == 3:
            escolha.take_photo()