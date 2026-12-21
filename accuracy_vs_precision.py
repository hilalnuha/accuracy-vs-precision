"""
Reproduksi percobaan paper:
  H. H. Nuha dan V. I. HAM, "Accuracy vs. Precision",
  LOGIC: Jurnal Penelitian Informatika, Vol. 2, No. 2, 2024.

Isi skrip:
  1. Fungsi metrik (Persamaan 1-2: accuracy, precision; ditambah recall dan F1)
  2. Kasus 1: diagnosis medis (N=1000; 20 sakit, 980 sehat) -> Model A vs Model B  (Tabel 2)
  3. Kasus 2: deteksi phishing (N=1000; 50 phishing, 950 normal) -> Sistem C vs D (Tabel 3)
  4. Kasus 3: simulasi manual spam (N=10)
  5. Verifikasi otomatis terhadap angka di paper
  6. Simulasi tambahan (opsional): sapuan threshold pada data sintetis untuk
     memperlihatkan trade-off accuracy vs precision seperti Sistem C vs D
  7. Gambar ringkasan (bar chart) disimpan ke PNG

Jalankan:  python accuracy_vs_precision.py
Kebutuhan: numpy, matplotlib (opsional, untuk gambar)
"""

import math
import numpy as np


# ---------------------------------------------------------------------------
# 1. Metrik
# ---------------------------------------------------------------------------
def safe_div(a, b):
    """Pembagian aman; mengembalikan NaN bila penyebut 0 (mis. precision 0/0)."""
    return a / b if b != 0 else float("nan")


def accuracy(tp, tn, fp, fn):
    # Persamaan (1)
    return safe_div(tp + tn, tp + tn + fp + fn)


def precision(tp, fp):
    # Persamaan (2)
    return safe_div(tp, tp + fp)


def recall(tp, fn):
    return safe_div(tp, tp + fn)


def f1_score(tp, fp, fn):
    p, r = precision(tp, fp), recall(tp, fn)
    if math.isnan(p) or math.isnan(r) or (p + r) == 0:
        return float("nan")
    return 2 * p * r / (p + r)


def evaluate(name, tp, fn, fp, tn):
    return {
        "name": name, "TP": tp, "FN": fn, "FP": fp, "TN": tn,
        "N": tp + fn + fp + tn,
        "accuracy": accuracy(tp, tn, fp, fn),
        "precision": precision(tp, fp),
        "recall": recall(tp, fn),
        "f1": f1_score(tp, fp, fn),
    }


def fmt(x):
    return "undefined" if math.isnan(x) else f"{x*100:6.2f}%"


def print_confusion(r):
    print(f"\n  {r['name']}")
    print("                      Prediksi Positif   Prediksi Negatif")
    print(f"    Aktual Positif    TP = {r['TP']:<12d}  FN = {r['FN']}")
    print(f"    Aktual Negatif    FP = {r['FP']:<12d}  TN = {r['TN']}")


def print_table(title, results):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)
    for r in results:
        print_confusion(r)
    print("\n  {:<28s}{:>6s}{:>6s}{:>6s}{:>6s}{:>11s}{:>11s}{:>11s}{:>11s}".format(
        "Model", "TP", "FN", "FP", "TN", "Accuracy", "Precision", "Recall", "F1"))
    for r in results:
        print("  {:<28s}{:>6d}{:>6d}{:>6d}{:>6d}{:>11s}{:>11s}{:>11s}{:>11s}".format(
            r["name"], r["TP"], r["FN"], r["FP"], r["TN"],
            fmt(r["accuracy"]), fmt(r["precision"]), fmt(r["recall"]), fmt(r["f1"])))


# ---------------------------------------------------------------------------
# 2-4. Kasus-kasus di paper
# ---------------------------------------------------------------------------
# Kasus 1 - Diagnosis medis (Tabel 2)
medis = [
    evaluate("Model A (selalu 'sehat')", tp=0, fn=20, fp=0, tn=980),
    evaluate("Model B", tp=15, fn=5, fp=50, tn=930),
]

# Kasus 2 - Deteksi phishing (Tabel 3)
phishing = [
    evaluate("Sistem C (threshold longgar)", tp=45, fn=5, fp=55, tn=895),
    evaluate("Sistem D (threshold ketat)", tp=40, fn=10, fp=5, tn=945),
]

# Kasus 3 - Simulasi manual spam (N = 10)
spam = [evaluate("Filter spam (N=10)", tp=3, fn=1, fp=1, tn=5)]


# ---------------------------------------------------------------------------
# 5. Verifikasi terhadap angka di paper
# ---------------------------------------------------------------------------
PAPER_VALUES = {
    "Model A (selalu 'sehat')":     {"accuracy": 0.98,  "precision": float("nan"), "recall": 0.0},
    "Model B":                      {"accuracy": 0.945, "precision": 0.231, "recall": 0.75},
    "Sistem C (threshold longgar)": {"accuracy": 0.94,  "precision": 0.45},
    "Sistem D (threshold ketat)":   {"accuracy": 0.985, "precision": 0.889},
    "Filter spam (N=10)":           {"accuracy": 0.80,  "precision": 0.75},
}


