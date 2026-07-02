import asyncio
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout,
                             QTextEdit, QLineEdit, QPushButton, QFileDialog)
from PyQt6.QtCore import pyqtSignal, QThread, QObject, pyqtSlot
import qtawesome as qta
from application.chat_service import ChatService

class WorkerSignals(QObject):
    chunk_received = pyqtSignal(str)
    finished = pyqtSignal()
    error = pyqtSignal(str)

class StreamWorker(QThread):
    def __init__(self, async_gen):
        super().__init__()
        self.async_gen = async_gen
        self.signals = WorkerSignals()
        self._is_cancelled = False

    def run(self):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            async def consume():
                async for chunk in self.async_gen:
                    if self._is_cancelled:
                        break
                    self.signals.chunk_received.emit(chunk)
                self.signals.finished.emit()
            loop.run_until_complete(consume())
        except Exception as e:
            self.signals.error.emit(str(e))
        finally:
            loop.close()

    def cancel(self):
        self._is_cancelled = True

class ChatWidget(QWidget):
    def __init__(self, chat_service: ChatService, main_window):
        super().__init__()
        self.chat_service = chat_service
        self.main_window = main_window
        self.worker = None
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        toolbar = QHBoxLayout()
        new_conv_btn = QPushButton(" Nouvelle conversation")
        new_conv_btn.setIcon(qta.icon('fa5s.plus', color='#CDD6F4'))
        new_conv_btn.clicked.connect(self.new_conversation)
        toolbar.addWidget(new_conv_btn)

        export_btn = QPushButton(" Exporter")
        export_btn.setIcon(qta.icon('fa5s.download', color='#CDD6F4'))
        export_btn.clicked.connect(self.export_conversation)
        toolbar.addWidget(export_btn)
        layout.addLayout(toolbar)

        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        self.chat_display.setObjectName("chatDisplay")
        layout.addWidget(self.chat_display)

        input_layout = QHBoxLayout()
        self.input_line = QLineEdit()
        self.input_line.setPlaceholderText("Votre message...")
        self.input_line.setObjectName("messageInput")
        self.input_line.returnPressed.connect(self.send_message)
        input_layout.addWidget(self.input_line)

        send_btn = QPushButton(" Envoyer")
        send_btn.setIcon(qta.icon('fa5s.paper-plane', color='#CDD6F4'))
        send_btn.clicked.connect(self.send_message)
        input_layout.addWidget(send_btn)

        stop_btn = QPushButton(" Stop")
        stop_btn.setIcon(qta.icon('fa5s.stop', color='#CDD6F4'))
        stop_btn.clicked.connect(self.stop_generation)
        input_layout.addWidget(stop_btn)

        regen_btn = QPushButton(" Régénérer")
        regen_btn.setIcon(qta.icon('fa5s.redo', color='#CDD6F4'))
        regen_btn.clicked.connect(self.regenerate)
        input_layout.addWidget(regen_btn)

        layout.addLayout(input_layout)
        self.setLayout(layout)

    def new_conversation(self):
        self.chat_display.clear()
        self.chat_service.create_conversation(self.main_window.current_user.id)

    def send_message(self):
        text = self.input_line.text().strip()
        if not text:
            return
        self.input_line.clear()
        self.chat_display.append(f"<b>Vous :</b> {text}")
        async_gen = self.chat_service.send_message(text)
        self.start_stream(async_gen)

    def regenerate(self):
        self.chat_display.append("<i>Régénération...</i>")
        async_gen = self.chat_service.regenerate_last()
        self.start_stream(async_gen)

    def start_stream(self, async_gen):
        if self.worker and self.worker.isRunning():
            self.worker.cancel()
            self.worker.wait()
        self.worker = StreamWorker(async_gen)
        self.worker.signals.chunk_received.connect(self.on_chunk_received)
        self.worker.signals.finished.connect(self.on_finished)
        self.worker.signals.error.connect(self.on_error)
        self.worker.start()

    @pyqtSlot(str)
    def on_chunk_received(self, chunk):
        cursor = self.chat_display.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        cursor.insertText(chunk)
        self.chat_display.setTextCursor(cursor)
        self.chat_display.ensureCursorVisible()

    @pyqtSlot()
    def on_finished(self):
        self.chat_display.append("")
        self.worker = None

    @pyqtSlot(str)
    def on_error(self, err):
        self.chat_display.append(f"<font color='red'>Erreur : {err}</font>")
        self.worker = None

    def stop_generation(self):
        if self.worker:
            self.worker.cancel()

    def export_conversation(self):
        if not self.chat_service.current_conv:
            return
        path, _ = QFileDialog.getSaveFileName(self, "Exporter", "", "Markdown (*.md)")
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(f"# {self.chat_service.current_conv.title}\n\n")
                for msg in self.chat_service.current_conv.messages:
                    role = "Vous" if msg.role.value == "user" else "AI Mentor"
                    f.write(f"**{role}** : {msg.content}\n\n")
