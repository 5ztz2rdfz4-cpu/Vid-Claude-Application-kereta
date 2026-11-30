# Spectral noise reduction from a noise profile taken in the recording's quiet gaps,
# then (ffmpeg) highpass 75 -> EQ -> de-esser -> compressor 3.2:1 -> gate -> limiter -> loudnorm -15 LUFS.
import numpy as np, soundfile as sf, noisereduce as nr
x, sr = sf.read("raw.wav"); x = x.astype(np.float32)
regs = [(5.75,6.1),(8.3,8.55),(14.82,15.0),(19.5,19.75),(32.32,32.8),(34.62,34.85),(38.2,38.8)]
noise = np.concatenate([x[int(a*sr):int(b*sr)] for a,b in regs])
y = nr.reduce_noise(y=x, sr=sr, y_noise=noise, stationary=True, prop_decrease=0.85, n_std_thresh_stationary=1.5,
                    freq_mask_smooth_hz=400, time_mask_smooth_ms=60, n_fft=2048)
sf.write("voice_dn.wav", y, sr, subtype="PCM_24")
# ffmpeg -i voice_dn.wav -af "highpass=f=75,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=350:t=q:w=1.2:g=-3,
#   equalizer=f=3200:t=q:w=1:g=3,highshelf=f=9000:g=2.5,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3.2:attack=8:release=120:makeup=2,
#   agate=threshold=0.01:ratio=2:attack=5:release=150,alimiter=limit=0.9,loudnorm=I=-15:TP=-1.5:LRA=9" -ar 48000 voice_clean.wav
