"""Usage: silhouette_diff.py reference.png render.png diff.png | --test"""
import sys
import numpy as np
from PIL import Image

HEIGHT = 1000


def mask(img):
    """Object outline, cropped and scaled to a common height."""
    a = np.asarray(img.convert("RGBA")).astype(int)
    if a[..., 3].min() < 128:
        m = a[..., 3] >= 128
    else:
        # shortcut: background = median corner colour, use a transparent image if the backdrop is busy
        bg = np.median([a[0, 0], a[0, -1], a[-1, 0], a[-1, -1]], axis=0)
        m = np.abs(a - bg)[..., :3].max(axis=2) > 30
    if not m.any() or m.all():
        raise ValueError("no object found: use a plain or transparent background")
    ys, xs = np.where(m)
    m = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    w = max(1, round(m.shape[1] * HEIGHT / m.shape[0]))
    return np.asarray(Image.fromarray(m).resize((w, HEIGHT), Image.NEAREST))


def diff(ref, model):
    r, m = mask(ref), mask(model)
    w = max(r.shape[1], m.shape[1])
    # try every horizontal offset so one extra part does not shift the whole outline
    best = None
    small, big = (r, m) if r.shape[1] <= m.shape[1] else (m, r)
    for x in range(0, w - small.shape[1] + 1, max(1, w // 200)):
        s = np.zeros_like(big)
        s[:, x:x + small.shape[1]] = small
        hit = (s & big).sum()
        if best is None or hit > best[0]:
            best = (hit, s)
    r, m = (best[1], big) if small is r else (big, best[1])
    out = np.full((*r.shape, 3), 255, np.uint8)
    out[r & m] = 0
    out[r & ~m] = (220, 20, 40)
    out[m & ~r] = (40, 130, 255)
    return Image.fromarray(out), (r & m).sum() / (r | m).sum(), (r & ~m).mean(), (m & ~r).mean()


def test():
    def shape(boxes, size=(300, 400)):
        a = np.full((size[1], size[0], 3), 255, np.uint8)
        for x0, y0, x1, y1 in boxes:
            a[y0:y1, x0:x1] = 60
        return Image.fromarray(a)
    blade, guard = (100, 50, 140, 350), (140, 250, 200, 280)
    assert diff(shape([blade, guard]), shape([blade, guard]))[1] == 1
    moved = shape([(120, 60, 160, 360), (160, 260, 220, 290)], (500, 500))
    assert diff(shape([blade, guard]), moved)[1] == 1
    _, iou, red, blue = diff(shape([blade, guard]), shape([blade]))
    assert iou < 1 and red > 0 and blue == 0
    _, iou, red, blue = diff(shape([blade]), shape([blade, guard]))
    assert iou < 1 and red == 0 and blue > 0
    try:
        mask(shape([]))
        raise AssertionError("blank image accepted")
    except ValueError:
        print("ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        test()
    elif len(sys.argv) != 4:
        sys.exit(__doc__)
    else:
        img, iou, _, _ = diff(Image.open(sys.argv[1]), Image.open(sys.argv[2]))
        img.save(sys.argv[3])
        print(f"outline match (overlap / combined area): {iou:.1%}")
