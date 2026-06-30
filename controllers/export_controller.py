from PyQt5.QtWidgets import QFileDialog, QMessageBox

from ultils.excel_chart_exporter import ExcelChartExporter


class ExportController:
    def __init__(self, parent):
        self.parent = parent

    def export_excel(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self.parent,
            "Save Excel File",
            "report.xlsx",
            "Excel Files (*.xlsx)"
        )

        if not file_path:
            return

        if not file_path.endswith(".xlsx"):
            file_path += ".xlsx"

        try:
            exporter = ExcelChartExporter(file_path)

            exporter.add_chart(self.parent.chart)
            exporter.add_chart(self.parent.daily_chart)
            exporter.add_chart(self.parent.ppm_monitor_chart)

            monitor_dict = {
                group["handler"]: group
                for group in self.parent.handler_monitor_groups
            }

            for handler_group in self.parent.handler_groups:
                handler = handler_group["handler"]
                monitor_group = monitor_dict.get(handler)

                if monitor_group:
                    exporter.add_chart(monitor_group["chart"])

                exporter.add_chart(handler_group["monthly_chart"])
                exporter.add_chart(handler_group["daily_chart"])

            exporter.add_chart(self.parent.slot_yield_chart)
            exporter.add_chart(self.parent.slot_daily_chart)
            exporter.add_chart(self.parent.yield_slot_chart)
            exporter.add_chart(self.parent.yield_fail_daily_chart)
            exporter.add_chart(self.parent.model_daily_chart)

            exporter.save()

            QMessageBox.information(
                self.parent,
                "Export Success",
                f"File saved successfully:\n{file_path}"
            )

        except Exception as e:
            QMessageBox.critical(
                self.parent,
                "Export Failed",
                f"Error while exporting:\n{str(e)}"
            )