import logging
import re
from datetime import date
from pathlib import Path

import requests
from bs4 import BeautifulSoup

from src.constants import PASSWORD, RESULTS_PAGE_URL, TOKEN_URL, USERNAME

logger = logging.getLogger(__name__)


def get_token() -> str:
    r = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "password",
            "username": USERNAME,
            "password": PASSWORD,
            "client_id": "acled",
        },
    )
    r.raise_for_status()
    return r.json()["access_token"]


def _find_xlsx_url(html: str) -> str | None:
    soup = BeautifulSoup(html, "html.parser")
    # Prefer the specific conflict index filename pattern
    for tag in soup.find_all("a", href=True):
        href = tag["href"]
        if re.search(r"weekly_index_scores.*\.xlsx?$", href, re.IGNORECASE):
            return href
    # Fall back to any xlsx link on the page
    for tag in soup.find_all("a", href=True):
        href = tag["href"]
        if re.search(r"\.xlsx?$", href, re.IGNORECASE):
            return href
    return None


def download_conflict_index(dest_dir: Path) -> Path:
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}

    logger.info("Fetching results page")
    page = requests.get(RESULTS_PAGE_URL, headers=headers)
    page.raise_for_status()

    xlsx_url = _find_xlsx_url(page.text)
    if not xlsx_url:
        raise RuntimeError(
            "No .xlsx download link found on the results page. "
            "The page may require cookie-based auth — check the URL structure."
        )

    filename = xlsx_url.split("/")[-1]
    logger.info("Downloading %s", filename)
    r = requests.get(xlsx_url, headers=headers)
    r.raise_for_status()

    dest_path = dest_dir / filename
    dest_path.write_bytes(r.content)
    logger.info("Saved to %s", dest_path)
    return dest_path
