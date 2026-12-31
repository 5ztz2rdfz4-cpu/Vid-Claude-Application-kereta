# ElevenLabs word list (JSON: [{"text","start","end"},...]) -> times.json for _kit/ads.py. Usage: words2times.py <project_dir> <words.json>
import sys, json, re, os
P, F = sys.argv[1], sys.argv[2]
say = re.sub(r"\{([^|}]+)\|([^}]+)\}", r"\2", open(os.path.join(P, "vo.txt")).read()).split()
D = json.load(open(F)); w = [x for x in (D["words"] if isinstance(D, dict) else D) if x.get("type", "word") == "word"]
k = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
assert len(say) == len(w), (P, len(say), len(w))
bad = [(a, b["text"]) for a, b in zip(say, w) if k(a) != k(b["text"])]; assert not bad, bad
json.dump([[x["start"], x["end"]] for x in w], open(os.path.join(P, "times.json"), "w")); print(P, len(w), "words", w[-1]["end"])
