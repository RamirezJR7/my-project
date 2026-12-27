# JR Stickman Motivation Demo

A silent, procedural 9:16 stickman animation about recovering after academic failure.

## Render

Requirements: Python 3, Pillow, NumPy, FFmpeg.

```bash
pip install pillow numpy
python3 stickman_demo.py jr-stickman-demo-10fps.mp4
ffmpeg -y -i jr-stickman-demo-10fps.mp4 -vf fps=30 -an -c:v libx264 -preset ultrafast -crf 20 -pix_fmt yuv420p jr-stickman-demo.mp4
```

The Python script draws each frame programmatically. The final MP4 is intentionally not stored in this repository; it is delivered separately.

## Notes

- 720 × 1280, 60 seconds, silent.
- English ALL-CAPS subtitles.
- Fictional motivational story.
- The first render is 10 fps; the second FFmpeg command converts the delivery file to a 30 fps stream by frame-rate conversion (not motion-compensated interpolation).
