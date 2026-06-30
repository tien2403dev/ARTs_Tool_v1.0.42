class BaseController:

    def __init__(self, context):

        self.context = context

    @property
    def ui(self):
        return self.context.ui

    @property
    def db(self):
        return self.context.db

    @property
    def report(self):
        return self.context.report

    @property
    def filters(self):
        return self.context.filter_state

    @property
    def scraps(self):
        return self.context.selected_scraps

    @property
    def date_range(self):
        return self.context.date_range