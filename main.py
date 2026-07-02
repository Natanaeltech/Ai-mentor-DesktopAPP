import sys
from PyQt6.QtWidgets import QApplication
import qtawesome as qta
from presentation.main_window import MainWindow

def main():
    app = QApplication(sys.argv)

    # Chargement de la police FontAwesome (forcé)
    qta.icon('fa5s.circle')

    # Thème sombre par défaut
    try:
        with open("resources/style_dark.qss", "r") as f:
            app.setStyleSheet(f.read())
    except FileNotFoundError:
        pass

    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
