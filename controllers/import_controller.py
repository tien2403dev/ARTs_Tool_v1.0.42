from ui.dialogs.import_dialog import ImportDialog
from ui.dialogs.loading_dialog import LoadingDialog
from workers.import_worker import ImportWorker


class ImportController:
    def __init__(self, parent):
        self.parent = parent
        self.worker = None
        self.loading_dialog = None

    def import_logs(self):
        dialog = ImportDialog()

        if not dialog.exec_():
            return

        self.worker = ImportWorker(
            dialog.selected_folder,
            dialog.selected_date
        )

        self.loading_dialog = LoadingDialog()
        self.loading_dialog.show()

        self.worker.finished.connect(
            self.import_finished
        )

        self.worker.error.connect(
            self.import_error
        )

        self.worker.start()

    def import_finished(self):
        if self.loading_dialog:
            self.loading_dialog.close()

        self.parent.load_table()

    def import_error(self, message):
        if self.loading_dialog:
            self.loading_dialog.close()

        self.parent.show_error(message)