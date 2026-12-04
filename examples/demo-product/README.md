# Demo: Acme Booking (fictional product)

`index.html` is a made-up booking app used to try the whole pipeline without your own product.
Ask Claude "try the demo" (the `setup` skill), or do it by hand from an empty project folder:

```bash
PLUGIN=<path to this plugin>
cp -r "$PLUGIN/workspace-template" marketing && cp "$PLUGIN/.env.example" .env   # then set GEMINI_API_KEY in .env
cp "$PLUGIN/examples/demo-product/logo.svg" marketing/brand/logo.svg
cd marketing
# brand in config.json: name "Acme Booking", colors bg #F5F7FC, bgEdge #E4E9F5, ink #141B34, accent #4F6BED, url "acme.example/demo"

URL="file:///$PLUGIN/examples/demo-product/index.html"
python "$PLUGIN/tools/capture.py" "$URL" --name Dashboard --selector "#dashboard" --width 1960 \
  --part Stats="#stats" --part Today="#today" --part Booking="#booking"
for n in 1 2 3; do python "$PLUGIN/tools/capture.py" "$URL" --name Note$n --selector "#note$n" --width 1960; done

mkdir -p creatives/demo-booking-night
cp "$PLUGIN/examples/demo-product/voiceover.txt" "$PLUGIN/examples/demo-product/spec.js" creatives/demo-booking-night/
python "$PLUGIN/tools/tts.py" creatives/demo-booking-night/voiceover.txt --voice Charon
# copy start/dur of each line from voiceover.json into spec.js (vo.lines), then:
python "$PLUGIN/tools/render.py" creatives/demo-booking-night/spec.js --fmt 9x16 4x5 --poster 7.5
```

Result: `creatives/demo-booking-night/demo-booking-night_9x16.mp4` and `_4x5.mp4` (about 20 s) with subtitles.
