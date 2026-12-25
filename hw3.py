from os import system,sys
system("cls")
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QApplication,
    QLabel,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


class MatnTahlilOyna(QWidget):

  def __init__(self):
    super().__init__()
    self.setWindowTitle("Matn tahlil dasturi")
    self.resize(420, 340)

    layout = QVBoxLayout()

    self.text_edit = QTextEdit()
    self.text_edit.setFont(QFont("Arial", 11))
    
    layout.addWidget(self.text_edit, stretch=1)

    self.label = QLabel(
        "So'zlar soni: 0\nHarflar soni: 0\nBelgilar soni: 0"
    )
    self.label.setFont(QFont("Arial", 11))
    layout.addWidget(self.label)

    self.btn = QPushButton("Hisobla")
    self.btn.setFont(QFont("Arial", 11))
    self.btn.clicked.connect(self.matnni_tahlil_qil)
    layout.addWidget(self.btn)

    self.setLayout(layout)

  def matnni_tahlil_qil(self):
    matn = self.text_edit.toPlainText()

    sozlar_soni = len(matn.split())
    harflar_soni = sum(1 for ch in matn if ch.isalpha())
    belgilar_soni = len(matn)

    self.label.setText(
        f"So'zlar soni: {sozlar_soni}\n"
        f"Harflar soni: {harflar_soni}\n"
        f"Belgilar soni: {belgilar_soni}"
    )


if __name__ == "__main__":
  app = QApplication(sys.argv)
  oyna = MatnTahlilOyna()
  oyna.show()
  sys.exit(app.exec())