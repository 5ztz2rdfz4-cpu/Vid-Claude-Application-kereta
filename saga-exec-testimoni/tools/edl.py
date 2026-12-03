# Edit decision list -> cleaned voice track + timeline (parts, video subs, word timings).
#
# The raw clip's audio is denoised (spectral, profile from its quietest frames) and mastered once
# (EQ / de-ess / compressor / gate / limiter / -15 LUFS). Then each part's keep-ranges (source
# seconds) are snapped to the quietest nearby point, long pauses inside are tightened, and the
# pieces are joined with short fades. Caption words are force-aligned (MMS) on the output track.
#
#   python3 tools/edl.py RAW.mov [VOICE_FULL.wav]    (from the project root)
#   -> assets/audio/voice.wav, tools/timeline.json
import json, sys, subprocess, numpy as np, soundfile as sf, noisereduce as nr

SR = 48000
MAXGAP, KEEPGAP = 0.30, 0.16
LEAD = 0.12      # silence before the first word
PARTGAP = 0.14   # silence between parts (a cut)
CHAIN = ("highpass=f=85,lowpass=f=13500,"
         "equalizer=f=200:t=q:w=1.2:g=1.5,equalizer=f=380:t=q:w=1.4:g=-3,"
         "equalizer=f=3200:t=q:w=1.0:g=3,equalizer=f=9000:t=h:w=0.7:g=2,"
         "deesser=i=0.35,acompressor=threshold=-21dB:ratio=3.2:attack=6:release=120:makeup=3,"
         "agate=threshold=0.012:ratio=2:attack=5:release=180,"
         "alimiter=limit=0.89,loudnorm=I=-15:TP=-1.5:LRA=7")

# (id, keep ranges in source seconds, caption text as spoken)
PARTS = [
    ("hook", [(22.05, 25.26)], "Saya kenal dekat TikTok. Tengok dekat live TikTok."),
    ("intro", [(0.82, 8.72)], "Baik, Alhamdulillah hari ni kita dah sampai dekat Batu Pahat, Johor. "
                              "Kita deliver sebuah kereta Saga Eksekutif dekat customer kita. Jom kita review customer."),
    ("r1", [(16.70, 18.70)], "Perasaan? Happy lah kan!"),
    ("r2", [(25.26, 27.41)], "Ni pun kali pertama kita berjumpa kan? Ha, betul."),
    ("r3", [(27.41, 30.66), (31.30, 34.50)], "Boleh cerita sikit tak? Proses daripada awal sampai dapat kita yang ni. "
                                             "So far okey je. Takde apa-apa masalah. Senang berurusan."),
    ("r4", [(41.70, 46.88)], "Kalau nak cari kereta, carilah Abang Nabil. Sebab senang nak cari, nak berurusan."),
    ("cta", [(51.26, 54.74)], "Kalau korang kat luar sana nak cari kereta, boleh isi form yang ada kat bawah."),
]
SPOKEN = {"okey": "okei", "tiktok": "tiktok", "live": "laif", "deliver": "diliver", "customer": "kastemer",
          "review": "riviu", "happy": "hepi", "so": "so", "far": "far", "form": "fom", "ha": "ha", "johor": "johor"}


def env_db(x, hop):
    n = len(x) // hop
    return 20 * np.log10(np.sqrt((x[: n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9)


def main():
    raw = sys.argv[1]
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", raw, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    x = np.frombuffer(p.stdout, np.float32).copy()
    hop = int(0.05 * SR)
    fr = [x[i:i + hop] for i in range(0, len(x) - hop, hop)]
    e = np.array([np.sqrt((f ** 2).mean()) for f in fr])
    idx = np.argsort(e)[: max(8, len(e) // 12)]
    noise = np.concatenate([fr[i] for i in sorted(idx)])
    y = nr.reduce_noise(y=x, sr=SR, y_noise=noise, stationary=True, prop_decrease=0.86,
                        n_std_thresh_stationary=1.5, freq_mask_smooth_hz=400, time_mask_smooth_ms=60, n_fft=2048)
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        "-af", CHAIN + f",aresample={SR}", "-f", "f32le", "-"], input=y.astype(np.float32).tobytes(),
                       capture_output=True, check=True)
    y = np.frombuffer(p.stdout, np.float32).copy()
    if len(sys.argv) > 2:  # optional: keep the full cleaned voice for inspection
        sf.write(sys.argv[2], y, SR, subtype="PCM_24")

    h10 = int(0.01 * SR)
    db = env_db(y, h10)
    sm = np.convolve(db, np.ones(5) / 5, mode="same")

    def snap(t, w=0.03):
        i0, i1 = int((t - w) * 100), int((t + w) * 100)
        return (i0 + int(np.argmin(sm[i0:i1]))) / 100

    speech = np.percentile(sm, 80)
    out, tl, t = [], {"parts": [], "words": []}, LEAD
    out.append(np.zeros(int(LEAD * SR), np.float32))
    for pid, keeps, _txt in PARTS:
        pstart = t
        subs = []
        for r0, r1 in keeps:
            r0, r1 = snap(r0), snap(r1)
            # tighten long pauses inside the range
            q = sm[int(r0 * 100):int(r1 * 100)] < speech - 18
            pieces, a, i = [], r0, 0
            while i < len(q):
                if q[i]:
                    j = i
                    while j < len(q) and q[j]:
                        j += 1
                    if (j - i) * 0.01 > MAXGAP and i > 0 and j < len(q):
                        pieces.append((a, r0 + i * 0.01 + KEEPGAP / 2))
                        a = r0 + j * 0.01 - KEEPGAP / 2
                    i = j
                else:
                    i += 1
            pieces.append((a, r1))
            for pi, (a, b) in enumerate(pieces):
                seg = y[int(a * SR):int(b * SR)].copy()
                f = int(0.012 * SR)
                fo = int((0.05 if pi == len(pieces) - 1 else 0.012) * SR)  # softer tail at a cut
                seg[:f] *= np.linspace(0, 1, f)
                seg[-fo:] *= np.linspace(1, 0, fo)
                out.append(seg)
                subs.append({"start": round(t, 3), "dur": round(b - a, 3), "mstart": round(a, 3)})
                t += b - a
        tl["parts"].append({"id": pid, "start": round(pstart, 3), "dur": round(t - pstart, 3), "subs": subs})
        out.append(np.zeros(int(PARTGAP * SR), np.float32))
        t += PARTGAP
    v = np.concatenate(out)
    from align import Aligner
    al = Aligner()
    for (pid, _k, txt), pp in zip(PARTS, tl["parts"]):
        a0, a1 = pp["start"] - 0.05, pp["start"] + pp["dur"] + 0.05
        for w in al.align(v[int(a0 * SR):int(a1 * SR)], SR, txt.split(), SPOKEN):
            tl["words"].append({"part": pid, "text": w["w"], "start": round(a0 + w["s"], 3), "end": round(a0 + w["e"], 3)})
    sf.write("assets/audio/voice.wav", v, SR, subtype="PCM_24")
    tl["voice"] = round(len(v) / SR, 3)
    json.dump(tl, open("tools/timeline.json", "w"), indent=1, ensure_ascii=False)
    for pp in tl["parts"]:
        print(pp["id"], pp["start"], pp["dur"], len(pp["subs"]), "subs")
    print("voice", tl["voice"])


if __name__ == "__main__":
    main()
