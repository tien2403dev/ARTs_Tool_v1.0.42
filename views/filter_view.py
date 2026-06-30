from PyQt5.QtWidgets import (
    QWidget,
    QPushButton,
    QComboBox,
    QDateEdit,
    QListWidget,
    QGridLayout
)
from PyQt5.QtCore import Qt

from ui.components.common_widgets import (
    ComboBoxDelegate,
    create_label
)


BUTTON_STYLE = """
QPushButton {
    background-color: #0078D7;
    color: white;
    border: none;
    border-radius: 5px;
    padding: 5px;
}
QPushButton:hover {
    background-color: #1E90FF;
}
"""


COMBO_STYLE = """
QComboBox {
    background-color: white;
    border: 1px solid #C0C0C0;
    border-radius: 4px;
    padding-left: 5px;
}
"""


class FilterView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.init_ui()

    def init_ui(self):
        self.setStyleSheet(COMBO_STYLE)

        self.btn_load = QPushButton("Import")
        self.btn_export = QPushButton("Export Excel")
        self.btn_apply_filter = QPushButton("Apply Filter")

        for button in [
            self.btn_load,
            self.btn_export,
            self.btn_apply_filter
        ]:
            button.setMinimumHeight(32)
            button.setStyleSheet(BUTTON_STYLE)

        self.cmb_eqp = QComboBox()
        self.cmb_handler = QComboBox()
        self.cmb_zone = QComboBox()
        self.cmb_slot = QComboBox()
        self.cmb_model = QComboBox()
        self.cmb_date = QComboBox()

        self.date_from = QDateEdit()
        self.date_to = QDateEdit()

        for widget in [
            self.date_from,
            self.date_to
        ]:
            widget.setCalendarPopup(True)
            widget.setDisplayFormat("yyyy-MM-dd")
            widget.setMinimumHeight(32)

        self.scrap_filter = QListWidget()
        self.scrap_filter.setMaximumWidth(180)
        self.scrap_filter.setMinimumWidth(150)
        self.scrap_filter.setFixedHeight(100)

        for combo in [
            self.cmb_eqp,
            self.cmb_handler,
            self.cmb_zone,
            self.cmb_slot,
            self.cmb_model,
            self.cmb_date
        ]:
            combo.setMinimumHeight(28)
            combo.setMinimumWidth(200)

            font = combo.font()
            font.setPointSize(9)
            combo.setFont(font)

            combo.setItemDelegate(
                ComboBoxDelegate(combo)
            )

            combo.addItem("All")

        self.layout = QGridLayout()
        self.layout.setContentsMargins(0, 0, 0, 10)

        self.layout.addWidget(create_label("Date From"), 0, 0)
        self.layout.addWidget(self.date_from, 0, 1)

        self.layout.addWidget(create_label("Date To"), 0, 2)
        self.layout.addWidget(self.date_to, 0, 3)

        self.layout.addWidget(create_label("EQP"), 0, 4)
        self.layout.addWidget(self.cmb_eqp, 0, 5)

        self.layout.addWidget(create_label("Handler"), 0, 6)
        self.layout.addWidget(self.cmb_handler, 0, 7)

        self.layout.addWidget(create_label("Zone"), 1, 0)
        self.layout.addWidget(self.cmb_zone, 1, 1)

        self.layout.addWidget(create_label("Slot"), 1, 2)
        self.layout.addWidget(self.cmb_slot, 1, 3)

        self.layout.addWidget(create_label("Model"), 1, 4)
        self.layout.addWidget(self.cmb_model, 1, 5)

        self.layout.addWidget(create_label("Date"), 1, 6)
        self.layout.addWidget(self.cmb_date, 1, 7)

        self.layout.addWidget(create_label("Error Code"), 0, 8)
        self.layout.addWidget(self.scrap_filter, 0, 9, 3, 1)

        self.layout.addWidget(self.btn_load, 3, 0)
        self.layout.addWidget(self.btn_export, 3, 1)
        self.layout.addWidget(self.btn_apply_filter, 3, 9)

        self.layout.setHorizontalSpacing(15)
        self.layout.setVerticalSpacing(20)

        self.setLayout(self.layout)