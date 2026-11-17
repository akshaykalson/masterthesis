# Thesis files — Akshay Kalson

## Contents

| File | Purpose |
|---|---|
| `Thesis Report_AkshayKalson.pdf` | Final thesis report: background, methods, results, and conclusions. Open with any PDF reader. |
| `Thesis Code_AkshayKalson.ipynb` | Jupyter notebook containing data preparation, model training, degradation testing, result calculation, plots, and Grad-CAM visualisations. Brief explanations appear above the code cells. |
| `Experiment Results_AkshayKalson.csv` | Saved evaluation results for all 75 model checkpoints across clean images, noise, blur, and reduced resolution. |
| `README.md` | This guide. |

## Using the notebook

**To read the code and existing results:** open the notebook in JupyterLab, Jupyter Notebook, or VS Code. Saved outputs can be viewed without running the cells.

**To run the experiments:**

1. Use a Python environment with Jupyter, PyTorch and TorchVision, NumPy, pandas, Matplotlib, seaborn, Pillow, scikit-learn, and tqdm. Use a CUDA-compatible PyTorch installation for GPU training.
2. Obtain the additional experiment inputs. They are **not included in this folder**. Arrange them under an experiment folder as follows:

   ```text
   experiment/
     data/
       fer2013.csv
       fer2013new.csv
     official_weights/
       vit_b_16-c867db91.pth
       resnet50-11ad3fa6.pth
     artifacts/checkpoints/   (existing checkpoints, if reusing trained models)
   ```

3. In the first code cell, set `PROJECT_ROOT_OVERRIDE` to that experiment folder. This also avoids reliance on automatic discovery of the notebook's original filename.
4. Check the execution settings before running. The supplied `university_a6000` profile requires an NVIDIA GPU with at least 38 GiB of visible memory. For another GPU, adjust the profile and batch sizes to suit the hardware. A fresh run plans 75 models; the current `MAX_NEW_TRAINING_RUNS = 66` guard must be increased to 75 if none of the checkpoints exist.
5. Run the numbered sections in order. Valid completed checkpoints are reused. New checkpoints, CSV tables, and plots are written under the experiment folder's `artifacts/` directory. To evaluate without retraining, the required completed checkpoints must already be present.

The notebook also includes Kaggle input-discovery helpers. Kaggle execution requires the full experiment input package; uploading this USB folder alone is insufficient.

## Using the results CSV

Open the CSV in Excel, LibreOffice Calc, or pandas. No model execution is needed to inspect these saved results.

- Each of the **975 rows** represents one checkpoint under one image condition. Noise results are already averaged across the three noise seeds.
- Use `role` (`teacher`, `baseline`, or `kd`), `architecture`, `teacher`, `alpha_hard`, `temperature`, and `training_seed` to select models. `run_id` identifies the checkpoint.
- Use `degradation` and `severity` to select conditions: `clean`; `awgn` with levels 5, 10, 15, 25; `gaussian_blur` with levels 0.5, 1, 1.5, 2; or `resolution` with sizes 36, 24, 16, 12.
- `accuracy` and `macro_f1` are stored on a **0–1 scale**. Multiply by 100, or apply percentage formatting, to display percentages.
- For the thesis's primary comparison, select `shufflenet_v2_x0_5`: compare `baseline` against `kd` with teacher `vit_b16`, `alpha_hard = 0.25`, and `temperature = 4`, under the same condition and training seed. Average seeds 42, 43, and 44 to obtain the mean result.
- This CSV contains overall scores; it does not contain per-image predictions, per-emotion scores, or model weights.
