import path from "node:path";
import fs from "node:fs/promises";
import { FileBlob, PresentationFile } from "@oai/artifact-tool";

const workspace = path.resolve(
  "C:/Users/aksha/Documents/Local Projects/VSCode/Thesis/outputs/manual-20260606-methodology/presentations/methodology-presentation",
);
const deckPath = path.resolve(
  "C:/Users/aksha/OneDrive/Documents/PowerPoint Documents/Master Thesis-Month 2 - Methodology.pptx",
);

const presentation = await PresentationFile.importPptx(await FileBlob.load(deckPath));
const slide = presentation.slides.items.find((candidate) =>
  candidate.elements.items.some(
    (element) =>
      element.text &&
      typeof element.text.toString === "function" &&
      element.text.toString().includes("FERPlus Is Compatible with Both Models"),
  ),
);

if (!slide) throw new Error("FERPlus compatibility slide not found");

const findByName = (name) => {
  const element = slide.elements.items.find((candidate) => candidate.name === name);
  if (!element) throw new Error(`Element ${name} not found`);
  return element;
};

const title = slide.elements.items.find(
  (element) =>
    element.text &&
    typeof element.text.toString === "function" &&
    element.text.toString().includes("FERPlus Is Compatible with Both Models"),
);
if (!title) throw new Error("Compatibility slide title not found");

title.text.set("Primary Pipeline Applies Degradation Before the Final Model Resize");
findByName("TextBox 11").text.set(
  "Primary protocol: create each isolated degradation on the stored 48 x 48 grayscale image, then perform the final 224 x 224 model-input resize.",
);
findByName("TextBox 13").text.set(
  "Reduced resolution uses 48 x 48 to r x r to 224 x 224. Applying blur or noise after resizing measures a separate model-input corruption condition.",
);

const data = await fs.readFile(path.join(workspace, "assets-generated", "input-compatibility-verified.png"));
findByName("Picture 8").replace({ data, mimeType: "image/png", fit: "contain" });

const pptx = await PresentationFile.exportPptx(presentation);
await pptx.save(deckPath);
console.log(deckPath);
