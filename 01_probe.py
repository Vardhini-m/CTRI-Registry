"""
STEP 1 - PROBE. Saves a few raw CTRI pages to probe_output/ so we can see the real HTML
before writing the real scraper. Makes only a handful of requests, politely spaced.

Usage (run from the repository folder):
    python scripts/01_probe.py "PASTE_THE_FULL_SAMPLE_RECORD_LINK_HERE"

What it does:
  1. Downloads the record page you give it.
  2. Tries the two neighbouring numeric IDs (the link ID looks like base64 of a number)
     to test whether CTRI record IDs are sequential.
  3. Downloads the CTRI home page and search page so we can see how to build the record list.
"""
import base64, re, sys, time, pathlib
import requests

OUT = pathlib.Path("probe_output")
OUT.mkdir(exist_ok=True)
DELAY = 5  # seconds between requests - be polite to a public government site
HEADERS = {"User-Agent": "ISCR-poster-research (academic registry audit; contact: YOUR_EMAIL_HERE)"}


def get(url, name):
    try:
        r = requests.get(url, headers=HEADERS, timeout=30)
        (OUT / name).write_text(r.text, encoding="utf-8", errors="replace")
        print(f"[{r.status_code}] {len(r.text):>7} chars  ->  {name}")
        return r
    except Exception as e:
        print(f"[FAILED] {name}: {e}")
    finally:
        time.sleep(DELAY)


def main():
    if len(sys.argv) < 2:
        sys.exit("Give the full record link as the argument (in quotes).")
    url = sys.argv[1]
    get(url, "record_sample.html")

    m = re.search(r"EncHid=([A-Za-z0-9=]+)", url)
    if m:
        num = int(base64.b64decode(m.group(1)).decode())
        print("Decoded ID:", num)
        for n in (num - 1, num + 1):
            enc = base64.b64encode(str(n).encode()).decode()
            get(url.replace(m.group(1), enc), f"record_id_{n}.html")
    else:
        print("No EncHid=... found in the link; skipping neighbour test.")

    get("https://ctri.nic.in/Clinicaltrials/login.php", "home.html")
    get("https://ctri.nic.in/Clinicaltrials/advancesearchmain.php", "search.html")
    print("\nDone. Zip or attach the probe_output folder and send it back to Claude.")


main()
