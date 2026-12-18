import sys, subprocess, soundfile as sf, sherpa_onnx
M='/home/claude/modelos/sherpa-onnx-whisper-'
recs={m:sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f'{M}{m}/{m}-encoder.int8.onnx',decoder=f'{M}{m}/{m}-decoder.int8.onnx',tokens=f'{M}{m}/{m}-tokens.txt',language='pt',task='transcribe',num_threads=2) for m in ('small','base')}
wav=sys.argv[1]
for ab in sys.argv[2:]:
    a,b=map(float,ab.split(':'))
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(a),'-to',str(b),'-i',wav,'-ac','1','-ar','16000','/tmp/_r.wav'])
    x,sr=sf.read('/tmp/_r.wav',dtype='float32')
    out=[]
    for m,r in recs.items():
        s=r.create_stream(); s.accept_waveform(sr,x); r.decode_stream(s); out.append(f'{m}: {s.result.text.strip()}')
    print(f'{a:6.2f}-{b:6.2f} | '+' || '.join(out))
