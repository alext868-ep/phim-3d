# tong.sh <thư mục> <ra.jpg>: ghép các khung thành bảng 2 cột
d=$1; o=$2; i=0; args=""; for f in $d/*.jpg; do args="$args -i $f"; i=$((i+1)); done
fl=""; for j in $(seq 0 $((i-1))); do fl="$fl[$j]scale=640:-2,drawtext=text='$(basename $(ls $d/*.jpg | sed -n "$((j+1))p") .jpg)':x=8:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black[v$j];"; done
ins=""; for j in $(seq 0 $((i-1))); do ins="$ins[v$j]"; done
ffmpeg -v error $args -filter_complex "${fl}${ins}xstack=inputs=$i:grid=2x$(( (i+1)/2 ))" -y $o
