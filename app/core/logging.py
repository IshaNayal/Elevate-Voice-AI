## Logging ka matlab: application mein kya ho raha hai, errors aa rahe hain ya requests process ho rahi hain — unka record maintain karna.


import logging
import sys


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )

    return logging.getLogger("elevatevoice")