#!/bin/bash
# Build the deck and render every slide to PNG with Windows PowerPoint
set -e
cd "$(dirname "$0")" && python3 build_deck.py
WT=/mnt/c/Users/amalviya/AppData/Local/Temp/8/rf_render/endterm
mkdir -p "$WT/png"; rm -f "$WT"/png/*; cp ../Adarsh_EndTerm_Presentation.pptx "$WT/deck.pptx"; W=$(wslpath -w "$WT")
timeout 240 powershell.exe -NoProfile -Command "\$app = New-Object -ComObject PowerPoint.Application; \$p = \$app.Presentations.Open('$W\\deck.pptx', \$true, \$false, \$false); foreach (\$s in \$p.Slides) { \$s.Export(('$W\\png\\slide{0:D2}.png' -f \$s.SlideIndex), 'PNG', 1600, 900) }; \$p.Close(); \$app.Quit()" 2>&1 | tail -3
ls "$WT/png" | wc -l
