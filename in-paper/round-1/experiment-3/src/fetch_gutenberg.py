import re, sys, time, urllib.request
from pathlib import Path
# public-domain English books (Project Gutenberg); IDs chosen by hand
IDS = [1342,84,11,2701,98,345,174,1661,2600,76,219,1400,1260,768,236,55,158,161,164,205,215,244,374,394,408,514,521,541,600,730,805,829,844,910,926,1952,2554,2641,3207,4300,5200,6130,28054,46,1184,2814,3600,4363,16328,23,96,135,1232,2148]
out = Path(__file__).resolve().parent / "data" / "tok_corpus.txt"
out.parent.mkdir(parents=True, exist_ok=True)
total = 0
kept = []
with out.open("w", encoding="utf-8") as f:
    for i in IDS:
        if total > 50_000_000: break
        for url in (f"https://www.gutenberg.org/cache/epub/{i}/pg{i}.txt", f"https://www.gutenberg.org/files/{i}/{i}-0.txt"):
            try:
                raw = urllib.request.urlopen(url, timeout=60).read().decode("utf-8", "ignore")
                break
            except Exception as e:
                raw = None
        if raw is None: print("skip", i); continue
        s = re.search(r"\*\*\* ?START OF.*?\*\*\*", raw); e = re.search(r"\*\*\* ?END OF.*?\*\*\*", raw)
        body = raw[s.end() if s else 0: e.start() if e else len(raw)]
        body = "\n".join(l.strip() for l in body.splitlines() if l.strip())
        f.write(body + "\n"); total += len(body.encode()); kept.append(i)
        time.sleep(0.5)
print("books", len(kept), "bytes", total)
