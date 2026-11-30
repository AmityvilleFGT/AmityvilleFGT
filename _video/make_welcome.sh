#!/bin/bash
# Builds Pages/assets/video/welcome.mp4 from the 3 Meta AI clips and the text overlays.
# Run from the _video folder:  bash make_welcome.sh
set -e
OUT=../Pages/assets/video
mkdir -p "$OUT"
ffmpeg -v error -y \
  -i clips/1-exterior.mp4 -i clips/2-worship.mp4 -i clips/3-welcome.mp4 \
  -loop 1 -t 10 -i overlays/o1.png -loop 1 -t 10 -i overlays/o2.png -loop 1 -t 10 -i overlays/o3.png \
  -loop 1 -t 6 -i overlays/end.png \
  -f lavfi -t 6 -i anullsrc=r=44100:cl=stereo \
  -filter_complex "
  [3:v]format=rgba,fade=in:st=1:d=1:alpha=1,fade=out:st=8.3:d=0.8:alpha=1[t1];
  [4:v]format=rgba,fade=in:st=1:d=1:alpha=1,fade=out:st=8.3:d=0.8:alpha=1[t2];
  [5:v]format=rgba,fade=in:st=1:d=1:alpha=1,fade=out:st=8.3:d=0.8:alpha=1[t3];
  [0:v]scale=1280:720,setsar=1,fps=30,format=yuv420p[c1];[c1][t1]overlay=format=auto,format=yuv420p[v1];
  [1:v]scale=1280:720,setsar=1,fps=30,format=yuv420p[c2];[c2][t2]overlay=format=auto,format=yuv420p[v2];
  [2:v]scale=1280:720,setsar=1,fps=30,format=yuv420p[c3];[c3][t3]overlay=format=auto,format=yuv420p[v3];
  [6:v]scale=1280:720,setsar=1,fps=30,format=yuv420p[v4];
  [v1][v2]xfade=transition=fade:duration=0.8:offset=9.2[x1];
  [x1][v3]xfade=transition=fade:duration=0.8:offset=18.4[x2];
  [x2][v4]xfade=transition=fade:duration=1:offset=27.4,fade=out:st=32.4:d=1[v];
  [0:a]aresample=44100,volume=0.7[a1];[1:a]aresample=44100,volume=0.7[a2];[2:a]aresample=44100,volume=0.7[a3];[7:a]aresample=44100[a4];
  [a1][a2]acrossfade=d=0.8[y1];[y1][a3]acrossfade=d=0.8[y2];[y2][a4]acrossfade=d=1,afade=out:st=30.4:d=3[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 26 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart -t 33.4 \
  "$OUT/welcome.mp4"
ffmpeg -v error -y -ss 5 -i "$OUT/welcome.mp4" -frames:v 1 -q:v 4 "$OUT/welcome-poster.jpg"
ls -la "$OUT"
