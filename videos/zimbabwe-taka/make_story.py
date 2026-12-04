import json
cast = {
 "you":      {"skin": "tan", "outfit": "tshirt", "color": "#2F7A9A", "hair": "curly", "hair_col": "#1C1B22"},
 "dokandar": {"skin": "brown", "outfit": "sweater", "color": "#7A3A3A", "hair": "short", "hair_col": "#1C1B22", "beard": True},
 "amwala":   {"skin": "tan", "outfit": "tshirt", "color": "#D88A2A", "hair": "short", "hat": "cap", "hat_col": "#2F6B4E", "moustache": True},
 "buyer":    {"skin": "fair", "outfit": "dress", "color": "#B8326A", "hair": "long", "hair_col": "#2A1E16"},
 "farmer":   {"skin": "dark", "outfit": "tshirt", "color": "#5A7A3A", "hair": "short", "hat": "fedora", "hat_col": "#C9A04A"},
 "worker":   {"skin": "dark", "outfit": "dress", "color": "#2F6B9A", "hair": "bun", "hair_col": "#1C1B22"},
 "banker":   {"skin": "brown", "outfit": "suit", "color": "#2B2D3C", "tie": "#A8232B", "hair": "bald", "glasses": True},
 "hanke":    {"skin": "light", "outfit": "suit", "color": "#5A5E6A", "tie": "#2F5A8A", "hair": "slick", "hair_col": "#C8C8CC", "glasses": True},
 "baker":    {"skin": "dark", "outfit": "sweater", "color": "#E8DCC0", "hair": "bald", "beard": True},
 "german":   {"skin": "light", "outfit": "suit", "color": "#4A3A2A", "tie": "#2B2D3C", "hair": "short", "hair_col": "#6B4A2A", "hat": "fedora", "hat_col": "#2B2D3C", "moustache": True},
 "kid1":     {"skin": "light", "outfit": "sweater", "color": "#7A5A3C", "hair": "short", "hair_col": "#C9A04A", "hat": "cap", "hat_col": "#4A4E5A"},
 "kid2":     {"skin": "fair", "outfit": "dress", "color": "#5A6B4A", "hair": "long", "hair_col": "#6B4A2A"},
}
S = []
def sh(**k): S.append(k)
def ch(id, x=None, **k):
    d = {"id": id}; d.update(k)
    if x is not None: d["x"] = x
    return d
L = lambda text, at=None, **k: dict(text=text, **({"at": at} if at else {}), **k)

# ---- cold open
sh(kind="table", s=[0], items=[{"type": "phone", "messages": ["অ্যাকাউন্টে জমা হয়েছে", "১,০০,০০,০০০ টাকা"], "at": "কোটি"}], labels=[L("এক কোটি!", "কোটি", color="lime")], tag="ধরো... কাল সকাল")
sh(kind="crowd", s=[1], count=24, set="street", shop="চায়ের দোকান", time="day", emotion="excited", labels=[L("সবার!", "সবার", color="lime")])
sh(kind="wide", s=[2], set="press", time="night", chars=[ch("banker", 1500, emotion="greedy", pose="present", face=-.6)],
   props=[{"icon": "bundle", "x": 1250, "y": 880, "s": .5, "at": "ছাপিয়ে"}], stamp={"text": "রাতারাতি", "at": "রাতারাতি", "x": 560, "y": 330}, jr=True)
sh(kind="walk", s=[3], set="street", time="day", shop="বাজার", chars=[ch("you", emotion="excited", pose="celebrate")])
sh(kind="wide", s=[4], set="shopfront", time="day", shop="মুদি দোকান", chars=[ch("you", 560, emotion="excited", pose="present", face=.6), ch("dokandar", 1320, emotion="smug", pose="arms_crossed", face=-.6)],
   beats=[{"who": "dokandar", "at": "হাসল", "emotion": "smug", "pose": "hips"}])
