# University A6000 final-run handoff

## Mission for the university-side AI agent

Run `01_Comprehensive_MultiTeacher_KD_and_Evaluation.ipynb` from top to bottom on
the university workstation. Preserve the experimental matrix and all existing
checkpoints. Do not simplify the run, remove seeds, change KD settings, delete
outputs, or retrain completed checkpoints.

This package is self-contained:

- `data/`: `fer2013.csv` and `fer2013new.csv`;
- `official_weights/`: verified official torchvision ViT-B/16 V1 and ResNet-50 V2
  ImageNet state dictionaries;
- `artifacts/checkpoints/`: reusable teacher, baseline and matched-KD checkpoints,
  their completion markers, and legacy provenance checkpoints;
- `SALVAGED_CHECKPOINTS.csv`: checkpoint provenance;
- `AUDIT_AND_LIMITATIONS.md`: experiment critique and reporting cautions.
- `context/Task Description.pdf`: original thesis brief for decision checking.

No dataset or model downloader is required.

## Non-negotiable experimental design

- Teacher architectures: ViT-B/16 and ResNet-50.
- Student architectures, always initialized with `weights=None`: ShuffleNetV2
  x0.5, MobileNetV2 and MobileNetV3 Small.
- Matched end-to-end seeds: 42->42, 43->43 and 44->44. A student may only use the
  teacher checkpoint with the same seed.
- Every student has a scratch hard-label baseline at seeds 42, 43 and 44.
- Every teacher/student pair has T=4 KD at hard/soft weights 0.25/0.75 and
  0.50/0.50 for all three matched seeds.
- ShuffleNet additionally has T=2 and T=8 for both weightings, both teachers and
  all three matched seeds. Together with T=4, this is T={2,4,8}.
- Final inventory: 6 teachers + 9 baselines + 60 KD students = 75 checkpoints.
- The package reuses 2 teachers and 9 students; 4 teachers and 60 students are
  expected to be newly trained.

## A6000 preflight

1. Work inside this folder. Do not move the notebook away from `data/`,
   `official_weights/` or `artifacts/`.
   Ensure at least 15 GiB of free disk space for new checkpoints, recovery
   snapshots, prediction caches, figures and the final ZIP.
2. Confirm the GPU:

   ```bash
   nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv
   ```

   A full RTX A6000 should report approximately 49140 MiB. If the name or memory
   differs, report it before changing any batch setting.
3. Use the university's CUDA-compatible PyTorch environment. Register/select its
   `python3` Jupyter kernel. Install only missing non-CUDA packages from
   `requirements-a6000.txt`; do not replace a working institution-provided
   PyTorch build casually.
4. Run the first setup cells and confirm:

   - `Execution profile: university_a6000`
   - `Primary device: cuda:0`
   - `Parallel GPU workers: 1`
   - GPU memory close to 48 GiB
   - training/evaluation batch `32 / 512`
   - DataLoader workers between 1 and 8, normally 8 when at least 16 CPU cores
     are assigned to the process
   - `Experiment matrix audit passed`
   - 75 planned models, 64 new runs, and no official-weight SHA mismatch

Stop immediately if CUDA is unavailable, the CSV validation fails, an official
weight hash fails, the experiment count is not 75, or checkpoint validation fails.

## Hardware-only settings

The A6000 profile intentionally uses:

- one CUDA job worker;
- AMP and TF32;
- training batch size 32;
- evaluation batch size 512; the profile refuses to start with less than roughly
  40 GiB of visible VRAM;
- pinned memory;
- persistent DataLoader workers;
- 1-8 workers selected from the Linux CPU cores actually assigned to the process,
  with prefetch factor 4;
- non-blocking host-to-device copies.

Do not raise the training batch size: batch 32 is part of the controlled protocol
and matches the reusable checkpoints. If evaluation alone runs out of memory,
reduce only `EVAL_BATCH_SIZE` from 512 to 256 and record that operational change.

## Resume and interruption

Completed `.pt` checkpoints with matching `.complete` markers are validated and
skipped. Active training writes epoch-level recovery files under
`artifacts/recovery/`, including model, optimizer, scheduler, scaler, loader and
CUDA RNG state. Re-running all cells resumes the last completed epoch.

Never delete:

- `artifacts/checkpoints/`
- `artifacts/recovery/`
- `.complete` files
- prediction caches under `artifacts/predictions/`

Back up the entire folder periodically. An interrupted epoch may repeat, which is
acceptable; a completed epoch should not be discarded.

## Required robustness evaluation

Every one of the 75 checkpoints is evaluated on FERPlus PrivateTest under:

- clean: severity 0;
- AWGN sigma: 5, 10, 15 and 25, each with corruption seeds 101, 202 and 303;
- Gaussian blur sigma: 0.5, 1.0, 1.5 and 2.0;
- native resolution: 36, 24, 16 and 12 pixels, bicubic down/up-sampling.

Expected coverage:

- 25 model families;
- 13 clean/degradation conditions per checkpoint;
- 21 corruption evaluations per checkpoint;
- 1,575 prediction-cache files;
- 975 model-condition aggregate rows;
- 7,800 model-condition-emotion rows;
- 62,400 model-condition confusion cells;
- 975 per-run numbered confusion-matrix images;
- 325 family-mean confusion-matrix images.

The notebook must finish with
`artifacts/results/evaluation_coverage_audit.json` showing `"status": "passed"`.

## Required metrics and files

Overall metrics include loss/NLL, accuracy, WAR, balanced accuracy, UAR, macro,
micro and weighted precision/recall/F1, one-vs-rest ROC-AUC and PR-AUC, Cohen's
kappa, multiclass MCC, top-2 accuracy, mean confidence, multiclass Brier score and
15-bin expected calibration error.

For every emotion and every model/condition, outputs include precision, recall,
F1, support, specificity, negative predictive value, false-positive rate,
false-negative rate, one-vs-rest accuracy, ROC-AUC, PR-AUC and TP/FP/FN/TN.
Raw predictions and eight-class probabilities are retained. Family summaries
contain mean, sample standard deviation, SEM and 95% t-interval half-width across
the three matched seeds. Full epoch histories and loss/accuracy/macro-F1 learning
curves are exported for all 75 checkpoints.

## Completion

Do not declare success merely because training ended. Confirm:

1. `checkpoint_inventory_after_training.csv` has 75 valid rows.
2. `experiment_completion_report.csv` shows three matched replicates for every
   family.
3. `evaluation_coverage_audit.json` says `passed`.
4. `Remaining missing prediction caches: 0`.
5. `training_history_summary.csv` has 75 rows and 75 learning-curve images exist.
6. The final file exists:

   `iteration4_results_checkpoints_and_predictions.zip`

That ZIP, the executed notebook with outputs, and this original working folder are
the final handoff artifacts.
