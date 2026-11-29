# Build the voice track from the EDL: per segment -> spectral denoise (noise profile from
# the segment's own quietest 10 % frames), voice EQ/compression, loudness match, then concat
# with short fades. Writes assets/audio/voice.wav (48 kHz mono 24-bit).
#
#   python3 voice.py edl.json
import sys, json, subprocess, numpy as np, soundfile as sf, noisereduce as nr

SR = 48000
CHAIN = ("highpass=f=80,lowpass=f=13000,"
         "equalizer=f=200:t=q:w=1.2:g=1.5,equalizer=f=380:t=q:w=1.4:g=-3,"
         "equalizer=f=3200:t=q:w=1.0:g=3,equalizer=f=9000:t=h:w=0.7:g=2,"
         "deesser=i=0.35,acompressor=threshold=-21dB:ratio=3.2:attack=6:release=120:makeup=3,"
         "agate=threshold=0.012:ratio=2:attack=5:release=180,"
         "alimiter=limit=0.89,loudnorm=I=-15:TP=-1.5:LRA=7")


def load(src, t0, t1):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", src, "-vn", "-ac", "1",
                        "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).copy()


def denoise(x, prop):
    # pick the quietest 10 % of 50 ms frames (plus margin) as the noise profile
    hop = int(0.05 * SR)
    fr = [x[i:i + hop] for i in range(0, len(x) - hop, hop)]
    e = np.array([np.sqrt((f ** 2).mean()) for f in fr])
    idx = np.argsort(e)[: max(6, len(e) // 10)]
    noise = np.concatenate([fr[i] for i in sorted(idx)])
    return nr.reduce_noise(y=x, sr=SR, y_noise=noise, stationary=True, prop_decrease=prop,
                           n_std_thresh_stationary=1.5, freq_mask_smooth_hz=400, time_mask_smooth_ms=60, n_fft=2048)


def master(x):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        "-af", CHAIN + f",aresample={SR}", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(),
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).copy()


def main():
    edl = json.load(open(sys.argv[1]))
    out = []
    for seg in edl["segments"]:
        # pre-roll a little context so loudnorm/denoise settle, then trim it back off
        pre = 0.6
        a0 = max(0.0, seg["t0"] - pre)
        x = load(seg["src"], a0, seg["t1"])
        x = denoise(x, seg.get("nr", 0.85))
        x = master(x)
        x = x[int((seg["t0"] - a0) * SR):]
        n = int(round((seg["t1"] - seg["t0"]) * SR))
        x = np.pad(x, (0, max(0, n - len(x))))[:n]
        f = int(0.03 * SR)
        r = np.linspace(0, 1, f)
        x[:f] *= r
        x[-f:] *= r[::-1]
        x *= 10 ** (seg.get("gain", 0) / 20)
        print(seg["id"], round(len(x) / SR, 3), "s", flush=True)
        out.append(x)
    y = np.concatenate(out)
    sf.write("assets/audio/voice.wav", y, SR, subtype="PCM_24")
    print("voice", round(len(y) / SR, 3))


if __name__ == "__main__":
    main()
