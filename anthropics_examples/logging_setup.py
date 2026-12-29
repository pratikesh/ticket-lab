import logging

def setup_logging() -> None:
    level = getattr(logging, 'INFO', logging.INFO)

    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)-8s | %(filename)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.StreamHandler(),                  # Prints to terminal
            logging.FileHandler("app.log", encoding="utf-8"),  # Saves to app.log
        ],
    )