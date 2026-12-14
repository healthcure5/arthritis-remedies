#!/usr/bin/env python3
"""Hingewell Co free helper: builds a daily brief for the scheduled tasks.

Runs on GitHub Actions (free for this public repo), so it costs no Claude
credits and works even when the laptop is asleep. It does the mechanical
gathering only; choosing, writing and judging stay with the tasks.

Modes:
  morning  full brief: studies, news, cold snaps, observances, search
           suggestions, fresh forum questions, recent post topics, site check
  refresh  fresh forum questions only (before the midday and evening answer runs)

Standard library only. Every source is optional: if one can't be reached the
brief says so and moves on.
"""
import datetime as dt
import email.utils
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "helper" / "briefs"
UA = "HingewellCoHelper/1.0 (+https://www.hingewellco.com)"
TIMEOUT = 20

try:
    from zoneinfo import ZoneInfo
    ET_TZ = ZoneInfo("America/New_York")
except Exception:  # pragma: no cover
    ET_TZ = dt.timezone(dt.timedelta(hours=-5))

NOW = dt.datetime.now(ET_TZ)
TODAY = NOW.date()
problems = []


def get(url, accept="*/*"):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read()


def clean(text, limit=220):
    text = html.unescape(re.sub(r"<[^>]+>", " ", text or ""))
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def section(fn):
    """Run one source; never let a failure stop the brief."""
    try:
        return fn()
    except Exception as e:  # noqa: BLE001
        problems.append(f"{fn.__name__}: {type(e).__name__}: {clean(str(e), 120)}")
        return None


# ---------- studies (PubMed, the primary source) ----------
def pubmed():
    term = ("(arthritis[tiab] OR osteoarthritis[tiab] OR \"rheumatoid arthritis\"[tiab] "
            "OR gout[tiab] OR \"psoriatic arthritis\"[tiab] OR \"joint pain\"[tiab]) "
            "AND (\"randomized controlled trial\"[pt] OR \"meta-analysis\"[pt] OR "
            "\"systematic review\"[pt] OR cohort[tiab])")
    q = urllib.parse.urlencode({"db": "pubmed", "term": term, "reldate": 3, "datetype": "edat",
                                "retmax": 20, "sort": "date", "retmode": "json"})
    ids = json.loads(get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?" + q))[
        "esearchresult"]["idlist"]
    if not ids:
        return []
    s = json.loads(get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?"
                       + urllib.parse.urlencode({"db": "pubmed", "id": ",".join(ids), "retmode": "json"})))
    out = []
    for i in ids:
        d = s["result"].get(i, {})
        types = [t for t in d.get("pubtype", []) if t not in ("Journal Article", "English Abstract")]
        out.append({
            "title": clean(d.get("title"), 200),
            "journal": d.get("fulljournalname") or d.get("source"),
            "published": d.get("pubdate"),
            "type": ", ".join(types) or "check the paper",
            "url": f"https://pubmed.ncbi.nlm.nih.gov/{i}/",
        })
    return out


# ---------- news (RSS) ----------
FEEDS = [
    ("ScienceDaily, arthritis", "https://www.sciencedaily.com/rss/health_medicine/arthritis.xml"),
    ("NIH news releases", "https://www.nih.gov/news-releases/feed.xml"),
    ("Google News, arthritis (2 days)",
     "https://news.google.com/rss/search?q=arthritis+when:2d&hl=en-US&gl=US&ceid=US:en"),
    ("Google News, joint pain (2 days)",
     "https://news.google.com/rss/search?q=%22joint+pain%22+when:2d&hl=en-US&gl=US&ceid=US:en"),
]
KEEP = re.compile(r"arthrit|joint|rheumat|osteo|gout|lupus|cartilage|knee|hip\b|stiff|musculo|"
                  r"chronic pain|back pain|fibromyalg|inflamm", re.I)
SKIP = re.compile(r"\bcats?\b|\bdogs?\b|\bpets?\b|obituar|funeral|light$", re.I)


