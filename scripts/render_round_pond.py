"""Composite git-koi's transparent pixel-art animation inside a pixel-art round pond."""

from __future__ import annotations

import argparse
from math import atan2, hypot, pi
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

NATIVE_SIZE = 288
SCALE = 2
OUT_SIZE = NATIVE_SIZE * SCALE  # 576x576
TOP_PAD = 24  # transparent top padding to balance h1 vs hr margins in GitHub README
OUT_H = OUT_SIZE + TOP_PAD
CENTER = NATIVE_SIZE // 2  # 144
WATER_R = 124
RIM_OUTER_R = 139
OUTLINE_R = 141
KOI_OFFSET = (OUT_SIZE - 512) // 2  # 32px (16 native px)


def _hash2(x: int, y: int) -> int:
    n = (x * 374761393 + y * 668265263) ^ 0x5BF03635
    n = (n ^ (n >> 13)) * 1274126177
    return (n ^ (n >> 16)) & 0xFF


def _build_round_pond_base() -> tuple[Image.Image, Image.Image]:
    """Build native 288x288 pixel-art round pond RGB image and binary alpha mask."""
    rgb = Image.new("RGB", (NATIVE_SIZE, NATIVE_SIZE), (0, 0, 0))
    mask = Image.new("L", (NATIVE_SIZE, NATIVE_SIZE), 0)
    px = rgb.load()
    mpx = mask.load()

    water_palette = [
        (8, 24, 37),
        (11, 33, 50),
        (14, 43, 64),
        (18, 54, 78),
        (22, 64, 90),
    ]
    stones = [
        (46, 55, 65),
        (58, 69, 80),
        (71, 84, 96),
        (38, 46, 55),
        (84, 96, 108),
    ]
    moss = [
        (42, 84, 58),
        (56, 104, 68),
        (72, 120, 78),
    ]

    for y in range(NATIVE_SIZE):
        for x in range(NATIVE_SIZE):
            dx = x - CENTER + 0.5
            dy = y - CENTER + 0.5
            r = hypot(dx, dy)
            if r > OUTLINE_R:
                continue

            mpx[x, y] = 255
            if r > RIM_OUTER_R:
                px[x, y] = (18, 23, 29)
                continue

            if r >= WATER_R:
                angle = atan2(dy, dx)
                ring = 0 if r < (WATER_R + RIM_OUTER_R) / 2 else 1
                sectors = 24 if ring == 0 else 28
                pos = ((angle + pi) / (2 * pi)) * sectors + ring * 0.5
                sector = int(pos)
                stone_idx = (sector * 7 + ring * 3) % len(stones)
                sector_frac = pos % 1.0
                is_border = (
                    r < WATER_R + 1.2
                    or r > RIM_OUTER_R - 1.2
                    or abs(r - (WATER_R + RIM_OUTER_R) / 2) < 0.7
                    or sector_frac < 0.08
                )
                if is_border:
                    px[x, y] = (26, 32, 39)
                else:
                    h = _hash2(x, y)
                    moss_cluster = (
                        (-2.6 < angle < -2.1)
                        or (0.4 < angle < 0.9)
                        or (2.1 < angle < 2.55)
                    ) and (h < 120 if ring == 0 else h < 70)
                    if moss_cluster:
                        px[x, y] = moss[h % len(moss)]
                    else:
                        base_c = stones[stone_idx]
                        shade = 6 if (dx + dy) < 0 else -5
                        if h < 40:
                            shade -= 4
                        px[x, y] = tuple(max(0, min(255, c + shade)) for c in base_c)
                continue

            norm_r = r / WATER_R
            h = _hash2(x, y)
            dither = ((x + y) & 1) * 0.035 - 0.017 + ((h / 255.0) - 0.5) * 0.04
            t = max(0.0, min(1.0, 1.0 - norm_r + dither))
            if norm_r > 0.93:
                px[x, y] = water_palette[0]
            else:
                idx = min(len(water_palette) - 1, int(t * len(water_palette)))
                px[x, y] = water_palette[idx]

    draw = ImageDraw.Draw(rgb)
    pads = [
        (56, 62, 13, 35, True),
        (43, 82, 9, 80, False),
        (232, 72, 11, 210, False),
        (225, 224, 14, 230, True),
        (203, 237, 9, 270, False),
        (68, 226, 12, 320, False),
    ]
    for pcx, pcy, pr, notch_deg, has_flower in pads:
        for sy in range(pcy - pr - 2, pcy + pr + 4):
            for sx in range(pcx - pr - 2, pcx + pr + 4):
                if 0 <= sx < NATIVE_SIZE and 0 <= sy < NATIVE_SIZE:
                    if hypot(sx - (pcx + 1), sy - (pcy + 2)) <= pr and hypot(sx - CENTER, sy - CENTER) < WATER_R:
                        c = px[sx, sy]
                        px[sx, sy] = (max(0, c[0] - 5), max(0, c[1] - 12), max(0, c[2] - 16))
        notch_rad = notch_deg * pi / 180.0
        for py in range(pcy - pr, pcy + pr + 1):
            for px_i in range(pcx - pr, pcx + pr + 1):
                ddx = px_i - pcx
                ddy = py - pcy
                dist = hypot(ddx, ddy)
                if dist <= pr and hypot(px_i - CENTER, py - CENTER) < WATER_R - 1:
                    ang = atan2(ddy, ddx)
                    diff = abs((ang - notch_rad + pi) % (2 * pi) - pi)
                    if diff < 0.28 and dist > 1.5:
                        continue
                    if dist > pr - 1.2:
                        px[px_i, py] = (28, 68, 44)
                    elif (ddx + ddy) < -pr * 0.25:
                        px[px_i, py] = (64, 132, 78)
                    else:
                        px[px_i, py] = (46, 104, 62)
        if has_flower:
            fx, fy = pcx - 2, pcy - 2
            for oy in range(-3, 4):
                for ox in range(-3, 4):
                    if abs(ox) + abs(oy) <= 3:
                        px[fx + ox, fy + oy] = (232, 138, 168)
            for oy in range(-1, 2):
                for ox in range(-1, 2):
                    if abs(ox) + abs(oy) <= 1:
                        px[fx + ox, fy + oy] = (252, 206, 222)
            px[fx, fy] = (248, 212, 92)

    for sx, sy in [(112, 46), (178, 52), (46, 148), (242, 138), (138, 240)]:
        if hypot(sx - CENTER, sy - CENTER) < WATER_R - 4:
            draw.point((sx, sy), fill=(52, 118, 142))

    return rgb, mask


