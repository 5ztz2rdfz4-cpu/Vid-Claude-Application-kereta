# Spectral noise reduction using a noise profile from the recording's quiet gaps.
# Then ffmpeg chain (see bottom) for EQ / de-ess / compression / loudness.
import numpy as np, soundfile as sf, noisereduce as nr, sys
x, sr = sf.read(sys.argv[1]); x = x.astype(np.float32)
regs = [(15.30,15.95),(25.95,26.62),(40.45,41.10),(0.02,0.40)]
noise = np.concatenate([x[int(a*sr):int(b*sr)] for a,b in regs])
y = nr.reduce_noise(y=x, sr=sr, y_noise=noise, stationary=True, prop_decrease=0.88, n_std_thresh_stationary=1.5,
                    freq_mask_smooth_hz=400, time_mask_smooth_ms=60, n_fft=2048)
sf.write(sys.argv[2], y, sr, subtype="PCM_24")
# ffmpeg -i voice_dn.wav -af "highpass=f=80,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=350:t=q:w=1.2:g=-3,
#   equalizer=f=3200:t=q:w=1:g=3,highshelf=f=9000:g=2.5,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3.2:attack=8:release=120:makeup=2,
#   agate=threshold=0.01:ratio=2:attack=5:release=150,alimiter=limit=0.9,loudnorm=I=-15:TP=-1.5:LRA=9" -ar 48000 voice_clean.wav
