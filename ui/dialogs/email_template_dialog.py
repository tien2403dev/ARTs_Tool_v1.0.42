from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QFormLayout,
    QLineEdit, QTextEdit, QPushButton,
    QLabel, QMessageBox
)


class EmailTemplateDialog(QDialog):

    def __init__(self, db, parent=None):
        super().__init__(parent)

        self.db = db
        self.template = None

        self.setWindowTitle("Customize Email Template")
        self.resize(600, 500)

        self.init_ui()
        self.load_template()

    def init_ui(self):

        layout = QVBoxLayout()

        form = QFormLayout()

        # ======================
        # SUBJECT
        # ======================
        self.txt_subject = QLineEdit()
        form.addRow("Subject *", self.txt_subject)

        # ======================
        # HEADING
        # ======================
        self.txt_heading = QLineEdit()
        form.addRow("Heading *", self.txt_heading)

        # ======================
        # BODY PREVIEW (read-only)
        # ======================
        self.lbl_body = QLabel("Body: Slot error table (auto-generated)")
        form.addRow(self.lbl_body)

        # ======================
        # CLOSING
        # ======================
        self.txt_closing = QTextEdit()
        self.txt_closing.setFixedHeight(100)
        form.addRow("Closing", self.txt_closing)

        layout.addLayout(form)

        # ======================
        # BUTTONS
        # ======================
        self.btn_save = QPushButton("Save")
        self.btn_save.clicked.connect(self.save_template)

        self.btn_close = QPushButton("Close")
        self.btn_close.clicked.connect(self.close)

        layout.addWidget(self.btn_save)
        layout.addWidget(self.btn_close)

        self.setLayout(layout)

    # def load_template(self):
    #
    #     self.template = self.db.get_active_template()
    #
    #     if not self.template:
    #         QMessageBox.warning(self, "Warning", "No template found")
    #         return
    #
    #     self.txt_subject.setText(self.template.get("subject", ""))
    #     self.txt_heading.setText(self.template.get("heading", ""))
    #     self.txt_closing.setPlainText(self.template.get("closing", ""))
    def load_template(self):

        self.template = self.db.get_active_template()

        if not self.template:
            QMessageBox.warning(self, "Warning", "No template found in database")
            return

        self.txt_subject.setText(self.template.get("subject", ""))
        self.txt_heading.setText(self.template.get("heading", ""))
        self.txt_closing.setPlainText(self.template.get("closing", ""))

    def save_template(self):

        subject = self.txt_subject.text().strip()
        heading = self.txt_heading.text().strip()
        closing = self.txt_closing.toPlainText().strip()

        # ======================
        # VALIDATION
        # ======================
        if not subject:
            QMessageBox.warning(self, "Error", "Subject is required")
            return

        if not heading:
            QMessageBox.warning(self, "Error", "Heading is required")
            return

        # ======================
        # SAVE DB
        # ======================
        self.db.update_template(
            self.template["id"],
            subject,
            heading,
            closing
        )

        QMessageBox.information(self, "Success", "Template saved successfully")
        self.accept()