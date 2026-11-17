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

function Draw-Text($g, [string]$text, $font, $color, [float]$x, [float]$y, [float]$w, [float]$h, [string]$align = "Center") {
    $format = New-Object System.Drawing.StringFormat
    $format.Alignment = [System.Drawing.StringAlignment]::$align
    $format.LineAlignment = [System.Drawing.StringAlignment]::Center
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

function Draw-Box($g, [float]$x, [float]$y, [float]$w, [float]$h, $border, [string]$title, [string]$body) {
    $brush = New-Object System.Drawing.SolidBrush $light
    $pen = New-Object System.Drawing.Pen $border, 5
    Draw-RoundRect $g $brush $pen $x $y $w $h 22
    $brush.Dispose()
    $pen.Dispose()
    Draw-Text $g $title (New-Font 20 $true) $border ($x + 12) ($y + 20) ($w - 24) 55
    Draw-Text $g $body (New-Font 18 $false) $ink ($x + 14) ($y + 82) ($w - 28) ($h - 98)
}

$bmp = New-Object System.Drawing.Bitmap 1800, 570
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
$g.Clear($white)

Draw-Box $g 25 70 245 190 $teal "FERPlus" "stored 48 x 48`ngrayscale image"

$degradeBrush = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(253, 242, 235))
$degradePen = New-Object System.Drawing.Pen $orange, 5
Draw-RoundRect $g $degradeBrush $degradePen 330 35 575 260 22
$degradeBrush.Dispose()
$degradePen.Dispose()
Draw-Text $g "Degrade stored 48 x 48 image" (New-Font 22 $true) $orange 350 48 535 45
Draw-Text $g "Resolution" (New-Font 19 $true) $orange 360 108 155 35 "Near"
Draw-Text $g "downsample to r x r" (New-Font 18 $false) $ink 525 108 330 35 "Near"
Draw-Text $g "Blur" (New-Font 19 $true) $orange 360 165 155 35 "Near"
Draw-Text $g "fixed kernel and sigma" (New-Font 18 $false) $ink 525 165 330 35 "Near"
Draw-Text $g "Noise" (New-Font 19 $true) $orange 360 222 155 35 "Near"
Draw-Text $g "fixed distribution and seed" (New-Font 18 $false) $ink 525 222 330 35 "Near"

Draw-Box $g 965 70 285 190 $cyan "Final Resize" "bicubic upsample`nto 224 x 224"
Draw-Box $g 1310 70 215 190 $green "RGB Repeat" "copy the same`ngrayscale channel"
Draw-Box $g 1585 70 190 190 $teal "Normalize" "pinned model`ntransform"

Draw-Arrow $g 280 165 320 165 $mid 6
Draw-Arrow $g 915 165 955 165 $mid 6
Draw-Arrow $g 1260 165 1300 165 $mid 6
Draw-Arrow $g 1535 165 1575 165 $mid 6

$teacherBrush = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(226, 240, 247))
$studentBrush = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(253, 237, 228))
Draw-RoundRect $g $teacherBrush (New-Object System.Drawing.Pen $teal, 4) 490 385 350 105 20
Draw-RoundRect $g $studentBrush (New-Object System.Drawing.Pen $orange, 4) 960 385 350 105 20
$teacherBrush.Dispose()
$studentBrush.Dispose()
Draw-Text $g "ViT-B/16 teacher" (New-Font 21 $true) $teal 510 410 310 50
Draw-Text $g "MobileNetV2 student" (New-Font 21 $true) $orange 980 410 310 50
Draw-Arrow $g 1680 280 840 375 $teal 5
Draw-Arrow $g 1680 280 1135 375 $orange 5
Draw-Text $g "The identical corrupted tensor is sent to both models." (New-Font 19 $false) $mid 505 510 790 35

$g.Dispose()
$output = Join-Path $assetDir "input-compatibility-verified.png"
$bmp.Save($output, [System.Drawing.Imaging.ImageFormat]::Png)
$bmp.Dispose()
Write-Output $output
