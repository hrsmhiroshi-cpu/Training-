#!/bin/bash
# 使い方: ./sheet.sh <pptx> <出力png>  … pptx を PDF にして、縮小サムネイルを1枚に並べる（確認用）
set -e
T=$(mktemp -d); soffice --headless --convert-to pdf --outdir $T "$1" >/dev/null 2>&1
pdftoppm -r 22 -png $T/*.pdf $T/s >/dev/null
python3 - "$T" "$2" <<'P'
import sys,glob
from PIL import Image
fs=sorted(glob.glob(sys.argv[1]+'/s-*.png')); ims=[Image.open(f) for f in fs]
w,h=ims[0].size; c=4; r=(len(ims)+c-1)//c
S=Image.new('RGB',(c*w+(c+1)*6,r*h+(r+1)*6),'white')
for i,im in enumerate(ims): S.paste(im,(6+(i%c)*(w+6),6+(i//c)*(h+6)))
S.save(sys.argv[2]); print(len(ims),'pages',S.size)
P
rm -rf $T
