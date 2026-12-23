"""Motion test (picture only; sound: sound.py): python3 clip.py <out.mp4> [seconds]  (race scene, 4 processes)"""
import subprocess, sys
from multiprocessing import Pool
from scenes import *


def frame(i):
    t = i / FPS; return race(t, "FALLING IS NOT LOSING." if .8 <= t < 2.35 else "NOT GETTING UP IS." if 2.35 <= t < 4.4 else None).tobytes()


if __name__ == "__main__":
    n = int(float(sys.argv[2] if len(sys.argv) > 2 else 5) * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "19", "-preset", "fast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", sys.argv[1]], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for b in pool.imap(frame, range(n), chunksize=4): p.stdin.write(b)
    p.stdin.close(); sys.exit(p.wait())
