# Investigating the Impact of Knowledge Distillation on Robustness in Facial Expression Recognition under Degraded Inputs

**Akshay Kalson** · Master of Science in Artificial Intelligence<br>
Brandenburg University of Technology Cottbus–Senftenberg · Chair of Graphical Systems<br>
Advisers: Dr.-Ing. Ibtissam Saadi and Prof. Dr. habil. Douglas W. Cunningham

This repository contains the implementation, trained models, experimental results, and report for my master's thesis. I investigated whether a small facial expression recognition model becomes more robust to poor image quality when it learns from a larger teacher model.

[Thesis report](USB/Thesis%20Report_AkshayKalson.pdf) · [Final notebook](USB/Thesis%20Code_AkshayKalson.ipynb) · [Results](USB/Experiment%20Results_AkshayKalson.csv) · [Defence presentation](literature/presentations/Akshay_Kalson_Thesis_Defence.pptx)

## Abstract

Facial expression recognition (FER) classifies visible facial expressions and supports applications such as human–computer interaction. However, recognition performance can decline when image quality deteriorates. This thesis investigates whether knowledge distillation (KD), which trains a compact student model using guidance from a larger teacher, improves robustness to image degradations that are absent from training.

In this thesis, a Vision Transformer (ViT-B/16) teacher guides a ShuffleNetV2 x0.5 student via logit-based knowledge distillation (KD). The distilled student is compared with a scratch-trained baseline of the same architecture across three matched training runs. All models are trained on undegraded images from the FERPlus dataset and evaluated on undegraded images as well as images subjected to four levels each of additive white Gaussian noise, Gaussian blur, and reduced resolution. Performance is assessed using accuracy, macro-F1, and per-emotion results.

With the primary KD setting, the distilled student achieved higher mean accuracy than the scratch baseline at every tested blur and reduced-resolution level. Knowledge distillation also improved the overall accuracy of the distilled model under mild noise, but the performance of the distilled model was lower than the baseline under stronger noise. These accuracy gains did not consistently translate into higher macro-F1 or improvements across all emotions. Thus, guidance from a stronger teacher provided benefits under specific image conditions but did not guarantee better robustness. The benefits depended on the type and severity of degradation and the emotion being recognised.

## Research question

**Can teacher guidance during training on clean images improve a compact model's recognition of facial expressions when the test images are degraded?**

The task was to train a larger teacher, train the same lightweight student architecture with and without teacher guidance, and compare their performance as image quality decreased. I kept the students' data preparation and training settings matched so that the comparison focused on the effect of distillation. Noise, blur, and reduced resolution were introduced only during final testing.

## Experimental design

| Component | Setting used in the thesis |
|---|---|
| Dataset | FERPlus, with eight expression classes |
| Teacher | ViT-B/16, initialised with ImageNet-1K weights and fine-tuned on FERPlus |
| Student | ShuffleNetV2 x0.5, with an eight-class classifier and 349,992 trainable parameters |
| Baseline | The same ShuffleNet architecture, trained from random weights using the expression labels alone |
| Distillation | Guidance from the teacher's final class scores, combined with learning from the correct labels |
| Primary KD setting | Temperature `T = 4`; hard-label weight `α = 0.25`, with `1 − α = 0.75` weighting the teacher-guidance term |
| Additional KD settings | `T ∈ {2, 4, 8}` and `α ∈ {0.25, 0.50}` |
| Repeated runs | Three matched training runs, using seeds `42`, `43`, and `44` |
| Model selection | Best macro-F1 on the clean validation split (`PublicTest`) |
| Final evaluation | The same 3,153 retained `PrivateTest` images under every test condition |

The frozen teacher supplies guidance during student training. The trained student makes its own predictions during evaluation without needing the teacher.

### Image degradations

Each degradation was applied separately, at four levels, alongside evaluation on the original images.

| Degradation | Tested levels |
|---|---|
| Additive white Gaussian noise | Standard deviation `σ = 5, 10, 15, 25`, expressed on the 0–255 pixel scale |
| Gaussian blur | Standard deviation `σ = 0.5, 1.0, 1.5, 2.0` pixels |
| Reduced resolution | `36 × 36`, `24 × 24`, `16 × 16`, and `12 × 12` pixels, downsampled from the original `48 × 48` images |

The reduced-resolution images were enlarged back to `48 × 48` before the shared model preparation resized them to `224 × 224`. Noise evaluation used three independently generated versions at each level, with seeds `101`, `202`, and `303`.