def rss():
    out = []
    for name, url in FEEDS:
        try:
            root = ET.fromstring(get(url, "application/rss+xml, application/xml"))
        except Exception as e:  # noqa: BLE001
            problems.append(f"news feed '{name}': {type(e).__name__}")
            continue
        n = 0
        for item in root.iter("item"):
            title = clean(item.findtext("title"), 180)
            if not KEEP.search(title) or SKIP.search(title):
                continue
            raw_date = item.findtext("pubDate") or ""
            try:
                when = email.utils.parsedate_to_datetime(raw_date)
                if (NOW - when).days > 3:
                    continue
            except Exception:  # noqa: BLE001
                pass
            out.append({"source": name, "title": title, "date": clean(raw_date, 40),
                        "url": (item.findtext("link") or "").strip()})
            n += 1
            if n >= 8:
                break
    return out


# ---------- weather: cold snaps and pressure drops in big US cities ----------
CITIES = [("Orlando", 28.54, -81.38), ("New York", 40.71, -74.01), ("Chicago", 41.88, -87.63),
          ("Atlanta", 33.75, -84.39), ("Dallas", 32.78, -96.80), ("Denver", 39.74, -104.99),
          ("Los Angeles", 34.05, -118.24), ("Seattle", 47.61, -122.33), ("Minneapolis", 44.98, -93.27),
          ("Boston", 42.36, -71.06), ("Phoenix", 33.45, -112.07), ("Miami", 25.76, -80.19)]


def weather():
    lat = ",".join(str(c[1]) for c in CITIES)
    lon = ",".join(str(c[2]) for c in CITIES)
    q = urllib.parse.urlencode({"latitude": lat, "longitude": lon, "timezone": "America/New_York",
                                "daily": "temperature_2m_min,temperature_2m_max,precipitation_sum",
                                "hourly": "pressure_msl", "temperature_unit": "fahrenheit",
                                "past_days": 1, "forecast_days": 3})
    data = json.loads(get("https://api.open-meteo.com/v1/forecast?" + q))
    if isinstance(data, dict):
        data = [data]
    rows = []
    for (city, _, _), d in zip(CITIES, data):
        mins = d["daily"]["temperature_2m_min"]
        p = [x for x in d["hourly"]["pressure_msl"] if x is not None]
        # past day vs next 2 days
        drop_min = mins[1] - min(mins[2:]) if len(mins) > 2 else 0
        pdrop = (max(p[:48]) - min(p[24:72])) if len(p) >= 72 else 0
        flag = []
        if drop_min >= 12:
            flag.append(f"lows falling {drop_min:.0f}°F")
        if min(mins[1:]) <= 32:
            flag.append(f"freezing (low {min(mins[1:]):.0f}°F)")
        if pdrop >= 10:
            flag.append(f"pressure dropping about {pdrop:.0f} hPa")
        rows.append({"city": city, "low_today": mins[1], "lows_next": mins[2:], "flags": flag})
    return rows


# ---------- observances (fixed dates only; floating ones must be checked) ----------
FIXED = {
    (1, 1): "New Year's Day", (2, 14): "Valentine's Day", (3, 17): "St. Patrick's Day",
    (5, 20): "World Autoimmune Arthritis Day", (6, 14): "Flag Day", (7, 4): "Independence Day",
    (10, 12): "World Arthritis Day", (10, 31): "Halloween", (11, 11): "Veterans Day",
    (12, 21): "Winter solstice (about; check the year)", (12, 24): "Christmas Eve",
    (12, 25): "Christmas Day", (12, 26): "Boxing Day (UK, Canada, Australia)",
    (12, 31): "New Year's Eve",
}
MONTHS = {5: "Arthritis Awareness Month (US)", 9: "Healthy Aging Month",
          7: "Juvenile Arthritis Awareness Month"}


