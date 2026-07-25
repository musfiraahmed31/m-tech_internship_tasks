import traceback
from utils.logging_service import LoggingService
from utils.notification_service import NotificationService

class ErrorHandler:
    @staticmethod
    def handle(e, context="An error occurred"):
        LoggingService.error(f"{context}: {str(e)}", exc_info=True)
        NotificationService.show_error("Application Error", f"{context}.\n\nDetails: {str(e)}")
