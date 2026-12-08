import numpy as np, soundfile as sf, noisereduce as nr, sys
from scipy.ndimage import uniform_filter1d
x, sr = sf.read(sys.argv[1]); x = x.astype(np.float32)
h=int(0.02*sr); e=20*np.log10(np.sqrt(uniform_filter1d(x**2,h)[::h])+1e-9)
q=e < np.percentile(e,12)+3
# keep runs >= 0.2 s
m=np.zeros_like(q); i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=10: m[i+2:j-2]=True
        i=j
    else: i+=1
idx=np.repeat(m,h)[:len(x)]
noise=x[:len(idx)][idx.astype(bool)]
print("noise secs",len(noise)/sr,"floor dB",np.percentile(e,12))
y = nr.reduce_noise(y=x, sr=sr, y_noise=noise, stationary=True, prop_decrease=0.9, n_std_thresh_stationary=1.5,
                    freq_mask_smooth_hz=400, time_mask_smooth_ms=60, n_fft=2048)
sf.write(sys.argv[2], y, sr, subtype="PCM_24")
