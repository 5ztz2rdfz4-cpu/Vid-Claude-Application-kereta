# Search Wikimedia Commons and download candidates + a numbered contact sheet.
# python3 commons.py <outdir> <tag> "<query>" [n]
import sys, json, os, time, urllib.error, urllib.request, urllib.parse, subprocess
out, tag, q = sys.argv[1], sys.argv[2], sys.argv[3]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 8
os.makedirs(out, exist_ok=True)
def get(url):
    for k in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(8 * (k + 1))
    raise RuntimeError("429")
UA = {"User-Agent": "SalamVideoKit/1.0 (internal marketing video tool; python-urllib)"}
u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search", "gsrsearch": q + " filetype:bitmap", "gsrnamespace": 6, "gsrlimit": n * 3, "prop": "imageinfo", "iiprop": "url|size|mime", "iiurlwidth": 1280})
d = json.loads(get(u))
pages = sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
files = []
for p in pages:
    ii = p["imageinfo"][0]
    if ii["mime"] not in ("image/jpeg", "image/png") or ii["width"] < 900: continue
    f = os.path.join(out, f"{tag}{len(files)}.jpg")
    try:
        raw = get(ii.get("thumburl") or ii["url"]); time.sleep(2.5)
        if len(raw) > 25e6: continue
        open(f + ".raw", "wb").write(raw)
        subprocess.run(f'ffmpeg -nostdin -loglevel error -y -i "{f}.raw" -vf "scale=\'min(1600,iw)\':-2" -q:v 2 "{f}"', shell=True, check=True); os.remove(f + ".raw")
    except Exception as e: print("fail", e); continue
    files.append(f); print(len(files) - 1, p["title"], ii["width"], ii["height"])
    if len(files) >= n: break
if files:
    args = " ".join(f'-i "{f}"' for f in files)
    fl = ";".join(f"[{i}]scale=300:200:force_original_aspect_ratio=increase,crop=300:200,drawtext=text='{i}':x=8:y=6:fontsize=36:fontcolor=yellow:borderw=3[v{i}]" for i in range(len(files)))
    cols = 4; rows = (len(files) + cols - 1) // cols
    lay = "|".join(f"{(i%cols)*300}_{(i//cols)*200}" for i in range(len(files)))
    subprocess.run(f'ffmpeg -nostdin -loglevel error -y {args} -filter_complex "{fl};{"".join(f"[v{i}]" for i in range(len(files)))}xstack=inputs={len(files)}:layout={lay}:fill=black" -frames:v 1 "{out}/{tag}_sheet.jpg"' if len(files) > 1 else f'cp "{files[0]}" "{out}/{tag}_sheet.jpg"', shell=True)