def verify(results, tol=1e-3):
    print("\n" + "=" * 78)
    print("Verifikasi terhadap nilai yang dilaporkan di paper (toleransi pembulatan 0.001)")
    print("=" * 78)
    all_ok = True
    for r in results:
        for metric, expected in PAPER_VALUES[r["name"]].items():
            got = r[metric]
            if math.isnan(expected):
                ok = math.isnan(got)
            else:
                ok = abs(got - expected) <= tol
            all_ok &= ok
            exp_s = "undefined" if math.isnan(expected) else f"{expected:.3f}"
            got_s = "undefined" if math.isnan(got) else f"{got:.4f}"
            print(f"  [{'OK ' if ok else 'BEDA'}] {r['name']:<30s} {metric:<10s} "
                  f"paper={exp_s:<10s} hitung={got_s}")
    print("\n  Hasil: " + ("semua nilai cocok dengan paper." if all_ok
                           else "ada nilai yang tidak cocok, periksa di atas."))
    return all_ok


# ---------------------------------------------------------------------------
# 6. Simulasi tambahan: sapuan threshold (data sintetis)
# ---------------------------------------------------------------------------
def threshold_sweep(n_pos=50, n_neg=950, seed=42):
    """
    Membangkitkan skor sintetis untuk 50 email phishing dan 950 email normal
    (komposisi sama dengan Kasus 2), lalu menyapu threshold untuk
    memperlihatkan bahwa threshold longgar -> recall tinggi, precision rendah,
    dan threshold ketat -> precision dan accuracy naik.
    Distribusi skor adalah asumsi ilustratif, bukan data dari paper.
    """
    rng = np.random.default_rng(seed)
    s_pos = rng.normal(0.75, 0.12, n_pos)   # skor kelas phishing
    s_neg = rng.normal(0.35, 0.12, n_neg)   # skor kelas normal
    thresholds = np.round(np.arange(0.30, 0.91, 0.05), 2)
    rows = []
    for t in thresholds:
        tp = int((s_pos >= t).sum()); fn = n_pos - tp
        fp = int((s_neg >= t).sum()); tn = n_neg - fp
        rows.append(evaluate(f"t={t:.2f}", tp, fn, fp, tn) | {"t": t})

    print("\n" + "=" * 78)
    print("Simulasi tambahan: sapuan threshold pada data sintetis (50 phishing, 950 normal)")
    print("=" * 78)
    print("  {:>6s}{:>6s}{:>6s}{:>6s}{:>6s}{:>11s}{:>11s}{:>11s}".format(
        "t", "TP", "FN", "FP", "TN", "Accuracy", "Precision", "Recall"))
    for r in rows:
        print("  {:>6.2f}{:>6d}{:>6d}{:>6d}{:>6d}{:>11s}{:>11s}{:>11s}".format(
            r["t"], r["TP"], r["FN"], r["FP"], r["TN"],
            fmt(r["accuracy"]), fmt(r["precision"]), fmt(r["recall"])))
    return rows


# ---------------------------------------------------------------------------
# 7. Gambar
# ---------------------------------------------------------------------------
def plot_all(results, sweep, fname="accuracy_vs_precision.png"):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nmatplotlib tidak terpasang; gambar dilewati.")
        return

    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))

    # (a) Bar chart accuracy / precision / recall per model
    names = [r["name"].split(" (")[0] for r in results]
    x = np.arange(len(results))
    w = 0.26
    metrics = [("accuracy", "Accuracy", "#2a6f97"),
               ("precision", "Precision", "#e07a5f"),
               ("recall", "Recall", "#81b29a")]
    ax = axes[0]
    for i, (key, label, color) in enumerate(metrics):
        vals = [0 if math.isnan(r[key]) else r[key] * 100 for r in results]
        bars = ax.bar(x + (i - 1) * w, vals, w, label=label, color=color)
        for b, r in zip(bars, results):
            if math.isnan(r[key]):
                ax.text(b.get_x() + b.get_width() / 2, 2, "N/A",
                        ha="center", fontsize=7, rotation=90)
    ax.set_xticks(x)
    ax.set_xticklabels(names, fontsize=9)
    ax.set_ylabel("Nilai (%)")
    ax.set_ylim(0, 105)
    ax.set_title("(a) Metrik untuk kasus-kasus di paper")
    ax.legend(frameon=False, fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)

    # (b) Kurva sapuan threshold
    ax = axes[1]
    t = [r["t"] for r in sweep]
    for key, label, color in metrics:
        ax.plot(t, [np.nan if math.isnan(r[key]) else r[key] * 100 for r in sweep],
                marker="o", ms=4, label=label, color=color)
    ax.set_xlabel("Threshold")
    ax.set_ylabel("Nilai (%)")
    ax.set_title("(b) Pengaruh threshold (data sintetis, 50:950)")
    ax.legend(frameon=False, fontsize=9)
    ax.grid(alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)

    fig.tight_layout()
    fig.savefig(fname, dpi=300)
    print(f"\nGambar disimpan: {fname}")


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print_table("Kasus 1 - Diagnosis medis (N = 1000; 20 sakit, 980 sehat) - Tabel 2", medis)
    print_table("Kasus 2 - Deteksi phishing (N = 1000; 50 phishing, 950 normal) - Tabel 3", phishing)
    print_table("Kasus 3 - Simulasi manual spam (N = 10)", spam)

    all_results = medis + phishing + spam
    verify(all_results)

    sweep = threshold_sweep()
    plot_all(all_results, sweep)
