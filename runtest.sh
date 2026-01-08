API_KEY="X489XOFtsqarFaf8McUz"
ENDPOINT="https://detect.roboflow.com/detect-and-classify-object-detection-ngovl/6"
mkdir -p test/results

for img in realtest/*.{jpg,jpeg,png}; do
  [ -f "$img" ] || continue
  name=$(basename "$img")
  out="test/results/${name%.*}.json"

  echo "Processing $name …"
  curl -s -X POST "$ENDPOINT?api_key=${API_KEY}&confidence=0.20" \
       -F "file=@$img" \
    > "$out"

  echo "  → saved to $out"
done