def observances():
    out = []
    for k in range(0, 8):
        d = TODAY + dt.timedelta(days=k)
        if (d.month, d.day) in FIXED:
            out.append(f"{d:%a %b} {d.day}: {FIXED[(d.month, d.day)]}")
    if TODAY.month in MONTHS:
        out.append(f"All month: {MONTHS[TODAY.month]}")
    return out


# ---------- real search suggestions (for "search" posts and topic ideas) ----------
SEEDS = ["arthritis", "why does arthritis", "arthritis in hands", "morning stiffness",
         "can arthritis", "arthritis at 30", "rheumatoid arthritis", "osteoarthritis knee",
         "arthritis pain at night", "best thing for arthritis"]


def suggestions():
    out = {}
    for s in SEEDS:
        try:
            raw = get("https://suggestqueries.google.com/complete/search?"
                      + urllib.parse.urlencode({"client": "firefox", "hl": "en", "gl": "us", "q": s}))
            out[s] = json.loads(raw.decode("utf-8", "replace"))[1][:8]
        except Exception as e:  # noqa: BLE001
            problems.append(f"suggestions '{s}': {type(e).__name__}")
    return out


# ---------- fresh questions on Reddit (public, read-only) ----------
SUBS = ["Arthritis", "rheumatoid", "Osteoarthritis", "ChronicPain", "Fibromyalgia", "Gout"]
QUESTION = re.compile(r"\?|anyone|tips|help|advice|how do|what helps|does anyone|is it normal|new to|diagnos",
                      re.I)


def reddit():
    out = []
    for sub in SUBS:
        try:
            data = json.loads(get(f"https://www.reddit.com/r/{sub}/new.json?limit=30&raw_json=1"))
        except Exception as e:  # noqa: BLE001
            problems.append(f"Reddit refused the helper ({type(e).__name__}); "
                            "the answer tasks find fresh questions themselves")
            break
        for c in data.get("data", {}).get("children", []):
            p = c["data"]
            age_h = (NOW.timestamp() - p.get("created_utc", 0)) / 3600
            text = f"{p.get('title', '')} {p.get('selftext', '')[:300]}"
            if age_h > 30 or not QUESTION.search(text) or p.get("stickied"):
                continue
            out.append({"sub": sub, "title": clean(p.get("title"), 160), "hours_ago": round(age_h, 1),
                        "comments": p.get("num_comments", 0),
                        "url": "https://www.reddit.com" + p.get("permalink", "")})
    out.sort(key=lambda x: (x["comments"], x["hours_ago"]))  # least answered, then newest
    return out[:30]


# ---------- fresh questions on Bluesky and Mastodon (public, read-only) ----------
def fediverse():
    out = []
    try:
        q = urllib.parse.urlencode({"q": "arthritis", "sort": "latest", "limit": 50})
        data = json.loads(get("https://public.api.bsky.app/xrpc/app.bsky.feed.searchPosts?" + q))
        for p in data.get("posts", []):
            rec = p.get("record", {})
            text = rec.get("text", "")
            when = dt.datetime.fromisoformat(rec.get("createdAt", "").replace("Z", "+00:00"))
            age_h = (NOW - when).total_seconds() / 3600
            if age_h > 30 or not QUESTION.search(text):
                continue
            rkey = p.get("uri", "").rsplit("/", 1)[-1]
            handle = p.get("author", {}).get("handle", "")
            out.append({"where": "Bluesky", "title": clean(text, 160), "hours_ago": round(age_h, 1),
                        "comments": p.get("replyCount", 0),
                        "url": f"https://bsky.app/profile/{handle}/post/{rkey}"})
    except Exception as e:  # noqa: BLE001
        problems.append(f"Bluesky search: {type(e).__name__}")
    for tag in ("arthritis", "rheumatoidarthritis", "chronicpain"):
        try:
            data = json.loads(get(f"https://mastodon.social/api/v1/timelines/tag/{tag}?limit=40"))
        except Exception as e:  # noqa: BLE001
            problems.append(f"Mastodon #{tag}: {type(e).__name__}")
            continue
        for p in data:
            text = clean(p.get("content", ""), 300)
            when = dt.datetime.fromisoformat(p.get("created_at", "").replace("Z", "+00:00"))
            age_h = (NOW - when).total_seconds() / 3600
            if age_h > 30 or not QUESTION.search(text):
                continue
            out.append({"where": f"Mastodon #{tag}", "title": clean(text, 160), "hours_ago": round(age_h, 1),
                        "comments": p.get("replies_count", 0), "url": p.get("url", "")})
    seen, uniq = set(), []
    for o in sorted(out, key=lambda x: (x["comments"], x["hours_ago"])):
        if o["url"] in seen:
            continue
        seen.add(o["url"]); uniq.append(o)
    return uniq[:20]


