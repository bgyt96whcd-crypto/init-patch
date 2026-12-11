#!/usr/bin/env python3
"""Deterministic, original audio examples and a code-native signal-flow SVG."""
from pathlib import Path
import math
import struct
import wave

MEDIA=Path(__file__).resolve().parents[1]/'static/media'
PRESETS={'sine':[1,0,0,0,0,0,0,0], 'saw':[1/n for n in range(1,9)], 'square':[1/n if n%2 else 0 for n in range(1,9)]}
for name,values in PRESETS.items():
    divisor=max(1,sum(values)); rate=24000; seconds=3; frames=[]
    for i in range(rate*seconds):
        t=i/rate; envelope=min(1,t/.04,(seconds-t)/.08)
        signal=sum(a/divisor*math.sin(2*math.pi*110*(n+1)*t) for n,a in enumerate(values))
        frames.append(struct.pack('<h',round(signal*envelope*.08*32767)))
    with wave.open(str(MEDIA/f'001-{name}.wav'),'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(rate); f.writeframes(b''.join(frames))

parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 420" role="img" aria-labelledby="title desc"><title id="title">Аддитивный синтез</title><desc id="desc">Три синусоиды 110, 220 и 330 Гц проходят через отдельные регуляторы амплитуды и складываются в общий сигнал.</desc><rect width="360" height="420" fill="#17191b"/><text x="180" y="32" text-anchor="middle" fill="#a0a4aa" font-family="Arial" font-size="16">ТРИ СОСТАВЛЯЮЩИЕ</text>']
for n,x in enumerate([60,180,300],1):
    pts=' '.join(f'{x-38+i:.1f},{93-18*math.sin(2*math.pi*n*i/76):.1f}' for i in range(77))
    parts.append(f'<polyline points="{pts}" fill="none" stroke="#dadcd9" stroke-width="1.5"/><text x="{x}" y="143" text-anchor="middle" fill="#e5e6e8" font-family="Arial" font-size="18">{110*n} Гц</text><path d="M{x} 157V185 M{x} 231V270H180V290" fill="none" stroke="#777f85" stroke-width="1.5"/><rect x="{x-36}" y="185" width="72" height="46" rx="4" stroke="#555b61" fill="#1d2022"/><text x="{x}" y="214" text-anchor="middle" fill="#e5e6e8" font-family="Arial" font-size="20">a{n}</text>')
parts.append('<circle cx="180" cy="310" r="20" fill="#17191b" stroke="#dadcd9" stroke-width="1.5"/><text x="180" y="317" fill="#e5e6e8" text-anchor="middle" font-family="Arial" font-size="24">+</text><path d="M180 330V350" stroke="#777f85" stroke-width="1.5"/><text x="33" y="256" fill="#a0a4aa" font-family="Arial" font-size="16">Амплитуды</text>')
pts=' '.join(f'{80+x:.1f},{378-22*sum(math.sin(2*math.pi*n*x/200)/n for n in range(1,4))/1.8333:.1f}' for x in range(201))
parts.append(f'<polyline points="{pts}" fill="none" stroke="#e5e6e8" stroke-width="2"/></svg>')
(MEDIA/'harmonics-signal.svg').write_text(''.join(parts))
print('Created 3 WAV examples and signal-flow diagram')
