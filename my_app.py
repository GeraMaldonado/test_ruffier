from PyQt5.QtWidgets import QWidget, QApplication, QLabel, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt
from inst import txt_title, win_width, win_height, win_x, win_y, txt_hello, txt_instruction, txt_next
from second_win import TestWin

class MainWin(QWidget):
  def __init__(self):
    super().__init__()
    self.set_appear()
    self.initUI()
    self.connection()
    self.show()


  def set_appear(self):
    self.setWindowTitle(txt_title)
    self.resize(win_width,win_height)
    self.move(win_x,win_y)
    

  def initUI(self):
    self.hello_txt = QLabel(txt_hello)
    self.instruction = QLabel(txt_instruction)
    self.button = QPushButton(txt_next)
    self.layout = QVBoxLayout()
    self.layout.addWidget(self.hello_txt)
    self.layout.addWidget(self.instruction)
    self.layout.addWidget(self.button, alignment= Qt.AlignCenter)
    self.setLayout(self.layout)

  def connection(self):
    self.button.clicked.connect(self.next_click)



  def next_click(self):
    self.hide()
    self.tw = TestWin()






























app = QApplication([])
win = MainWin()
app.exec_()