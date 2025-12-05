import sys
from PyQt6.QtWidgets import *
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from killer import kill_all_sessions  # ONLY THIS ONE IMPORT — CORRECT

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CYBERDUDEBIVASH EVILGINX SESSION COOKIE KILLER v1.0")
        self.setGeometry(100, 100, 800, 650)
        self.setStyleSheet("background:#0d0d0d; color:#E0E0E0; font-family: Consolas; font-size: 12pt;")

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)

        # Logo
        logo = QLabel()
        try:
            logo.setPixmap(QPixmap("resources/skull.png").scaled(140, 140, Qt.AspectRatioMode.KeepAspectRatio))
        except:
            logo.setText("CYBERDUDEBIVASH")
            logo.setStyleSheet("font-size:42pt; color:#AB47BC; font-weight:bold;")
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(logo)

        title = QLabel("EVILGINX SESSION KILLER")
        title.setStyleSheet("font-size:28pt; color:#CE93D8; font-weight:bold;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        subtitle = QLabel("Kill hijacked sessions before attackers use them.")
        subtitle.setStyleSheet("font-size:14pt; color:#888;")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(subtitle)

        layout.addSpacing(20)

        # Checkboxes
        self.checkboxes = {}
        services = [
            ("Google / Gmail / YouTube", "google"),
            ("Microsoft / Outlook / Office365", "microsoft"),
            ("GitHub", "github"),
            ("Amazon", "amazon"),
            ("Facebook / Meta", "facebook")
        ]
        for name, key in services:
            cb = QCheckBox(name)
            cb.setChecked(True)
            cb.setStyleSheet("font-size:14pt; padding:5px;")
            self.checkboxes[key] = cb
            layout.addWidget(cb)

        layout.addSpacing(20)

        nuke_btn = QPushButton("NUKE ALL SELECTED SESSIONS")
        nuke_btn.setStyleSheet("background:#8E24AA; color:white; font-size:20pt; font-weight:bold; padding:18px; border-radius:12px;")
        nuke_btn.clicked.connect(self.kill_sessions)
        layout.addWidget(nuke_btn)

        layout.addSpacing(10)

        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setStyleSheet("background:#1E1E1E; border:2px solid #333; border-radius:8px; padding:10px; font-family: Consolas;")
        self.output.setMinimumHeight(200)
        layout.addWidget(QLabel("NUKE LOG:"))
        layout.addWidget(self.output)

        central.setLayout(layout)

    def kill_sessions(self):
        self.output.clear()
        self.output.append("INITIALIZING NUCLEAR STRIKE...\n")

        selected = [key for key, cb in self.checkboxes.items() if cb.isChecked()]
        if not selected:
            self.output.append("No services selected.")
            return

        results, count = kill_all_sessions(selected)

        self.output.append(f"TARGETS: {', '.join(s.upper() for s in selected)}\n")
        self.output.append(f"COOKIES TERMINATED: {count}\n")
        for r in results:
            self.output.append(r)

        self.output.append("\nALL HIJACKED SESSIONS DESTROYED")
        self.output.append("YOU ARE NOW SAFE FROM EVILGINX")
        self.output.append("CYBERDUDEBIVASH — WE WIN")

def run_app():
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    run_app()