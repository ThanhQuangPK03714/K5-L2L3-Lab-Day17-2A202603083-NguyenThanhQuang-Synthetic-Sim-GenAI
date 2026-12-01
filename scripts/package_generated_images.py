"""Write honest provenance and manually reviewed CVAT boxes for the generated batch."""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import write_xml  # noqa: E402
from simkit.io import write_csv  # noqa: E402

MODEL = "OpenAI built-in image_gen (exact model identifier/revision not exposed)"
NOT_EXPOSED = "Not exposed by built-in image_gen"
PROMPTS = {
"g1_01.png": "Use case: photorealistic-natural. Asset type: landscape 16:9 dashcam training photograph. Primary request: a quiet Vietnamese neighborhood street viewed from a car windshield; a city bus is parked at the curb and a school-age child is visible beside its front corner on the sidewalk, waiting safely. Subject: stopped bus and one clearly visible child on sidewalk. Natural realistic anatomy, clothing, proportions. Composition/framing: forward-facing dashcam viewpoint, wide landscape framing, distinct separated silhouettes suitable for object bounding-box annotation. Setting: authentic Vietnamese street with modest storefronts and overhead cables. Daylight, crisp natural exposure. Unedited documentary traffic photography. Avoid logos, legible text, watermark, collage, split panels, dramatic action.",
"g1_02.png": "Use case: photorealistic-natural. Asset type: landscape 16:9 dashcam dataset photo. Primary request: realistic Vietnamese neighborhood street seen through a car windshield; a parked bus fills the left foreground and a school-age child is partly visible just emerging beside the bus's front edge onto the sidewalk, clearly safe and not in the road. Natural anatomy. Distinct child and bus silhouettes. Daylight, candid documentary photography, natural road perspective. Avoid logos, text, watermark, collage.",
"g1_03.png": "Use case: photorealistic-natural. Asset type: landscape dashcam training photograph. Primary request: authentic Vietnamese residential street from a car windshield; parked bus on right side, one school-age child visible near its far rear edge on the sidewalk, trees, storefronts and overhead cables. Bus and child clearly recognizable and separately visible, realistic geometry. Soft overcast light. Avoid logos, legible text, watermark, collage.",
"g1_04.png": "Use case: photorealistic-natural. Asset type: landscape 16:9 dashcam training photo. Primary request: Vietnamese neighborhood street seen through a car windshield; parked city bus fills the near right side, a school-age child is cautiously stepping from behind the bus front corner and only the child's visible upper body and legs outside the bus silhouette can be seen, child remains on the sidewalk beside the bus. Realistic natural proportions, moderate partial occlusion, clear separate bus and child edges, daytime. Avoid dangerous action, logos, text, watermark, collage.",
"g2_01.png": "Use case: photorealistic-natural. Asset type: landscape 16:9 synthetic dashcam traffic photo. Primary request: nighttime Hanoi street in steady rain, wet asphalt reflecting headlights and shop lights; one pedestrian crossing at a marked crosswalk, several cars with realistic spacing, rain visible in headlight beams. Forward-facing windshield view from car, pedestrian clearly recognizable and not obscured, realistic perspective and anatomy, documentary photography. Avoid logos, text, watermark, collage, motion blur hiding subjects.",
"g2_02.png": "Use case: photorealistic-natural. Asset type: landscape dashcam road-scene training image. Primary request: Vietnamese city street at night during rain, seen from inside a car; a person in a light raincoat walking across a wet road while a car waits well back, reflections of headlights on pavement, storefronts and motorbikes in background. Plausible traffic, crisp visible pedestrian, naturally dark exposure. Avoid logos, text, watermark, collage.",
"g2_03.png": "Use case: photorealistic-natural. Asset type: landscape dashcam training photo. Primary request: rain-soaked Hanoi street at night seen from car windshield, a pedestrian in dark trousers with pale jacket crosses mid-block, clearly separated from vehicles; two cars approach slowly with headlights, wet road has realistic reflections and raindrops on windshield. Detailed but natural low-light exposure, clear boxable silhouettes. Avoid logos, watermark, text, collage.",
"g2_04.png": "Use case: photorealistic-natural. Asset type: landscape dashcam road image. Primary request: Vietnamese urban street at night in light rain, one pedestrian crossing near a zebra crossing, a city bus and a car visible at different distances, wet asphalt reflecting lamps, forward view from inside a car. Balanced exposure so person, bus and car stay recognizable. Avoid logos, text, watermark, collage.",
"g3_01.png": "Use case: photorealistic-natural. Asset type: landscape 16:9 dashcam dataset image. Primary request: daytime view through car windshield in a very narrow Vietnamese residential alley, parked compact car along one wall and several pedestrians walking toward the camera, motorbikes parked at doors, dense overhead wires and close shop-house facades. Realistic cramped geometry, clear full human figures and car silhouette. Documentary photo, natural daylight. Avoid watermark, legible text, collage.",
"g3_02.png": "Use case: photorealistic-natural. Asset type: landscape dashcam training photograph. Primary request: narrow Hanoi alley in daylight from a car camera, a small white car parked tight to the curb partly blocking the lane, two pedestrians passing each other near the car with natural partial occlusion, Vietnamese tube houses and parked scooters. Keep each person recognizable and separately visible, realistic perspective. Avoid logos, text, watermark, collage.",
"g3_03.png": "Use case: photorealistic-natural. Asset type: landscape 16:9 dashcam photograph. Primary request: a narrow Vietnamese alley in midday sun with a parked dark sedan at the right edge, three pedestrians at staggered distances walking along the lane, scooters parked tightly by tube houses, leafy potted plants and overhead cables. Forward car windshield viewpoint, clear human figures larger than 20 pixels, realistic occlusion, street feels compact but passable. Avoid watermark, text, collage.",
"g3_04.png": "Use case: photorealistic-natural. Asset type: wide landscape dashcam image. Primary request: daytime Vietnamese residential lane viewed from a car, a compact silver car parked near the left wall, a woman and a man walking separately past it, small parked scooters against shop-house fronts, close buildings and tangled utility wires. Natural perspective and daylight, clear individually labelable people and car. Avoid logos, legible text, watermark, collage.",
"g4_01.png": "Use case: photorealistic-natural. Asset type: landscape 16:9 dashcam photograph. Primary request: Vietnamese highway approach in thick morning fog from car windshield, a city bus and one passenger car ahead with softened outlines but still clearly identifiable, a pedestrian standing on the roadside shoulder, visibility reduced gradually into distance. No whiteout, balanced gray light, realistic road geometry. Avoid logos, watermark, text, collage.",
"g4_02.png": "Use case: photorealistic-natural. Asset type: wide dashcam training image. Primary request: Vietnamese urban road at sunrise with low sun glare through light mist, a dark bus and a small car on road ahead, one pedestrian walking along the roadside, silhouettes and vehicle contours remain readable despite backlighting. Windshield viewpoint, realistic exposure with no blown-out frame. Avoid watermark, text, collage.",
"g4_03.png": "Use case: photorealistic-natural. Asset type: landscape dashcam photo for object detection. Primary request: Vietnamese two-lane road seen from inside a car in light fog, moderate reduced visibility; bus ahead toward the left lane, a car farther ahead, pedestrian walking on the right shoulder near a barrier. Fog does not wash out image and every main object has a clear outline. Overcast daylight, realistic road scene. Avoid watermark, text, collage.",
"g4_04.png": "Use case: photorealistic-natural. Asset type: wide landscape dashcam photo. Primary request: a Vietnamese country road at dawn in moderate fog, a bus crossing a gentle bend ahead, a car following at distance, one pedestrian in reflective jacket on the shoulder. Keep road, bus, car, pedestrian readable in the midground, mist fades background only. Realistic windshield perspective. Avoid washed-out whiteout, watermark, text, collage.",
"g5_01.png": "Use case: photorealistic-natural. Asset type: landscape 16:9 dashcam traffic image. Primary request: dense but orderly Hanoi rush-hour avenue viewed through a car windshield, a city bus ahead, several cars and motorcyclists in adjacent lanes, pedestrians on sidewalks and one crossing at the far crosswalk. Distinct vehicle and human silhouettes, plausible safe following distances and realistic Vietnamese urban context. Avoid impossible overlaps, watermark, text, collage.",
"g5_02.png": "Use case: photorealistic-natural. Asset type: wide dashcam dataset photograph. Primary request: Vietnamese city street in evening rush hour from inside a car, bus stopped near curb, cars queued in lane, several scooter riders and pedestrians on sidewalk, overhead wires and shopfronts. Busy layered scene with clear separate objects at near and far distances, realistic traffic spacing. Avoid logos, watermark, text, collage.",
"g5_03.png": "Use case: photorealistic-natural. Asset type: landscape 16:9 dashcam traffic photograph. Primary request: busy Vietnamese downtown avenue at dusk, a large city bus in the right lane, cars in traffic at multiple distances, scooter riders weaving carefully in adjacent lane and several pedestrians clearly visible on broad sidewalk. View through windshield, natural mixed street lighting, realistic spacing and perspective. Avoid severe object overlap, logos, watermark, text, collage.",
"g5_04.png": "Use case: photorealistic-natural. Asset type: wide dashcam training image. Primary request: Hanoi rush-hour street after sunset with a bus, cars, scooter riders and pedestrians; car windshield viewpoint from a slow queue, red brake lights and shop lighting, dense but plausible traffic, distinct readable outlines for one near pedestrian, bus, and cars. Avoid illegible artifacts, watermark, text, collage.",
}

