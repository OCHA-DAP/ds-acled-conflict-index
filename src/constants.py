import os

PROJECT_PREFIX = "ds-acled-conflict-index"
TOKEN_URL = "https://acleddata.com/oauth/token"
RESULTS_PAGE_URL = "https://acleddata.com/results/weekly-conflict-index-results"

USERNAME = os.getenv("ACLED_USERNAME")
PASSWORD = os.getenv("ACLED_PASSWORD")
