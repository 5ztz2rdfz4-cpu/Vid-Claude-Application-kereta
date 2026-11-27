import sys, numpy as np, soundfile as sf, noisereduce as nr
x, sr = sf.read(sys.argv[1]); x = x.astype(np.float32)
noise_regions = [(17.99,18.40),(37.70,38.11),(40.57,41.02),(54.02,54.48),(54.56,55.06),(64.07,64.41),(47.86,48.03),(28.47,28.78)]
noise = np.concatenate([x[int(a*sr):int(b*sr)] for a,b in noise_regions])
print("noise rms dB", 20*np.log10(np.sqrt((noise**2).mean())+1e-9), "len", len(noise)/sr)
y = nr.reduce_noise(y=x, sr=sr, y_noise=noise, stationary=True, prop_decrease=float(sys.argv[3]), n_std_thresh_stationary=1.5, freq_mask_smooth_hz=400, time_mask_smooth_ms=60, n_fft=2048)
sf.write(sys.argv[2], y, sr, subtype="PCM_24")
yn = np.concatenate([y[int(a*sr):int(b*sr)] for a,b in noise_regions])
print("residual noise rms dB", 20*np.log10(np.sqrt((yn**2).mean())+1e-9))
