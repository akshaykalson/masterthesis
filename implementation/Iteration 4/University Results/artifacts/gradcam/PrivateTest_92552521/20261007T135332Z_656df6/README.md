# PrivateTest_92552521: image exports and Grad-CAM

Original FERPlus record: `fer0034472.png`, CSV row 34553 (zero-based), filtered PrivateTest index 1969. FERPlus votes: happiness 10, all other categories 0. The downloaded JPEG identified the record; all analysis uses the original CSV pixels, not JPEG-compressed pixels.

## Files to use

- `report_images/`: 13 separate, unannotated 224x224 PNGs: clean, noise 5/10/15/25, blur 0.5/1/1.5/2, and resolution 36/24/16/12. Noise seed 101 is used consistently for this report selection.
- `images/native48/`: the original-sized clean image and every degraded variant (21 PNGs including all three noise seeds).
- `images/model_input224/`: the same 21 conditions after the notebook's resizing, before normalisation. These are not heatmaps.
- `image_manifest.csv`: conditions, file locations, and both the base noise seed and effective per-image seed.
- `predictions.csv` and `predictions.json`: all 126 predictions, eight-class probabilities and logits, checkpoint hashes, and comparison with saved thesis predictions.
- `maps/`: 126 NumPy archives containing the numerical Grad-CAM maps for the predicted class and for the fixed happiness target. Arrays include signed and positive 7x7 maps and normalised 224x224 maps, plus logits and probabilities. Open with `numpy.load(..., allow_pickle=False)`.
- `overlays/`: 252 separate PNG overlays, one for each prediction-target combination. `_predicted` explains that model's predicted label; `_happiness` always targets happiness, even when the model predicts another emotion.
- `previews/`: 18 baseline/KD comparison panels covering each training seed, every degradation family, and all three noise seeds. These panels, 13 image examples, and the complete prediction table are embedded below the notebook's Section 16 code cell; rerunning is not required to view them. Fixed-happiness maps remain individually available in `overlays/`.
- `manifest.json`: settings, software, image and checkpoint identities, and completion status.

There are three matched training seeds (42/43/44), two students (scratch and ViT-distilled ShuffleNetV2 x0.5, alpha 0.25 and T=4), and 21 image conditions: 1 clean + 12 noise realisations + 4 blur + 4 resolution = 126 predictions. Prediction probabilities use ordinary softmax, not the training temperature.

## Verification

- All 126 predicted labels agree with the original saved thesis prediction caches.
- All 21 native image arrays and all normalised model inputs match the original notebook's degradation and evaluation-transform functions exactly.
- All maps are finite with the expected shapes. None of the predicted-class or happiness maps is empty in this run.
- On the checked clean baseline and strongly noisy KD examples, the gradient implementation matches the analytic CAM for ShuffleNet's final convolution/global-average-pooling/linear-classifier structure. Repeated evaluation gives identical maps, and hooks are removed afterwards.
- Grad-CAM ran in float32 on CPU. Original cached inference used a different execution environment/mixed precision; the largest probability difference is 0.0119231 (about 1.19 percentage points), without any label differences. The per-record difference is retained in the prediction files; existing thesis results were not changed.
- The notebook's preceding 31 cells and its existing metadata are unchanged. A byte-for-byte backup is under `writeup_backups/notebooks/gradcam_20261007/` in the thesis workspace.

## Interpretation and rerunning

Grad-CAM highlights positive contributions to a chosen class score. It does not establish causation. These maps start at 7x7 resolution and are enlarged for display; colours are scaled separately for each map and must not be interpreted as comparable absolute strengths. A single selected image is an illustration, not evidence about the whole test set.

Run the new Section 16 code cell in the University Results notebook on its own. It needs compatible PyTorch/torchvision, NumPy and Pillow; it does not run training or require the earlier training cells. Each run creates a fresh output folder and preserves earlier results. This completed local run used Python 3.14, PyTorch 2.10.0+cpu and an isolated workspace installation of torchvision 0.25.0+cpu; no global package installation was changed.

Method: [Selvaraju et al., Grad-CAM](https://arxiv.org/abs/1610.02391).
