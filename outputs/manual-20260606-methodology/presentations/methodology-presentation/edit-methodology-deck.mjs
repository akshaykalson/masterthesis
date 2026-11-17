import path from "node:path";
import fs from "node:fs/promises";
import { FileBlob, PresentationFile } from "@oai/artifact-tool";

const workspace = path.resolve(
  "C:/Users/aksha/Documents/Local Projects/VSCode/Thesis/outputs/manual-20260606-methodology/presentations/methodology-presentation",
);
const starterPptx = path.join(workspace, "template-starter.pptx");
const outputPptx = path.resolve(
  "C:/Users/aksha/OneDrive/Documents/PowerPoint Documents/Master Thesis-Month 2 - Methodology.pptx",
);
const assets = path.join(workspace, "assets-generated");

const presentation = await PresentationFile.importPptx(await FileBlob.load(starterPptx));
const slides = presentation.slides.items;

function textElements(slide) {
  return slide.elements.items.filter((element) => element.text && typeof element.text.set === "function");
}

function findByName(slide, name, occurrence = 0) {
  const matches = slide.elements.items.filter((element) => element.name === name);
  if (!matches[occurrence]) throw new Error(`Element ${name}[${occurrence}] not found`);
  return matches[occurrence];
}

function findByText(slide, needle) {
  const element = textElements(slide).find((candidate) => candidate.text.toString().includes(needle));
  if (!element) throw new Error(`Text element containing "${needle}" not found`);
  return element;
}

function setByName(slide, name, text, occurrence = 0) {
  findByName(slide, name, occurrence).text.set(text);
}

function setByOriginalText(slide, needle, text) {
  findByText(slide, needle).text.set(text);
}

async function replaceImage(slide, name, filename) {
  const image = findByName(slide, name);
  const data = await fs.readFile(path.join(assets, filename));
  image.replace({ data, mimeType: "image/png", fit: "contain" });
}

function addCandidateModelTable(slide) {
  const values = [
    ["Model", "Reported FERPlus Accuracy", "Parameters", "FERPlus Evidence and Availability"],
    [
      "POSTER v1",
      "91.62%",
      "71.8M",
      "FERPlus result reported; no official FERPlus-trained weights; custom FER pipeline required.",
    ],
    [
      "POSTER++",
      "Not reported",
      "43.7M",
      "FERPlus was not evaluated; no FERPlus-trained weights are available.",
    ],
    [
      "ViT-B/16",
      "88.91% SL\n90.18% MAE",
      "86.5M",
      "Published FERPlus baselines and standard pretrained implementations; selected teacher.",
    ],
    [
      "MobileNetV2",
      "77.18%",
      "2.3M",
      "Explicit baseline in Nan et al.; standard implementation; selected student.",
    ],
    [
      "MobileNetV1",
      "85.40%",
      "3.2M",
      "Explicit lightweight FERPlus baseline in Nan et al.; alternative student candidate.",
    ],
    [
      "ResNet-50",
      "69.94%",
      "~25.6M",
      "FERPlus baseline reported in the CE-KD paper; standard CNN comparator.",
    ],
  ];

  const table = slide.elements.tables.add({
    rows: values.length,
    columns: values[0].length,
    values,
    left: 88.84,
    top: 99,
    width: 1130.36,
    height: 503,
    columnWidths: [160, 215, 125, 630],
  });

  table.name = "Editable Candidate Model Table";
  table.styleOptions = { headerRow: true, bandedRows: false };
  table.rows[0].height = 55;
  for (let row = 1; row < table.rowCount; row += 1) table.rows[row].height = 74.67;

  for (let row = 0; row < table.rowCount; row += 1) {
    for (let column = 0; column < table.columnCount; column += 1) {
      const cell = table.getCell(row, column);
      cell.margins = { left: 8, right: 8, top: 5, bottom: 5 };
      cell.anchor = "middle";
      cell.text.typeface = "Aptos";
      cell.text.autoFit = "shrinkText";
      cell.text.fontSize = row === 0 ? 16 : 15;
      cell.text.bold = row === 0 || column === 0;
      cell.text.color = row === 0 ? "#FFFFFF" : "#0E2841";
      cell.text.alignment = column === 1 || column === 2 ? "center" : "left";
      cell.fill.color =
        row === 0 ? "#156082" : row % 2 === 0 ? "#E8F2F6" : "#F7FAFB";
      cell.borders = {
        top: { color: "#C7D5DC", width: 1 },
        right: { color: "#C7D5DC", width: 1 },
        bottom: { color: "#C7D5DC", width: 1 },
        left: { color: "#C7D5DC", width: 1 },
      };
    }
  }

  table.getCell(3, 0).fill.color = "#DCEEF5";
  table.getCell(3, 0).text.color = "#156082";
  table.getCell(4, 0).fill.color = "#FFF0E8";
  table.getCell(4, 0).text.color = "#C64F12";
}

