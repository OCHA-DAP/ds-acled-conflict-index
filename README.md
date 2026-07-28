# ds-acled-conflict-index

Downloads the weekly ACLED conflict index Excel file and stores it in Azure blob storage.

## How it works

1. Authenticates with ACLED via OAuth2 password flow
2. Fetches the [weekly conflict index results page](https://acleddata.com/results/weekly-conflict-index-results) and parses the `.xlsx` download link
3. Uploads the file to blob storage at `ds-acled-conflict-index/raw/acled/<filename>.xlsx`

Runs every Monday at 09:00 UTC via GitHub Actions, or can be triggered manually.

## Running locally

```bash
ACLED_USERNAME=you@email.com \
ACLED_PASSWORD=yourpassword \
DSCI_AZ_BLOB_DEV_SAS_WRITE=... \
uv run python pipelines/run_scrape.py
```

## Secrets

| Secret | Description | Source |
|---|---|---|
| `ACLED_USERNAME` | ACLED account email | **must be set on this repo** |
| `ACLED_PASSWORD` | ACLED account password | **must be set on this repo** |
| `DSCI_AZ_BLOB_DEV_SAS_WRITE` | Azure blob write SAS token | inherited from the `OCHA-DAP` org |

`ACLED_USERNAME` / `ACLED_PASSWORD` are **not** org-level secrets — they have to be
set per repo (`gh secret set ACLED_USERNAME -R OCHA-DAP/ds-acled-conflict-index`).
The sibling `ds-acled-fetcher` repo sets its own copies of the same credentials.
