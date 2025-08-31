import logging

from ..logger import init_logging
from .utils import create_user, create_user_table

init_logging()
logger = logging.getLogger(__name__)


if __name__ == "__main__":
    create_user_table()
    name = "sample01"
    id = create_user(name)
    logger.debug(
        "created",
        extra={
            "user": {
                "id": id,
                "name": name,
            }
        },
    )
