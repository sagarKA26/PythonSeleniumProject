import logging
import os

class LogGen:
    @staticmethod
    def loggen():
        # Define logs directory
        log_dir = os.path.join(os.getcwd(), "logs")
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        # Define full log file path
        log_path = os.path.join(log_dir, "automation.log")

        # Configure logger
        logging.basicConfig(
            filename=log_path,
            format="%(asctime)s: %(levelname)s: %(message)s",
            datefmt="%m/%d/%Y %I:%M:%S %p",
            level=logging.DEBUG,
            force=True
        )

        logger = logging.getLogger()
        return logger