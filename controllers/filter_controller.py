from PyQt5.QtWidgets import QListWidgetItem
from PyQt5.QtWidgets import QListWidgetItem, QMessageBox
from models.filter_state import FilterState

class FilterController:
    def __init__(self, filter_view, db):
        self.view = filter_view
        self.db = db

    def load_filter_values(self):
        v = self.view

        v.cmb_eqp.blockSignals(True)

        v.cmb_eqp.clear()
        v.cmb_handler.clear()
        v.cmb_zone.clear()
        v.cmb_slot.clear()
        v.cmb_model.clear()
        v.cmb_date.clear()

        v.cmb_eqp.addItem("Chọn EQP")
        v.cmb_handler.addItem("Chọn Handler")
        v.cmb_zone.addItem("Chọn Zone")
        v.cmb_slot.addItem("Chọn Slot")
        v.cmb_model.addItem("Chọn Model")
        v.cmb_date.addItem("Chọn ngày")

        v.cmb_eqp.addItems(self.db.get_distinct_values("EQP"))
        v.cmb_handler.addItems(self.db.get_distinct_values("Handler"))
        v.cmb_zone.addItems(self.db.get_distinct_values("ZONE"))
        v.cmb_slot.addItems(self.db.get_distinct_values("SLOT"))
        v.cmb_model.addItems(self.db.get_distinct_values("Model"))

        v.cmb_eqp.blockSignals(False)

    def load_filter_dates(self):
        date_from, date_to = self.get_date_range()

        dates = self.db.get_dates_in_range(
            date_from,
            date_to
        )

        v = self.view

        v.cmb_date.blockSignals(True)
        v.cmb_date.clear()
        v.cmb_date.addItem("Chọn ngày")
        v.cmb_date.addItems(dates)
        v.cmb_date.blockSignals(False)

    def load_scrap_filter(self):
        v = self.view

        v.scrap_filter.blockSignals(True)
        v.scrap_filter.clear()

        codes = self.db.get_scrap_codes()

        for code in codes:
            item = QListWidgetItem(code)
            item.setCheckState(0)
            v.scrap_filter.addItem(item)

        v.scrap_filter.blockSignals(False)

    def get_selected_scrap_codes(self):
        result = []
        v = self.view

        for i in range(v.scrap_filter.count()):
            item = v.scrap_filter.item(i)

            if item.checkState():
                result.append(item.text())

        return result

    def get_date_range(self):
        date_from = self.view.date_from.date().toString("yyyyMMdd")
        date_to = self.view.date_to.date().toString("yyyyMMdd")

        return date_from, date_to

    def get_current_filters(self):
        return FilterState(
            eqp=self.view.cmb_eqp.currentText().strip(),
            handler=self.view.cmb_handler.currentText().strip(),
            zone=self.view.cmb_zone.currentText().strip(),
            slot=self.view.cmb_slot.currentText().strip(),
            model=self.view.cmb_model.currentText().strip(),
            date=self.view.cmb_date.currentText().strip(),
            date_from=self.view.date_from.date().toString("yyyyMMdd"),
            date_to=self.view.date_to.date().toString("yyyyMMdd"),
            scraps=tuple(sorted(self.get_selected_scrap_codes()))
        )

    def get_filter_changes(self, last_filters):
        current = self.get_current_filters()

        if last_filters is None:
            changes = {
                "eqp": True,
                "handler": True,
                "zone": True,
                "slot": True,
                "model": True,
                "date": True,
                "date_range": True,
                "scraps": True,
            }
        else:
            changes = {
                "eqp": current.eqp != last_filters.eqp,
                "handler": current.handler != last_filters.handler,
                "zone": current.zone != last_filters.zone,
                "slot": current.slot != last_filters.slot,
                "model": current.model != last_filters.model,
                "date": current.date != last_filters.date,
                "date_range": (
                        current.date_from != last_filters.date_from
                        or current.date_to != last_filters.date_to
                ),
                "scraps": current.scraps != last_filters.scraps,
            }

        return changes, current

    def validate_date_range(self, parent=None):
        date_from = self.view.date_from.date()
        date_to = self.view.date_to.date()

        if date_from.year() == 2000:
            QMessageBox.warning(
                parent,
                "Warning",
                "Please select Date From"
            )
            return False

        if date_to.year() == 2000:
            QMessageBox.warning(
                parent,
                "Warning",
                "Please select Date To"
            )
            return False

        if date_from > date_to:
            QMessageBox.warning(
                parent,
                "Warning",
                "Date From must <= Date To"
            )
            return False

        return True

    def changed(self, changes, *filters):
        return any(
            changes[f]
            for f in filters
        )