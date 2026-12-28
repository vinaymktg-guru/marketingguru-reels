#!/bin/bash
J=$1; i=$2; mkdir -p $J/fr$i && rm -f $J/fr$i/*
node /tmp/claude-0/-home-claude-marketingguru-reels/f970daf1-bd6e-59f5-a847-94c24d936491/scratchpad/x/shots.js $J/r$i.html $J/fr$i 1 >/dev/null && \
ffmpeg -v error -y -framerate 30 -i $J/fr$i/f%04d.png -f lavfi -i anullsrc=r=44100:cl=stereo -shortest -c:v libx264 -preset veryfast -crf 20 -profile:v high -level 4.1 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart $J/out/r$i.mp4 && rm -rf $J/fr$i && echo done $i
