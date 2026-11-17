# Iteration 4 run guide

## Main notebook

Run `01_Comprehensive_MultiTeacher_KD_and_Evaluation.ipynb` from top to bottom.

Local VS Code kernel:

`C:\Users\aksha\Documents\Local Projects\VSCode\Thesis\implementation\.venv\Scripts\python.exe`

For Kaggle, open `Kaggle_Upload_Flat`, press `Ctrl+A`, and upload all selected files to
one private Kaggle Dataset. No uploaded subfolders are required. Attach that Dataset to
a notebook, select the **GPU T4 x2** accelerator when available, upload/open the
included notebook, and select
**Run All**. The notebook reads `KAGGLE_FLAT_UPLOAD_MAP.csv` and reconstructs the
checkpoint directory tree automatically under:

`/kaggle/working/iteration4`

The notebook detects up to two CUDA devices and schedules independent teacher,
baseline, KD, and robustness jobs concurrently, one worker per GPU. A one-GPU T4/P100
runtime remains supported and runs the same jobs sequentially. Mixed precision is
enabled, evaluation batch size is 256 per GPU on devices with at least 12 GiB, and the
controlled training batch remains 32 per run so new checkpoints stay comparable with
the reusable checkpoints. Dual-GPU mode deliberately uses `DataLoader workers per
GPU: 0`: each GPU job loads data in its own notebook thread, avoiding the deadlock that
can occur when two notebook threads each start nested multiprocessing DataLoader
workers. On a dual-GPU runtime, the first setup cell should print `Parallel GPU
workers: 2` and list both `cuda:0` and `cuda:1`.

## Matched experiment design

Seeds 42, 43, and 44 are three complete end-to-end replicates. For each replicate `r`:

- ViT-B/16 teacher `r` is fine-tuned from official ImageNet V1 weights.
- ResNet-50 teacher `r` is fine-tuned from official ImageNet V2 weights.
- ShuffleNetV2 x0.5, MobileNetV2, and MobileNetV3 Small are initialized from scratch.
- Each student with seed `r` is distilled separately from ViT teacher `r` and ResNet
  teacher `r`.
- A student never uses a teacher from a different replicate in the primary analysis.

The primary KD setting is `T=4`, hard-label weight `0.25`, and teacher-logit weight
`0.75`. Every student architecture also receives a complete matched `0.50/0.50`
experiment for both teachers and all three seeds. The ShuffleNet temperature experiment
also covers both teachers, every matched seed and both loss weightings. ShuffleNet
therefore uses `T=2, 4, 8` with `0.25/0.75` and `0.50/0.50` for ViT and ResNet at
`42->42`, `43->43`, and `44->44`; the two standard experiments already supply `T=4`.

The upload bundle reuses:

- two teacher checkpoints at seed 42;
- five scratch baseline checkpoints;
- four matched seed-42 ShuffleNet KD checkpoints.

It therefore requires 4 new teacher runs and 60 new student runs. The four historical
ViT-to-ShuffleNet runs with student seeds 43/44 and fixed teacher seed 42 are retained
under `artifacts/checkpoints/legacy_fixed_teacher`, but they are excluded from all
matched three-replicate summaries.

## Resume and evaluation

Completed checkpoints are skipped. Each active training group writes epoch-level
recovery state, including model, optimizer, scheduler, scaler, random-number generator,
history, and next epoch. Rerunning **Run All** resumes incomplete work.

Every teacher, baseline, and KD checkpoint is evaluated on clean FERPlus PrivateTest and
three degradation families:

- AWGN sigma 5, 10, 15, and 25, averaged over corruption seeds 101, 202, and 303;
- Gaussian blur sigma 0.5, 1.0, 1.5, and 2.0;
- reduced native resolution 36, 24, 16, and 12 pixels.

Outputs include mean and sample standard deviation across matched replicates, paired KD
minus baseline deltas, WAR, UAR, accuracy, balanced accuracy, macro and weighted
metrics, raw predictions/probabilities, per-emotion precision/recall/F1/support,
specificity, one-vs-rest accuracy, ROC-AUC, PR-AUC, TP/FP/FN/TN, class distributions,
annotated raw and row-normalized confusion matrices, and comparison plots for both
`0.25/0.75` and `0.50/0.50` students.

The final cell creates:

`/kaggle/working/iteration4/iteration4_results_checkpoints_and_predictions.zip`

Download it from the notebook link or Kaggle's right-side **Files** panel. It contains
all trained checkpoints and generated evaluation outputs.