# Manually reviewed visible-object rectangles in source-image pixel coordinates.
# Each row is (label, xtl, ytl, xbr, ybr, occluded, truncated).
BOXES = {
"g1_01.png": [("bus",830,155,1427,625,0,0),("person",1388,397,1455,631,0,0)],
"g1_02.png": [("bus",0,0,395,790,0,1),("person",377,374,487,731,0,0),("car",674,357,744,424,0,0)],
"g1_03.png": [("bus",954,249,1339,616,0,0),("person",1378,435,1447,616,0,0),("car",771,402,839,456,0,0)],
"g1_04.png": [("bus",1177,0,1672,712,0,1),("person",1123,276,1212,635,1,0)],
"g2_01.png": [("person",977,249,1216,691,0,0),("car",419,354,704,535,0,0),("car",767,351,916,491,0,0),("car",1189,351,1322,451,0,0)],
"g2_02.png": [("person",810,303,936,497,0,0),("car",1299,355,1442,445,0,0)],
"g2_03.png": [("person",864,300,1004,550,0,0),("car",414,363,573,470,0,0),("car",609,369,731,469,0,0)],
"g2_04.png": [("person",371,374,520,690,0,0),("bus",378,299,768,521,0,0),("car",1001,371,1098,457,0,0)],
"g3_01.png": [("person",518,338,625,641,0,0),("person",628,384,732,619,0,0),("person",708,374,802,559,0,0),("person",824,389,858,487,0,0),("car",927,331,1278,654,0,0)],
"g3_02.png": [("person",646,314,815,723,0,0),("person",870,286,1013,753,0,0),("car",992,339,1404,711,0,0)],
"g3_03.png": [("person",298,295,529,821,0,0),("person",708,352,809,624,0,0),("person",990,376,1068,541,0,0),("car",1121,325,1672,817,0,1)],
"g3_04.png": [("car",131,360,551,715,0,0),("person",526,324,681,756,0,0),("person",916,329,1045,649,0,0)],
"g4_01.png": [("bus",814,471,969,615,0,0),("person",1278,529,1329,668,0,0),("car",655,534,748,611,0,0)],
"g4_02.png": [("bus",497,289,802,585,0,0),("car",876,454,1012,570,0,0),("person",1291,426,1382,635,0,0)],
"g4_03.png": [("bus",537,236,812,505,0,0),("car",873,394,948,464,0,0),("person",1208,341,1307,610,0,0)],
"g4_04.png": [("bus",760,299,986,474,0,0),("car",992,392,1075,456,0,0),("person",1185,370,1270,561,0,0)],
"g5_01.png": [("bus",620,210,945,555,0,0),("car",86,365,461,674,0,0),("car",432,361,626,512,0,0),("person",969,380,1022,483,0,0),("person",27,349,65,533,0,0),("person",104,373,170,526,0,0),("person",1550,370,1645,540,0,0),("person",1110,365,1168,493,0,0),("person",1198,375,1254,501,0,0),("person",1280,372,1343,491,0,0),("person",1400,366,1488,502,0,0)],
"g5_02.png": [("bus",842,333,1125,598,0,0),("car",0,411,351,757,0,1),("car",267,423,614,641,0,0),("car",567,450,717,632,0,0),("person",1245,415,1407,675,0,0),("person",1442,411,1583,661,0,0),("person",1112,417,1160,589,0,0),("person",1170,398,1224,581,0,0),("person",1224,390,1271,582,0,0),("person",706,438,770,565,0,0),("person",789,432,843,541,0,0)],
"g5_03.png": [("bus",1122,51,1672,701,0,1),("car",600,411,852,650,0,0),("car",834,408,1017,558,0,0),("person",76,370,154,635,0,0),("person",148,374,230,634,0,0),("person",232,401,295,562,0,0),("person",319,373,389,603,0,0),("person",397,366,471,543,0,0),("person",466,399,508,545,0,0),("person",504,405,550,540,0,0),("person",544,407,591,537,0,0),("person",1026,414,1099,571,0,0)],
"g5_04.png": [("bus",740,203,1194,565,0,0),("car",0,335,354,714,0,1),("car",408,388,875,742,0,0),("person",1347,343,1502,677,0,0),("person",1198,378,1267,574,0,0),("person",1268,374,1345,568,0,0),("person",888,376,1007,670,0,0)],
}

