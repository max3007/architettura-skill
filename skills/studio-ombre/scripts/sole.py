#!/usr/bin/env python3
"""Posizione del sole e lunghezza delle ombre per un sito, una data e un'altezza.

Algoritmo: equazioni approssimate NOAA (declinazione ed equazione del tempo in
serie di Fourier), precisione dell'ordine di qualche decimo di grado: adeguata
per studi di massa preliminari, non per verifiche contrattuali.

  python3 sole.py --lat 45.4642 --lon 9.19 --data 2026-12-21 --altezza 18 \
      --fuso 1 --dalle 8 --alle 17 --passo 60
  python3 sole.py --lat 41.9 --lon 12.5 --data 2026-06-21 --altezza 10 --fuso 2

--fuso: ore di differenza da UTC dell'ora civile da usare (Italia: 1 in ora
solare, 2 in ora legale). Azimut misurato da Nord in senso orario.
L'ombra è proiettata in direzione azimut+180°; lunghezza = altezza / tan(alt).
Solo libreria standard.
"""
import argparse, datetime as dt, math


def posizione(lat, lon, quando_utc):
    doy = quando_utc.timetuple().tm_yday
    ora = quando_utc.hour + quando_utc.minute / 60 + quando_utc.second / 3600
    g = 2 * math.pi / 365 * (doy - 1 + (ora - 12) / 24)
    eqt = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g)
                    - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    decl = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g)
            - 0.006758 * math.cos(2 * g) + 0.000907 * math.sin(2 * g)
            - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    tst = ora * 60 + eqt + 4 * lon  # tempo solare vero in minuti
    ha = math.radians(tst / 4 - 180)
    phi = math.radians(lat)
    cos_zen = math.sin(phi) * math.sin(decl) + math.cos(phi) * math.cos(decl) * math.cos(ha)
    cos_zen = max(-1.0, min(1.0, cos_zen))
    zen = math.acos(cos_zen)
    alt = 90 - math.degrees(zen)
    az = math.degrees(math.atan2(math.sin(ha), math.cos(ha) * math.sin(phi) - math.tan(decl) * math.cos(phi))) + 180
    return alt, az % 360, math.degrees(decl), eqt


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lat", type=float, required=True)
    ap.add_argument("--lon", type=float, required=True, help="positiva a Est")
    ap.add_argument("--data", required=True, help="AAAA-MM-GG")
    ap.add_argument("--altezza", type=float, default=1.0, help="altezza dell'ostacolo in m")
    ap.add_argument("--fuso", type=float, required=True, help="ore da UTC (1 ora solare, 2 ora legale)")
    ap.add_argument("--dalle", type=float, default=7)
    ap.add_argument("--alle", type=float, default=19)
    ap.add_argument("--passo", type=int, default=60, help="minuti")
    a = ap.parse_args()
    giorno = dt.date.fromisoformat(a.data)
    print(f"Sito {a.lat}, {a.lon} — {a.data} — ora civile UTC{a.fuso:+g} — ostacolo h = {a.altezza} m")
    print("| Ora | Altezza sole (°) | Azimut (°) | Direzione ombra (°) | Lunghezza ombra (m) |")
    print("|---|---|---|---|---|")
    t = a.dalle * 60
    while t <= a.alle * 60 + 1e-9:
        civ = dt.datetime.combine(giorno, dt.time()) + dt.timedelta(minutes=t)
        utc = civ - dt.timedelta(hours=a.fuso)
        alt, az, _, _ = posizione(a.lat, a.lon, utc)
        if alt <= 0:
            riga = f"| {civ:%H:%M} | {alt:.1f} | {az:.1f} | — | sole sotto l'orizzonte |"
        else:
            L = a.altezza / math.tan(math.radians(alt))
            riga = f"| {civ:%H:%M} | {alt:.1f} | {az:.1f} | {(az + 180) % 360:.1f} | {L:.1f} |"
        print(riga)
        t += a.passo
    # mezzogiorno vero
    best = max(((posizione(a.lat, a.lon, dt.datetime.combine(giorno, dt.time()) + dt.timedelta(minutes=m) - dt.timedelta(hours=a.fuso))[0], m) for m in range(0, 1440, 2)))
    hh, mm = divmod(best[1], 60)
    print(f"\nCulminazione circa alle {hh:02d}:{mm:02d}, altezza massima {best[0]:.1f}°")


if __name__ == "__main__":
    main()
