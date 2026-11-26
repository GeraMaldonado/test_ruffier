from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton
from random import randint

app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle("Determinante de ganador")
main_win.resize(300,150)
text = QLabel("Click para descubir al ganador")
winner = QLabel("¿?")
button = QPushButton("Generar")


main_layout = QVBoxLayout()
main_layout.addWidget(text, alignment=Qt.AlignCenter)
main_layout.addWidget(winner, alignment=Qt.AlignCenter)
main_layout.addWidget(button, alignment=Qt.AlignCenter)


def prueba():
  winner.setText(str(randint(1,100)))
  text.setText("Ganador:")


button.clicked.connect(prueba)

main_win.setLayout(main_layout)
main_win.show()
app.exec_()