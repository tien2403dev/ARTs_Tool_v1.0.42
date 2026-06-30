from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QTableView,
    QScrollArea,
    QSizePolicy
)
from PyQt5.QtCore import Qt

from ui.table_model import TableModel

from widgets.yield_chart import YieldChart
from widgets.yield_chart_daily import YieldChartDaily
from widgets.yield_month_chart import YieldMonthChart
from widgets.slot_yield_chart import SlotYieldChart
from widgets.slot_daily_chart import SlotDailyChart
from widgets.yield_fail_daily_chart import YieldFailDailyChart
from widgets.model_daily_chart import ModelDailyChart


TITLE_STYLE = """
font-size:14px;
font-weight:bold;
"""


class AnalyzeView(QScrollArea):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.page = QWidget()
        self.layout = QVBoxLayout()

        self.create_ui()

        self.page.setLayout(self.layout)

        self.setWidgetResizable(True)
        self.setWidget(self.page)

    def create_title(self, text):
        label = QLabel(text)
        label.setStyleSheet(TITLE_STYLE)
        return label

    def create_ui(self):
        # =========================
        # MONTH ANALYZE
        # =========================
        self.analyze_title = self.create_title(
            "Yield ARTs machine on month"
        )

        self.analyze_table = QTableView()
        self.analyze_table.setFixedHeight(450)

        self.chart = YieldChart()
        self.chart.setFixedHeight(450)

        row_layout = QHBoxLayout()
        row_layout.addWidget(self.chart, 5)
        row_layout.addWidget(self.analyze_table, 2)

        self.analyze_row_widget = QWidget()
        self.analyze_row_widget.setLayout(row_layout)
        self.analyze_row_widget.setFixedHeight(450)

        self.layout.addWidget(self.analyze_title)
        self.layout.addWidget(self.analyze_row_widget)

        # =========================
        # DAILY ANALYZE
        # =========================
        self.daily_title = self.create_title(
            "Yield ARTs machine on day"
        )

        self.daily_table = QTableView()
        self.daily_table.setFixedHeight(450)

        self.daily_chart = YieldChartDaily()
        self.daily_chart.setFixedHeight(450)

        daily_row_layout = QHBoxLayout()
        daily_row_layout.addWidget(self.daily_chart, 5)
        daily_row_layout.addWidget(self.daily_table, 2)

        self.daily_row_widget = QWidget()
        self.daily_row_widget.setLayout(daily_row_layout)
        self.daily_row_widget.setFixedHeight(450)
        self.layout.addWidget(self.daily_title)
        self.layout.addWidget(self.daily_row_widget)

        # =========================
        # PPM MONITOR BY EQP
        # =========================
        self.ppm_monitor_title = self.create_title(
            "Yield ARTs By EQP"
        )

        self.ppm_monitor_chart = YieldMonthChart()
        self.ppm_monitor_chart.setFixedHeight(450)

        self.layout.addWidget(self.ppm_monitor_title)
        self.layout.addWidget(self.ppm_monitor_chart)

        # =========================
        # HANDLER MONITOR GROUPS
        # =========================
        self.handler_monitor_groups = []

        for handler_no in range(1, 5):
            title = self.create_title(
                f"Yield ARTs By Handler {handler_no}"
            )

            chart = YieldMonthChart()
            chart.setFixedHeight(450)

            self.layout.addWidget(title)
            self.layout.addWidget(chart)

            self.handler_monitor_groups.append(
                {
                    "handler": handler_no,
                    "title": title,
                    "chart": chart
                }
            )

        # =========================
        # SLOT MONTH TABLE
        # =========================
        self.slot_yield_title = self.create_title(
            "Yield Slot On Month"
        )

        self.slot_yield_table = QTableView()

        self.layout.addWidget(self.slot_yield_title)
        self.layout.addWidget(self.slot_yield_table)

        # =========================
        # SLOT MONTH CHART
        # =========================
        self.slot_yield_chart_title = self.create_title(
            "Yield Slot On Month"
        )

        self.slot_yield_chart = SlotYieldChart()

        self.slot_chart_scroll = QScrollArea()
        self.slot_chart_scroll.setWidget(self.slot_yield_chart)
        self.slot_chart_scroll.setWidgetResizable(False)
        self.slot_chart_scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarAsNeeded
        )
        self.slot_chart_scroll.setVerticalScrollBarPolicy(
            Qt.ScrollBarAlwaysOff
        )
        self.slot_chart_scroll.setFixedHeight(550)

        self.layout.addWidget(self.slot_yield_chart_title)
        self.layout.addWidget(self.slot_chart_scroll)

        # =========================
        # SLOT DAILY TABLE
        # =========================
        self.slot_daily_title = self.create_title(
            "Yield Slot On Day"
        )

        self.slot_daily_table = QTableView()
        self.slot_daily_table.setFixedHeight(160)

        self.layout.addWidget(self.slot_daily_title)
        self.layout.addWidget(self.slot_daily_table)

        # =========================
        # SLOT DAILY CHART
        # =========================
        self.slot_daily_chart_title = self.create_title(
            "Yield Slot On Day"
        )

        self.slot_daily_chart = SlotYieldChart()

        self.slot_daily_chart_scroll = QScrollArea()
        self.slot_daily_chart_scroll.setWidget(
            self.slot_daily_chart
        )
        self.slot_daily_chart_scroll.setWidgetResizable(False)
        self.slot_daily_chart_scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarAsNeeded
        )
        self.slot_daily_chart_scroll.setVerticalScrollBarPolicy(
            Qt.ScrollBarAlwaysOff
        )
        self.slot_daily_chart_scroll.setFixedHeight(550)

        self.layout.addWidget(self.slot_daily_chart_title)
        self.layout.addWidget(self.slot_daily_chart_scroll)

        # =========================
        # SLOT DAILY ANALYSIS TABLE
        # =========================
        self.slot_daily_analyze = self.create_title(
            "Yield Slot On Day"
        )

        self.slot_daily_total_label = self.create_title("")

        self.slot_daily_analysis_table = QTableView()
        self.slot_daily_analysis_table.setFixedHeight(720)

        self.layout.addWidget(self.slot_daily_analyze)
        self.layout.addWidget(self.slot_daily_total_label)
        self.layout.addWidget(self.slot_daily_analysis_table)

        # =========================
        # YIELD SLOT DAILY CHART
        # =========================
        self.yield_slot_chart_title = self.create_title(
            "Yield Slot On Day"
        )

        self.yield_slot_chart = SlotDailyChart()
        self.yield_slot_chart.setFixedHeight(450)

        self.layout.addWidget(self.yield_slot_chart_title)
        self.layout.addWidget(self.yield_slot_chart)

        # =========================
        # YIELD FAIL DAILY TABLE
        # =========================
        self.yield_fail_daily_title = self.create_title(
            "Yield Fail Qty Daily"
        )

        self.yield_fail_daily_table = QTableView()
        self.yield_fail_daily_table.setFixedHeight(790)

        self.layout.addWidget(self.yield_fail_daily_title)
        self.layout.addWidget(self.yield_fail_daily_table)

        # =========================
        # YIELD FAIL DAILY CHART
        # =========================
        self.yield_fail_daily_chart_title = self.create_title(
            "Yield Fail Qty Daily Chart"
        )

        self.yield_fail_daily_chart = YieldFailDailyChart()
        self.yield_fail_daily_chart.setFixedHeight(450)

        self.layout.addWidget(self.yield_fail_daily_chart_title)
        self.layout.addWidget(self.yield_fail_daily_chart)

        # =========================
        # MODEL DAILY TABLE
        # =========================
        self.model_daily_title = self.create_title(
            "Model Daily Summary"
        )

        self.model_daily_table = QTableView()
        self.model_daily_table.setFixedHeight(790)

        self.layout.addWidget(self.model_daily_title)
        self.layout.addWidget(self.model_daily_table)

        # =========================
        # MODEL DAILY CHART
        # =========================
        self.model_daily_chart_title = self.create_title(
            "Model Daily Summary"
        )

        self.model_daily_chart = ModelDailyChart()
        self.model_daily_chart.setFixedHeight(450)

        self.layout.addWidget(self.model_daily_chart_title)
        self.layout.addWidget(self.model_daily_chart)

        self.chart.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Fixed
        )

    # =====================================================
    # DISPLAY METHODS
    # =====================================================

    def show_month_analyze(self, title, data, headers):
        self.analyze_table.setModel(TableModel(data, headers))
        self.analyze_table.resizeColumnsToContents()

        self.analyze_title.setText(title)
        self.chart.export_title = title
        self.chart.plot_data(data)

        self.chart.setFixedHeight(450)
        self.analyze_table.setFixedHeight(450)
        self.analyze_row_widget.setFixedHeight(450)

    def show_daily_analyze_empty(self, title, headers):
        self.daily_title.setText(title)
        self.daily_chart.export_title = title

        self.daily_table.setModel(TableModel([], headers))

        self.daily_chart.clear_chart()
        self.daily_chart.figure.canvas.draw_idle()

    def show_daily_analyze(self, title, data, headers):
        self.daily_title.setText(title)
        self.daily_chart.export_title = title

        self.daily_table.setModel(TableModel(data, headers))
        self.daily_table.resizeColumnsToContents()

        self.daily_chart.plot_data(data)
        self.daily_chart.figure.canvas.draw()

        self.daily_table.setFixedHeight(450)
        self.daily_chart.setFixedHeight(450)
        self.daily_row_widget.setFixedHeight(450)

    def show_ppm_monitor_empty(self):
        self.ppm_monitor_title.setText("Yield ARTs By EQP")
        self.ppm_monitor_chart.clear_chart()

    def show_ppm_monitor(self, title, ppm_data, selected_scraps, all_codes):
        self.ppm_monitor_title.setText(title)
        self.ppm_monitor_chart.export_title = title

        self.ppm_monitor_chart.plot_data(
            ppm_data,
            selected_scraps,
            all_codes
        )

    def show_handler_monitor(
        self,
        group,
        title,
        ppm_data,
        selected_codes,
        all_codes
    ):
        group["title"].setText(title)

        chart = group["chart"]
        chart.export_title = title

        if not ppm_data:
            chart.clear_chart()
            return

        chart.plot_data(
            ppm_data,
            selected_codes,
            all_codes
        )

        chart.figure.canvas.draw_idle()