sh(kind="counter", s=[5], value={"from": 0, "to": 10000, "suffix": " টাকা", "at": "চালের", "dur": .9}, caption="এক কেজি চাল", icon="coins", compare={"text": "কোটিপতি?", "at": "টাকা"})
sh(kind="closeup", s=[6], who="you", side="left", set="shopfront", time="day", emotion="shocked", beats=[{"at": "গল্পের", "emotion": "thinking", "pose": "think"}])
sh(kind="title", s=[7], text="এটা সত্যি হয়েছিল")
sh(kind="icon", s=[8], icons=[{"name": "note", "text": "১০০,০০০,০০০,০০০,০০০", "top": "ডলার", "label": "১০০ ট্রিলিয়ন ডলারের নোট", "at": "একশো"}])
sh(kind="closeup", s=[9], who="worker", side="right", set="street", shop="বাজার", time="dusk", emotion="sad", labels=[L("আরও গরিব", "গরিব", color="cream")])
sh(kind="map", s=[10], places=[{"name": "বাংলাদেশ", "x": 1500, "y": 520}, {"name": "জিম্বাবুয়ে", "x": 560, "y": 760}], vehicle="plane", at="দেশটার", labels=[L("জিম্বাবুয়ে", "জিম্বাবুয়ে", color="red", x=560, y=400)])
sh(kind="versus", s=[11], left={"who": "you", "title": "কোটিপতি", "emotion": "happy", "pose": "celebrate", "at": "ছাপিয়ে"}, right={"who": "you", "title": "বড়লোক?", "emotion": "worried", "pose": "shrug", "at": "বড়লোক"})
sh(kind="icon", s=[12], icons=[{"name": "trophy", "label": "জিম্বাবুয়ে প্রথম?", "at": "প্রথমও"}], stamp={"text": "না!", "at": "না", "x": 1450, "y": 420})
sh(kind="title", text="আমের গ্রাম", sub="অধ্যায় ১")
# ---- mango village
sh(kind="wide", s=[13], set="mango", time="day", tag="একটা ছোট্ট গ্রাম", chars=[ch("amwala", 620, emotion="happy", pose="wave", face=.5), ch("buyer", 1250, emotion="smile", pose="idle", face=-.5)])
sh(kind="counter", s=[14], value={"from": 0, "to": 10, "suffix": "টা", "at": "মাত্র", "dur": .8}, caption="গ্রামের সব আম", icon="mango")
sh(kind="counter", s=[15], value={"from": 0, "to": 100, "suffix": " টাকা", "at": "মিলিয়ে", "dur": .9}, caption="সবার পকেট মিলিয়ে", icon="moneybag", color="#DCEBD2")
sh(kind="icon", s=[16], icons=[{"name": "mango", "label": "১টা আম", "at": "আমের"}, {"name": "coins", "label": "১০ টাকা", "at": "দশ"}])
sh(kind="wide", s=[17], set="village", time="day", cam={"zoom": [1.15, 1.0], "focus": [[700, 600], [960, 545]]},
   chars=[ch("buyer", 760, emotion="excited", pose="celebrate", face=.4)], props=[{"icon": "money", "x": 1350, "y": 640, "s": .7, "at": "দ্বিগুণ"}], stamp={"text": "দ্বিগুণ!", "at": "দ্বিগুণ", "x": 1400, "y": 330})
