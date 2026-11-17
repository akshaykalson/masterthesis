# Audit and limitations

## What is complete

- Three matched teacher/student replicates are specified for both teachers and all
  students.
- Both 0.25/0.75 and 0.50/0.50 KD objectives are complete for all students.
- ShuffleNet temperature analysis covers T=2, 4 and 8 for both teachers, both
  weightings and all seeds.
- Every checkpoint receives clean, AWGN, blur and resolution evaluation.
- Raw probabilities, aggregate metrics, per-emotion metrics and confusion values
  are retained at corruption-seed, training-run and family-summary levels.
- Hard assertions prevent an incomplete model matrix or evaluation grid from
  being exported as a successful experiment.

## Reporting cautions

- WAR is numerically identical to overall accuracy in this single-label task.
- UAR is macro recall and is normally identical to balanced accuracy here. Report
  the aliases required by FER literature, but do not present them as independent
  findings.
- Micro F1 is also identical to accuracy for single-label multiclass prediction.
- With only three training seeds, standard deviations and confidence intervals
  are informative but imprecise. Avoid strong significance claims.
- Many model/degradation comparisons are made; no multiple-comparison corrected
  hypothesis-testing procedure is included.
- PublicTest is used for checkpoint selection and PrivateTest only for final
  clean/robustness evaluation. There is no nested cross-validation.
- FERPlus is the only dataset, so conclusions should not be generalized to other
  FER datasets without external validation.
- AWGN, Gaussian blur and bicubic resolution reduction are controlled synthetic
  corruptions; they do not represent every real camera or compression artifact.
- Training deliberately excludes AWGN, blur and resolution augmentation because
  the thesis tests robustness without exposure to those evaluation corruptions.
- Teachers start from official ImageNet weights while students start from scratch.
  Scratch baselines control the KD effect, but this is not a comparison of equally
  pretrained architectures.
- T={2,4,8} is exhaustive only for the targeted ShuffleNet study. MobileNet
  students use T=4 with two loss weightings by design.
- Seed-42 checkpoints were produced earlier and reused after strict architecture
  validation. Fixed seeds improve comparability, but cross-GPU/CUDA execution is
  not guaranteed to be bitwise identical.
- Parameter counts, checkpoint sizes and compression ratios are reported.
  Hardware latency, power and energy are not benchmarked, so deployment-efficiency
  claims should be limited accordingly.
