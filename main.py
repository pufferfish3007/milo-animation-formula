import os

ENTRY = """LOCK(verbatim every prompt):Milo=small orange tabby,cream muzzle/chest/paws,3 forehead stripes,amber eyes,nicked left ear,teal scarf,brass bell;Lantern=round amber paper,red tassel,warm flicker.No redesign/recolor.
TEMPLATE:[LOCK]+[scene/action]+'hand-painted 2D anime,teal rain vs amber lantern,wet reflections,35mm slow dolly,16:9' NEG:no text/morph/extra cat/style-shift.
WORKFLOW:1 Flux sheet(front/side/expressions)>hero.2 Kling/Runway img2vid:hero+keyframe,char-ref max,seed4217,5s,24fps,motion4/10,creativity.3;last frame=next first.3 Upscale1080p,teal/amber grade,8% grain;regenerate any stripe/scarf/bell drift.
SOUND:rain bed+lantern hum(220Hz tremolo)unbroken;felt-piano E-G-B motif/scene,same meow,no dialogue;-14LUFS,rain-6dB under motif.
SCENES:1 rainy street wide,shakes scarf.2 puddle glow,eye close-up.3 nose lights lantern,bell chimes.4 alley tracking,carries by tassel.5 flooded lane,glow shows stepping-stones home.6 dawn doorstep,rain stops,hum>piano,curls by lantern."""

def validate(text):
    # Gate: UTF-8 text of 1..1000 characters, not only whitespace.
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} outside 1..1000")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")  # raises if not encodable
    for marker in ("LOCK", "TEMPLATE", "WORKFLOW", "SOUND", "SCENES"):
        if marker not in text:
            raise ValueError(f"missing section {marker}")
    return text

def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