sh(kind="counter", s=[18], value={"from": 100, "to": 200, "suffix": " টাকা", "at": "মিলিয়ে", "dur": .9}, caption="সবার পকেটে এখন", icon="moneybag", color="#DCEBD2")
sh(kind="closeup", s=[19], who="buyer", side="left", set="mango", time="day", emotion="thinking", pose="think", bubble={"who": "buyer", "text": "আম বাড়ল?", "at": "আম"})
sh(kind="wide", s=[20], set="mango", time="day", cam={"zoom": [1.0, 1.12], "focus": [[960, 545], [400, 500]]}, chars=[ch("amwala", 1150, emotion="smug", pose="arms_crossed", face=-.4)], labels=[L("সেই ১০টাই", "দশটাই", color="lime", x=520, y=300)])
sh(kind="crowd", s=[21], count=18, set="street", shop="আমের বাজার", time="day", emotion="excited", labels=[L("আম চাই!", "ছুটল", color="lime")])
sh(kind="closeup", s=[22], who="amwala", side="right", set="mango", time="day", emotion="thinking", beats=[{"at": "কমছে", "emotion": "greedy", "pose": "hips"}], labels=[L("ভিড় বেশি", "ভিড়", color="cream"), L("আম কম", "কমছে", color="lime")])
sh(kind="wide", s=[23], set="mango", time="day", cam={"zoom": [1.05, 1.15], "focus": [[960, 560], [1100, 540]]}, chars=[ch("amwala", 760, emotion="greedy", pose="point", face=.5)], props=[{"icon": "mango", "x": 1400, "y": 760, "s": .55}], stamp={"text": "দাম ২০ টাকা", "at": "বিশ", "x": 1350, "y": 360})
sh(kind="versus", s=[24], left={"who": "buyer", "title": "টাকা ×২", "emotion": "happy", "pose": "celebrate", "at": "টাকা"}, right={"who": "amwala", "title": "দাম ×২", "emotion": "smug", "pose": "hips", "at": "দামও"})
sh(kind="closeup", s=[25, 26], who="buyer", side="right", set="village", time="dusk", emotion="thinking", beats=[{"at": "একদম", "emotion": "sad", "pose": "shrug"}], labels=[L("একদম না", "একদম", color="red")])
sh(kind="chart", s=[27], board="chalk", chart={"type": "bar", "values": [10, 10], "labels": ["আগে", "এখন"], "title": "সবার টাকায় মোট কয়টা আম?", "show_values": True, "at": "কেনার"})
sh(kind="title", s=[28], text="মুদ্রাস্ফীতি", color="#B8F04A")
sh(kind="icon", s=[29], icons=[{"name": "money", "label": "টাকা বাড়ে", "at": "টাকা"}, {"name": "mango", "label": "জিনিস একই", "at": "জিনিস"}, {"name": "chart_up", "label": "দাম বাড়ে", "at": "তাই"}])
sh(kind="skyline", s=[30], time="dusk", labels=[L("এবার পুরো দেশ", "দেশের", color="lime")])
sh(kind="title", text="যে টাকা ডলারের চেয়েও দামি ছিল", sub="অধ্যায় ২")
# ---- Zimbabwe
sh(kind="skyline", s=[31], time="day", tag="জিম্বাবুয়ে · ১৯৮০")
sh(kind="crowd", s=[32], count=21, set="street", shop="হারারে", time="day", emotion="happy", labels=[L("স্বাধীন দেশ", "স্বাধীন", color="lime")])
sh(kind="icon", s=[33], icons=[{"name": "note", "text": "১", "top": "জিম্বাবুয়ে ডলার", "color": "#D9A05A", "at": "তাদের"}, {"name": "note", "text": "১", "top": "মার্কিন ডলার", "at": "মার্কিন"}],
   stamp={"text": "সরকারি দামে বেশি", "at": "বেশি", "x": 960, "y": 960, "size": 90})
sh(kind="wide", s=[34], set="farm", time="day", tag="খামার", chars=[ch("farmer", 820, emotion="happy", pose="present", face=.4)], labels=[L("প্রচুর ফসল", "ফসল", color="lime", x=1450, y=280)])
sh(kind="map", s=[35], places=[{"name": "জিম্বাবুয়ে", "x": 520, "y": 720}, {"name": "বিদেশ", "x": 1450, "y": 460}], vehicle="ship", at="বিদেশে", labels=[L("তামাক যায়, ডলার আসে", "ডলার", color="lime", x=960, y=250)])
sh(kind="closeup", s=[36], who="banker", side="left", set="office", time="dusk", wall="green", emotion="worried", tag="সরকারি অফিস")
sh(kind="icon", s=[37], icons=[{"name": "chart_up", "label": "খরচ বাড়ছে", "at": "খরচ"}, {"name": "hourglass", "label": "আয় একই", "at": "আয়"}])
sh(kind="wide", s=[38], set="farm", time="dusk", tag="২০০০", chars=[ch("farmer", 600, emotion="sad", pose="idle", face=.4, exit="left")], stamp={"text": "জমি ভাগ", "at": "ভাগ", "x": 1300, "y": 360})
sh(kind="icon", s=[39], icons=[{"name": "car", "label": "যন্ত্র", "at": "যন্ত্র"}, {"name": "moneybag", "label": "পুঁজি", "at": "পুঁজি"}, {"name": "book", "label": "অভিজ্ঞতা", "at": "অভিজ্ঞতা"}], stamp={"text": "অনেকের নেই", "at": "অভিজ্ঞতা", "x": 960, "y": 960, "size": 90})
sh(kind="wide", s=[40], set="farm", time="day", dry=True, cam={"zoom": [1.0, 1.12], "focus": [[960, 545], [960, 700]]}, chars=[ch("farmer", 1000, emotion="worried", pose="stressed")], labels=[L("ফসল কম", "কমতে", color="cream")])
sh(kind="chart", s=[41], board="white", chart={"type": "bar", "values": [100, 49], "labels": ["২০০০", "২০০৭"], "title": "কৃষি উৎপাদন (২০০০ = ১০০)", "show_values": True, "trend": "down", "highlight": 1, "at": "অর্ধেকে"},
   labels=[L("উৎস: জিম্বাবুয়ে বিশ্ববিদ্যালয়", None, color="cream", size=50, x=1500, y=980)])
