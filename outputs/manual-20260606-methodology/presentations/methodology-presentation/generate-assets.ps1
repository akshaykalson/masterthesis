Add-Type -AssemblyName System.Drawing

$assetDir = Join-Path $PSScriptRoot "assets-generated"
New-Item -ItemType Directory -Force -Path $assetDir | Out-Null

$white = [System.Drawing.Color]::White
$ink = [System.Drawing.Color]::FromArgb(14, 40, 65)
$teal = [System.Drawing.Color]::FromArgb(21, 96, 130)
$cyan = [System.Drawing.Color]::FromArgb(15, 158, 213)
$orange = [System.Drawing.Color]::FromArgb(233, 113, 50)
$green = [System.Drawing.Color]::FromArgb(25, 107, 36)
$light = [System.Drawing.Color]::FromArgb(237, 243, 246)
$mid = [System.Drawing.Color]::FromArgb(102, 122, 135)
$gray = [System.Drawing.Color]::FromArgb(214, 223, 229)

function New-Canvas([int]$width, [int]$height) {
    $bmp = New-Object System.Drawing.Bitmap $width, $height
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
    $g.Clear($white)
    return @($bmp, $g)
}

function New-Font([float]$size, [bool]$bold = $false) {
    $style = if ($bold) { [System.Drawing.FontStyle]::Bold } else { [System.Drawing.FontStyle]::Regular }
    return New-Object System.Drawing.Font "Aptos", $size, $style
}

function Draw-RoundRect($g, $brush, $pen, [float]$x, [float]$y, [float]$w, [float]$h, [float]$r = 18) {
    $p = New-Object System.Drawing.Drawing2D.GraphicsPath
    $d = 2 * $r
    $p.AddArc($x, $y, $d, $d, 180, 90)
    $p.AddArc($x + $w - $d, $y, $d, $d, 270, 90)
    $p.AddArc($x + $w - $d, $y + $h - $d, $d, $d, 0, 90)
    $p.AddArc($x, $y + $h - $d, $d, $d, 90, 90)
    $p.CloseFigure()
    if ($brush) { $g.FillPath($brush, $p) }
    if ($pen) { $g.DrawPath($pen, $p) }
    $p.Dispose()
}

function Draw-Text($g, [string]$text, $font, $color, [float]$x, [float]$y, [float]$w, [float]$h, [string]$align = "Near") {
    $format = New-Object System.Drawing.StringFormat
    $format.Alignment = [System.Drawing.StringAlignment]::$align
    $format.LineAlignment = [System.Drawing.StringAlignment]::Near
    $format.Trimming = [System.Drawing.StringTrimming]::EllipsisWord
    $format.FormatFlags = [System.Drawing.StringFormatFlags]::LineLimit
    $brush = New-Object System.Drawing.SolidBrush $color
    $g.DrawString($text, $font, $brush, (New-Object System.Drawing.RectangleF $x, $y, $w, $h), $format)
    $brush.Dispose()
    $format.Dispose()
}

function Draw-Arrow($g, [float]$x1, [float]$y1, [float]$x2, [float]$y2, $color, [float]$width = 7) {
    $pen = New-Object System.Drawing.Pen $color, $width
    $pen.EndCap = [System.Drawing.Drawing2D.LineCap]::ArrowAnchor
    $g.DrawLine($pen, $x1, $y1, $x2, $y2)
    $pen.Dispose()
}

# Model-selection evidence matrix
$c = New-Canvas 1800 820
$bmp = $c[0]; $g = $c[1]
$fHead = New-Font 23 $true
$fRow = New-Font 22 $false
$fRowBold = New-Font 22 $true
$fSmall = New-Font 19 $false

$headers = @("Model", "Accuracy", "Setup / reproducibility", "Methodology decision")
$xs = @(35, 520, 820, 1320)
$ws = @(450, 270, 460, 440)
for ($i = 0; $i -lt $headers.Count; $i++) {
    $b = New-Object System.Drawing.SolidBrush $teal
    Draw-RoundRect $g $b $null $xs[$i] 22 $ws[$i] 60 10
    $b.Dispose()
    Draw-Text $g $headers[$i] $fHead $white ($xs[$i] + 16) 34 ($ws[$i] - 32) 38
}

