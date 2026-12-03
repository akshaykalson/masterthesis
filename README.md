# **Knowledge Distillation for Robustness**

*Investigating the Impact of Knowledge Distillation on Robustness in Facial Expression Recognition under Degraded Inputs*

**Akshay Kalson · Master of Science in Artificial Intelligence**<br>
Brandenburg University of Technology Cottbus–Senftenberg

[Thesis report](USB/Thesis%20Report_AkshayKalson.pdf) · [Implementation notebook](USB/Thesis%20Code_AkshayKalson.ipynb) · [Experimental results](USB/Experiment%20Results_AkshayKalson.csv) · [Defence presentation](literature/presentations/Akshay_Kalson_Thesis_Defence.pptx)

## Abstract

Facial expression recognition (FER) classifies visible facial expressions and supports applications such as human–computer interaction. However, recognition performance can decline when image quality deteriorates. This thesis investigates whether knowledge distillation (KD), which trains a compact student model using guidance from a larger teacher, improves robustness to image degradations that are absent from training.

In this thesis, a Vision Transformer (ViT-B/16) teacher guides a ShuffleNetV2 x0.5 student via logit-based knowledge distillation (KD). The distilled student is compared with a scratch-trained baseline of the same architecture across three matched training runs. All models are trained on undegraded images from the FERPlus dataset and evaluated on undegraded images as well as images subjected to four levels each of additive white Gaussian noise, Gaussian blur, and reduced resolution. Performance is assessed using accuracy, macro-F1, and per-emotion results.

With the primary KD setting, the distilled student achieved higher mean accuracy than the scratch baseline at every tested blur and reduced-resolution level. Knowledge distillation also improved the overall accuracy of the distilled model under mild noise, but the performance of the distilled model was lower than the baseline under stronger noise. These accuracy gains did not consistently translate into higher macro-F1 or improvements across all emotions. Thus, guidance from a stronger teacher provided benefits under specific image conditions but did not guarantee better robustness. The benefits depended on the type and severity of degradation and the emotion being recognised.

[Source: thesis abstract](USB/Thesis%20Report_AkshayKalson.pdf#page=4)

## Research Objectives and Contributions

The main objective is to assess whether KD improves FER robustness and to quantify how performance changes under standard and distilled training. The following objectives define the study’s contributions:

- **Assess the benefit of clean-image distillation for FER.** Establish a comparison between scratch-trained and knowledge-distilled ShuffleNetV2 students, keeping the architecture, training data, and shared training settings the same across three matched runs. This provides evidence on whether guidance from a ViT teacher improves the compact student’s recognition when the tested degradations are absent from training.

- **Quantify robustness for each degradation and strength.** Apply Gaussian noise, Gaussian blur, and reduced resolution separately to FERPlus test images, using four levels of each degradation. Evaluate the saved models on identical test conditions, compare their performance with the clean-image results, and report differences between the students. This provides a detailed account of where KD helps or hurts as image quality decreases.

- **Examine whether the benefits extend across emotions.** Use accuracy to assess how often predictions are correct. Complement it with macro-F1, which gives each emotion equal weight while accounting for missed and incorrect predictions. Examine individual emotion scores and use confusion matrices to show which expressions are mistaken for one another. This identifies gains and losses that overall accuracy alone can hide.

[Source: Section 1.3, pages 2–3](USB/Thesis%20Report_AkshayKalson.pdf#page=16)

## Methodology and Implementation

The methodology follows four phases: training the ViT teacher, training the baseline ShuffleNet, training the distilled ShuffleNet, and testing the saved models on clean and degraded images. The main comparison uses ViT-B/16 as the frozen teacher and ShuffleNetV2 x0.5 as the small student. All student runs use the same data splits and training settings, and matching seeds are paired for comparison. The planned difference is that the distilled student also receives guidance from ViT. Because noise, blur, and reduced resolution are added only after training, the final results show whether this teacher guidance changes how well the student handles image damage that it did not see during training.

[Source: Section 4.9, page 58](USB/Thesis%20Report_AkshayKalson.pdf#page=72)

## Implementation and Reproducibility

The experiments were implemented in a Jupyter notebook using Python 3.9.23 and PyTorch 2.1.2 with CUDA 12.1 on an NVIDIA RTX A6000 GPU. PyTorch provides the model-training operations, while TorchVision supplies the ViT and ShuffleNet implementations and the image-preparation functions. NumPy and pandas are used to organise the data and results, and scikit-learn is used to calculate the evaluation metrics.

The same notebook covers data preparation, teacher training, baseline and distilled student training, and final evaluation. The data splits, training settings, and seeds are specified in the preceding sections. For each run, the settings, training history, best saved model, and test predictions are retained. These records allow the reported scores to be recalculated and linked to the corresponding experiment.

[Source: Section 4.8, pages 57–58](USB/Thesis%20Report_AkshayKalson.pdf#page=71)

## Repository Contents

| Material | Where to start |
|---|---|
| Final thesis report | [Thesis Report_AkshayKalson.pdf](USB/Thesis%20Report_AkshayKalson.pdf) |
| Submitted notebook with explanations and saved outputs | [Thesis Code_AkshayKalson.ipynb](USB/Thesis%20Code_AkshayKalson.ipynb) |
| Full Iteration 4 experiment notebook | [University Results notebook](implementation/Iteration%204/University%20Results/01_Comprehensive_MultiTeacher_KD_and_Evaluation.ipynb) |
| Saved overall results | [Experiment Results_AkshayKalson.csv](USB/Experiment%20Results_AkshayKalson.csv) |
| Checkpoints, predictions, and detailed results | [Iteration 4 artifacts](implementation/Iteration%204/University%20Results/artifacts/) |
| Thesis defence slides | [Akshay_Kalson_Thesis_Defence.pptx](literature/presentations/Akshay_Kalson_Thesis_Defence.pptx) |
| Report source and figures | [main.tex](main.tex), [chapter sources](contents/global/), [bibliography](bib/example.bib), and [figures](figures/) |

[Notebook and results guide](USB/README.md) · [Git LFS download instructions](#downloading-checkpoints) · [File manifest](backup_manifest.json)

### Downloading checkpoints

```sh
git lfs install
git clone https://github.com/akshaykalson/masterthesis.git
cd masterthesis
git lfs pull
```

## Attribution

**Advisers:** Dr.-Ing. Ibtissam Saadi and Prof. Dr. habil. Douglas W. Cunningham.

The [licence file](LICENSE) accompanies the original LaTeX thesis template. Literature papers, pretrained weights, and other third-party materials retain their respective rights and licences.
