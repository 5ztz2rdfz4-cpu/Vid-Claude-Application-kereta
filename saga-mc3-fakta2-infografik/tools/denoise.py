import numpy as np, soundfile as sf, noisereduce as nr, sys
x, sr = sf.read(sys.argv[1]); x = x.astype(np.float32)
regs = [(8.49,8.83),(12.37,12.76),(15.23,15.67),(20.03,20.75),(22.16,22.60),(31.12,31.45)]
noise = np.concatenate([x[int(a*sr):int(b*sr)] for a,b in regs])
y = nr.reduce_noise(y=x, sr=sr, y_noise=noise, stationary=True, prop_decrease=0.9, n_std_thresh_stationary=1.5,
                    freq_mask_smooth_hz=400, time_mask_smooth_ms=60, n_fft=2048)
sf.write(sys.argv[2], y, sr, subtype="PCM_24")