// 1. Opening thesis
setByName(
  slides[0],
  "Title 1",
  "Methodology: Knowledge Distillation for Robust Facial Expression Recognition under Degraded Inputs",
);
setByName(
  slides[0],
  "Subtitle 2",
  "Akshay Kalson | Methodology Presentation\nProf. Dr. habil. Douglas W. Cunningham\nDr.-Ing. Ibtissam Saadi",
);

// 2. Research scope
setByName(slides[1], "Title 1", "Three Controlled Input Degradations");

// 3. Selection criteria
setByName(slides[2], "Title 1", "Model Selection Prioritizes Evidence and Reproducibility");
setByName(
  slides[2],
  "Content Placeholder 2",
  "Direct FERPlus Evidence: Prefer architectures with a published, clearly identified FERPlus result.",
);
setByName(
  slides[2],
  "TextBox 15",
  "Easy Local Setup: Official PyTorch or Hugging Face implementation and available pretrained weights.",
);
setByName(
  slides[2],
  "TextBox 17",
  "Clear Teacher-Student Gap: The teacher must offer substantially greater capacity than the deployable student.",
);
setByName(
  slides[2],
  "TextBox 18",
  "Experimental Fit: Shared input dimensions, eight-class logits, and minimal architecture-specific KD machinery.",
);

// 4. Candidate findings
setByOriginalText(slides[3], "Methods Comparison", "Findings Across Candidate Models");
setByOriginalText(slides[3], "Parameters (millions)", "Published FERPlus evidence and model availability");
setByOriginalText(slides[3], "RAF-DB Accuracy", "FERPlus");
findByName(slides[3], "Picture 2").delete();
addCandidateModelTable(slides[3]);
const candidateCaption = findByText(slides[3], "Published FERPlus evidence");
candidateCaption.text.fontSize = 18;
candidateCaption.text.color = "#64748B";
candidateCaption.text.alignment = "center";

// 5. ViT teacher rationale
setByName(slides[4], "Title 1", "ViT-B/16 Is a Strong and Reproducible Teacher");
setByName(
  slides[4],
  "Content Placeholder 2",
  "FERPlus Evidence: Supervised/ImageNet ViT-B reaches 88.91%; AffectNet-MAE ViT-B reaches 90.18% (Li et al.).",
);
setByName(
  slides[4],
  "TextBox 15",
  "Available Baseline: Standard ViT-B/16 checkpoints and training APIs are provided by torchvision and Hugging Face.",
);
setByName(
  slides[4],
  "TextBox 17",
  "Teacher Capacity: Global self-attention and approximately 86.5M parameters provide a clear capacity advantage.",
);
setByName(
  slides[4],
  "TextBox 18",
  "Important Caveat: 90.18% uses AffectNet MAE pretraining; the ordinary ImageNet-pretrained result is 88.91%.",
);

// 6. MobileNetV2 student rationale
setByName(slides[5], "Title 1", "MobileNetV2 Is the Easiest Reproducible Lightweight Student");
setByName(
  slides[5],
  "Content Placeholder 2",
  "Direct FERPlus Evidence: Nan et al. report MobileNetV2 alpha=1.0 at 77.18% with 2.3M parameters.",
);
setByName(
  slides[5],
  "TextBox 15",
  "Ease of Setup: Official torchvision and Hugging Face models require only an eight-class classifier replacement.",
);
setByName(
  slides[5],
  "TextBox 17",
  "Deployment Relevance: Inverted residuals and depthwise convolution create a meaningful efficiency target.",
);
setByName(
  slides[5],
  "TextBox 18",
  "Baseline Duty: Nan et al. used Keras and leave protocol details ambiguous, so this thesis will establish its own controlled baseline.",
);