# ---------- recent post topics from the repo (avoid repeats) ----------
def recent_posts():
    out = []
    days = ROOT / "social-kit" / "days"
    for f in list(days.glob("*/modern.json")) + list(days.glob("*/posts.json")):
        m = re.fullmatch(r"d(\d{2})(\d{2})", f.parent.name)
        if not m:
            continue
        try:
            day = dt.date(TODAY.year, int(m.group(1)), int(m.group(2)))
        except ValueError:
            continue
        if day > TODAY:
            day = day.replace(year=TODAY.year - 1)
        if (TODAY - day).days > 8:
            continue
        try:
            items = json.loads(f.read_text())
        except Exception:  # noqa: BLE001
            continue
        if isinstance(items, dict):
            items = items.get("posts", [])
        for it in items:
            h = clean(it.get("headline") or it.get("title") or "", 120)
            if h:
                out.append(f"{f.parent.name}: {h}")
    return out


# ---------- site check (offline: every internal link and sitemap page exists) ----------
def site_check():
    pages = [p for p in ROOT.glob("*.html")] + list((ROOT / "es").glob("*.html"))
    missing = {}
    for p in pages:
        txt = p.read_text(errors="ignore")
        for href in re.findall(r'href="([^"#?]+)', txt):
            if "+" in href or href.startswith(("sms:", "{", "$")):
                continue
            if href.startswith(("http", "mailto:", "tel:", "javascript:", "data:")):
                if "hingewellco.com/" not in href:
                    continue
                href = href.split("hingewellco.com", 1)[1]
            base = ROOT if href.startswith("/") else p.parent
            target = (base / href.lstrip("/")).resolve()
            if target.is_dir():
                target = target / "index.html"
            if not target.exists() and not target.with_suffix(".html").exists():
                missing.setdefault(href, set()).add(p.name)
    sm = ROOT / "sitemap.xml"
    sm_missing = []
    if sm.exists():
        for loc in re.findall(r"<loc>https?://[^/]+/([^<]*)</loc>", sm.read_text()):
            t = ROOT / loc
            if loc and not (t.exists() or (t / "index.html").exists() or t.with_suffix(".html").exists()):
                sm_missing.append(loc)
    return {"broken_links": {k: sorted(v)[:5] for k, v in sorted(missing.items())[:40]},
            "sitemap_missing": sm_missing[:40]}


