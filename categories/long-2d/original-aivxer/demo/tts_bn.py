"""Bangla narration with the free Coqui VITS Bengali model (sherpa-onnx). One trimmed WAV per line + lines.json."""
import os, glob, json, numpy as np, soundfile as sf, sherpa_onnx
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "audio"); os.makedirs(OUT, exist_ok=True)
M = os.path.expanduser("~/models/vits-coqui-bn-custom_female")
LINES = {
    "n1": "আঠারোশো ছিয়াশি সাল। আমেরিকায় এক বোতল কোকা-কোলার দাম, পাঁচ সেন্ট।",
    "n2": "তারপর কেটে গেল সত্তরটা বছর।",
    "n3": "দুটো বিশ্বযুদ্ধ হলো। রুটি, ভাড়া, সবকিছুর দাম বাড়ল কয়েক গুণ।",
    "n4": "কিন্তু উনিশশো ঊনষাট সালেও, কোকের দাম সেই পাঁচ সেন্টই!",
    "n5": "কিন্তু কেন?",
    "n6": "আঠারোশো নিরানব্বই সাল। কোম্পানির মালিক আসা ক্যান্ডলার, বোতলের ব্যবসাকে তেমন গুরুত্ব দেননি।",
    "n7": "দুজন উকিল এসে, বোতলে ভরে বিক্রির অধিকার চাইলেন।",
    "n8": "ক্যান্ডলার দিয়ে দিলেন। মাত্র এক ডলারে!",
    "n9": "আর চুক্তিতে লেখা হলো, সিরাপের দাম থাকবে বাঁধা।",
    "n10": "কিন্তু গল্প এখানেই শেষ না।",
}
if __name__ == "__main__":
    cfg = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
        vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=glob.glob(M + "/*.onnx")[0], tokens=M + "/tokens.txt"), num_threads=4))
    tts = sherpa_onnx.OfflineTts(cfg); meta = {}
    for k, text in LINES.items():
        a = tts.generate(text, sid=0, speed=1.0)
        s = np.array(a.samples, dtype=np.float32)
        idx = np.where(np.abs(s) > 0.012 * np.abs(s).max())[0]
        s = s[max(idx[0] - 300, 0): idx[-1] + 1500]
        sf.write(f"{OUT}/{k}.wav", s, a.sample_rate)
        meta[k] = {"text": text, "dur": round(len(s) / a.sample_rate, 3)}
        print(k, meta[k]["dur"])
    json.dump(meta, open(f"{OUT}/lines.json", "w"), ensure_ascii=False, indent=1)
