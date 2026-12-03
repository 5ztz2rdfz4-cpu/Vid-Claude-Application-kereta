# CTC forced alignment with the MMS-300m forced aligner (Hugging Face
# MahmoudAshraf/mms-300m-1130-forced-aligner). Used by edl.py to time every caption word on the
# finished voice track, one part at a time (short windows with known text align cleanly).
import re, numpy as np, torch, scipy.signal as ss
from huggingface_hub import snapshot_download
from transformers import Wav2Vec2ForCTC, AutoTokenizer


class Aligner:
    def __init__(self):
        torch.set_num_threads(4)
        m = snapshot_download("MahmoudAshraf/mms-300m-1130-forced-aligner")
        self.tok = AutoTokenizer.from_pretrained(m)
        self.model = Wav2Vec2ForCTC.from_pretrained(m).eval()
        self.vocab = self.tok.get_vocab()

    def align(self, x, sr, words, spoken=None):
        """x: mono float audio; words: display words in order -> [{w, s, e}] in seconds from x[0]"""
        spoken = spoken or {}
        x16 = ss.resample_poly(x, 1, sr // 16000).astype(np.float32)
        x16 = (x16 - x16.mean()) / (x16.std() + 1e-7)
        with torch.inference_mode():
            lp = torch.log_softmax(self.model(torch.from_numpy(x16)[None]).logits[0], -1).numpy()
        T = lp.shape[0]
        fdur = len(x16) / 16000 / T
        blank = self.vocab["<blank>"]
        tokens, wid = [], []
        for i, d in enumerate(words):
            k = re.sub(r"[^a-z]", "", d.lower())
            for ch in spoken.get(k, k):
                if ch in self.vocab:
                    tokens.append(self.vocab[ch])
                    wid.append(i)
        N = len(tokens)
        tr = np.full((T + 1, N + 1), -np.inf)
        tr[0, 0] = 0
        tr[1:, 0] = np.cumsum(lp[:, blank])
        for t in range(T):
            tr[t + 1, 1:] = np.maximum(tr[t, 1:] + lp[t, blank], tr[t, :-1] + lp[t, tokens])
        j, t, path = N, T, []
        while j > 0 and t > 0:
            if tr[t - 1, j - 1] + lp[t - 1, tokens[j - 1]] > tr[t - 1, j] + lp[t - 1, blank]:
                path.append((j - 1, t - 1))
                j -= 1
            t -= 1
        starts, ends = {}, {}
        for j, t in path[::-1]:
            starts.setdefault(wid[j], t)
            ends[wid[j]] = t + 1
        return [{"w": d, "s": round(starts[i] * fdur, 3), "e": round(ends[i] * fdur, 3)}
                for i, d in enumerate(words) if i in starts]
