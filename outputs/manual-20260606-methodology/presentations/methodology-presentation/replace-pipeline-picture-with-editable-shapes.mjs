import path from "node:path";
import { FileBlob, PresentationFile } from "@oai/artifact-tool";

const deckPath = path.resolve(
  "C:/Users/aksha/OneDrive/Documents/PowerPoint Documents/Master Thesis-Month 2 - Methodology.pptx",
);

const presentation = await PresentationFile.importPptx(await FileBlob.load(deckPath));
const slide = presentation.slides.items.find((candidate) =>
  candidate.elements.items.some(
    (element) =>
      element.text &&
      typeof element.text.toString === "function" &&
      element.text.toString().includes("Primary Pipeline Applies Degradation"),
  ),
);

if (!slide) throw new Error("Primary pipeline slide not found");

const picture = slide.elements.items.find((element) => element.name === "Picture 8");
if (!picture) throw new Error("Pipeline picture not found");
picture.delete();

const colors = {
  ink: "#0E2841",
  teal: "#156082",
  cyan: "#0F9ED5",
  orange: "#E97132",
  green: "#196B24",
  gray: "#667A87",
  light: "#EDF3F6",
  teacher: "#E2F0F7",
  student: "#FDEDE4",
  degrade: "#FDF2EB",
  transparent: "#00000000",
};

function addShape(name, frame, fill, lineColor, lineWidth = 2.25, geometry = "roundRect") {
  return slide.shapes.add({
    geometry,
    name,
    position: frame,
    fill,
    line: { style: "solid", fill: lineColor, width: lineWidth },
  });
}

function addText(name, text, frame, options = {}) {
  const shape = slide.shapes.add({
    geometry: "rect",
    name,
    position: frame,
    fill: colors.transparent,
    line: { style: "solid", fill: colors.transparent, width: 0 },
  });
  shape.text = text;
  shape.text.fontSize = options.fontSize ?? 14;
  shape.text.typeface = "Aptos";
  shape.text.color = options.color ?? colors.ink;
  shape.text.bold = options.bold ?? false;
  shape.text.alignment = options.alignment ?? "center";
  shape.text.verticalAlignment = options.verticalAlignment ?? "middle";
  shape.text.autoFit = "shrinkText";
  shape.text.insets = options.insets ?? { left: 3, right: 3, top: 2, bottom: 2 };
  return shape;
}

function addArrow(name, left, top, width = 25) {
  return addText(name, "→", { left, top, width, height: 30 }, {
    fontSize: 22,
    bold: true,
    color: colors.gray,
  });
}

const stored = addShape(
  "Pipeline - FERPlus stored image",
  { left: 48, top: 190, width: 150, height: 108 },
  colors.light,
  colors.teal,
);
addText("Pipeline - FERPlus title", "FERPlus", { left: 60, top: 200, width: 126, height: 28 }, {
  fontSize: 16,
  color: colors.teal,
});
addText(
  "Pipeline - FERPlus body",
  "stored 48 x 48\ngrayscale image",
  { left: 58, top: 236, width: 130, height: 48 },
  { fontSize: 13 },
);

const degrade = addShape(
  "Pipeline - degradation group",
  { left: 237, top: 170, width: 360, height: 148 },
  colors.degrade,
  colors.orange,
);
addText(
  "Pipeline - degradation heading",
  "Degrade stored 48 x 48 image",
  { left: 256, top: 178, width: 322, height: 27 },
  { fontSize: 15, color: colors.orange, bold: true },
);
addText("Pipeline - resolution label", "Resolution", { left: 256, top: 211, width: 92, height: 25 }, {
  fontSize: 13,
  color: colors.orange,
  bold: true,
  alignment: "left",
});
addText("Pipeline - resolution method", "downsample to r x r", { left: 356, top: 211, width: 218, height: 25 }, {
  fontSize: 12,
  alignment: "left",
});
addText("Pipeline - blur label", "Blur", { left: 256, top: 246, width: 92, height: 25 }, {
  fontSize: 13,
  color: colors.orange,
  bold: true,
  alignment: "left",
});
addText("Pipeline - blur method", "fixed kernel and sigma", { left: 356, top: 246, width: 218, height: 25 }, {
  fontSize: 12,
  alignment: "left",
});
addText("Pipeline - noise label", "Noise", { left: 256, top: 281, width: 92, height: 25 }, {
  fontSize: 13,
  color: colors.orange,
  bold: true,
  alignment: "left",
});
addText(
  "Pipeline - noise method",
  "fixed distribution and seed",
  { left: 356, top: 281, width: 218, height: 25 },
  { fontSize: 12, alignment: "left" },
);

