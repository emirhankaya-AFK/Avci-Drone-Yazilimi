"""Bağımsız çevresel ölçümleri SVG grafiğine dönüştürür."""
from pathlib import Path
from html import escape


def yaz(veriler, yol):
    genislik, yukseklik = 640, 440
    parcalar = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 440">', '<rect width="640" height="440" fill="white"/>']
    for i, (alan, d) in enumerate(veriler.items()):
        x, y, w, h = 90, 35 + i * 210, 515, 145
        alt, ust = min(d), max(d)
        fark = ust - alt
        puanlar = [(x + w * j / max(1, len(d)-1), y + h * (1-(v-alt)/fark) if fark else y+h/2) for j,v in enumerate(d)]
        parcalar += [f'<text x="{x}" y="{y-10}" font-size="15">{escape(alan)}</text>', f'<path d="M{x} {y}V{y+h}H{x+w}" stroke="black" fill="none"/>', f'<text x="5" y="{y+10}" font-size="12">{ust:.2f}</text>', f'<text x="5" y="{y+h}" font-size="12">{alt:.2f}</text>', '<polyline fill="none" stroke="#2463a0" stroke-width="2" points="' + " ".join(f"{px:.2f},{py:.2f}" for px,py in puanlar) + '"/>']
        if len(puanlar) == 1:
            px,py = puanlar[0]
            parcalar.append(f'<circle cx="{px}" cy="{py}" r="3" fill="#2463a0"/>')
        parcalar.append(f'<text x="{x+w-85}" y="{y+h+18}" font-size="12">Ölçüm sırası</text>')
    parcalar.append("</svg>")
    with Path(yol).open("x", encoding="utf-8") as dosya:
        dosya.write("\n".join(parcalar))
