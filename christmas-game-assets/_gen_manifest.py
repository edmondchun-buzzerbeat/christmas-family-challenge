#!/usr/bin/env python3
# 產生 55 張換裝圖的提示清單 manifest.json（11 角色 x 5 級）
import json

SUF = ("Adorable 3D rendered chibi character, Pixar-Disney style, big head and small body (chibi proportions), "
       "full body standing front view, arms relaxed at sides. Isolated on a clean pure white seamless studio "
       "background, soft even lighting, no ground shadow, high detail, 3D render, festive Christmas theme, "
       "no text, no watermark, no sparkles or particles.")

ANTLER = "plus a brown reindeer antler headband decorated with tiny red berries and green holly leaves on the head."

def scarf(c):
    return f"plus a warm chunky {c} knit scarf wrapped around the neck and matching knit mittens."

def cape(c):
    return f"plus a warm {c} winter cape with thick white fluffy fur trim draped over the shoulders."

CHARS = [
    dict(key="01",
         ident="a brave cheerful teenage boy about 16, short messy dark-brown hair, bright sky-blue eyes, rosy cheeks, light skin, confident friendly smile, a snow explorer theme",
         l1="He wears a simple plain winter travel outfit: a navy-blue cable-knit sweater and dark grey snow trousers with brown winter boots. Minimal, NO scarf, NO hat, NO cape.",
         scarf="navy-blue and white striped", cape="navy-blue",
         santa="He wears a full festive Santa-style outfit: a rich red coat with thick white fluffy fur trim, a wide black belt with a gold buckle, and a classic red Santa hat with a white fur band and pom-pom."),
    dict(key="02",
         ident="a cheerful teenage girl about 16, long wavy bright red-orange hair, big emerald-green eyes, rosy cheeks, light tan skin, warm happy smile",
         l1="She wears a simple plain winter travel outfit: a pale ice-blue knitted sweater and a white skirt with white winter boots. Minimal, NO scarf, NO hat, NO cape.",
         scarf="red and white patterned", cape="ice-blue",
         santa="She wears a full festive Santa-style outfit: a rich red coat-dress with thick white fluffy fur trim, a black belt with a gold buckle, and a classic red Santa hat with a white fur band and pom-pom."),
    dict(key="03",
         ident="a friendly teenage boy about 16, short wavy light-brown hair, warm hazel eyes, light skin, cheerful smile",
         l1="He wears a simple plain winter travel outfit: a plain blue knitted sweater and dark grey trousers with brown winter boots. Minimal, NO scarf, NO hat, NO cape.",
         scarf="pine-green and white", cape="deep blue",
         santa="He wears a full festive Santa-style outfit: a rich red coat with thick white fluffy fur trim, a wide black belt with a gold buckle, and a classic red Santa hat with a white fur band and pom-pom."),
    dict(key="04",
         ident="a cheerful teenage girl about 17, shoulder-length straight violet-black hair with a small purple hair clip, violet eyes, fair skin, gentle smile",
         l1="She wears a simple plain winter travel outfit: a plain lavender knitted sweater and a dark purple skirt with brown winter boots. Minimal, NO scarf, NO hat, NO cape.",
         scarf="purple and white striped", cape="purple",
         santa="She wears a full festive Santa-style outfit: a rich red coat-dress with thick white fluffy fur trim, a black belt with a gold buckle, and a classic red Santa hat with a white fur band and pom-pom."),
    dict(key="06",
         ident="a cheerful mischievous teenage wizard boy about 16, messy dark hair, amber eyes, light skin, wearing a deep-purple starry pointed wizard hat",
         l1="He wears a simple plain winter travel outfit: a plain dark-blue knitted sweater and dark trousers with brown boots, keeping his pointed wizard hat. Minimal, NO scarf, NO cape.",
         scarf="purple and gold", cape="deep purple starry",
         l3="plus a brown reindeer antler headband decorated with tiny red berries, while still wearing his pointed wizard hat.",
         santa="He wears a full festive Santa-style outfit: a rich red coat with thick white fluffy fur trim, a wide black belt with a gold buckle, and a classic red Santa hat replacing his wizard hat."),
    dict(key="07",
         ident="a cheerful elf about 16 with slightly pointed ears, short ginger hair, green eyes, light skin, big happy grin",
         l1="He wears a simple plain winter travel outfit: a plain green knitted tunic sweater and dark green trousers with brown pointed elf boots. Minimal, NO scarf, NO hat, NO cape.",
         scarf="red and green striped", cape="red",
         santa="He wears a festive elf Santa-style outfit: a red coat-dress with thick white fluffy fur trim, a black belt with a gold buckle, a classic red Santa hat, and pointed green elf boots with little jingle bells."),
    dict(key="08",
         ident="a brave cheerful teenage boy about 16, short auburn hair, warm brown eyes, light skin, determined confident smile, a reindeer warrior theme in brown and green",
         l1="He wears a simple plain winter travel outfit: a plain brown knitted sweater and dark green trousers with brown fur-lined boots. Minimal, NO scarf, NO hat, NO cape.",
         scarf="green and red", cape="brown and green",
         santa="He wears a full festive Santa-style outfit: a rich red coat with thick white fluffy fur trim, a wide black belt with a gold buckle, and a classic red Santa hat with a white fur band and pom-pom."),
    dict(key="09",
         ident="a kind elderly woman around 70, silver-white hair in a gentle bun, warm soft eyes, delicate smile lines, rosy cheeks, light skin, sweet warm smile",
         l1="She wears a simple plain winter travel outfit: a plain beige knitted cardigan and a dark grey skirt with brown winter boots. Minimal, NO scarf, NO hat, NO cape.",
         scarf="red and cream", cape="deep red",
         santa="She wears a full festive Santa-style outfit: a red coat-dress with thick white fluffy fur trim, a black belt with a gold buckle, and a classic red Santa hat with a white fur band and pom-pom."),
    dict(key="10",
         ident="an elegant serene ice queen, long platinum-silver hair, pale icy-blue eyes, fair porcelain skin, a delicate ice-crystal crown, graceful gentle smile",
         l1="She wears a simple plain winter travel outfit: a plain pale ice-blue knitted dress with silver details and elegant white winter boots. Minimal, NO scarf, NO hat, NO cape.",
         scarf="white and ice-blue shimmering", cape="ice-blue with frost patterns",
         l3="plus a delicate silver reindeer antler headband decorated with tiny ice crystals and red berries.",
         santa="She wears a regal festive Santa-style outfit: a flowing red gown with thick white fluffy fur trim, a black belt with a gold buckle, and a classic red Santa hat."),
    dict(key="11",
         ident="a cheerful young adult elf man about 25 with slightly pointed ears, short blond hair, bright green eyes, light skin, a wide friendly grin, wearing a big green pointed elf hat with a red feather",
         l1="He wears a simple plain winter travel outfit: a plain dark-green knitted tunic and brown trousers with brown pointed elf boots, keeping his green pointed elf hat. Minimal, NO scarf, NO cape.",
         scarf="red and white", cape="green",
         santa="He wears a festive Santa-style outfit: a red coat with thick white fluffy fur trim, a black belt with a gold buckle, and a classic red Santa hat."),
    dict(key="12",
         ident="a cute anthropomorphic young reindeer character standing upright like a person, soft light-brown fur, a big shiny red nose, small youthful antlers, large friendly dark eyes, warm happy smile",
         l1="He wears a simple plain winter travel outfit: a plain green knitted sweater over his fur and dark trousers with brown boots. Minimal, NO scarf, NO hat, NO cape.",
         scarf="red and white", cape="green",
         l3="plus bigger festive reindeer antlers decorated with tiny red berries and green holly leaves.",
         santa="He wears a full festive Santa-style outfit: a red coat with thick white fluffy fur trim, a wide black belt with a gold buckle, and a classic red Santa hat with a white pom-pom."),
]

LEVELS = ["初雪旅裝", "暖冬圍巾", "鹿角", "冬日披風", "聖誕老人造型"]
out = []
for c in CHARS:
    ident = c["ident"]
    cap = ident[0].upper() + ident[1:]
    outfits = [
        c["l1"],
        scarf(c["scarf"]),
        c.get("l3", ANTLER),
        cape(c["cape"]),
        c["santa"],
    ]
    for i, o in enumerate(outfits, start=1):
        prompt = (f"Game avatar asset, level {i} of 5 for a Christmas party quiz game: "
                  f"{cap}. {o} {SUF}")
        out.append({
            "key": c["key"],
            "level": i,
            "path": f"/workspace/christmas-game-assets/avatar-{c['key']}-lvl{i}",
            "prompt": prompt,
        })

with open("/workspace/christmas-game-assets/manifest.json", "w") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(f"wrote {len(out)} entries")
print(json.dumps({l: LEVELS[l-1] for l in range(1,6)}, ensure_ascii=False))
