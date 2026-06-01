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


def download_conflict_index(dest_dir: Path) -> tuple[Path, date]:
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

    logger.info("Downloading Excel from %s", xlsx_url)
    r = requests.get(xlsx_url, headers=headers)
    r.raise_for_status()

    # Infer date from Content-Disposition filename or fall back to today
    valid_date = _infer_date(xlsx_url, r.headers)
    filename = f"{valid_date}_weekly-conflict-index.xlsx"
    dest_path = dest_dir / filename
    dest_path.write_bytes(r.content)
    logger.info("Saved to %s", dest_path)
    return dest_path, valid_date


def _infer_date(url: str, headers: dict) -> date:
    # Try Content-Disposition header first
    cd = headers.get("Content-Disposition", "")
    m = re.search(r"(\d{4}-\d{2}-\d{2})", cd)
    if m:
        return date.fromisoformat(m.group(1))
    # Try the URL itself
    m = re.search(r"(\d{4}-\d{2}-\d{2})", url)
    if m:
        return date.fromisoformat(m.group(1))
    return date.today()
