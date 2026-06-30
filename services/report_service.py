class ReportService:
    def __init__(self, db):
        self.db = db

    # Analyze
    def get_monthly_eqp_headers(self):
        return self.db.get_monthly_eqp_headers()

    def get_monthly_eqp_summary(self, date_from, date_to):
        return self.db.get_monthly_eqp_summary(date_from, date_to)

    def get_daily_eqp_summary(self, file_date):
        return self.db.get_daily_eqp_summary(file_date)

    # Summary
    def get_summary_headers(self):
        return self.db.get_summary_headers()

    def get_summary_data(self, eqp, date_from, date_to):
        return self.db.get_summary_data(eqp, date_from, date_to)

    def get_ppm_headers(self):
        return self.db.get_ppm_headers()

    def get_ppm_summary_data(self, summary_data):
        return self.db.get_ppm_summary_data(summary_data)

    def get_handler_summary_data(self, eqp, handler, date_from, date_to):
        return self.db.get_handler_summary_data(
            eqp,
            handler,
            date_from,
            date_to
        )

    def get_handler_ppm_summary_data(self, summary_data):
        return self.db.get_handler_ppm_summary_data(summary_data)

    # Handler
    def get_handler_monthly_summary(self, eqp, handler, date_from, date_to):
        return self.db.get_handler_monthly_summary(
            eqp,
            handler,
            date_from,
            date_to
        )

    def get_handler_daily_summary(self, eqp, handler, file_date):
        return self.db.get_handler_daily_summary(
            eqp,
            handler,
            file_date
        )

    # Slot
    def get_slot_headers(self):
        return self.db.get_slot_headers()

    def get_slot_table_data(self, **kwargs):
        return self.db.get_slot_table_data(**kwargs)

    def get_slot_chart_data(self, **kwargs):
        return self.db.get_slot_chart_data(**kwargs)

    def get_slot_daily_headers(self):
        return self.db.get_slot_daily_headers()

    def get_slot_daily_summary(
        self,
        eqp,
        handler,
        zone,
        slot,
        date_from,
        date_to
    ):
        return self.db.get_slot_daily_summary(
            eqp,
            handler,
            zone,
            slot,
            date_from,
            date_to
        )

    def get_slot_daily_chart_data(
        self,
        eqp,
        handler,
        zone,
        slot,
        date_from,
        date_to,
        selected_scraps
    ):
        return self.db.get_slot_daily_chart_data(
            eqp,
            handler,
            zone,
            slot,
            date_from,
            date_to,
            selected_scraps
        )

    # Yield fail
    def get_yield_fail_daily_headers(self):
        return self.db.get_yield_fail_daily_headers()

    def get_yield_fail_daily_data(self, date_from, date_to):
        return self.db.get_yield_fail_daily_data(date_from, date_to)

    def get_yield_fail_daily_chart_data(
        self,
        date_from,
        date_to,
        selected_scraps
    ):
        return self.db.get_yield_fail_daily_chart_data(
            date_from,
            date_to,
            selected_scraps
        )

    # Model
    def get_model_daily_headers(self):
        return self.db.get_model_daily_headers()

    def get_model_daily_summary(self, **kwargs):
        return self.db.get_model_daily_summary(**kwargs)

    def get_model_daily_chart_data(self, **kwargs):
        return self.db.get_model_daily_chart_data(**kwargs)

    # Alarm
    def get_alarm_summary(self, date_from, date_to):
        return self.db.get_alarm_summary(date_from, date_to)