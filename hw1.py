from os import system,sys
system("cls")
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QApplication,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class KvadratOyna(QWidget):

  def __init__(self):
    super().__init__()
    self.setWindowTitle("Kvadrat chizish")
    self.resize(320, 360)

    layout = QVBoxLayout()

    self.entry = QLineEdit()
    self.entry.setFont(QFont("Arial", 12))
    self.entry.setText("5")
    layout.addWidget(self.entry)

    self.btn = QPushButton("Chizish")
    self.btn.setFont(QFont("Arial", 11))
    self.btn.clicked.connect(self.kvadrat_chizish)
    layout.addWidget(self.btn)

    self.label = QLabel("")
    self.label.setFont(QFont("Consolas", 14))
    self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    layout.addWidget(self.label, stretch=1)

    self.setLayout(layout)

  def kvadrat_chizish(self):
    try:
      n = int(self.entry.text())
      if n <= 0:
        self.label.setText("Musbat butun son kiriting!")
        return
      qator = " ".join(["*"] * n)
      kvadrat = "\n".join([qator] * n)
      self.label.setText(kvadrat)
    except ValueError:
      self.label.setText("Iltimos, butun son kiriting!")
    

if __name__ == "__main__":
  app = QApplication(sys.argv)
  oyna = KvadratOyna()
  oyna.show()
  sys.exit(app.exec())
  