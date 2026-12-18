# resumo por trechos: classe (V vogal, S sibilante, . silêncio, c outro), início, duração, F1/F2 médios e intensidade
import sys, parselmouth, numpy as np
wav,t0,t1=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
s=parselmouth.Sound(wav)
it=s.to_intensity(minimum_pitch=200,time_step=0.005)
pt=s.to_pitch(time_step=0.005)
fo=s.to_formant_burg(max_number_of_formants=5, maximum_formant=5500, time_step=0.005)
sp=s.to_spectrogram(window_length=0.01, maximum_frequency=10000, time_step=0.005)
fr=sp.y_grid()[:-1]; X=sp.x_grid()[:-1]; hi=(fr>5000)&(fr<9500)
rows=[]
for t in np.arange(t0,t1,0.01):
    j=np.argmin(abs(X-t)); e=10*np.log10(sp.values[hi,j].mean()+1e-12)
    I=it.get_value(t); f0=pt.get_value_at_time(t); v=not np.isnan(f0)
    k='S' if e>-45 else ('.' if I<50 else ('V' if v else 'c'))
    rows.append((t,k,I,fo.get_value_at_time(1,t),fo.get_value_at_time(2,t),e))
i=0
while i<len(rows):
    j=i
    while j<len(rows) and rows[j][1]==rows[i][1]: j+=1
    seg=rows[i:j]; k=seg[0][1]
    if k=='V':
        # parte a vogal em fatias de 40 ms pra ver o movimento dos formantes
        fat=[seg[a:a+4] for a in range(0,len(seg),4)]
        desc=' '.join(f"{np.nanmean([r[3] for r in f]):.0f}/{np.nanmean([r[4] for r in f]):.0f}/{np.nanmean([r[2] for r in f]):.0f}" for f in fat)
        print(f"{seg[0][0]:6.2f} V {len(seg)*10:4d}ms  {desc}")
    else:
        print(f"{seg[0][0]:6.2f} {k} {len(seg)*10:4d}ms  I={np.nanmean([r[2] for r in seg]):.0f} HF={np.mean([r[5] for r in seg]):.0f}")
    i=j