$rows = @(
    @("POSTER v1", "91.62%", "Specialized FER pipeline", "Strong; harder to reproduce"),
    @("TransFER", "90.83%", "IR-50 + transformer", "Strong; custom setup"),
    @("MAE-ViT-B", "90.18%", "AffectNet MAE pretraining", "Teacher-capacity evidence"),
    @("ImageNet ViT-B", "88.91%", "Official pretrained weights", "Selected teacher"),
    @("MobileNetV1", "85.40%", "No standard torchvision model", "Alternative student"),
    @("MobileNetV2", "77.18%", "Official PyTorch + HF", "Selected student"),
    @("POSTER++", "Not reported", "No FERPlus result/checkpoint", "Excluded")
)

for ($r = 0; $r -lt $rows.Count; $r++) {
    $y = 102 + $r * 88
    $selected = $rows[$r][0] -in @("ImageNet ViT-B", "MobileNetV2")
    $rowColor = if ($selected) { [System.Drawing.Color]::FromArgb(229, 242, 247) } else { if ($r % 2 -eq 0) { $light } else { $white } }
    $brush = New-Object System.Drawing.SolidBrush $rowColor
    Draw-RoundRect $g $brush $null 35 $y 1725 70 10
    $brush.Dispose()
    if ($selected) {
        $bar = New-Object System.Drawing.SolidBrush $(if ($rows[$r][0] -eq "ImageNet ViT-B") { $teal } else { $orange })
        Draw-RoundRect $g $bar $null 35 $y 12 70 6
        $bar.Dispose()
    }
    for ($col = 0; $col -lt 4; $col++) {
        $font = if ($col -eq 0 -or $selected) { $fRowBold } else { $fRow }
        $color = if ($selected -and $col -eq 3) { $green } else { $ink }
        Draw-Text $g $rows[$r][$col] $font $color ($xs[$col] + 14) ($y + 18) ($ws[$col] - 24) 40
    }
}
Draw-Text $g "Reported figures come from different FERPlus protocols and are selection evidence, not a controlled leaderboard." $fSmall $mid 35 740 1725 35 "Center"
$g.Dispose(); $bmp.Save((Join-Path $assetDir "model-selection-matrix.png"), [System.Drawing.Imaging.ImageFormat]::Png); $bmp.Dispose()

# Selected teacher-student pair diagram
$c = New-Canvas 1800 570
$bmp = $c[0]; $g = $c[1]
$fTitle = New-Font 34 $true
$fBody = New-Font 25 $false
$fMetric = New-Font 27 $true
$fNote = New-Font 19 $false

$inputBrush = New-Object System.Drawing.SolidBrush $light
Draw-RoundRect $g $inputBrush (New-Object System.Drawing.Pen $gray, 3) 55 145 330 230 24
$inputBrush.Dispose()
Draw-Text $g "Shared FERPlus input" $fTitle $ink 80 175 280 50 "Center"
Draw-Text $g "3 x 224 x 224`n8 classes`nsame tensor" $fBody $mid 85 230 270 125 "Center"

$teacherBrush = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(226, 240, 247))
Draw-RoundRect $g $teacherBrush (New-Object System.Drawing.Pen $teal, 5) 540 65 430 390 28
$teacherBrush.Dispose()
Draw-Text $g "TEACHER" $fMetric $teal 575 95 360 40 "Center"
Draw-Text $g "ViT-B/16" $fTitle $ink 575 150 360 50 "Center"
Draw-Text $g "Global self-attention`n~86.5M parameters`n88.91% ImageNet baseline`n90.18% AffectNet-MAE" (New-Font 22 $false) $ink 585 215 340 180 "Center"

$studentBrush = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(253, 237, 228))
Draw-RoundRect $g $studentBrush (New-Object System.Drawing.Pen $orange, 5) 1315 65 430 390 28
$studentBrush.Dispose()
Draw-Text $g "STUDENT" $fMetric $orange 1350 95 360 40 "Center"
Draw-Text $g "MobileNetV2" $fTitle $ink 1350 150 360 50 "Center"
Draw-Text $g "Inverted residual CNN`n2.3M parameters in Nan et al.`n77.18% FERPlus`nOfficial PyTorch + HF" (New-Font 22 $false) $ink 1360 215 340 180 "Center"

Draw-Arrow $g 390 260 525 260 $green 8
Draw-Arrow $g 985 260 1300 260 $cyan 9
Draw-Text $g "soft logits" $fMetric $cyan 1040 205 210 42 "Center"
Draw-Text $g "large capacity gap + shared output space" $fNote $mid 650 500 600 35 "Center"
$g.Dispose(); $bmp.Save((Join-Path $assetDir "selected-pair.png"), [System.Drawing.Imaging.ImageFormat]::Png); $bmp.Dispose()

