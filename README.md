# Master's thesis backup — Akshay Kalson

Backup of the thesis workspace on 17 November 2026. The original folder structure is retained so that notebooks, results, presentations, and report sources can be traced back to the working files.

## Main files

- [Final submitted report](USB/Thesis%20Report_AkshayKalson.pdf)
- [Submitted code notebook](USB/Thesis%20Code_AkshayKalson.ipynb)
- [Submitted experiment results](USB/Experiment%20Results_AkshayKalson.csv)
- [Thesis defence presentation](literature/presentations/Akshay_Kalson_Thesis_Defence.pptx)
- [Latest full experiment notebook](implementation/Iteration%204/University%20Results/01_Comprehensive_MultiTeacher_KD_and_Evaluation.ipynb)
- [Iteration 4 experiment documentation](implementation/Iteration%204/README.md)

## Included

- Implementation notebooks from the development iterations and the submitted notebook.
- The earlier notebook version inside the results ZIP is retained under `implementation/Iteration 4/Archived_bundle_metadata/`. The ZIP's checkpoint files match the extracted copies, and its README and salvage list are already present under `University_A6000_Takeaway/`.
- Two earlier notebooks from the dataset-transfer ZIP are preserved under `implementation/Archived_transfer_notebooks/`; the dataset and its downloaded dependency copy are excluded.
- Available trained checkpoints, their completion markers (needed to reuse completed runs), saved predictions, experiment tables, and plots. Earlier experiment files are retained as historical records; their presence does not mean they contributed to the final reported results.
- Downloaded initial model weights where present in the selected experiment folders.
- Final report PDF and the current LaTeX source, bibliography, and figure assets.
- Akshay Kalson's thesis presentations and research-module presentations/posters, including the available numbered poster versions.
- Research literature PDFs, defence preparation material, and supporting analysis scripts.

The literature papers remain the work of their respective authors and publishers. The template licence is retained in `LICENSE`; it does not replace the rights or licences of the papers, pretrained weights, or other third-party assets.

## Restore the complete backup

Model checkpoints (`.pt`, `.pth`) and saved predictions (`.npz`) use **Git LFS**, which stores large file contents separately from the Git history. Identical large files at different paths share one stored object.

Install Git and Git LFS, then run:

```sh
git lfs install
git clone https://github.com/akshaykalson/masterthesis.git
cd masterthesis
git lfs pull
git lfs fsck
```

Use a Git LFS clone to restore checkpoints rather than relying on GitHub's ZIP download. Access to this private repository is required. On Windows, enable long paths for Git if necessary: `git config --global core.longpaths true`.

`backup_manifest.json` records the original byte count and SHA-256 checksum of each selected source file. It can be used to verify restored contents. The backup preserves files; it does not rerun training or establish that every historical notebook will run unchanged on a new computer. Obtain the FER dataset separately and adjust local paths and dependencies as needed.

## Excluded

- Other students' reports and presentations, including the example music poster and the supervisor's poster.
- Reviewed report PDFs and old report backup folders; the final report is included.
- Dataset folders and dataset CSV files, virtual environments, downloaded dependency trees, Git metadata, session files, temporary working folders, and LaTeX build products.
- Large ZIP bundles whose extracted experiment files are already present, and training-service logs.
- Temporary generated presentation copies and the explicitly named poster backup copy.

Source files were copied into a separate checkout. The original thesis workspace and its GitLab remote were not replaced.
