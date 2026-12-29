"""Explainable candidate rules over a single frozen screenshot and DOM."""
from io import BytesIO
import re
from PIL import Image, ImageStat

RULES = [
    ("Confirmshaming", r"\b(?:i prefer to miss out|i hate saving|i enjoy paying more)\b"),
    ("Misleading wording", r"\b(?:decline to opt out|don't disable|do not unsubscribe)\b"),
    ("Urgency", r"\b(?:only (?:\d+|two) (?:seats|items) left|offer expires in \d+ minutes?)\b"),
]


def inspect_regions(png, regions):
    image = Image.open(BytesIO(png)).convert("L")
    for region in regions:
        x, y, w, h = region["box"]
        if min(x, y) < 0 or min(w, h) < 1 or x+w > image.width or y+h > image.height:
            raise ValueError("Region outside viewport")
        crop = image.crop((x, y, x+w, y+h))
        region["ink"] = round(ImageStat.Stat(crop).mean[0], 1)
        region["spread"] = round(ImageStat.Stat(crop).stddev[0], 1)
    findings = []
    accept = next((r for r in regions if r["text"].lower() == "accept all" and r["tag"] == "button"), None)
    for i, r in enumerate(regions):
        if r["spread"] < 2:
            continue
        for name, pattern in RULES:
            match = re.search(pattern, r["text"], re.I)
            if match:
                findings.append(dict(region=i, cue=name,
                    reason=f'Wording matched “{match[0]}” on a visible {r["tag"]}. Review the surrounding context.'))
        if accept and r["text"].lower() == "reject all" and r["tag"] == "button":
            def area(z):
                return z["box"][2] * z["box"][3]
            ratio = area(accept) / area(r)
            gap = abs(accept["ink"] - r["ink"])
            if ratio >= 2 and gap >= 45 and accept["font"] > r["font"]:
                findings.append(dict(region=i, cue="Visual interference",
                    reason=f'Accept is {ratio:.1f}× the area of Reject. Font sizes are {accept["font"]} vs {r["font"]} px. Mean pixel brightness differs by {gap:.0f}/255.'))
    return findings
