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


class JuftSonlarOyna(QWidget):

  def __init__(self):
    super().__init__()
    self.setWindowTitle("Juft sonlarni chiqarish")
    self.resize(380, 260)

    layout = QVBoxLayout()

    self.entry = QLineEdit()
    self.entry.setFont(QFont("Arial", 12))
    self.entry.setText("2 3 4 6 7 11 100")
    layout.addWidget(self.entry)

    self.btn = QPushButton("Juft sonlarni chiqarish")
    self.btn.setFont(QFont("Arial", 11))
    self.btn.clicked.connect(self.juft_sonlarni_chiqar)
    layout.addWidget(self.btn)

    self.label = QLabel("")
    self.label.setFont(QFont("Arial", 13))
    self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    layout.addWidget(self.label, stretch=1)

    self.setLayout(layout)

  def juft_sonlarni_chiqar(self):
    matn = self.entry.text().strip()
    if not matn:
      self.label.setText("Sonlar kiriting!")
      return

    try:
      sonlar = [int(x) for x in matn.split()]
      juft_sonlar = [str(s) for s in sonlar if s % 2 == 0]
      if juft_sonlar:
        self.label.setText(" ".join(juft_sonlar))
      else:
        self.label.setText("Juft sonlar topilmadi")
    except ValueError:
      self.label.setText("Faqat butun sonlarni probel bilan kiriting!")


if __name__ == "__main__":
  app = QApplication(sys.argv)
  oyna = JuftSonlarOyna()
  oyna.show()
  sys.exit(app.exec())