# Accuracy vs. Precision

Kode Python untuk mereproduksi contoh-contoh numerik pada paper tutorial **"Accuracy vs. Precision"** (LOGIC: Jurnal Penelitian Informatika, 2024).

Skrip ini menghitung accuracy, precision, recall, dan F1 dari confusion matrix untuk setiap kasus di paper, lalu memverifikasi hasilnya terhadap nilai yang dilaporkan. Skrip juga memuat simulasi tambahan berupa sapuan threshold pada data sintetis.

## Percobaan

| Kasus | Skenario | Model | Rujukan di paper |
|---|---|---|---|
| 1 | Diagnosis medis, N = 1000 (20 sakit, 980 sehat) | Model A (selalu memprediksi "sehat") vs. Model B | Tabel 2 |
| 2 | Deteksi phishing, N = 1000 (50 phishing, 950 normal) | Sistem C (threshold longgar) vs. Sistem D (threshold ketat) | Tabel 3 |
| 3 | Simulasi manual filter spam, N = 10 | Satu filter | Teks |
| Tambahan | Sapuan threshold pada skor sintetis (50 : 950) | Threshold 0,30 sampai 0,90 | Tidak ada di paper |

Metrik:

- Accuracy = (TP + TN) / (TP + TN + FP + FN)  (Persamaan 1)
- Precision = TP / (TP + FP)  (Persamaan 2)
- Recall = TP / (TP + FN)
- F1 = 2 · Precision · Recall / (Precision + Recall)

Precision dilaporkan sebagai *tidak terdefinisi* bila TP + FP = 0, seperti pada Model A.

## Hasil

| Model | TP | FN | FP | TN | Accuracy | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|---:|
| Model A | 0 | 20 | 0 | 980 | 98,0% | tidak terdefinisi | 0,0% |
| Model B | 15 | 5 | 50 | 930 | 94,5% | 23,1% | 75,0% |
| Sistem C | 45 | 5 | 55 | 895 | 94,0% | 45,0% | 90,0% |
| Sistem D | 40 | 10 | 5 | 945 | 98,5% | 88,9% | 80,0% |
| Filter spam | 3 | 1 | 1 | 5 | 80,0% | 75,0% | 75,0% |

Semua nilai accuracy dan precision sesuai dengan paper. Distribusi skor sintetis pada sapuan threshold adalah asumsi ilustratif dan tidak diambil dari paper.

## Cara Menjalankan

```bash
pip install -r requirements.txt
python accuracy_vs_precision.py
```

Skrip menampilkan confusion matrix, tabel metrik, hasil verifikasi terhadap paper, dan tabel sapuan threshold. Skrip juga membuat gambar ringkasan `accuracy_vs_precision.png` (diagram batang metrik dan kurva sapuan threshold).

## Sitasi

Jika Anda menggunakan kode ini, mohon sitasi paper berikut:

H. H. Nuha dan V. I. HAM, "Accuracy vs. Precision," *LOGIC: Jurnal Penelitian Informatika*, vol. 2, no. 2, hlm. 1–5, 2024, doi: 10.25124/logic.v2i2.

```bibtex
@article{nuha2024accuracy,
  author  = {Nuha, Hilal H. and HAM, Vidia Ilyana},
  title   = {Accuracy vs. Precision},
  journal = {LOGIC: Jurnal Penelitian Informatika},
  volume  = {2},
  number  = {2},
  pages   = {1--5},
  year    = {2024},
  doi     = {10.25124/logic.v2i2}
}
```

PDF paper: [logic-jurnal-accuracy-vs-precision.pdf](https://citilabs.telkomuniversity.ac.id/files/uploads/20260823-061034-be6e8c55-logic-jurnal-accuracy-vs-precision.pdf)

## Penulis

- Hilal H. Nuha, Telkom University, Bandung, Indonesia ([ORCID](https://orcid.org/0000-0002-3018-6788))
- Vidia Ilyana HAM, Ma'had Al Imarat, Bandung, Indonesia