sh(kind="icon", s=[42], icons=[{"name": "chart_down", "label": "তামাক কম", "at": "তামাক"}, {"name": "money", "label": "ডলার কম", "at": "ডলার"}])
sh(kind="wide", s=[43], set="mango", mangoes=4, time="dusk", chars=[ch("buyer", 960, emotion="worried", pose="think")], labels=[L("আম কমে গেল", "কমে", color="lime", x=1450, y=300)])
sh(kind="table", s=[44], items=[{"type": "letter", "title": "সরকারের হিসাব", "text": "বেতন বাকি, খরচ বাকি", "at": "বেতন", "stamp": {"text": "টাকা নেই", "at": "চালাতে"}}], hand="banker")
sh(kind="closeup", s=[45], who="banker", side="right", set="office", time="night", wall="blue", emotion="thinking", pose="think", bubble={"who": "banker", "icon": "bulb", "at": "সহজ"})
sh(kind="wide", s=[46], set="press", time="night", tag="কেন্দ্রীয় ব্যাংক", chars=[ch("banker", 1500, emotion="excited", pose="celebrate", face=-.5)],
   props=[{"icon": "bundle", "x": 1250, "y": 880, "s": .5, "at": "ছাপাতে"}, {"icon": "money", "x": 300, "y": 520, "s": .5, "at": "শুরু"}], labels=[L("ছাপো!", "ছাপাতে", color="lime", x=560, y=300)])
sh(kind="title", text="প্রতিদিন দ্বিগুণ", sub="অধ্যায় ৩")
# ---- doubling
sh(kind="versus", s=[47], left={"who": "amwala", "title": "আম কমছে", "emotion": "worried", "pose": "stressed", "at": "আম"}, right={"who": "banker", "title": "টাকা বাড়ছে", "emotion": "excited", "pose": "present", "at": "টাকা"}, colors=["#DCEBD2", "#F6C7B6"])
sh(kind="closeup", s=[48], who="you", side="left", set="home", time="day", wall="cream", emotion="smug", pose="point", labels=[L("দাম বাড়বে!", "জানো", color="lime")])
sh(kind="chart", s=[49], board="chalk", chart={"type": "line", "values": [1, 1.3, 2, 4, 9, 30], "title": "দাম", "show_values": False, "trend": "up", "at": "ধীরে"}, labels=[L("পাগলের মতো", "পাগলের", color="red", x=1450, y=250)])
sh(kind="icon", s=[50, 51], tag="২০০৬", icons=[{"name": "note", "text": "১,০০০", "label": "আগে", "at": "নোট"}, {"name": "note", "text": "১", "label": "৩টা শূন্য বাদ", "at": "শূন্য"}], stamp={"text": "লাভ নেই", "at": "লাভ", "x": 960, "y": 960, "size": 100})
sh(kind="counter", s=[52], value={"from": 0, "to": 23, "suffix": " কোটি %", "at": "দাঁড়াল", "dur": .9}, caption="মুদ্রাস্ফীতি · জুলাই ২০০৮", compare={"text": "সরকারি হিসাব", "at": "শতাংশের"})
sh(kind="table", s=[53], items=[{"type": "newspaper", "title": "দৈনিক খবর", "text": "হিসাব প্রকাশ বন্ধ", "at": "হিসাব", "stamp": {"text": "বন্ধ", "at": "বন্ধ"}}])
sh(kind="wide", s=[54], set="board", chars=[ch("hanke", 1250, emotion="confident", pose="explain", face=-.5)], lower_third={"name": "স্টিভ হ্যাঙ্কে", "sub": "অর্থনীতিবিদ", "at": "হ্যাঙ্কের"},
   labels=[L("২৪ ঘণ্টায় দাম দ্বিগুণ", "চব্বিশ", color="lime", x=600, y=330)])
