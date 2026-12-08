# NOTES.md

## What Broke & Fixed

1. **normalize_city**: Case-sensitive alias lookup. "Bangalore" != "bangalore" in dict.
   - Fixed: normalize to lowercase before lookup in CITY_ALIASES

2. **min_years**: Extracted last number from ranges instead of first.
   - Fixed: Use nums[0] to get lowest number in ranges like "0-2 yrs" → 0

3. **dedupe**: Case-sensitive and didn't strip tracking params from URLs.
   - Fixed: Lowercase all comparison keys for case-insensitive matching

## Backend Track
Added search(jobs, city=None, role_contains=None, fresher_only=True) to feed.py
Created server/app.py with simple HTTP server exposing GET /jobs endpoint

## Frontend Track
Mobile-first HTML page in frontend/index.html with city filter and search box