def main() -> None:
    folder = ROOT / "ai_images"
    rows = []
    dimensions = {}
    for path in sorted(folder.glob("g[1-5]_*.png")):
        with Image.open(path) as im:
            width, height = im.size
            im.verify()
        dimensions[path.name] = (width, height)
        rows.append({"filename": path.name, "group": path.stem[:2], "model": MODEL,
                     "revision": NOT_EXPOSED, "prompt": PROMPTS[path.name],
                     "negative_prompt": "Not a separate parameter in built-in image_gen; avoid constraints were included in prompt.",
                     "seed": NOT_EXPOSED, "width": width, "height": height,
                     "steps": NOT_EXPOSED, "guidance_scale": NOT_EXPOSED,
                     "scheduler": NOT_EXPOSED,
                     "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                     "status": "accepted", "reason": "Visually reviewed; recognizable target objects and usable frame."})
    if set(PROMPTS) != set(dimensions) or set(BOXES) != set(dimensions):
        raise SystemExit("Prompt/annotation filename set mismatch")
    write_csv(folder / "generation_manifest.csv", tuple(rows[0]), rows)
    found = {}
    for filename, size in dimensions.items():
        w, h = size
        labels = []
        for label, x1, y1, x2, y2, occluded, truncated in BOXES[filename]:
            if not (0 <= x1 < x2 <= w and 0 <= y1 < y2 <= h):
                raise ValueError(f"Invalid coordinates: {filename} {x1,y1,x2,y2}")
            labels.append({"label": label, "bounds": [x1, y1, x2, y2], "occluded": str(occluded),
                           "attributes": {"source": "fixed", "truncated": str(bool(truncated)).lower()}})
        found[filename] = labels
    write_xml(folder / "boxes.xml", "Day17-ai-images", dimensions, found)
    review_dir = ROOT / "out" / "ai_review"
    overlay_dir = review_dir / "overlays"
    overlay_dir.mkdir(parents=True, exist_ok=True)
    tiles = []
    colors = {"person": (255, 70, 70), "car": (60, 220, 100), "bus": (60, 150, 255)}
    for filename, rows in found.items():
        with Image.open(folder / filename) as source:
            overlay = source.convert("RGB")
        draw = ImageDraw.Draw(overlay)
        for row in rows:
            x1, y1, x2, y2 = row["bounds"]
            color = colors[row["label"]]
            draw.rectangle((x1, y1, x2, y2), outline=color, width=4)
            draw.text((x1, max(0, y1 - 18)), row["label"], fill=color, stroke_width=2, stroke_fill="black")
        overlay.save(overlay_dir / filename)
        overlay.thumbnail((400, 225))
        tile = Image.new("RGB", (400, 250), "white")
        tile.paste(overlay, ((400 - overlay.width) // 2, 0))
        ImageDraw.Draw(tile).text((8, 230), filename, fill="black")
        tiles.append(tile)
    sheet = Image.new("RGB", (5 * 400, 4 * 250), (225, 225, 225))
    for index, tile in enumerate(tiles):
        sheet.paste(tile, ((index % 5) * 400, (index // 5) * 250))
    sheet.save(review_dir / "contact_sheet.jpg", quality=92)
    print(f"Manifest and CVAT XML written: {len(found)} images, {sum(map(len, found.values()))} boxes")

if __name__ == "__main__":
    main()