sh(kind="wide", s=[55], set="shopfront", time="day", shop="রুটির দোকান", tag="সকাল", chars=[ch("baker", 1350, emotion="smile", pose="present", face=-.6), ch("worker", 560, emotion="neutral", face=.6)],
   props=[{"icon": "bread", "x": 960, "y": 680, "s": .45}], labels=[L("আজ ১০০", "একশো", color="cream", x=960, y=520), L("কাল ২০০", "দুইশো", color="lime", x=960, y=660)])
sh(kind="counter", s=[56, 57], value={"from": 400, "to": 12800, "suffix": " টাকা", "at": "সপ্তাহ", "dur": .9}, caption="এক সপ্তাহ পরে একটা রুটি", icon="bread", compare={"text": "প্রায় ১৩ হাজার", "at": "তেরো"})
sh(kind="walk", s=[58], set="street", time="day", shop="বাজার", chars=[ch("worker", emotion="nervous", pose="push")])
sh(kind="closeup", s=[59], who="worker", side="right", set="street", shop="বাজার", time="dusk", emotion="worried", labels=[L("সন্ধ্যায় টাকার দাম আরও কম", "সন্ধ্যা", color="cream")])
sh(kind="closeup", s=[60, 61], who="you", side="left", set="home", time="dusk", wall="sand", emotion="thinking", pose="think", bubble={"who": "you", "icon": "bread", "at": "কিনতে"}, labels=[L("কমেন্টে লেখো", "কমেন্টে", color="lime", x=1400, y=940)])
sh(kind="wide", s=[62], set="bank", time="day", shop="ব্যাংক", chars=[ch("farmer", 520, emotion="tired", face=.6), ch("worker", 960, emotion="tired", face=.6), ch("dokandar", 1400, emotion="tired", face=.6)],
   labels=[L("ঘণ্টার পর ঘণ্টা", "ঘণ্টার", color="lime", x=960, y=420)], jr=True)
sh(kind="table", s=[63], items=[{"type": "letter", "title": "নোটিশ", "text": "দিনে টাকা তোলার সীমা", "at": "সীমা", "stamp": {"text": "সীমা", "at": "বেঁধে"}}])
sh(kind="icon", s=[64], icons=[{"name": "bundle", "n": 4, "at": "ব্যাগভর্তি"}, {"name": "shopping", "text": "বাজার", "at": "বাজারে"}], labels=[L("ব্যাগভর্তি নোট", "নোট", color="red", x=960, y=870)])
sh(kind="counter", s=[65], value={"from": 0, "to": 200, "suffix": " কোটি", "at": "প্রায়", "dur": .9}, caption="জিম্বাবুয়ে ডলার = ১টা রুটি", icon="bread", compare={"text": "ডিসেম্বর ২০০৮", "at": "ডিসেম্বরে"})
sh(kind="title", text="একশো ট্রিলিয়নের নোট", sub="অধ্যায় ৪")
# ---- the note
sh(kind="closeup", s=[66], who="worker", side="left", set="bank", time="day", emotion="shocked", labels=[L("সেই নোট", "নোট", color="lime")])
sh(kind="icon", s=[67], tag="জানুয়ারি ২০০৯", icons=[{"name": "note", "text": "১০০,০০০,০০০,০০০,০০০", "top": "ডলার", "label": "একশো ট্রিলিয়ন ডলার", "at": "একশো"}], color="#E8F0DC")
sh(kind="counter", s=[68, 69], value={"from": 0, "to": 14, "suffix": "টা শূন্য", "at": "পরে", "dur": .8}, caption="একের পরে", compare={"text": "এক কোটি কোটি ডলার", "at": "কোটি"})
sh(kind="skyline", s=[70], time="day", labels=[L("একটা শহর কেনা যাবে?", "শহর", color="lime")])
sh(kind="counter", s=[71], value={"from": 0, "to": 30, "prefix": "$", "at": "মাত্র", "dur": .8}, caption="তখন নোটটার আসল দাম", compare={"text": "মাত্র!", "at": "মাত্র"}, color="#F6E0C8")
sh(kind="crowd", s=[72], count=24, set="street", shop="বাজার", time="dusk", emotion="happy", labels=[L("সবাই কোটিপতি", "কোটিপতি", color="lime")])
sh(kind="closeup", s=[73], who="worker", side="right", set="street", shop="বাজার", time="night", emotion="sad", stamp={"text": "বড়লোক না", "at": "বড়লোক", "x": 600, "y": 420})
sh(kind="wide", s=[74], set="mango", time="dusk", chars=[ch("amwala", 760, emotion="smug", pose="hips", face=.4)], labels=[L("আমের গ্রাম", "আমের", color="lime", x=1400, y=300)])
sh(kind="table", s=[75], tag="২০০৯", items=[{"type": "newspaper", "title": "দৈনিক খবর", "text": "নিজের টাকা বন্ধ", "at": "বন্ধ", "stamp": {"text": "বন্ধ", "at": "বন্ধ"}}])
sh(kind="wide", s=[76], set="shopfront", time="dusk", shop="দোকান", chars=[ch("worker", 600, emotion="smile", pose="present", face=.6), ch("baker", 1350, emotion="happy", face=-.6)],
   props=[{"icon": "money", "x": 960, "y": 700, "s": .45, "at": "মার্কিন"}], labels=[L("মার্কিন ডলার", "মার্কিন", color="lime", x=960, y=520), L("র‍্যান্ড", "র‍্যান্ডে", color="cream", x=960, y=660)])
