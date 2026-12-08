"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re, os

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path=None):
    if path is None:
        path = os.path.join(os.path.dirname(__file__), '..', 'data', 'jobs.json')
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (j["company"].lower(), j["title"].lower(), j["city"].lower())
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Search jobs with optional filters. Returns JSON sorted newest first."""
    results = jobs.copy()

    if fresher_only:
        results = [j for j in results if is_fresher(j)]

    if city:
        city_lower = city.lower()
        results = [j for j in results if j.get("city", "").lower() == city_lower]

    if role_contains:
        q_lower = role_contains.lower()
        results = [j for j in results if q_lower in j.get("title", "").lower()]

    seen = set()
    unique = []
    for j in results:
        key = (j.get("title", "").lower(), j.get("company", "").lower(), j.get("city", "").lower())
        if key not in seen:
            seen.add(key)
            unique.append(j)

    results = unique
    results.sort(key=lambda x: x.get("posted_on", ""), reverse=True)

    for j in results:
        j["city"] = normalize_city(j.get("city", ""))

    return results
