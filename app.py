"""Vicky AI Windows desktop application."""
from __future__ import annotations

import sys
from PySide6.QtCore import QThread, Signal
from PySide6.QtWidgets import (
    QApplication, QComboBox, QGridLayout, QHBoxLayout, QLabel,
    QMainWindow, QPushButton, QTextEdit, QVBoxLayout, QWidget,
)

from assistant.commands import parse_command
from assistant.voice import Voice
from assistant.windows_actions import open_app


class VoiceWorker(QThread):
    message = Signal(str)
    status = Signal(str)
    listening_changed = Signal(bool)

    def __init__(self, language: str):
        super().__init__()
        self.language = language
        self._keep_running = True

    def stop(self):
        self._keep_running = False

    def run(self):
        try:
            voice = Voice(language=self.language)
            voice.say("Hello. Vicky AI is ready. I am listening.")
            self.status.emit("Listening for commands")
            self.listening_changed.emit(True)

            while self._keep_running:
                spoken = voice.listen()
                if not self._keep_running:
                    break
                if not spoken:
                    continue

                self.message.emit(f"You: {spoken}")
                action, value = parse_command(spoken)

                if action == "stop":
                    voice.say("Okay, stopping voice listening.")
                    self.status.emit("Voice assistant stopped")
                    break
                elif action == "open" and value:
                    response = open_app(value)
                else:
                    response = (
                        "I don't know that command yet. Try opening Chrome, "
                        "Excel, VS Code, Notepad, or Calculator."
                    )

                self.message.emit(f"Vicky AI: {response}")
                voice.say(response)

        except Exception as exc:
            self.message.emit(f"Error: {exc}")
            self.status.emit("Could not start voice assistant")
        finally:
            self.listening_changed.emit(False)
            if self._keep_running:
                self.status.emit("Ready")

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.worker: VoiceWorker | None = None
        self.setWindowTitle("Vicky AI Desktop Assistant")
        self.setMinimumSize(760, 560)

        root = QWidget()
        layout = QVBoxLayout(root)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(16)

        header = QHBoxLayout()
        title_box = QVBoxLayout()
        title = QLabel("VICKY AI")
        title.setObjectName("title")
        subtitle = QLabel("Your personal desktop assistant")
        subtitle.setObjectName("subtitle")
        title_box.addWidget(title)
        title_box.addWidget(subtitle)
        header.addLayout(title_box)
        header.addStretch()
        self.status_label = QLabel("●  Ready")
        self.status_label.setObjectName("status")
        header.addWidget(self.status_label)
        layout.addLayout(header)

        hero = QLabel("Hello! I'm Vicky.\nHow can I help you today?")
        hero.setObjectName("hero")
        hero.setMinimumHeight(118)
        hero.setAlignment(__import__("PySide6.QtCore", fromlist=["Qt"]).Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(hero)

        controls = QHBoxLayout()
        self.language = QComboBox()
        self.language.addItem("English (India)", "en-IN")
        self.language.addItem("Hindi (India)", "hi-IN")
        self.start_button = QPushButton("🎙  Start listening")
        self.start_button.setObjectName("primary")
        self.stop_button = QPushButton("Stop")
        self.stop_button.setEnabled(False)
        controls.addWidget(QLabel("Voice language"))
        controls.addWidget(self.language)
        controls.addStretch()
        controls.addWidget(self.start_button)
        controls.addWidget(self.stop_button)
        layout.addLayout(controls)

        apps_label = QLabel("QUICK LAUNCH")
        apps_label.setObjectName("section")
        layout.addWidget(apps_label)
        app_grid = QGridLayout()
        app_grid.setSpacing(10)
        for index, (label, key) in enumerate([
            ("Chrome", "chrome"), ("Edge", "edge"),
            ("VS Code", "vscode"), ("Excel", "excel"),
            ("Notepad", "notepad"), ("Calculator", "calculator"),
        ]):
            button = QPushButton(label)
            button.clicked.connect(lambda checked=False, app_key=key: self.launch_app(app_key))
            app_grid.addWidget(button, index // 3, index % 3)
        layout.addLayout(app_grid)

        log_label = QLabel("ACTIVITY")
        log_label.setObjectName("section")
        layout.addWidget(log_label)
        self.log = QTextEdit()
        self.log.setReadOnly(True)
        self.log.setPlaceholderText("Your voice commands and assistant responses will appear here.")
        layout.addWidget(self.log, 1)

        footer = QLabel("Vicky AI runs on this Windows PC. Voice recognition requires an internet connection.")
        footer.setObjectName("footer")
        layout.addWidget(footer)

        self.setCentralWidget(root)
        self.setStyleSheet("""
            QMainWindow, QWidget { background: #0b1220; color: #e8eef8; font-family: Segoe UI; font-size: 14px; }
            QLabel#title { font-size: 28px; font-weight: 800; letter-spacing: 2px; color: #ffffff; }
            QLabel#subtitle, QLabel#footer { color: #94a3b8; }
            QLabel#status { color: #4ade80; font-weight: 700; padding: 8px 12px; background: #132a27; border-radius: 12px; }
            QLabel#hero { background: #121f33; border: 1px solid #263a56; border-radius: 18px; color: #f8fafc; font-size: 24px; font-weight: 600; }
            QLabel#section { color: #93c5fd; font-size: 11px; font-weight: 800; letter-spacing: 2px; }
            QPushButton, QComboBox { background: #1b2a40; border: 1px solid #31445f; border-radius: 10px; padding: 11px 14px; color: #e8eef8; }
            QPushButton:hover { background: #263c59; }
            QPushButton:disabled { color: #64748b; background: #111b2a; }
            QPushButton#primary { background: #2563eb; border: none; font-weight: 700; padding-left: 18px; padding-right: 18px; }
            QPushButton#primary:hover { background: #1d4ed8; }
            QTextEdit { background: #0f1a2b; border: 1px solid #263a56; border-radius: 12px; padding: 10px; color: #dbeafe; }
        """)

        self.start_button.clicked.connect(self.start_listening)
        self.stop_button.clicked.connect(self.stop_listening)
        self.log.append("Vicky AI desktop app started. Choose a language and press Start listening.")

    def launch_app(self, key: str):
        response = open_app(key)
        self.log.append(f"Vicky AI: {response}")

    def start_listening(self):
        if self.worker and self.worker.isRunning():
            return
        self.worker = VoiceWorker(self.language.currentData())
        self.worker.message.connect(self.log.append)
        self.worker.status.connect(self.set_status)
        self.worker.listening_changed.connect(self.set_listening)
        self.worker.start()
        self.set_status("Starting microphone...")

    def stop_listening(self):
        if self.worker and self.worker.isRunning():
            self.worker.stop()
            self.set_status("Stopping...")

    def set_status(self, text: str):
        self.status_label.setText(f"●  {text}")

    def set_listening(self, active: bool):
        self.start_button.setEnabled(not active)
        self.stop_button.setEnabled(active)

    def closeEvent(self, event):
        if self.worker and self.worker.isRunning():
            self.worker.stop()
            self.worker.wait(7000)
        event.accept()


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Vicky AI")
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
