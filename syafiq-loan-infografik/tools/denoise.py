import numpy as np, soundfile as sf, noisereduce as nr, sys
x, sr = sf.read(sys.argv[1]); x = x.astype(np.float32)
regs = [(1.83,2.13),(2.98,3.34),(8.33,8.71),(11.76,12.11),(21.60,21.91),(30.80,31.03),(40.32,40.96),(51.50,51.80)]
noise = np.concatenate([x[int(a*sr):int(b*sr)] for a,b in regs])
y = nr.reduce_noise(y=x, sr=sr, y_noise=noise, stationary=True, prop_decrease=0.9, n_std_thresh_stationary=1.5,
                    freq_mask_smooth_hz=400, time_mask_smooth_ms=60, n_fft=2048)
sf.write(sys.argv[2], y, sr, subtype="PCM_24")