# ---------- write ----------
def md_list(items, fmt):
    return "\n".join(fmt(i) for i in items) if items else "- (nothing found)"


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "morning"
    OUT.mkdir(parents=True, exist_ok=True)
    stamp = NOW.strftime("%Y-%m-%d")
    data = {"made": NOW.isoformat(timespec="minutes"), "mode": mode}
    data["forum_questions"] = section(reddit) or []
    data["social_questions"] = section(fediverse) or []
    if mode == "morning":
        data["studies"] = section(pubmed) or []
        data["news"] = section(rss) or []
        data["weather"] = section(weather) or []
        data["observances"] = section(observances) or []
        data["search_suggestions"] = section(suggestions) or {}
        data["recent_posts"] = section(recent_posts) or []
        data["site_check"] = section(site_check) or {}
    data["problems"] = problems

    if mode == "refresh":
        path = OUT / f"{stamp}-forums-{NOW:%H%M}.md"
        lines = [f"# Fresh forum questions, {NOW:%a %b %d, %I:%M %p} ET", "",
                 "Least answered first. Read each post fully before answering; these are leads, not facts.", "",
                 md_list(data["forum_questions"],
                         lambda q: f"- r/{q['sub']} · {q['hours_ago']} h ago · {q['comments']} replies: "
                                   f"{q['title']} {q['url']}")]
        if problems:
            lines += ["", "## Couldn't reach", *[f"- {p}" for p in problems]]
        path.write_text("\n".join(lines) + "\n")
        (OUT / "latest-forums.md").write_text(path.read_text())
        print(path)
        return

    flagged = [w for w in data["weather"] if w["flags"]]
    sc = data["site_check"] or {}
    lines = [
        f"# Hingewell Co daily brief, {NOW:%A %B %d, %Y}",
        f"Made {NOW:%I:%M %p} ET by the free helper (GitHub Actions, no Claude credits).",
        "This is raw material, not truth: open the primary source before any fact goes into a post or answer.",
        "",
        "## New studies (PubMed, last 3 days, trials, reviews and cohorts)",
        md_list(data["studies"], lambda s: f"- {s['title']} | {s['journal']} | published {s['published']} | "
                                            f"type: {s['type']} | {s['url']}"),
        "",
        "## News (last 1 to 2 days)",
        md_list(data["news"], lambda n: f"- [{n['source']}] {n['title']} ({n['date']}) {n['url']}"),
        "",
        "## Weather hooks (cold snaps, freezing lows, pressure drops)",
        md_list(flagged, lambda w: f"- {w['city']}: {', '.join(w['flags'])}"),
        "",
        "## Dates in the next 7 days (fixed dates only; check floating holidays yourself)",
        md_list(data["observances"], lambda o: f"- {o}"),
        "",
        "## What people are typing into Google right now (real suggestions, collected today)",
    ]
    for seed, sug in (data["search_suggestions"] or {}).items():
        lines.append(f"- \"{seed}\": " + " / ".join(sug))
    if not data["search_suggestions"]:
        lines.append("- (couldn't collect; gather fresh ones yourself before a search post)")
    lines += [
        "",
        "## Fresh questions on Reddit (last 30 hours, least answered first)",
        md_list(data["forum_questions"],
                lambda q: f"- r/{q['sub']} · {q['hours_ago']} h ago · {q['comments']} replies: {q['title']} {q['url']}"),
        "",
        "## Fresh questions on Bluesky and Mastodon (last 30 hours, least answered first)",
        md_list(data["social_questions"],
                lambda q: f"- {q['where']} · {q['hours_ago']} h ago · {q['comments']} replies: {q['title']} {q['url']}"),
        "",
        "## Our posts in the last 8 days (don't repeat these topics)",
        md_list(data["recent_posts"], lambda p: f"- {p}"),
        "",
        "## Site check",
        "\n".join(f"- broken link: {k} (linked from {', '.join(v)})"
                  for k, v in (sc.get("broken_links") or {}).items()) or "- links: none broken",
        md_list(sc.get("sitemap_missing") or [], lambda x: f"- sitemap page missing: {x}")
        if sc.get("sitemap_missing") else "- sitemap: every page exists",
    ]
    if problems:
        lines += ["", "## Couldn't reach (the task should check these itself)", *[f"- {p}" for p in problems]]
    path = OUT / f"{stamp}.md"
    path.write_text("\n".join(lines) + "\n")
    (OUT / f"{stamp}.json").write_text(json.dumps(data, indent=1, default=str))
    (OUT / "latest.md").write_text(path.read_text())
    # keep 21 days of briefs
    for f in OUT.glob("20*"):
        try:
            if (TODAY - dt.date.fromisoformat(f.name[:10])).days > 21:
                f.unlink()
        except ValueError:
            pass
    print(path)


if __name__ == "__main__":
    main()
