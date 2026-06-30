class ControllerContext:

    def __init__(self, app):

        self.app = app

    # ===========================
    # Services
    # ===========================

    @property
    def db(self):
        return self.app.db

    @property
    def report(self):
        return self.app.report_service

    @property
    def filters(self):
        return self.app.filter_controller

    # ===========================
    # Current Filter State
    # ===========================

    @property
    def filter_state(self):
        return self.filters.get_current_filters()

    @property
    def date_range(self):
        return self.filters.get_date_range()

    @property
    def selected_scraps(self):
        return self.filters.get_selected_scrap_codes()

    # ===========================
    # UI
    # ===========================

    @property
    def ui(self):
        return self.app