const resize = addShape(
  "Pipeline - final resize",
  { left: 637, top: 190, width: 175, height: 108 },
  colors.light,
  colors.cyan,
);
addText("Pipeline - resize title", "Final Resize", { left: 649, top: 200, width: 151, height: 28 }, {
  fontSize: 15,
  color: colors.cyan,
  bold: true,
});
addText(
  "Pipeline - resize body",
  "bicubic upsample\nto 224 x 224",
  { left: 649, top: 236, width: 151, height: 48 },
  { fontSize: 13 },
);

const rgb = addShape(
  "Pipeline - RGB repeat",
  { left: 850, top: 190, width: 145, height: 108 },
  colors.light,
  colors.green,
);
addText("Pipeline - RGB title", "RGB Repeat", { left: 860, top: 200, width: 125, height: 28 }, {
  fontSize: 15,
  color: colors.green,
  bold: true,
});
addText(
  "Pipeline - RGB body",
  "copy the same\ngrayscale channel",
  { left: 860, top: 236, width: 125, height: 48 },
  { fontSize: 12 },
);

const normalize = addShape(
  "Pipeline - normalize",
  { left: 1035, top: 190, width: 130, height: 108 },
  colors.light,
  colors.teal,
);
addText("Pipeline - normalize title", "Normalize", { left: 1043, top: 200, width: 114, height: 28 }, {
  fontSize: 14,
  color: colors.teal,
  bold: true,
});
addText(
  "Pipeline - normalize body",
  "pinned model\ntransform",
  { left: 1043, top: 236, width: 114, height: 48 },
  { fontSize: 12 },
);

addArrow("Pipeline - arrow stored to degrade", 204, 229);
addArrow("Pipeline - arrow degrade to resize", 604, 229);
addArrow("Pipeline - arrow resize to RGB", 819, 229);
addArrow("Pipeline - arrow RGB to normalize", 1002, 229);

const teacher = addShape(
  "Pipeline - ViT teacher",
  { left: 340, top: 385, width: 270, height: 66 },
  colors.teacher,
  colors.teal,
);
addText("Pipeline - ViT teacher label", "ViT-B/16 teacher", { left: 355, top: 396, width: 240, height: 42 }, {
  fontSize: 16,
  color: colors.teal,
  bold: true,
});

const student = addShape(
  "Pipeline - MobileNetV2 student",
  { left: 675, top: 385, width: 270, height: 66 },
  colors.student,
  colors.orange,
);
addText(
  "Pipeline - MobileNetV2 student label",
  "MobileNetV2 student",
  { left: 690, top: 396, width: 240, height: 42 },
  { fontSize: 16, color: colors.orange, bold: true },
);

slide.shapes.connect(normalize, teacher, {
  kind: "straight",
  fromSide: "bottom",
  toSide: "top",
  line: { style: "solid", fill: colors.teal, width: 2.25 },
});
slide.shapes.connect(normalize, student, {
  kind: "straight",
  fromSide: "bottom",
  toSide: "top",
  line: { style: "solid", fill: colors.orange, width: 2.25 },
});
addText(
  "Pipeline - identical tensor caption",
  "The identical corrupted tensor is sent to both models.",
  { left: 350, top: 458, width: 585, height: 28 },
  { fontSize: 12, color: colors.gray },
);

// Keep the diagram boxes above the connector routes.
for (const box of [stored, degrade, resize, rgb, normalize, teacher, student]) box.bringToFront();

const pptx = await PresentationFile.exportPptx(presentation);
await pptx.save(deckPath);
console.log(deckPath);