// 7. Selected pair
setByOriginalText(slides[6], "Literature Timeline", "Selected Pair: ViT-B/16 to MobileNetV2");
setByOriginalText(slides[6], "Evolution of FER", "Shared Input, Shared Logits, Clear Capacity Gap");
await replaceImage(slides[6], "Picture 6", "selected-pair.png");

// 8. Transformer versus CNN teacher
setByName(slides[7], "Title 1", "A Transformer Teacher Offers Complementary Global Knowledge");
setByName(
  slides[7],
  "Content Placeholder 2",
  "Global Context: Self-attention directly relates distant facial regions, such as brow, eyes, and mouth.",
);
setByName(
  slides[7],
  "TextBox 15",
  "Complementary Biases: A global transformer teacher guides a locally efficient convolutional student.",
);
setByName(
  slides[7],
  "TextBox 17",
  "Clearer Teacher Role: ViT-B/16 has substantially greater capacity and stronger reported FERPlus accuracy than MobileNetV2.",
);
setByName(
  slides[7],
  "TextBox 18",
  "Controlled Choice: The objective is reproducible knowledge transfer, not proving transformers are universally superior to CNNs.",
);

// 9. Logit KD rationale
setByName(slides[8], "Title 1", "Logit KD Is the Cleanest Cross-Architecture Method");
setByName(
  slides[8],
  "Content Placeholder 2",
  "Same Output Space: Both networks produce eight FERPlus logits, enabling direct probability-distribution matching.",
);
setByName(
  slides[8],
  "TextBox 15",
  "Architecture-Agnostic: Logit KD does not require ViT tokens to align with MobileNet convolutional feature maps.",
);
setByName(
  slides[8],
  "TextBox 17",
  "Richer Supervision: Temperature-scaled soft targets communicate relationships between ambiguous emotion classes.",
);
setByName(
  slides[8],
  "TextBox 18",
  "Documented Precedent: Hugging Face demonstrates ViT-to-MobileNetV2 logit KD, validating this pipeline outside FER.",
);

// 10. POSTER++ exclusion
setByName(slides[9], "Title 1", "Why POSTER++ Was Not Selected");
setByName(
  slides[9],
  "Content Placeholder 2",
  "No FERPlus result or FERPlus-trained checkpoint.\n\nThe official repository targets RAF-DB, AffectNet, and CAER-S.\n\nIts specialized FER pipeline raises reproduction and integration risk.\n\nPOSTER v1 reports 91.62% on FERPlus, but requires a custom FERPlus adaptation.",
);

// 11. FERPlus compatibility
findByText(slides[10], "Thank You").delete();
setByOriginalText(slides[10], "Post Poster++", "FERPlus Is Compatible with Both Models through One Input Contract");
await replaceImage(slides[10], "Picture 8", "input-compatibility.png");
setByName(
  slides[10],
  "TextBox 11",
  "Channel replication changes tensor shape, not the grayscale facial information.",
);
setByName(
  slides[10],
  "TextBox 13",
  "Apply resolution, noise, and blur at the native FERPlus scale before resizing; pin interpolation and normalization for reproducibility.",
);

// 12. Training pipeline
setByName(slides[11], "Title 1", "Proposed Training and Distillation Pipeline");
await replaceImage(slides[11], "Picture 5", "training-pipeline.png");

// 13. Evaluation and reproducibility
setByName(slides[12], "Title 1", "Success Means Preserving Accuracy as Image Quality Declines");
setByName(
  slides[12],
  "Content Placeholder 2",
  "Recognition Quality: Report clean accuracy and macro-F1 for the teacher, baseline student, and KD student.",
);
setByName(
  slides[12],
  "TextBox 15",
  "Robustness: Plot performance across severity levels and measure relative degradation from the clean condition.",
);
setByName(
  slides[12],
  "TextBox 17",
  "Efficiency: Report parameters, FLOPs, model size, and inference time for the deployed student.",
);
setByName(
  slides[12],
  "TextBox 18",
  "Auditability: Fix splits, seeds, pretrained-weight identifiers, transforms, degradation parameters, and software versions.",
);

// 14. Closing
setByName(slides[13], "Title 1", "Thank You\nQuestions?");

const pptx = await PresentationFile.exportPptx(presentation);
await pptx.save(outputPptx);
console.log(outputPptx);