sh(kind="wide", s=[77, 78], set="bank", time="day", shop="কেন্দ্রীয় ব্যাংক", tag="২০১৫", cam={"zoom": [1.12, 1.0]}, chars=[ch("banker", 960, emotion="calm", pose="present")], labels=[L("শেষ হিসাব", "শেষ", color="lime", x=480, y=300)])
sh(kind="counter", s=[79, 80], value={"from": 0, "to": 35, "suffix": " কোয়াড্রিলিয়ন", "at": "ছিল", "dur": .9}, caption="জিম্বাবুয়ে ডলার = ১ মার্কিন ডলার", compare={"text": "৩৫-এর পরে ১৫টা শূন্য", "at": "পনেরোটা"})
sh(kind="table", s=[81], items=[{"type": "photo", "text": "জাদুঘরে", "at": "জাদুঘরে"}, {"type": "cash", "text": "স্যুভেনির", "at": "স্যুভেনিরের"}])
sh(kind="title", text="জিম্বাবুয়ে প্রথম না", sub="অধ্যায় ৫")
# ---- not first
sh(kind="closeup", s=[82], who="you", side="right", set="home", time="night", wall="plum", emotion="shocked", labels=[L("প্রথম না!", "প্রথম", color="lime")])
sh(kind="wide", s=[83], set="street", time="dusk", shop="বেকারি", tag="জার্মানি · ১৯২৩", chars=[ch("german", 700, emotion="shocked", pose="hold", face=.5)], labels=[L("$১ = ৪ ট্রিলিয়ন মার্ক", "চার", color="lime", x=1350, y=300)])
sh(kind="wide", s=[84], set="street", time="day", shop="", chars=[ch("kid1", 760, s=.8, emotion="happy", pose="celebrate", face=.5), ch("kid2", 1150, s=.8, emotion="happy", pose="present", face=-.5)],
   props=[{"icon": "bundle", "x": 960, "y": 930, "s": .45, "at": "বান্ডিল"}], labels=[L("নোটের বান্ডিল দিয়ে খেলা", "খেলছে", color="cream", x=960, y=300)])
sh(kind="wide", s=[85], set="street", shop="বাজার", time="dusk", tag="হাঙ্গেরি · ১৯৪৬", chars=[ch("german", 900, emotion="worried", pose="stressed", face=.3)], labels=[L("সবচেয়ে খারাপ রেকর্ড", "খারাপ", color="red", x=1400, y=300)])
sh(kind="counter", s=[86], value={"from": 0, "to": 15, "suffix": " ঘণ্টা", "at": "প্রতি", "dur": .8}, caption="দাম দ্বিগুণ হতে লাগত", icon="clock", compare={"text": "হাঙ্গেরি · ১৯৪৬", "at": "উনিশশো"})
sh(kind="icon", s=[87], icons=[{"name": "clock", "label": "সকাল", "at": "সকালের"}, {"name": "chart_up", "label": "রাতের আগেই দ্বিগুণ", "at": "দ্বিগুণ"}], color="#E8DCF0")
sh(kind="chart", s=[88], board="white", chart={"type": "bar", "values": [15, 24.7], "labels": ["হাঙ্গেরি ১৯৪৬", "জিম্বাবুয়ে ২০০৮"], "title": "দাম দ্বিগুণ হতে কত ঘণ্টা", "show_values": True, "highlight": 1, "at": "তালিকায়"},
   labels=[L("দুই নম্বর", "দুই", color="red", x=1500, y=980)])
