# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "opencv-python-headless", "pillow"]
# ///
"""Make the pictures the pages show from the paintings as the models returned them.

    uv run scripts/prepare.py

Reads originals/ and writes pictures/. Most pictures need little; the cross-section, the tiles,
the wooden model, the stained glass and the cube of the five rooms were repaired by hand here.
"""

from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageOps

FOLDER = Path(__file__).resolve().parent.parent
AMBER = np.float32([255, 176, 60])


def load(name):
    path = next((FOLDER / "originals").glob(name + ".*"))
    return np.asarray(Image.open(path).convert("RGB")).astype(np.float32)


def save(name, picture, quality=90):
    pixels = picture.round().clip(0, 255).astype(np.uint8)
    Image.fromarray(pixels).save(FOLDER / "pictures" / name, quality=quality, subsampling=0)
    print(name, pixels.shape[1], "x", pixels.shape[0])


def blur(a, sigma):
    return cv2.GaussianBlur(a, (0, 0), sigma)


# 1 Cross-section


def cross_section():
    """Lift the footbridges to floor level, cut doorways, and draw the same section as a blueprint."""
    a = load("cross-section")
    height, width = a.shape[:2]
    light = a.min(-1)
    mask = (light > 222).astype(np.float32)
    paper = blur(a * mask[..., None], 45) / np.maximum(blur(mask, 45), 1e-3)[..., None]
    before = np.clip(a / paper, 0, 1.04)
    ink = before.copy()
    lift = 124

    def bridge(x0, x1, wall, windows, top, bottom, blank):
        """Move a neighbour's upper part and its bridge up, and give the wall below one more row of windows."""
        y0, y1 = windows
        upper = before[top:bottom, x0:x1].copy()
        ink[top - lift : bottom, x0:x1] = 1
        ink[top - lift : bottom - lift, x0:x1] = upper
        ink[bottom - lift : bottom, wall[0] : wall[1]] = np.median(before[1160:1170, wall[0] : wall[1]], 0)[None]
        row = before[y0 - 4 : y1 + 4, blank[0] : blank[1]]
        y = y0 - 4 - (lift - 13 if x0 < 1000 else 116)
        target = ink[y : y + len(row), blank[0] : blank[1]]
        target[:] = np.minimum(target, row)

    bridge(628, 1057, (655, 880), (1092, 1157), 850, 1080, (690, 842))
    bridge(2183, 2560, (2386, 2560), (1081, 1155), 806, 1079, (2442, 2506))
    dark = np.median(a[700:740, 1060:1070].reshape(-1, 3), 0) / paper[720, 1000]
    for x0, x1 in ((1057, 1096), (2146, 2183)):  # doorways in the outer walls of the M
        ink[846:948, x0:x1] = 1
        ink[836:846, x0:x1] = dark
        ink[948:965, x0:x1] = dark
    ink[836:842, 1018:1057] = dark  # canopies above the doors
    ink[836:842, 2183:2222] = dark
    for x in (872, 2393):  # the neighbours' walls are open at the bridge
        ink[858:946, x - 3 : x + 4] = 1
    save("cross-section.jpg", ink * paper)
    save("blueprint.jpg", blueprint(ink))


