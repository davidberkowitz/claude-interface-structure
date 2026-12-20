import json, base64, urllib.request, os, sys, concurrent.futures as cf

KEY = open("/tmp/k.txt").read().strip()
MODEL = "nano-banana-pro-preview"
OUT = "/tmp/claude-0/s/508529925536/scratchpad/new"
os.makedirs(OUT, exist_ok=True)

STYLE = (" Rendered in a clean flat-vector editorial infographic style with subtle paper-grain "
"texture, lit by soft diffused light from the upper left casting long gentle shadows. The "
"composition is a three-quarter isometric view, centered, with generous negative space on a "
"warm bone-white ground. The mood is calm, analytical and precise. No real brand logos. "
"Absolutely no text, no letters, no numerals, no signage, and no lettering of any kind anywhere in the image.")

PROMPTS = {
"hero": ("A set of three translucent interface panels — a slim vertical navigation rail, a tall "
"central conversation column, and a wider output panel — exploded apart and floating in neat "
"parallel layers, hovering just above a soft rounded cloud shape that supports them from below. "
"Color palette emphasizes deep teal (#0F7A85) for all three panels and a single warm amber-orange "
"(#A94F08) for the cloud beneath them, on a bone-white ground." + STYLE),

"desktop-hero": ("A single translucent application window anchored by short roots and cables that plug "
"down into a small matte laptop and a stack of local hard-disk shapes directly beneath it, firmly "
"bolted to hardware; a faint soft cloud floats in the far background, joined to the window by one thin "
"line. Color palette emphasizes deep indigo-blue (#2F4FB5) for the window, laptop and disks, with a "
"muted warm orange (#A94F08) distant cloud, on a bone-white ground." + STYLE),

"mobile-hero": ("A single upright smartphone with a few small abstract sensor glyphs floating around it "
"— a simple heart-pulse mark, a camera aperture, a microphone, and two small rounded widget tiles — each "
"joined to the phone by a thin line, while another thin line runs upward from the phone to a soft cloud "
"above it. Color palette emphasizes violet-purple (#7A3AA6) for the phone and its sensor glyphs, with a "
"warm amber-orange (#A94F08) cloud above, on a bone-white ground." + STYLE),

"chrome-hero": ("A browser window seen in three-quarter view with a small pointing-hand cursor reaching "
"inside it to press a rounded button on a simple web form, and one small key shape resting beside the "
"window to suggest saved logins. Color palette emphasizes forest green (#27703D) for the browser frame, "
"button and cursor, with a single warm orange (#A94F08) accent, on a bone-white ground." + STYLE),

"compare-hero": ("A split composition: on the left a translucent teal app panel floating weightless in "
"empty space with a small violet smartphone drifting beside it; on the right a near-identical indigo-blue "
"panel anchored firmly onto a small matte hardware base with short legs touching a surface; a thin vertical "
"divider line runs down the centre; a faint soft cloud underlies the weightless left side. Color palette "
"emphasizes teal (#0F7A85) and violet (#7A3AA6) on the weightless left, indigo-blue (#2F4FB5) on the "
"anchored right, and a warm amber-orange (#A94F08) cloud, on a bone-white ground." + STYLE),

"merged-hero": ("An isometric conceptual field map: a wide flat soft cloud plane forms the floor, crossed "
"by two faint perpendicular axis lines; arranged across the plane sit four distinct translucent objects — a "
"teal interface panel, an indigo-blue panel anchored on a small hardware base, a violet smartphone standing "
"upright, and a green browser window — each resting at a different position on the grid. Color palette "
"emphasizes a warm amber-orange (#A94F08) ground cloud with teal (#0F7A85), indigo-blue (#2F4FB5), "
"violet (#7A3AA6) and green (#27703D) objects, on a bone-white surround." + STYLE),
}

def generate(name, prompt):
    raw = os.path.join(OUT, name + ".jpg")
    png = os.path.join(OUT, name + ".png")
    if os.path.exists(png) and os.path.getsize(png) > 10000:
        return name, "skip"
    body = json.dumps({"contents":[{"parts":[{"text":prompt}]}],
        "generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"16:9"}}}).encode()
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(
                f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                data=body, headers={"x-goog-api-key":KEY,"Content-Type":"application/json"})
            d = json.load(urllib.request.urlopen(req, timeout=240))
            for p in d["candidates"][0]["content"]["parts"]:
                if "inlineData" in p:
                    open(raw,"wb").write(base64.b64decode(p["inlineData"]["data"]))
                    try:
                        from PIL import Image
                        Image.open(raw).convert("RGB").save(png,"PNG",optimize=True)
                        os.remove(raw)
                    except Exception:
                        os.replace(raw, png)  # fallback: jpeg bytes in .png
                    return name, "ok %d" % os.path.getsize(png)
            last = "no-image-part"
        except Exception as e:
            last = str(e)[:140]
            import time; time.sleep(8*(attempt+1))
    return name, "FAIL " + str(last)

items = list(PROMPTS.items())
with cf.ThreadPoolExecutor(max_workers=4) as ex:
    res = list(ex.map(lambda kv: generate(*kv), items))
done = sum(1 for _,s in res if s.startswith(("ok","skip")))
for n,s in res: print(f"  {n}: {s}")
print(f"PROGRESS {done}/{len(items)}")
