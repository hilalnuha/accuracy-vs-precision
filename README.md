# Accuracy vs. Precision

Python code that reproduces the numerical examples in the tutorial paper **"Accuracy vs. Precision"** (LOGIC: Jurnal Penelitian Informatika, 2024).

The script computes accuracy, precision, recall and F1 from confusion matrices for every case in the paper and checks the results against the reported values. It also includes an extra threshold-sweep simulation on synthetic data.

## Experiments

| Case | Setting | Models | Paper reference |
|---|---|---|---|
| 1 | Medical diagnosis, N = 1000 (20 sick, 980 healthy) | Model A (always predicts "healthy") vs. Model B | Table 2 |
| 2 | Phishing detection, N = 1000 (50 phishing, 950 normal) | System C (loose threshold) vs. System D (strict threshold) | Table 3 |
| 3 | Manual spam filter simulation, N = 10 | Single filter | Text |
| Extra | Threshold sweep on synthetic scores (50 : 950) | Thresholds 0.30 to 0.90 | Not in the paper |

Metrics:

- Accuracy = (TP + TN) / (TP + TN + FP + FN)  (Eq. 1)
- Precision = TP / (TP + FP)  (Eq. 2)
- Recall = TP / (TP + FN)
- F1 = 2 · Precision · Recall / (Precision + Recall)

Precision is reported as *undefined* when TP + FP = 0, as for Model A.

## Results

| Model | TP | FN | FP | TN | Accuracy | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|---:|
| Model A | 0 | 20 | 0 | 980 | 98.0% | undefined | 0.0% |
| Model B | 15 | 5 | 50 | 930 | 94.5% | 23.1% | 75.0% |
| System C | 45 | 5 | 55 | 895 | 94.0% | 45.0% | 90.0% |
| System D | 40 | 10 | 5 | 945 | 98.5% | 88.9% | 80.0% |
| Spam filter | 3 | 1 | 1 | 5 | 80.0% | 75.0% | 75.0% |

All accuracy and precision values match the paper. The synthetic score distributions in the threshold sweep are illustrative assumptions and are not taken from the paper.

## Usage

```bash
pip install -r requirements.txt
python accuracy_vs_precision.py
```

The script prints the confusion matrices, the metric tables, the verification against the paper, and the threshold sweep. It also generates the summary figure `accuracy_vs_precision.png` (metric bar chart and threshold-sweep curves).

## Citation

If you use this code, please cite the paper:

H. H. Nuha and V. I. HAM, "Accuracy vs. Precision," *LOGIC: Jurnal Penelitian Informatika*, vol. 2, no. 2, pp. 1–5, 2024, doi: 10.25124/logic.v2i2.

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

Paper PDF: [logic-jurnal-accuracy-vs-precision.pdf](https://citilabs.telkomuniversity.ac.id/files/uploads/20260823-061034-be6e8c55-logic-jurnal-accuracy-vs-precision.pdf)

## Authors

- Hilal H. Nuha, School of Computing, Telkom University, Bandung, Indonesia ([ORCID](https://orcid.org/0000-0002-3018-6788))
- Vidia Ilyana HAM, Ma'had Al Imarat, Bandung, Indonesia
