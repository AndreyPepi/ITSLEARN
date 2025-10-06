from PySide6.QtWidgets import QApplication, QPushButton, QWidget, QMainWindow, QGridLayout

app = QApplication()

class main_window():
    ...

main_window = QMainWindow()
central_widget = QWidget()
main_window.setCentralWidget(central_widget)
main_window.setWindowTitle("Softwarezão insano")

botao1 = QPushButton("texto grandao hein")
botao1.setStyleSheet("font-size: 20px; color: white")

botao2 = QPushButton("outro texto grandao hein")
botao2.setStyleSheet("font-size: 20px; color: white")

botao3 = QPushButton("outro texto grandao hein pt. 2")
botao3.setStyleSheet("font-size: 20px; color: white")

layout = QGridLayout()

#L = linha
#C = Coluna 
#RL = Range Linha
#RC = Range Coluna      #L #C #RL#RC
layout.addWidget(botao1, 1, 1, 1, 1)
layout.addWidget(botao2, 1, 2, 1, 1)
layout.addWidget(botao3, 3, 1, 1, 2)
central_widget.setLayout(layout)

#status bar
status_bar = main_window.statusBar()
status_bar.showMessage("ESTA É A STATUS BAR!")

#menubar

def printar_oi():
    print("Salve")

def printar_oi_2():
    print("Salve parte 2!")

menu = main_window.menuBar()
menu1 = menu.addMenu("Menu!")

opcao_1 = menu1.addAction("Opção #1")
opcao_1.triggered.connect(printar_oi)

opcao_2 = menu1.addAction("Opção #2")
opcao_2.setCheckable(True)
opcao_2.toggled.connect(printar_oi_2)


main_window.show()

app.exec()