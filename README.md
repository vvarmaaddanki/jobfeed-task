# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Fixes Applied

1. **normalize_city**: Case-insensitive alias lookup (bangalore -> Bengaluru)
2. **min_years**: Extract first number from ranges (0-2 yrs -> 0)
3. **dedupe**: Case-insensitive comparison

## API

```bash
cd server && python app.py
# GET /jobs?city=Pune&q=analyst
```

## Frontend

Open `frontend/index.html` in a browser.
