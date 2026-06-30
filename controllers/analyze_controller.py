from ui.table_model import TableModel
from core.base_controller import BaseController


class AnalyzeController(BaseController):
    def __init__(self, context, view):
        super().__init__(context)
        self.view = view

    def load_analyze_table(self):
        date_from, date_to = self.date_range

        headers = self.report.get_monthly_eqp_headers()

        data = self.report.get_monthly_eqp_summary(
            date_from,
            date_to
        )

        self.view.show_month_analyze(
            "Yield ARTs machine on month",
            data,
            headers
        )

    def load_daily_analyze_table(self):
        filters = self.filters
        date = filters.date

        headers = self.report.get_monthly_eqp_headers()

        if date in ["", "Chọn ngày"]:
            self.view.show_daily_analyze_empty(
                "Yield ARTs machine on day",
                headers
            )
            return

        data = self.report.get_daily_eqp_summary(date)

        self.view.show_daily_analyze(
            f"Yield ARTs machine on day | Date: {date}",
            data,
            headers
        )

    def load_ppm_monitor_chart(self):
        filters = self.filters
        eqp = filters.eqp

        if eqp in ["", "All", "Chọn EQP"]:
            self.view.show_ppm_monitor_empty()
            return

        date_from, date_to = self.date_range

        summary_data = self.report.get_summary_data(
            eqp,
            date_from,
            date_to
        )

        ppm_data = self.report.get_ppm_summary_data(
            summary_data
        )

        self.view.show_ppm_monitor(
            f"Yield ARTs By EQP | EQP: {eqp}",
            ppm_data,
            self.scraps,
            self.db.get_scrap_codes()
        )

    def load_handler_monitor_chart(self):
        ui = self.ui
        filters = self.filters

        eqp = filters.eqp
        selected_codes = self.scraps
        all_codes = self.db.get_scrap_codes()
        date_from, date_to = self.date_range

        for group in ui.handler_monitor_groups:
            try:
                handler_no = group["handler"]

                summary_data = self.report.get_handler_summary_data(
                    eqp,
                    handler_no,
                    date_from,
                    date_to
                )

                ppm_data = self.report.get_ppm_summary_data(
                    summary_data
                )

                self.view.show_handler_monitor(
                    group,
                    f"Yield ARTs By Handler {handler_no} | EQP: {eqp}",
                    ppm_data,
                    selected_codes,
                    all_codes
                )

            except Exception as e:
                print(f"Handler {group.get('handler')} ERROR:", e)
                continue
    def load_slot_yield_table(self):
        try:
            ui = self.ui
            filters = self.filters

            eqp = filters.eqp
            handler = filters.handler
            zone = filters.zone

            ui.slot_yield_title.setText(
                f"Yield Slot On Month | EQP: {eqp} & Handler: {handler} & Zone: {zone}"
            )

            date_from, date_to = self.date_range

            headers = self.report.get_slot_headers()

            data = self.report.get_slot_table_data(
                eqp=eqp,
                handler=handler,
                zone=zone,
                date_from=date_from,
                date_to=date_to
            )

            ui.slot_yield_table.setModel(
                TableModel(data, headers)
            )

            ui.slot_yield_table.resizeColumnsToContents()
            ui.slot_yield_table.resizeRowsToContents()
            ui.slot_yield_table.setFixedHeight(160)

        except Exception as e:
            import traceback
            traceback.print_exc()
            print("LOAD SLOT ERROR:", repr(e))

    def load_slot_daily_table(self):
        try:
            ui = self.ui
            filters = self.filters

            eqp = filters.eqp
            handler = filters.handler
            zone = filters.zone
            file_date = filters.date

            headers = self.report.get_slot_headers()

            if (
                file_date in ["", "Chọn ngày"]
                or eqp in ["", "Chọn EQP"]
                or handler in ["", "Chọn Handler"]
                or zone in ["", "Chọn Zone"]
            ):
                ui.slot_daily_table.setModel(
                    TableModel([], headers)
                )
                return

            ui.slot_daily_title.setText(
                f"Yield Slot On Day | EQP: {eqp} & Handler: {handler} & Zone: {zone} & Date: {file_date}"
            )

            data = self.report.get_slot_table_data(
                eqp=eqp,
                handler=handler,
                zone=zone,
                file_date=file_date
            )

            ui.slot_daily_table.setModel(
                TableModel(data, headers)
            )

            ui.slot_daily_table.resizeColumnsToContents()
            ui.slot_daily_table.resizeRowsToContents()
            ui.slot_daily_table.setFixedHeight(160)

        except Exception as e:
            import traceback
            traceback.print_exc()
            print("LOAD SLOT DAILY ERROR:", repr(e))

    def load_slot_yield_chart(self):
        try:
            ui = self.ui
            filters = self.filters

            eqp = filters.eqp
            handler = filters.handler
            zone = filters.zone

            date_from, date_to = self.date_range

            title = (
                f"Yield Slot On Month | EQP: {eqp} & Handler: {handler} & Zone: {zone}"
            )

            ui.slot_yield_chart_title.setText(title)
            ui.slot_yield_chart.export_title = title

            slots, fails, yields = self.report.get_slot_chart_data(
                eqp=eqp,
                handler=handler,
                zone=zone,
                date_from=date_from,
                date_to=date_to
            )

            ui.slot_yield_chart.update_chart(
                slots,
                fails,
                yields,
                eqp,
                handler,
                zone
            )

        except Exception as e:
            import traceback
            traceback.print_exc()
            print("LOAD SLOT CHART ERROR:", repr(e))

    def load_slot_daily_chart(self):
        try:
            ui = self.ui
            filters = self.filters

            eqp = filters.eqp
            handler = filters.handler
            zone = filters.zone
            file_date = filters.date

            if (
                not eqp
                or not handler
                or not zone
                or not file_date
            ):
                return

            title = (
                f"Yield Slot On Day | EQP: {eqp} & Handler: {handler} & Zone: {zone} & Date: {file_date}"
            )

            ui.slot_daily_chart_title.setText(title)
            ui.slot_daily_chart.export_title = title

            slots, fails, yields = self.report.get_slot_chart_data(
                eqp=eqp,
                handler=handler,
                zone=zone,
                file_date=file_date
            )

            ui.slot_daily_chart.update_chart(
                slots,
                fails,
                yields,
                eqp,
                handler,
                zone
            )

        except Exception as e:
            import traceback
            traceback.print_exc()
            print("LOAD SLOT DAILY CHART ERROR:", repr(e))