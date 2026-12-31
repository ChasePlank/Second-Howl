"""Draws the red portal. With no argument it saves the portal alone.
With a cutout PNG (transparent background, hand pointing left) it makes
whatever is in the picture come out of the portal."""
import sys
import numpy as np
from PIL import Image

W, H = 620, 680
CX, CY, RX, RY = 420, 265, 150, 232

y, x = np.mgrid[0:H, 0:W].astype(float)
ang = np.arctan2((y - CY) / RY, (x - CX) / RX)
# A wavering edge so the ring looks torn open instead of stamped.
wob = 1 + 0.035 * np.sin(7 * ang + 1) + 0.025 * np.sin(13 * ang)
r = np.hypot((x - CX) / RX, (y - CY) / RY) / wob
swirl = 0.5 + 0.5 * np.sin(5 * ang + 14 * r)

def band(mid, width):
    return np.exp(-((r - mid) / width) ** 2)

rgb = np.zeros((H, W, 3))
inside = (r < 1)[..., None]
core = np.array([20, 0, 6]) + (r ** 3 * (0.4 + 0.6 * swirl))[..., None] * np.array([150, 10, 20])
rgb = np.where(inside, core, np.array([190, 14, 28]))
rgb = rgb + band(1, 0.07)[..., None] * np.array([80, 90, 60])
rgb = rgb + band(1, 0.025)[..., None] * np.array([60, 130, 110])
alpha = np.where(r < 1, 1.0, band(1, 0.16))
portal = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), alpha * 255]).astype(np.uint8), "RGBA")

if len(sys.argv) > 1:
    arm = Image.open(sys.argv[1]).convert("RGBA")
    arm = arm.crop(arm.getbbox())
    k = min(460 / arm.width, 440 / arm.height)
    arm = arm.resize((round(arm.width * k), round(arm.height * k)), Image.LANCZOS)
    layer = Image.new("RGBA", (W, H))
    # The far end of the arm sits past the middle of the portal and fades into it.
    layer.paste(arm, (CX + 60 - arm.width, CY - arm.height // 2))
    a = np.array(layer).astype(float)
    fade = np.clip((CX + 30 - x) / 90, 0, 1)
    glow = (1 - fade)[..., None]
    a[..., :3] = a[..., :3] * (1 - glow) + np.array([150, 8, 22]) * glow
    a[..., 3] *= fade
    portal.alpha_composite(Image.fromarray(a.astype(np.uint8), "RGBA"))

portal.save("game/images/char/vox_arm.png", optimize=True)
