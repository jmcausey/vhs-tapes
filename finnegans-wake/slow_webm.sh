#!/bin/bash

BYTES=$(stat -c%s 2015.207614.Finnegans-Wake_djvu_cleaned.txt)
SRC_SEC=$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 finnegans_wake_full.webm)
TARGET_SEC=$(awk -v b="$BYTES" 'BEGIN { printf "%.2f", b / 30 }')
FACTOR=$(awk -v t="$TARGET_SEC" -v s="$SRC_SEC" 'BEGIN { printf "%.4f", t / s }')
echo "Target: ${TARGET_SEC}s | Current: ${SRC_SEC}s | setpts factor: ${FACTOR}"

ffmpeg -i finnegans_wake_full.webm \
  -filter:v "setpts=${FACTOR}*PTS" \
  -c:v libvpx-vp9 -crf 32 -b:v 0 -an \
  finnegans_wake_30bps.webm
