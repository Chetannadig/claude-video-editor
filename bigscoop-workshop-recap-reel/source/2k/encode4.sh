# $1 = output file, $2 = crf
cd /tmp/claude-0/s/294478665487/scratchpad/w4
ffmpeg -v error -stats -y -framerate 30 -i out3/%04d.jpg -i audio/score2.wav -map 0:v -map 1:a -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,setsar=1,format=yuv420p" -c:v libx264 -preset medium -profile:v high -level 5.1 -crf $2 -maxrate 24M -bufsize 36M -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -ar 48000 -t 52.8 -movflags +faststart -map_metadata -1 "$1"
