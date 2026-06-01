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
DSCI_AZ_ENDPOINT=... \
uv run python pipelines/run_scrape.py
```

## Secrets

| Secret | Description |
|---|---|
| `ACLED_USERNAME` | ACLED account email |
| `ACLED_PASSWORD` | ACLED account password |
| `DSCI_AZ_BLOB_DEV_SAS_WRITE` | Azure blob write SAS token |
| `DSCI_AZ_ENDPOINT` | Azure blob endpoint URL |
