# quadro a quadro (5 ms): intensidade, f0 (0 = sem voz), F1, F2, energia 5-9,5 kHz e energia 0-500 Hz
import sys, parselmouth, numpy as np
wav,t0,t1=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); passo=float(sys.argv[4]) if len(sys.argv)>4 else 0.01
s=parselmouth.Sound(wav)
it=s.to_intensity(minimum_pitch=200,time_step=0.005); pt=s.to_pitch(time_step=0.005)
fo=s.to_formant_burg(max_number_of_formants=5, maximum_formant=5500, time_step=0.005)
sp=s.to_spectrogram(window_length=0.01, maximum_frequency=10000, time_step=0.005)
fr=sp.y_grid()[:-1]; X=sp.x_grid()[:-1]; hi=(fr>5000)&(fr<9500); lo=(fr<500)
for t in np.arange(t0,t1,passo):
    j=np.argmin(abs(X-t)); e=10*np.log10(sp.values[hi,j].mean()+1e-12); l=10*np.log10(sp.values[lo,j].mean()+1e-12)
    f0=pt.get_value_at_time(t); f0=0 if np.isnan(f0) else f0
    print(f"{t:.3f} I={it.get_value(t):4.0f} f0={f0:4.0f} F1={fo.get_value_at_time(1,t):5.0f} F2={fo.get_value_at_time(2,t):5.0f} HF={e:5.0f} LF={l:5.0f}")
