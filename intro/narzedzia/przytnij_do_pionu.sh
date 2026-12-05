#!/bin/sh
# Przycina dowolne nagranie do pionu 1080x1920: ostry wycinek na rozmytym, przyciemnionym tle.
# Wynik trafia do film/assets/wideo/<nazwa>.mp4, bez dźwięku, 30 kl./s, gotowy do bloku VIDEO.
#
# Użycie (z folderu filmu):
#   sh narzedzia/przytnij_do_pionu.sh <nazwa> <plik źródłowy> <start s> <długość s> [wycinek] [pole_y] [pole_wys]
#
#   wycinek    szer:wys:x:y w pikselach źródła (która część kadru ma być ostra); domyślnie cały kadr
#   pole_y     odległość ostrego pola od góry kadru w pikselach (domyślnie 380)
#   pole_wys   wysokość ostrego pola (domyślnie 1160); wycinek jest skalowany tak, żeby się w nim zmieścił
#
# Przykład: sh narzedzia/przytnij_do_pionu.sh auto zrodla/klipy/auto.mp4 2.5 8 800:815:530:0
set -eu
[ $# -ge 4 ] || { sed -n '2,12p' "$0"; exit 1; }
NAZWA=$1; SRC=$2; START=$3; DLUG=$4; CROP=${5:-iw:ih:0:0}; Y=${6:-380}; POLE=${7:-1160}
W=film/assets/wideo; mkdir -p "$W"
ffmpeg -v error -y -ss "$START" -t "$DLUG" -i "$SRC" -filter_complex "
  [0:v]crop=$CROP,setsar=1,split[a][b];
  [a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=28:3,eq=brightness=-0.22:saturation=0.7[bg];
  [b]scale=1080:$POLE:force_original_aspect_ratio=decrease[fg];
  [bg][fg]overlay=(W-w)/2:$Y+($POLE-h)/2,fps=30,format=yuv420p" \
  -an -c:v libx264 -preset medium -crf 19 -movflags +faststart "$W/$NAZWA.mp4"
echo "$NAZWA: $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$W/$NAZWA.mp4") s -> $W/$NAZWA.mp4"
