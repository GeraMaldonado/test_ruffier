from PyQt5.QtWidgets import QWidget, QApplication


class MainWin(QWidget):
  def __init__(self):
    super().__init__()
    self.set_appear()
    self.initUI()
    self.connection()
    self.show()


  def set_appear(self):
    1

  def initUI(self):
    pass

  def connection(self):
    1

































app = QApplication([])
win = MainWin()
app.exec_()