# FERPlus compatibility pipeline
$c = New-Canvas 1800 570
$bmp = $c[0]; $g = $c[1]
$steps = @(
    @("FERPlus", "48 x 48 grayscale", $ink),
    @("Degrade", "resolution, noise, blur", $orange),
    @("RGB repeat", "copy grayscale channel", $green),
    @("Resize", "224 x 224", $cyan),
    @("Normalize", "pinned transform", $teal)
)
$sx = 45
for ($i = 0; $i -lt $steps.Count; $i++) {
    $x = $sx + $i * 340
    $brush = New-Object System.Drawing.SolidBrush $light
    $pen = New-Object System.Drawing.Pen $steps[$i][2], 5
    Draw-RoundRect $g $brush $pen $x 80 275 190 24
    $brush.Dispose(); $pen.Dispose()
    Draw-Text $g $steps[$i][0] $fTitle $steps[$i][2] ($x + 20) 115 235 48 "Center"
    Draw-Text $g $steps[$i][1] (New-Font 21 $false) $ink ($x + 20) 175 235 75 "Center"
    if ($i -lt $steps.Count - 1) { Draw-Arrow $g ($x + 285) 175 ($x + 330) 175 $mid 6 }
}
Draw-Text $g "RGB Repeat" $fTitle $green 745 115 235 48 "Center"

$b1 = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(226, 240, 247))
$b2 = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(253, 237, 228))
Draw-RoundRect $g $b1 (New-Object System.Drawing.Pen $teal, 4) 430 355 400 115 22
Draw-RoundRect $g $b2 (New-Object System.Drawing.Pen $orange, 4) 970 355 400 115 22
$b1.Dispose(); $b2.Dispose()
Draw-Text $g "Teacher: 8 logits" (New-Font 24 $true) $teal 455 390 350 45 "Center"
Draw-Text $g "Student: 8 logits" (New-Font 24 $true) $orange 995 390 350 45 "Center"
Draw-Arrow $g 900 285 630 345 $teal 6
Draw-Arrow $g 900 285 1170 345 $orange 6
Draw-Text $g "One preprocessing contract keeps teacher and student predictions aligned." $fNote $mid 430 500 940 35 "Center"
$g.Dispose(); $bmp.Save((Join-Path $assetDir "input-compatibility.png"), [System.Drawing.Imaging.ImageFormat]::Png); $bmp.Dispose()

# Training and evaluation pipeline
$c = New-Canvas 1900 800
$bmp = $c[0]; $g = $c[1]
$phaseColors = @($teal, $mid, $cyan, $orange)
$phaseTitles = @("Fine-tune Teacher", "Baseline Student", "Distill Student", "Robustness Tests")
$phaseBodies = @(
    "ImageNet-pretrained ViT-B/16`nTrain on clean FERPlus`nFreeze best checkpoint",
    "MobileNetV2 without KD`nSame split and transforms`nReference condition",
    "Frozen teacher + trainable student`nCE + temperature-scaled KL`nClean teacher / degraded student",
    "Clean and severity-wise tests`nResolution, noise, and blur`nAccuracy, macro-F1, relative drop"
)
for ($i = 0; $i -lt 4; $i++) {
    $x = 55 + $i * 455
    $brush = New-Object System.Drawing.SolidBrush $light
    $pen = New-Object System.Drawing.Pen $phaseColors[$i], 6
    Draw-RoundRect $g $brush $pen $x 115 380 400 28
    $brush.Dispose(); $pen.Dispose()
    Draw-Text $g $phaseTitles[$i] (New-Font 29 $true) $phaseColors[$i] ($x + 25) 160 330 90 "Center"
    Draw-Text $g $phaseBodies[$i] (New-Font 22 $false) $ink ($x + 32) 265 316 210 "Center"
    if ($i -lt 3) { Draw-Arrow $g ($x + 390) 315 ($x + 445) 315 $mid 7 }
}

$controlBrush = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(229, 242, 247))
Draw-RoundRect $g $controlBrush (New-Object System.Drawing.Pen $green, 4) 270 600 1360 110 22
$controlBrush.Dispose()
Draw-Text $g "Controls: baseline vs KD  |  same-view vs degraded-view  |  repeated seeds" (New-Font 23 $true) $green 315 630 1270 55 "Center"
$g.Dispose(); $bmp.Save((Join-Path $assetDir "training-pipeline.png"), [System.Drawing.Imaging.ImageFormat]::Png); $bmp.Dispose()

Write-Output $assetDir
