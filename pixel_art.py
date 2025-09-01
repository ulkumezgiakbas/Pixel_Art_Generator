#!/usr/bin/env python3
"""
Pixel Art Generator (CLI)
- Downscale -> Quantize palette -> Upscale (NEAREST) -> optional grid
- Fast and light on dependencies (Pillow + NumPy)
"""

from __future__ import annotations
import argparse, os, sys, math, pathlib
from typing import Tuple, Optional
import numpy as np
from PIL import Image, ImageDraw, ImageOps, ImageFilter

def parse_hex_color(c: str) -> Tuple[int,int,int]:
    c = c.strip().lstrip("#")
    if len(c) == 3:
        c = "".join([ch*2 for ch in c])
    if len(c) != 6: raise ValueError("Color must be #RRGGBB or #RGB")
    r = int(c[0:2], 16); g = int(c[2:4], 16); b = int(c[4:6], 16)
    return (r,g,b)

def pixelate(
    img: Image.Image,
    blocks: int = 64,
    palette: int = 16,
    scale: int = 16,
    dither: bool = False,
    blur: float = 0.0,
    method: str = "mediancut",
    add_grid: bool = False,
    grid_color: Tuple[int,int,int] = (34,34,34),
    grid_alpha: int = 128,
) -> Image.Image:
    if img.mode not in ("RGB","RGBA"):
        img = img.convert("RGBA")

    w, h = img.size
    small_w = max(1, blocks)
    small_h = max(1, round(h * small_w / w))
    work = img
    if blur > 0:
        work = work.filter(ImageFilter.GaussianBlur(blur))
    work = work.resize((small_w, small_h), resample=Image.Resampling.BILINEAR)

    if method.lower() == "fastoctree":
        m = Image.Quantize.FASTOCTREE
    else:
        m = Image.Quantize.MEDIANCUT
    d = Image.Dither.FLOYDSTEINBERG if dither else Image.Dither.NONE

    work = work.convert("RGB").quantize(colors=palette, method=m, dither=d)
    work = work.convert("RGB")

    up = work.resize((small_w*scale, small_h*scale), resample=Image.Resampling.NEAREST)

    if add_grid:
        draw = ImageDraw.Draw(up, "RGBA")
        gw, gh = up.size
        for x in range(0, gw, scale):
            draw.line([(x,0),(x,gh)], fill=(*grid_color, grid_alpha))
        for y in range(0, gh, scale):
            draw.line([(0,y),(gw,y)], fill=(*grid_color, grid_alpha))
    return up

def process_one(in_path: pathlib.Path, out_path: pathlib.Path, **kw):
    img = Image.open(in_path)
    out = pixelate(img, **kw)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out.save(out_path)
    return out_path

def main():
    ap = argparse.ArgumentParser(description="Pixel Art Generator (CLI)")
    ap.add_argument("input", help="Input file or folder")
    ap.add_argument("--out", default="out", help="Output file or folder")
    ap.add_argument("--blocks", type=int, default=64, help="Small image width (number of blocks)")
    ap.add_argument("--palette", type=int, default=16, help="Total colors (8/16/32/64...)")
    ap.add_argument("--scale", type=int, default=16, help="Scaling factor (block pixel size)")
    ap.add_argument("--dither", action="store_true", help="Floyd–Steinberg dithering")
    ap.add_argument("--blur", type=float, default=0.0, help="Gaussian blur before quantize (0=off)")
    ap.add_argument("--method", choices=["mediancut","fastoctree"], default="mediancut")
    ap.add_argument("--grid", action="store_true", help="Draw grid")
    ap.add_argument("--grid-color", default="#222222", help="Grid color (#RRGGBB)")
    ap.add_argument("--grid-alpha", type=int, default=128, help="Grid opacity 0-255")
    args = ap.parse_args()

    kw = dict(
        blocks=args.blocks,
        palette=args.palette,
        scale=args.scale,
        dither=args.dither,
        blur=args.blur,
        method=args.method,
        add_grid=args.grid,
        grid_color=parse_hex_color(args.grid_color),
        grid_alpha=max(0, min(255, args.grid_alpha)),
    )

    inp = pathlib.Path(args.input)
    outp = pathlib.Path(args.out)

    exts = {".png",".jpg",".jpeg",".webp",".bmp",".tiff"}
    if inp.is_file():
        if outp.is_dir() or outp.suffix.lower() == "":
            outp.mkdir(parents=True, exist_ok=True)
            dst = outp / (inp.stem + f"_px{args.blocks}_pal{args.palette}_x{args.scale}.png")
        else:
            dst = outp
        p = process_one(inp, dst, **kw)
        print("saved:", p)
    elif inp.is_dir():
        outp.mkdir(parents=True, exist_ok=True)
        count = 0
        for f in inp.iterdir():
            if f.suffix.lower() in exts:
                dst = outp / (f.stem + f"_px{args.blocks}_pal{args.palette}_x{args.scale}.png")
                p = process_one(f, dst, **kw)
                print("saved:", p)
                count += 1
        if count == 0:
            print("No images found in folder:", inp)
    else:
        print("Input not found:", inp)
        sys.exit(1)

if __name__ == "__main__":
    main()