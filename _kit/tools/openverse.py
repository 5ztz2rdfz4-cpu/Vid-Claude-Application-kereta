# Search Openverse (CC images, commercial-use licences) -> candidates + numbered contact sheet.
# python3 openverse.py <outdir> <tag> "<query>" [n]
import sys, json, os, time, urllib.request, urllib.parse, subprocess
out, tag, q = sys.argv[1], sys.argv[2], sys.argv[3]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 8
os.makedirs(out, exist_ok=True)
UA = {"User-Agent": "SalamVideoKit/1.0 (internal marketing video tool; python-urllib)"}
u = "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode({"q": q, "page_size": n * 3, "license_type": "commercial", "size": "large"})
d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read())
files = []
for r in d.get("results", []):
    if (r.get("width") or 0) < 1000 or "wikimedia" in r["url"]: continue
    f = os.path.join(out, f"{tag}{len(files)}.jpg")
    try:
        raw = urllib.request.urlopen(urllib.request.Request(r["url"], headers=UA), timeout=40).read()
        open(f + ".raw", "wb").write(raw)
        subprocess.run(f'ffmpeg -nostdin -loglevel error -y -i "{f}.raw" -vf "scale=\'min(1600,iw)\':-2" -q:v 2 "{f}"', shell=True, check=True); os.remove(f + ".raw")
    except Exception as e: print("skip", r["url"][:60], e); continue
    files.append(f); print(len(files) - 1, r["title"][:60], r["width"], r["height"], r["license"], r.get("creator", "")[:30])
    if len(files) >= n: break
if files:
    args = " ".join(f'-i "{f}"' for f in files)
    fl = ";".join(f"[{i}]scale=300:200:force_original_aspect_ratio=increase,crop=300:200,drawtext=text='{i}':x=8:y=6:fontsize=36:fontcolor=yellow:borderw=3[v{i}]" for i in range(len(files)))
    lay = "|".join(f"{(i%4)*300}_{(i//4)*200}" for i in range(len(files)))
    subprocess.run(f'ffmpeg -nostdin -loglevel error -y {args} -filter_complex "{fl};{"".join(f"[v{i}]" for i in range(len(files)))}xstack=inputs={len(files)}:layout={lay}:fill=black" -frames:v 1 "{out}/{tag}_sheet.jpg"' if len(files)>1 else f'cp "{files[0]}" "{out}/{tag}_sheet.jpg"', shell=True)