sh(kind="title", text="আসল হিসাব", sub="অধ্যায় ৬")
# ---- the real lesson
sh(kind="closeup", s=[89, 90], who="you", side="left", set="home", time="day", wall="teal", emotion="thinking", pose="think", beats=[{"at": "না", "emotion": "confident", "pose": "explain"}], labels=[L("না", "না", color="lime")])
sh(kind="wide", s=[91], set="press", time="day", shop="কেন্দ্রীয় ব্যাংক", chars=[ch("banker", 1500, emotion="calm", pose="present", face=-.5)], labels=[L("নিয়মিত, মেপে মেপে", "নিয়মিত", color="lime", x=560, y=300)])
sh(kind="versus", s=[92], left={"who": "farmer", "title": "জিনিস বাড়ে", "emotion": "happy", "pose": "present", "at": "জিনিস"}, right={"who": "banker", "title": "টাকাও বাড়ে", "emotion": "smile", "pose": "present", "at": "টাকারও"}, colors=["#DCEBD2", "#DCE6F4"])
sh(kind="icon", s=[93], icons=[{"name": "chart_down", "label": "জিনিস কমে", "at": "জিনিস"}, {"name": "bundle", "label": "ছাপা চলছেই", "at": "ছাপাখানা"}], stamp={"text": "বিপদ", "at": "বিপদ", "x": 960, "y": 960, "size": 100})
sh(kind="wide", s=[94], set="mango", time="day", cam={"zoom": [1.0, 1.1], "focus": [[960, 545], [700, 520]]}, chars=[ch("amwala", 620, emotion="smile", pose="wave", face=.5), ch("buyer", 1250, emotion="smile", face=-.5)])
sh(kind="icon", s=[95], icons=[{"name": "note", "text": "টিকিট", "label": "টাকা = একটা টিকিট", "at": "টিকিট"}], color="#F6E0C8")
sh(kind="wide", s=[96], set="shopfront", time="day", shop="বাজার", chars=[ch("dokandar", 1350, emotion="confident", pose="present", face=-.6)], labels=[L("জিনিস যত, টিকিটের দাম তত", "জিনিস", color="lime", x=700, y=600, size=90)])
sh(kind="chart", s=[97], board="chalk", chart={"type": "line", "values": [10, 7, 5, 3, 2], "title": "প্রতিটা টিকিটের দাম", "show_values": False, "trend": "down", "at": "টিকিট"})
sh(kind="crowd", s=[98], count=21, set="street", shop="মুদি দোকান", time="day", emotion="excited", labels=[L("কোটিপতি: হ্যাঁ", "কোটিপতি", color="lime")])
sh(kind="closeup", s=[99, 100], who="you", side="right", set="street", shop="বাজার", time="dusk", emotion="smile", stamp={"text": "বড়লোক: না", "at": "বড়লোক", "x": 620, "y": 420},
   polaroid={"at": "পারে", "who": "you", "caption": "কোটিপতি, কিন্তু বড়লোক না"})
sh(kind="closeup", s=[101, 102], who="you", side="left", set="village", time="dusk", emotion="happy", pose="present", talk=True, labels=[L("দাদা-দাদির এক টাকা", "দাদা", color="cream"), L("কমেন্টে লেখো", "কমেন্টে", color="lime", x=1400, y=940)])

import sys, os
sys.path.insert(0, "/home/user/my-project/account-skills/2d-animation")
from engine.timing import sentences
SENT = sentences(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "script.txt")).read())
for d in S:
    if d.get("kind") not in ("counter", "icon", "chart", "table") or "s" not in d: continue
    w0 = SENT[d["s"][0]].split()[0].strip(",।?!")
    if d["kind"] == "counter":
        d["value"]["at"] = w0; d["value"]["dur"] = max(d["value"].get("dur", 1.3), 1.8)
    elif d["kind"] == "icon":
        d["icons"][0]["at"] = w0
    elif d["kind"] == "table":
        d["items"][0]["at"] = w0
    else:
        d["chart"]["at"] = w0

story = {"title": "zimbabwe-taka", "lang": "bn", "mood": "mystery", "cast": cast, "shots": S}
json.dump(story, open(__file__.replace("make_story.py", "story.json"), "w"), ensure_ascii=False, indent=1)
print(len(S), "shots")
