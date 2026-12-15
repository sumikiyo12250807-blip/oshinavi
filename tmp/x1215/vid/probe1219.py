import subprocess, numpy as np, imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
for k in ('o', 'p'):
    p = 'C:/Users/user/oshinavi/tmp/video/matome1219%s/song.mp3' % k
    sr = 11025
    raw = subprocess.run([FF, '-v', 'error', '-i', p, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout
    y = np.frombuffer(raw, dtype=np.float32)
    DUR = len(y) / sr
    hop, nfft = 256, 1024
    nfr = (len(y) - nfft) // hop
    Sx = np.log1p(np.abs(np.fft.rfft(np.stack([y[i * hop:i * hop + nfft] * np.hanning(nfft) for i in range(nfr)]), axis=1)))
    flux = np.maximum(0, np.diff(Sx, axis=0)).sum(axis=1)
    flux = (flux - flux.mean()) / (flux.std() + 1e-9)
    fps_o = sr / hop
    best = (-1e9, 0, 0)
    for b in np.arange(70, 180.01, 0.25):
        per = fps_o * 60 / b
        for ph in np.linspace(0, per, 24, endpoint=False):
            idx = np.arange(ph, len(flux) - 1, per).astype(int)
            sc = flux[idx].mean()
            if sc > best[0]:
                best = (sc, b, ph)
    print(k, 'dur %.1f bpm %.2f' % (DUR, best[1]))
