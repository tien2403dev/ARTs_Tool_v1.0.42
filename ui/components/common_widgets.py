from PyQt5.QtWidgets import QLabel, QStyledItemDelegate
from PyQt5.QtCore import QSize


class ComboBoxDelegate(QStyledItemDelegate):
    def sizeHint(self, option, index):
        return QSize(
            super().sizeHint(option, index).width(),
            28
        )


def create_label(text):
    label = QLabel(text)

    label.setStyleSheet("""
        font-size: 10pt;
    """)

    return label