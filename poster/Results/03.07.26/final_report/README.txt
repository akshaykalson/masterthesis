FINAL REPORT GUIDE

Student overall metrics
- Accuracy: fraction of all test images classified correctly.
- Macro precision: precision computed per emotion and averaged equally across emotions.
- Macro recall: recall computed per emotion and averaged equally; useful for class imbalance.
- Macro F1: harmonic mean of per-class precision and recall, averaged equally.
- Weighted metrics: per-class metrics averaged according to class support.

Teacher statistics
- Overall accuracy: accuracy over every FERPlus test image.
- Assigned-class recall: performance on the emotion for which CE-KD selected that teacher.
- Specialist harmonic score: harmonic mean of assigned-class recall and macro recall.

Confusion matrices
- Y-axis (rows): true/ground-truth emotion.
- X-axis (columns): model-predicted emotion.
- Diagonal cells: correct classifications.
- Off-diagonal cells: mistakes; the column shows what the true emotion was confused with.
- Each row is normalized to 100%, allowing minority and majority emotions to be compared fairly.
