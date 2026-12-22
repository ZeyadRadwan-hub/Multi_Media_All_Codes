import numpy as np
import scipy.io.wavfile as wf
from scipy.signal import wiener

fs , audio = wf.read('noisy_audio.wav')

audio = audio / np.max(np.abs(audio))
audio = wiener(audio,noise = 0.1)
audio = (audio * 32767).astype(np.int16)
wf.write('new.wav',fs,audio)