def blueprint(ink):
    """Pale lines on blue; only the agents and the shared room keep their light."""
    height, width = ink.shape[:2]
    scale = 1.25
    line = np.clip((1 - ink[..., 0]) * 1.12, 0, 1)
    beam = cv2.morphologyEx(
        (line > 0.62).astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
    )
    for centre in ((1682, 801), (1543, 793)):  # two dark heads that aren't beams
        cv2.circle(beam, centre, 30, 0, -1)
    beam = blur(cv2.dilate(beam, np.ones((3, 3))).astype(np.float32), 0.8)[..., None]
    pale = np.float32([221, 237, 247])
    down = (np.mgrid[0:height, 0:width][0] / height)[..., None]
    ground = np.float32([16, 49, 82]) * (1.05 - 0.12 * down)
    out = ground * (1 - line[..., None]) + pale * line[..., None]

    corners = [(1297, 382), (1152, 484), (1152, 708), (1297, 799), (1441, 708), (1441, 484)]
    cube = np.zeros((height, width), np.uint8)
    cv2.fillPoly(cube, [np.int32([[x * scale, y * scale] for x, y in corners])], 1)
    cube = cube.astype(np.float32)
    inside = blur(cube, 1)[..., None]
    stroke = np.clip(line * 1.15, 0, 1)[..., None]
    lit = np.clip(ink, 0, 1) * np.float32([255, 226, 158])
    lit = np.where(stroke > 0.02, lit * (1 - stroke) + np.float32([28, 44, 66]) * stroke, lit)
    lit = lit * (1 - beam) + pale * beam
    y, x = np.mgrid[0:height, 0:width].astype(np.float32)
    distance = np.hypot((x - 1297 * scale) / 330, (y - 670 * scale) / 330)
    lit = np.where(beam < 0.5, lit * (1.12 - 0.32 * np.clip(distance, 0, 1))[..., None], lit)
    out = out * (1 - inside) + lit * inside

    agents = [
        (1801, 466, 24, 21),
        (1145, 482, 24, 21),
        (1332, 676, 23, 19),
        (2039, 701, 25, 22),
        (1175, 822, 26, 22),
        (1609, 837, 27, 26),
        (1925, 869, 26, 23),
        (1841, 1059, 25, 22),
        (1293, 1071, 23, 21),
    ]
    glow = np.zeros((height, width), np.float32)
    for x, y, w, h in agents:
        cv2.circle(glow, (x + w // 2, y + h // 2), 15, 1, -1)
    out = out + AMBER * (blur(glow, 20) * 0.5 + blur(glow, 55) * 0.65)[..., None]
    out = out + AMBER * (blur(cube, 60) * 0.2)[..., None] * (1 - inside)
    for box in agents:
        small_cube(out, *box)
    grain = np.random.default_rng(1).normal(0, 1, (height, width)).astype(np.float32)
    return out + blur(grain, 0.8)[..., None] * 2.5


def small_cube(out, x, y, w, h, fine=8):
    """Draw one clean amber cube over the painted one."""
    x0, y0, size = x - 6, y - 6, w + 12
    colour = np.zeros((size * fine, size * fine, 3), np.float32)
    alpha = np.zeros((size * fine, size * fine), np.float32)

    def point(u, v):
        return [round((6 + u * w) * fine), round((6 + v * h) * fine)]

    top = [point(0.5, -0.06), point(1, 0.1), point(0.5, 0.24), point(0, 0.1)]
    left = [point(0, 0.1), point(0.5, 0.24), point(0.5, 1.05), point(0, 0.9)]
    right = [point(1, 0.1), point(0.5, 0.24), point(0.5, 1.05), point(1, 0.9)]
    for face, fill in ((top, (255, 240, 190)), (left, (255, 221, 128)), (right, (255, 203, 92))):
        cv2.fillPoly(colour, [np.int32(face)], fill)
        cv2.fillPoly(alpha, [np.int32(face)], 1)
    for face in (top, left, right):
        cv2.polylines(colour, [np.int32(face)], True, (150, 84, 20), round(1.5 * fine), cv2.LINE_AA)
        cv2.polylines(alpha, [np.int32(face)], True, 1, round(1.5 * fine), cv2.LINE_AA)
    colour = cv2.resize(colour, (size, size), interpolation=cv2.INTER_AREA)
    alpha = cv2.resize(alpha, (size, size), interpolation=cv2.INTER_AREA)[..., None]
    out[y0 : y0 + size, x0 : x0 + size] = out[y0 : y0 + size, x0 : x0 + size] * (1 - alpha) + colour


# 2 Print, and 7 Impossible house


def flat_paper():
    """Take the paper's colour out, so that the page can multiply the picture onto its own colour."""
    a = load("print")
    light = a.min(-1)
    mask = (light > np.percentile(light[:60], 20) - 6).astype(np.float32)
    paper = blur(a * mask[..., None], 60) / np.maximum(blur(mask, 60), 1e-3)[..., None]
    a = np.minimum(a / np.maximum(paper, 1) * 255, 255)
    white = blur(np.clip((a.min(-1) - 226) / 14, 0, 1), 1.2)[..., None]
    save("print.jpg", a * (1 - white) + 255 * white)
    save("impossible-house.jpg", np.minimum(load("impossible-house") * 1.004, 255))


# 3 Wooden model, and 8 Stained glass


def patch(picture, repair, box, outline):
    """Blend a repainted detail into a picture, inside an outline only."""
    x0, y0, x1, y1 = box
    old = picture[y0:y1, x0:x1].copy()
    new = cv2.resize(load(repair), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    mask = np.zeros(old.shape[:2], np.uint8)
    cv2.fillPoly(mask, [np.int32([(x - x0, y - y0) for x, y in outline])], 255)
    mask = mask.astype(np.float32) / 255
    ring = (cv2.dilate(mask, np.ones((31, 31))) - mask)[..., None] * (np.abs(old - new).max(-1, keepdims=True) < 26)
    tone = np.clip(((old - new) * ring).sum((0, 1)) / max(ring.sum(), 1), -8, 8)
    soft = blur(mask, 2.5)[..., None]
    picture[y0:y1, x0:x1] = old * (1 - soft) + (new + tone) * soft
    return picture


def grow(a, name, scale, bottom, width=2880, height=1800):
    """Put a picture smaller into the bottom right corner and continue its plain backdrop to the left and up."""
    w, h = int(width * scale), int(a.shape[0] * int(width * scale) / a.shape[1])
    a = cv2.resize(a, (w, h), interpolation=cv2.INTER_LANCZOS4)
    x, y = width - w, height - h + bottom
    a = a[: height - y]
    column, row = np.median(a[:, 4:40], 1), np.median(a[4:26], 0)
    odd = np.abs(row - np.median(a[4:26, :300].reshape(-1, 3), 0)).max(-1) > 14
    across = np.arange(w)
    row = np.stack([np.interp(across, across[~odd], row[~odd, i]) for i in range(3)], 1)

    def smooth(line, sigma):
        return blur(cv2.copyMakeBorder(line[None], 0, 0, 300, 300, cv2.BORDER_REPLICATE), sigma)[0, 300:-300]

    column, row = smooth(column, 40), smooth(row, 60)
    front = np.zeros((height, width, 3), np.float32)
    front[y:, x:] = a
    back = front.copy()
    back[y:, :x] = column[:, None]
    back[:y, x:] = row[None]
    back[:y, :x] = (column[0] + row[0]) / 2
    soft = blur(back, 14)
    soft[y + 16 :, x + 16 :] = back[y + 16 :, x + 16 :]
    mask = np.zeros((height, width), np.float32)
    mask[y + 16 :, x + 16 :] = 1
    mask = blur(mask, 7)[..., None]
    grain = (a - blur(a, 5))[20:220, 20:220]
    grain = np.tile(grain, (height // 200 + 1, width // 200 + 1, 1))[:height, :width]
    save(name, front * mask + (soft + grain) * (1 - mask))


def model_and_glass():
    """Give two people their legs back, and both pictures more room for the headline."""
    legs = [(1937, 905), (2410, 905), (2410, 1150), (1858, 1150), (1858, 1092), (1937, 1042)]
    grow(patch(load("model"), "model-legs", (1820, 900, 2420, 1500), legs), "model.jpg", 0.915, 30)
    legs = [(2210, 690), (2296, 690), (2296, 792), (2210, 792)]
    grow(
        patch(load("stained-glass"), "stained-glass-legs", (1980, 520, 2500, 1040), legs), "stained-glass.jpg", 0.93, 0
    )


# 4 Tiles


def tiles():
    """Add tiles at both sides and on top, so that the wall's grid is the page's grid, and whiten the wall."""
    a = Image.fromarray(load("tiles").astype(np.uint8))
    tile, top = 160, 200
    wall = Image.new("RGB", (18 * tile, 1800))
    wall.paste(a, (tile, top))
    wall.paste(a.crop((3 * tile, 0, 4 * tile, 1440)), (0, top))
    wall.paste(a.crop((5 * tile, 9 * tile, 6 * tile, 1600)), (0, top + 9 * tile))
    wall.paste(ImageOps.mirror(a.crop((2 * tile, 0, 3 * tile, 1440))), (17 * tile, top))
    wall.paste(a.crop((3 * tile, 9 * tile, 4 * tile, 1600)), (17 * tile, top + 9 * tile))
    strip = a.crop((0, 8 * tile - top, 6 * tile, 8 * tile))
    for i in range(3):
        wall.paste(ImageOps.mirror(strip) if i % 2 else strip, (i * 6 * tile, 0))
    t = np.asarray(wall).astype(np.float32) / 255
    low = t.min(-1, keepdims=True)
    glaze = np.clip((low - 0.55) / 0.25, 0, 1) * np.clip(1 - (t.max(-1, keepdims=True) - low) / 0.2, 0, 1)
    bright = np.clip(t * 1.085 + 0.012, 0, 1)
    save("tiles.jpg", 255 * (bright * (1 - glaze * 0.38) + np.float32([0.965, 0.973, 0.99]) * glaze * 0.38))


# 10 Nine painters


def nine_painters():
    """Take out two thin window bars that ran on across a beam into the sky."""
    for name in ("nine-painters-evening", "nine-painters-night"):
        a = load(name)
        grey = cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
        for x in (1207, 1447):
            part = grey[584:622, x - 16 : x + 17]
            dark = (blur(part, 5) - part).mean(0)
            bar = x - 16 + int(dark[4:-4].argmax()) + 4
            left = a[584:622, bar - 7 : bar - 4].mean(1, keepdims=True)
            right = a[584:622, bar + 5 : bar + 8].mean(1, keepdims=True)
            across = np.linspace(0, 1, 9)[None, :, None]
            a[584:622, bar - 4 : bar + 5] = left * (1 - across) + right * across  # the beam's edges run across
        save(name + ".jpg", a, 93)


# 11 Five rooms

CENTRE = np.array([1764.4, 853.0])
CORNERS = np.array([(1764.4, 484), (2084, 668.5), (2084, 1037.5), (1764.4, 1222), (1444.8, 1037.5), (1444.8, 668.5)])


def cube_corners(a, reach=26):
    """Find the six outer corners of the painted cube: fit a line to each edge near where it should be."""
    lab = blur(cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32), 1.6)
    steps = np.arange(-reach, reach + 1)
    lines = []
    for i in range(6):
        start, end = CORNERS[i], CORNERS[(i + 1) % 6]
        along = (end - start) / np.linalg.norm(end - start)
        out = np.array([along[1], -along[0]])
        out = out if np.dot((start + end) / 2 - CENTRE, out) > 0 else -out
        points = []
        for t in np.linspace(0.12, 0.88, 60):
            on_edge = start + (end - start) * t
            xy = (on_edge[None] + steps[:, None] * out[None]).astype(np.float32)
            colours = cv2.remap(lab, xy[:, :1], xy[:, 1:], cv2.INTER_LINEAR)[:, 0]
            jump = np.linalg.norm(colours[4:] - colours[:-4], axis=1) * np.exp(-((steps[2:-2] / 18.0) ** 2))
            points.append(on_edge + out * steps[2:-2][int(jump.argmax())])
        points, weight = np.array(points), np.ones(60)
        for _ in range(15):
            middle = (points * weight[:, None]).sum(0) / weight.sum()
            normal = np.linalg.svd((points - middle) * np.sqrt(weight)[:, None])[2][1]
            weight = 1 / (1 + ((points - middle) @ normal / 1.5) ** 2)
        lines.append((normal, normal @ middle))
    pairs = [(lines[i - 1], lines[i]) for i in range(6)]
    return np.array([np.linalg.solve(np.array([p[0], q[0]]), np.array([p[1], q[1]])) for p, q in pairs])


def five_rooms():
    """Bend the painted cube onto a true one: a regular hexagon, all nine edges equally long."""
    for name in ("five-rooms-evening", "five-rooms-night"):
        a = load(name)
        found = cube_corners(a)
        wide = (found[1, 0] + found[2, 0] - found[4, 0] - found[5, 0]) / 2
        print(name, f"cube was {(found[3, 1] - found[0, 1]) / wide:.3f} high per width; a true cube is 1.155")
        y, x = np.mgrid[0 : a.shape[0], 0 : a.shape[1]].astype(np.float32)
        px, py = x - CENTRE[0], y - CENTRE[1]
        shift = np.zeros((*a.shape[:2], 2), np.float32)
        for i in range(6):
            j = (i + 1) % 6
            inverse = np.linalg.inv(np.stack([CORNERS[i] - CENTRE, CORNERS[j] - CENTRE], 1))
            u, v = inverse[0, 0] * px + inverse[0, 1] * py, inverse[1, 0] * px + inverse[1, 1] * py
            here = (u >= -1e-6) & (v >= -1e-6)
            r = np.maximum(u + v, 1e-6)
            fade = np.where(r <= 1, 1, np.clip(1 - (r - 1) / 0.4, 0, 1))
            fade = fade * fade * (3 - 2 * fade) / np.maximum(r, 1)
            for k in (0, 1):
                move = (u * (found[i] - CORNERS[i])[k] + v * (found[j] - CORNERS[j])[k]) * fade
                shift[..., k][here] = move[here]
        warped = cv2.remap(
            a,
            (x + shift[..., 0]).astype(np.float32),
            (y + shift[..., 1]).astype(np.float32),
            cv2.INTER_LANCZOS4,
            borderMode=cv2.BORDER_REPLICATE,
        )
        save(name + ".jpg", warped, 92)


# Marks


def pixel_mark(size=28):
    """The logo in 28 pixels, for the chat rooms."""
    image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    def points(text):
        pairs = [p.split(",") for p in text.split()]
        return [((float(x) - 152) / 720 * size, (float(y) - 112) / 720 * size) for x, y in pairs]

    frame = "168,222 311,130 512,262 712,130 856,222 856,741 735,815 599,722 599,589 512,645 "
    frame += "424,589 424,722 288,815 168,741"
    draw.polygon(points(frame), fill="#0e4a56")
    rooms = [
        ("200,236 311,166 470,268 376,326", "#8fe0dc"),
        ("200,262 272,308 272,608 200,562", "#2f9aa3"),
        ("304,336 350,364 350,560 304,590", "#f2b75a"),
        ("200,628 272,668 272,760 200,718", "#2f9aa3"),
        ("304,672 395,612 395,700 304,762", "#f2b75a"),
    ]
    for mirrored in (False, True):
        for text, fill in rooms:
            draw.polygon([(size - 1 - x if mirrored else x, y) for x, y in points(text)], fill=fill)
    draw.polygon(points("358,361 512,265 666,361 666,546 512,643 358,546"), fill="#0e4a56")
    for text, fill in (
        ("404,362 512,300 620,362 512,424", "#ffe08a"),
        ("390,414 486,474 486,590 390,532", "#ffc94f"),
        ("634,414 538,474 538,590 634,532", "#f0ae35"),
    ):
        draw.polygon(points(text), fill=fill)
    image.resize((size * 6, size * 6), Image.NEAREST).save(FOLDER / "pictures" / "mark-pixels.png")


if __name__ == "__main__":
    (FOLDER / "pictures").mkdir(exist_ok=True)
    cross_section()
    flat_paper()
    model_and_glass()
    tiles()
    nine_painters()
    five_rooms()
    pixel_mark()
    for name in ("mind", "chat-rooms", "dutch-square"):  # shown as they were painted
        save(name + ".jpg", load(name))