def _measure_fish_glow(fish_rgba: Image.Image) -> float:
    """Estimate activity glow strength [0.20..1.0] from fish vibrancy/warm highlights."""
    box = fish_rgba.getbbox()
    if not box:
        return 0.30
    crop = fish_rgba.crop(box)
    getter = getattr(crop, "get_flattened_data", crop.getdata)
    sat_sum = 0.0
    count = 0
    for r, g, b, a in getter():
        if a > 128:
            mx = max(r, g, b)
            mn = min(r, g, b)
            sat = (mx - mn) / 255.0
            warm = max(0.0, (r - b) / 255.0)
            sat_sum += sat + 0.5 * warm
            count += 1
    if count == 0:
        return 0.30
    avg = sat_sum / count
    return max(0.20, min(1.0, 0.20 + avg * 1.85))


def render_pond(input_gif: Path, output_gif: Path) -> None:
    base_native, mask_native = _build_round_pond_base()
    base_rgb_2x = base_native.resize((OUT_SIZE, OUT_SIZE), Image.Resampling.NEAREST)
    mask_bin = mask_native.resize((OUT_SIZE, OUT_SIZE), Image.Resampling.NEAREST)

    water_mask_native = Image.new("L", (NATIVE_SIZE, NATIVE_SIZE), 0)
    wdraw = ImageDraw.Draw(water_mask_native)
    wdraw.ellipse(
        (CENTER - WATER_R + 1, CENTER - WATER_R + 1, CENTER + WATER_R - 1, CENTER + WATER_R - 1),
        fill=255,
    )

    src = Image.open(input_gif)
    frames: list[tuple[Image.Image, int]] = []
    for i in range(src.n_frames):
        src.seek(i)
        duration = int(src.info.get("duration", 70) or 70)
        frames.append((src.convert("RGBA"), duration))

    if not frames:
        raise ValueError(f"No frames found in {input_gif}")

    glow_strength = _measure_fish_glow(frames[0][0])

    # Build a shared 255-color palette including pure cyan-teal glow shades
    palette_sheet = Image.new("RGB", (OUT_SIZE, OUT_SIZE + 128), (8, 24, 37))
    palette_sheet.paste(base_rgb_2x, (0, 0))
    pdraw = ImageDraw.Draw(palette_sheet)
    glow_swatches = [
        (20, 62, 86), (25, 76, 102), (32, 92, 120),
        (42, 114, 142), (56, 138, 162), (76, 166, 188),
        (108, 198, 214), (4, 12, 20), (6, 16, 26),
    ]
    for si, col in enumerate(glow_swatches):
        pdraw.rectangle((si * 16, OUT_SIZE + 100, si * 16 + 15, OUT_SIZE + 127), fill=col)

    for idx, (fr, _) in enumerate(frames[:: max(1, len(frames) // 16)][:16]):
        b = fr.getbbox()
        if b:
            sp = fr.crop(b)
            sp.thumbnail((96, 96), Image.Resampling.NEAREST)
            palette_sheet.paste(sp, ((idx % 6) * 96, OUT_SIZE), sp)

    quant_ref = palette_sheet.quantize(colors=255, method=Image.Quantize.MEDIANCUT)
    raw_pal = quant_ref.getpalette()[: 255 * 3]
    full_palette = [0, 0, 0] + raw_pal + [0] * (768 - 3 - len(raw_pal))

    n_frames = len(frames)
    centers_native: list[tuple[int, int]] = []
    for fr, _ in frames:
        b = fr.getbbox()
        if b:
            cx_n = (KOI_OFFSET + (b[0] + b[2]) // 2) // SCALE
            cy_n = (KOI_OFFSET + (b[1] + b[3]) // 2) // SCALE
            centers_native.append((cx_n, cy_n))
        else:
            centers_native.append((CENTER, CENTER))

    out_frames: list[Image.Image] = []
    durations: list[int] = []

    for i, (fish, duration) in enumerate(frames):
        # 1) Render water glow + pixel ripples on native 288x288 grid for crisp 2x pixels
        native_scene = base_native.copy().convert("RGBA")
        fx_n, fy_n = centers_native[i]

        glow_native = Image.new("RGBA", (NATIVE_SIZE, NATIVE_SIZE), (0, 0, 0, 0))
        gdraw = ImageDraw.Draw(glow_native)
        # Stepped pixel-art radial aura centered under the fish
        steps = [
            (int(26 + 12 * glow_strength), (26, 92, 118, int(36 + 34 * glow_strength))),
            (int(19 + 9 * glow_strength), (42, 126, 152, int(44 + 40 * glow_strength))),
            (int(12 + 5 * glow_strength), (72, 168, 188, int(38 + 46 * glow_strength))),
        ]
        for rad, col in steps:
            gdraw.ellipse((fx_n - rad, fy_n - rad, fx_n + rad, fy_n + rad), fill=col)

        # Animated pixel-art ripple rings trailing behind the fish
        trail_idx = (i - 8) % n_frames
        tx_n, ty_n = centers_native[trail_idx]
        ripple_phase = (i % 24) / 24.0
        for ring_offset in (0.0, 0.5):
            p = (ripple_phase + ring_offset) % 1.0
            rr = int(7 + p * 17)
            ra = int((1.0 - p) * (48 + 40 * glow_strength))
            if ra > 8:
                gdraw.ellipse(
                    (tx_n - rr, ty_n - rr, tx_n + rr, ty_n + rr),
                    outline=(96, 194, 212, ra),
                    width=1,
                )

        glow_clipped = Image.new("RGBA", (NATIVE_SIZE, NATIVE_SIZE), (0, 0, 0, 0))
        glow_clipped.paste(glow_native, (0, 0), water_mask_native)
        native_scene = Image.alpha_composite(native_scene, glow_clipped)

        # Upscale native pond + glow + ripples to 576x576 with NEAREST
        scene = native_scene.resize((OUT_SIZE, OUT_SIZE), Image.Resampling.NEAREST)

        # 2) Underwater drop shadow under fish + crisp git-koi sprite
        fish_canvas = Image.new("RGBA", (OUT_SIZE, OUT_SIZE), (0, 0, 0, 0))
        fish_canvas.paste(fish, (KOI_OFFSET, KOI_OFFSET), fish)

        shadow_alpha = fish_canvas.split()[3].point(lambda a: int(a * 0.40))
        shadow = Image.new("RGBA", (OUT_SIZE, OUT_SIZE), (4, 12, 20, 0))
        shadow.putalpha(shadow_alpha)
        shadow = ImageChops.offset(shadow, 4, 6)
        shadow_clipped = Image.new("RGBA", (OUT_SIZE, OUT_SIZE), (0, 0, 0, 0))
        shadow_clipped.paste(shadow, (0, 0), mask_bin)

        scene = Image.alpha_composite(scene, shadow_clipped)
        scene = Image.alpha_composite(scene, fish_canvas)

        quant = scene.convert("RGB").quantize(palette=quant_ref, dither=Image.Dither.NONE)
        shifted = quant.point(lambda p: p + 1)
        transparent_frame = Image.new("P", (OUT_SIZE, OUT_H), 0)
        transparent_frame.paste(shifted, (0, TOP_PAD), mask_bin)
        transparent_frame.putpalette(full_palette)
        out_frames.append(transparent_frame)
        durations.append(duration)

    output_gif.parent.mkdir(parents=True, exist_ok=True)
    # Build minimal delta frames (index 0 = transparent) with disposal=1 so unchanged pond
    # pixels are not re-encoded on every frame, keeping the animated GIF compact.
    delta_frames: list[Image.Image] = [out_frames[0]]
    prev_bytes = out_frames[0].tobytes()
    for frame in out_frames[1:]:
        curr_bytes = frame.tobytes()
        diff_bytes = bytes(c if c != p else 0 for c, p in zip(curr_bytes, prev_bytes))
        df = Image.frombytes("P", (OUT_SIZE, OUT_H), diff_bytes)
        df.putpalette(full_palette)
        delta_frames.append(df)
        prev_bytes = curr_bytes

    delta_frames[0].save(
        output_gif,
        save_all=True,
        append_images=delta_frames[1:],
        duration=durations,
        loop=0,
        transparency=0,
        disposal=1,
        optimize=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Composite git-koi GIF onto a pixel-art round pond.")
    parser.add_argument("--input", type=Path, default=Path("koi/koi.gif"))
    parser.add_argument("--output", type=Path, default=Path("koi/pond.gif"))
    args = parser.parse_args()
    render_pond(args.input, args.output)


if __name__ == "__main__":
    main()