### Reading the results

Accuracy measures the fraction of all images classified correctly. Macro-F1 averages the F1 scores of the eight expressions, giving each expression equal weight. I report both, together with per-emotion scores and confusion matrices, because a gain in overall accuracy can coexist with poorer recognition of less-represented expressions.

The following figures show the primary setting, `T = 4` and `α = 0.25`. Each point is a mean across three matched training runs; noise scores are first averaged across the three noise versions within each run. The full analysis is in Chapter 5 of the [thesis report](USB/Thesis%20Report_AkshayKalson.pdf).

<details>
<summary>View accuracy and macro-F1 under noise, blur, and reduced resolution</summary>

**Gaussian noise**

![Accuracy and macro-F1 of the teacher, scratch student, and distilled student as Gaussian noise increases](figures/results/awgn_primary_metrics.png)

**Gaussian blur**

![Accuracy and macro-F1 of the teacher, scratch student, and distilled student as Gaussian blur increases](figures/results/blur_primary_metrics.png)

**Reduced resolution**

![Accuracy and macro-F1 of the teacher, scratch student, and distilled student as image resolution decreases](figures/results/resolution_primary_metrics.png)

</details>

The conclusions concern this teacher–student pair, FERPlus, and the tested degradation levels. The test set contains only 18 disgust images and 16 contempt images, so a small number of predictions can noticeably change their class scores. The experiments establish where performance improved or declined; they do not establish the internal mechanism responsible for each difference.

## Code, results, and report

| Material | Where to start |
|---|---|
| Final thesis report | [Thesis Report_AkshayKalson.pdf](USB/Thesis%20Report_AkshayKalson.pdf) |
| Submitted notebook with explanations and saved outputs | [Thesis Code_AkshayKalson.ipynb](USB/Thesis%20Code_AkshayKalson.ipynb) |
| Full Iteration 4 experiment notebook | [University Results notebook](implementation/Iteration%204/University%20Results/01_Comprehensive_MultiTeacher_KD_and_Evaluation.ipynb) |
| Saved overall results | [Experiment Results_AkshayKalson.csv](USB/Experiment%20Results_AkshayKalson.csv) |
| Checkpoints, predictions, and detailed results | [Iteration 4 artifacts](implementation/Iteration%204/University%20Results/artifacts/) |
| Thesis defence slides | [Akshay_Kalson_Thesis_Defence.pptx](literature/presentations/Akshay_Kalson_Thesis_Defence.pptx) |
| Report source and figures | [main.tex](main.tex), [chapter sources](contents/global/), [bibliography](bib/example.bib), and [figures](figures/) |

The implementation also retains experiments with ResNet-50 teachers and MobileNet students, along with earlier development iterations. The thesis's main analysis focuses on ViT-B/16 and ShuffleNetV2 x0.5. The `poster/` directory contains separate research-module work.

## Using the repository

Start with the [submitted notebook](USB/Thesis%20Code_AkshayKalson.ipynb) to read the code and saved outputs, or the [results CSV](USB/Experiment%20Results_AkshayKalson.csv) to explore the recorded scores without rerunning training. The [notebook and results guide](USB/README.md) explains the required packages, data files, execution settings, and result columns.

To run the experiments, obtain the FER data separately and set the notebook's `PROJECT_ROOT_OVERRIDE` to your experiment directory. Check the GPU profile, data paths, and training-run limit before starting a fresh run. The supplied configuration includes settings for the university A6000 system; adapt these to your hardware as described in the guide.

### Downloading model weights and saved predictions

Checkpoints and prediction arrays use **Git LFS**, which stores large files separately from the ordinary Git history. Install Git LFS before cloning to retrieve the actual files:

```sh
git lfs install
git clone https://github.com/akshaykalson/masterthesis.git
cd masterthesis
git lfs pull
```

Use a Git LFS clone when working with the saved models. The repository also includes a [file manifest](backup_manifest.json) with checksums for verifying the archived experiment files.

## Attribution

The report and implementation are part of my master's thesis at BTU Cottbus–Senftenberg, supervised by Dr.-Ing. Ibtissam Saadi and Prof. Dr. habil. Douglas W. Cunningham. The thesis credits the datasets, model architectures, software, and prior research used in the study.

The [licence file](LICENSE) accompanies the original LaTeX thesis template. Literature papers, pretrained weights, and other third-party materials retain their respective rights and licences.
