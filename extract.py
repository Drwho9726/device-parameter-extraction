"""MOSFET parameter extraction toolkit: saturation-fit mobility/Vth, on/off ratio,
contact-resistance trend from linear-region R_tot vs 1/(Vgs-Vth).

Demonstration data are SYNTHETIC (long-channel
square-law model + known series resistance + noise: 0.5% saturation, 0.1% linear).
No thesis data included.
"""
import csv
import json
import os

import numpy as np

COX = 3.45e-4   # F/m^2, ~100 nm SiO2
W = 142e-6      # m
L = 248e-6      # m
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")


def synth_saturation(mu_cm2=20.0, vth=0.7, lam=0.02, vds=3.0, noise=0.005, seed=7):
    mu = mu_cm2 * 1e-4
    vgs = np.arange(0.0, 3.01, 0.05)
    ideal = np.where(
        vgs > vth,
        0.5 * mu * COX * (W / L) * (vgs - vth) ** 2 * (1 + lam * vds),
        1e-12,
    )
    rng = np.random.default_rng(seed)
    return vgs, np.maximum(ideal * (1 + rng.normal(0, noise, ideal.shape)), 1e-13)


def extract_saturation(vgs, ids, cox=COX, w=W, length_m=L, lam=0.02, vds=3.0):
    m = ids > 1e-9
    a, b = np.polyfit(vgs[m], np.sqrt(ids[m]), 1)
    vth = -b / a
    mu = 2 * a * a / (cox * (w / length_m) * (1 + lam * vds))
    return mu * 1e4, vth


def synth_linear(mu_cm2=20.0, vth=0.7, rc=2e5, noise=0.001, seed=11):
    mu = mu_cm2 * 1e-4
    rows = []
    for vg in (1.5, 2.0, 2.5, 3.0):
        r_ch = L / (W * mu * COX * (vg - vth))
        for vds in np.arange(0.005, 0.051, 0.005):
            rows.append((vg, vds, vds / (rc + r_ch)))
    arr = np.array(rows)
    rng = np.random.default_rng(seed)
    arr[:, 2] *= 1 + rng.normal(0, noise, len(arr))
    return arr


def extract_contact(arr, vth):
    xs, rtots = [], []
    for vg in np.unique(arr[:, 0]):
        sub = arr[arr[:, 0] == vg]
        g = np.polyfit(sub[:, 1], sub[:, 2], 1)[0]
        xs.append(1.0 / (vg - vth))
        rtots.append(1.0 / g)
    slope, intercept = np.polyfit(xs, rtots, 1)
    return intercept, slope


def on_off_ratio(vgs, ids, vg_hi=3.0, vg_lo=0.0):
    hi = ids[np.argmin(np.abs(vgs - vg_hi))]
    lo = ids[np.argmin(np.abs(vgs - vg_lo))]
    return hi / lo


def main():
    os.makedirs(OUT, exist_ok=True)
    vgs, ids = synth_saturation()
    mu_rec, vth_rec = extract_saturation(vgs, ids)
    arr = synth_linear()
    rc_rec, slope = extract_contact(arr, vth_rec)
    ratio = on_off_ratio(vgs, ids)
    out = {
        "injected": {"mu_cm2_Vs": 20.0, "vth_V": 0.7, "rc_ohm": 2e5},
        "recovered": {"mu_cm2_Vs": round(float(mu_rec), 3),
                      "vth_V": round(float(vth_rec), 4),
                      "rc_ohm": round(float(rc_rec), 1),
                      "on_off_ratio": float(f"{ratio:.3e}")},
        "model": "long-channel square law + series Rc; synthetic, 0.5% sat / 0.1% linear noise",
    }
    with open(os.path.join(OUT, "extraction.json"), "w") as f:
        json.dump(out, f, indent=2)
    with open(os.path.join(OUT, "saturation_fit.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["vgs_V", "id_A", "sqrt_id"])
        for x, y in zip(vgs, ids):
            w.writerow([round(float(x), 3), float(y), math_sqrt(y)])
    with open(os.path.join(OUT, "r_vs_overdrive.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["inv_overdrive_1V", "r_tot_ohm"])
        for vg in np.unique(arr[:, 0]):
            sub = arr[arr[:, 0] == vg]
            g = np.polyfit(sub[:, 1], sub[:, 2], 1)[0]
            w.writerow([round(1 / (vg - vth_rec), 4), round(1 / g, 1)])
    print(json.dumps(out, indent=2))


def math_sqrt(y):
    return float(np.sqrt(y))


if __name__ == "__main__":
    main()