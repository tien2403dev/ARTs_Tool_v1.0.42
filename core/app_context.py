class AppContext:
    def __init__(
        self,
        main_window,
        db,
        report_service,
        filter_controller
    ):
        self.main_window = main_window
        self.db = db
        self.report_service = report_service
        self.filter_controller = filter_controller

    @property
    def filters(self):
        return self.filter_controller.get_current_filters()

    @property
    def date_range(self):
        return self.filter_controller.get_date_range()

    @property
    def selected_scraps(self):
        return self.filter_controller.get_selected_scrap_codes()