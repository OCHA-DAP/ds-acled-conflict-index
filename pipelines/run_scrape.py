import logging
import tempfile
from pathlib import Path

import ocha_stratus as stratus

from src.constants import PROJECT_PREFIX
from src.scraper import download_conflict_index

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        local_path, valid_date = download_conflict_index(Path(tmp))
        blob_name = f"{PROJECT_PREFIX}/raw/acled/{valid_date}_weekly-conflict-index.xlsx"
        logger.info("Uploading to blob: %s", blob_name)
        container_client = stratus.get_container_client(stage="dev", write=True)
        blob_client = container_client.get_blob_client(blob_name)
        blob_client.upload_blob(local_path.read_bytes(), overwrite=True)
        logger.info("Done")


if __name__ == "__main__":
    main()
