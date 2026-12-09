#!/usr/bin/env python3
"""Build assets/hero-dark.svg and assets/hero-light.svg for the profile README.

Fonts: Bricolage Grotesque (OFL), subset and embedded so the SVG renders the same everywhere.
Needs: fonttools + brotli, and the font files from `npm pack @fontsource/bricolage-grotesque`
unpacked to /tmp/heroFont. Run from the repo root.
"""
import base64, math, subprocess
F='/tmp/heroFont/package/files/bricolage-grotesque-latin-%d-normal.woff2'
NAME="Sunny Raghvendra Singh"
L1="Blue-team security researcher."
L2="I find security bugs in AI and MCP tools,"
L3="and run a honeypot that has logged 9.8 million attacks."
TAG="Dehradun, India  /  16 years in tech  /  open to remote work"
text=NAME+L1+L2+L3+TAG+"0123456789"
def sub(w):
    out=f'/tmp/heroFont/f{w}.woff2'
    subprocess.run(['python3','-m','fontTools.subset',F%w,'--text='+text,'--flavor=woff2','--output-file='+out],check=True)
    return base64.b64encode(open(out,'rb').read()).decode()
fonts={w:sub(w) for w in (400,700,800)}
def svg(dark):
    bg='#0F2536' if dark else '#FFFFFF'
    ink='#F3F6F9' if dark else '#0F2536'
    sub_='#A9B8C6' if dark else '#4A6072'
    line='#2A4459' if dark else '#D5DEE6'
    honey='#F0B429' if dark else '#E0A21C'
    honeyt='#F0B429' if dark else '#9A6200'
    W,H=1200,340
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME}. {L1} {L2} {L3}">']
    s.append('<style>'+''.join(f"@font-face{{font-family:B;font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2')}}" for w,b in fonts.items())+
             'text{font-family:B,Helvetica,Arial,sans-serif}@media (prefers-reduced-motion:reduce){animate{display:none}}</style>')
    s.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="{bg}" stroke="{line}"/>')
    # honeycomb: filled cells are attacks the honeypot caught
    r=26; hw=r*math.sqrt(3)
    hits={(1,1),(3,0),(4,2),(2,3),(6,1),(5,4),(6,3),(3,4),(7,0),(0,4),(1,4)}
    pulse={(4,2),(6,3)}
    ox,oy=800,38
    for row in range(6):
        for col in range(9):
            cx=ox+col*hw+(hw/2 if row%2 else 0); cy=oy+row*r*1.5
            if cx>W-20: continue
            pts=' '.join(f'{cx+r*0.92*math.cos(math.radians(60*i-30)):.1f},{cy+r*0.92*math.sin(math.radians(60*i-30)):.1f}' for i in range(6))
            if (col,row) in hits:
                op='1' if (col,row) in pulse else '0.85'
                s.append(f'<polygon points="{pts}" fill="{honey}" opacity="{op}">')
                if (col,row) in pulse:
                    d='3.2s' if col==4 else '4.1s'
                    s.append(f'<animate attributeName="opacity" values="1;0.35;1" dur="{d}" repeatCount="indefinite"/>')
                s.append('</polygon>')
            else:
                s.append(f'<polygon points="{pts}" fill="none" stroke="{line}" stroke-width="1.5"/>')
    x=56
    s.append(f'<text x="{x}" y="112" font-size="54" font-weight="800" fill="{ink}" letter-spacing="-1">{NAME}</text>')
    s.append(f'<text x="{x}" y="166" font-size="27" font-weight="700" fill="{honeyt}">{L1}</text>')
    s.append(f'<text x="{x}" y="206" font-size="22" font-weight="400" fill="{ink}">{L2}</text>')
    s.append(f'<text x="{x}" y="236" font-size="22" font-weight="400" fill="{ink}">{L3}</text>')
    s.append(f'<text x="{x}" y="292" font-size="16" font-weight="400" fill="{sub_}">{TAG}</text>')
    s.append('</svg>')
    return ''.join(s)
open('assets/hero-dark.svg','w').write(svg(True)); open('assets/hero-light.svg','w').write(svg(False))
