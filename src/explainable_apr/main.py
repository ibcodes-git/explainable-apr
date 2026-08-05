from explainable_apr.config import settings
from explainable_apr.config.settings import (
    MODEL_NAME,
    create_project_directories,
)
from explainable_apr.utils.logger import setup_logger


def main():
    create_project_directories()

    logger = setup_logger()

    logger.info("Starting Explainable APR prototype")
    logger.info("Configured model: %s", MODEL_NAME)

    print("Setup completed successfully.")


if __name__ == "__main__":
    main()

    print(settings.__file__)