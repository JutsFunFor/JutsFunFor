#!/usr/bin/env python3
"""Draws the pictures of the profile page: python3 assets/draw.py. Change a number or a word here, never in the .svg files."""
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME, TAG = "JustForFun", "bringing FPGA boards back to life"
BACK, LINE, DIM, AMBER, FLASH, ORANGE, CREAM, SAND, GREEN = (
    "#171519", "#665140", "#3a302a", "#ffc365", "#fff6df", "#ff784d", "#f5ead8", "#d2a77c", "#9ad27b")
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'DejaVu Sans Mono', monospace"
GLYPHS = {
    "J": "..###/...#./...#./...#./...#./#..#./.##..", "u": "...../...../#...#/#...#/#...#/#..##/.##.#", "s": "...../...../.####/#..../.###./....#/####.",
    "t": "..#../..#../#####/..#../..#../..#.#/...#.", "F": "#####/#..../#..../####./#..../#..../#....", "o": "...../...../.###./#...#/#...#/#...#/.###.",
    "r": "...../...../#.###/##.../#..../#..../#....", "n": "...../...../#.##./##..#/#...#/#...#/#...#",
    "0": ".###./#...#/#..##/#.#.#/##..#/#...#/.###.", "1": "..#../.##../..#../..#../..#../..#../.###.", "2": ".###./#...#/....#/...#./..#../.#.../#####",
    "3": "#####/...#./..#../...#./....#/#...#/.###.", "5": "#####/#..../####./....#/....#/#...#/.###.", "6": "..##./.#.../#..../####./#...#/#...#/.###.",
    "7": "#####/....#/...#./..#../.#.../.#.../.#...", "8": ".###./#...#/#...#/.###./#...#/#...#/.###.", "/": "....#/....#/...#./..#../.#.../#..../#....",
    ".": "./././././#/#", "x": "...../...../#...#/.#.#./..#../.#.#./#...#", " ": "../../../../../../..",
    "A": ".###./#...#/#...#/#####/#...#/#...#/#...#", "L": "#..../#..../#..../#..../#..../#..../#####", "I": "###/.#./.#./.#./.#./.#./###",
    "V": "#...#/#...#/#...#/#...#/#...#/.#.#./..#..", "U": "#...#/#...#/#...#/#...#/#...#/#...#/.###.", "P": "####./#...#/#...#/####./#..../#..../#....",
    "X": "#...#/#...#/.#.#./..#../.#.#./#...#/#...#", "C": ".###./#...#/#..../#..../#..../#...#/.###.", "Z": "#####/....#/...#./..#../.#.../#..../#####",
    "D": "####./#...#/#...#/#...#/#...#/#...#/####.", "R": "####./#...#/#...#/####./#.#../#..#./#...#",
}


def dots(text):
    """(letter, column, row) of every lit pixel, and the width in pixels."""
    out, at = [], 0
    for i, c in enumerate(text):
        rows = GLYPHS[c].split("/")
        out += [(i, at + x, y) for y, row in enumerate(rows) for x, p in enumerate(row) if p == "#"]
        at += max(map(len, rows)) + 1
    return out, at - 1


def path(points, size=0.94):
    return " ".join(f"M{x} {y}h{size}v{size}h-{size}z" for x, y in points)


def pixels(text, x, y, scale, colour):
    lit, width = dots(text)
    return f'<path transform="translate({x} {y}) scale({scale})" fill="{colour}" d="{path([p[1:] for p in lit])}"/>', width * scale


def write(x, y, size, colour, text, more=""):
    return f'<text x="{x}" y="{y}" fill="{colour}" font-family="{MONO}" font-size="{size}"{more}>{text}</text>'


def picture(name, width, height, title, about, style, body):
    calm = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"
    (HERE / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">'
        f"<title>{title}</title><desc>{about}</desc>\n<style>{style}{calm}</style>\n"
        f'<rect width="{width}" height="{height}" rx="10" fill="{BACK}"/>\n' + "\n".join(body) + "\n</svg>\n")


# ------------------------------------------------ the name, loaded like a bitstream: byte by byte, then DONE
def header(name, width, height, edge, scale, sizes, ys, small):
    lit, _ = dots(NAME)
    style = (f".p{{animation:load .4s both,shine 9s infinite}}@keyframes load{{0%{{fill:{DIM}}}55%{{fill:{FLASH}}}100%{{fill:{AMBER}}}}}"
             f"@keyframes shine{{0%,5%,100%{{fill:{AMBER}}}2.5%{{fill:{FLASH}}}}}"
             f".b{{animation:byte .3s both}}@keyframes byte{{0%{{opacity:.22}}100%{{opacity:1}}}}"
             f".d{{animation:done .25s 2.75s both}}@keyframes done{{0%{{fill:{DIM}}}100%{{fill:{GREEN}}}}}")
    body, step = [], 0.24
    advance = sizes[0] * 0.6 + 1
    for i, c in enumerate(NAME):
        body.append(write(round(edge + 3 * i * advance, 1), ys[0], sizes[0], SAND, f"{ord(c):02X}", f' class="b" style="animation-delay:{i * step:.2f}s"'))
        if small:
            bits = [(x, row) for row, half in enumerate((ord(c) >> 4, ord(c) & 15)) for x in range(4) if half >> (3 - x) & 1]
            rest = [(x, row) for row in range(2) for x in range(4) if (x, row) not in bits]
            for part, colour in ((bits, AMBER), (rest, "#55453b")):
                body.append(f'<path class="b" style="animation-delay:{i * step:.2f}s" fill="{colour}" d="'
                            + " ".join(f"M{small + 18 * i + 3 * x} {ys[0] - 12 + 5 * y}h2v4h-2z" for x, y in part) + '"/>')
    body.append(f'<rect x="{edge}" y="{ys[1]}" width="{width - 2 * edge}" height="1" fill="{LINE}"/>')
    body.append(f'<g transform="translate({edge} {ys[2]}) scale({scale})">')
    for i, x in sorted({(p[0], p[1]) for p in lit}):
        start = i * step + (x - 6 * i) * step / 6
        body.append(f'<path class="p" fill="{AMBER}" style="animation-delay:{start:.2f}s,{5 + x * 0.018:.2f}s" d="{path([(a, b) for _, a, b in lit if a == x])}"/>')
    body.append("</g>")
    body.append(write(edge, ys[3], sizes[1], ORANGE, "//") + write(edge + sizes[1] * 1.75, ys[3], sizes[1], CREAM, TAG))
    if small:
        body.append(write(width - edge - 24, ys[3], 16, SAND, "DONE", ' text-anchor="end" letter-spacing="1"'))
        body.append(f'<rect class="d" x="{width - edge - 14}" y="{ys[3] - 13}" width="14" height="14" fill="{GREEN}"/>')
    picture(name, width, height, NAME, f"The name in pixels, loaded byte by byte like a bitstream. {TAG.capitalize()}.", style, body)


# ------------------------------------------------ numbers under a picture
def numbers(entries, edge, top, width, wide):
    body, column = [], (width - 2 * edge) / len(entries)
    for i, (value, unit, lines) in enumerate(entries):
        x, y = (edge + i * column, top) if wide else (edge, top + i * 114)
        drawn, used = pixels(value, round(x, 1), y, 6 if wide else 5, AMBER)
        size = 42 if wide else 35
        body += [drawn, write(round(x + used + 10, 1), y + size, 22 if wide else 19, SAND, unit)]
        for k, line in enumerate(lines):
            body.append(write(round(x, 1), y + size + 28 + 21 * k, 15.5, CREAM, line))
    return body


def panel(name, wide, title, chip, about, caption, style, art, art_height, entries):
    width, edge = (960, 38) if wide else (480, 22)
    top = 100 if wide else 104
    drawn, _ = pixels(title, edge, 34 if wide else 28, 5 if wide else 4, CREAM)
    body = [drawn, write(width - edge, 60, 16, SAND, chip, ' text-anchor="end"') if wide else write(edge, 82, 14, SAND, chip)]
    body += art(edge, top, width - 2 * edge) + [write(edge, round(top + art_height + 25, 1), 14, SAND, caption)]
    body += numbers(entries, edge, round(top + art_height + 58, 1), width, wide)
    height = round(top + art_height + 58) + (124 if wide else 114 * len(entries) - 6)
    picture(name, width, height, title, about, style, body)


# ------------------------------------------------ VU13P: every square is eight of its 12,288 multipliers, on four dies
def dies(edge, top, width):
    columns, rows, groups = (96, 4, 9) if width > 600 else (48, 8, 9)
    pitch, pick, body = width / columns, random.Random(13), []
    parts = [[] for _ in range(groups)]
    for die in range(4):
        for y in range(rows):
            for x in range(columns):
                parts[pick.randrange(groups)].append((round(x * pitch, 2), round(die * (rows * pitch + 9) + y * pitch, 2)))
    side = round(pitch * 0.8, 2)
    for i, part in enumerate(parts):
        body.append(f'<path class="g" style="animation-delay:-{i * 0.61:.2f}s" transform="translate({edge} {top})" fill="{AMBER}" opacity="{0.25 + 0.75 * (i / groups):.2f}" d="{path(part, side)}"/>')
    assert sum(map(len, parts)) * 8 == 12288
    return body


# ------------------------------------------------ RFSoC: the two tones of the loopback test, 125 and 375 MHz, in pixels
def waves(edge, top, width):
    size, body = 7, [f'<clipPath id="c"><rect x="{edge}" y="{top - 4}" width="{width}" height="128"/></clipPath><g clip-path="url(#c)">']
    turn = 48                                                            # pixels in one turn of the slow wave; the fast one makes three
    count = math.ceil(width / size) + turn + 1
    for turns, colour, name in ((1, AMBER, "slow"), (3, ORANGE, "fast")):
        points, last = [], None
        for x in range(count):
            y = round(8 - 7.5 * math.sin(2 * math.pi * turns * x / turn))
            low, high = (y, y) if last is None or abs(y - last) < 2 else (min(y, last + (1 if y > last else -1)), max(y, last - (1 if y < last else -1)))
            points += [(x, k) for k in range(low, high + 1)]
            last = y
        body.append(f'<g transform="translate({edge} {top}) scale({size})"><path class="w" fill="{colour}" d="{path(points, 0.86)}"/></g>')
    return body + ["</g>"]


header("header.svg", 960, 304, 38, 15, (18, 23), (47, 63, 93, 255), 732)
header("header-mobile.svg", 480, 226, 22, 7.4, (16, 19), (39, 54, 83, 187), 0)
VU13P = ("ALIVU13P", "Virtex UltraScale+ XCVU13P", "The 12,288 multipliers of the chip on its four dies, one square for eight of them, and three measurements.",
         "four dies, 12,288 multipliers, 8 in each square", ".g{animation:glow 5.5s ease-in-out infinite}@keyframes glow{0%,100%{opacity:.18}50%{opacity:1}}", dies)
VU13P_NUMBERS = [("8.6", "million", ("network frames looped", "inside the card, 0 wrong")), ("1.3", "seconds", ("to swap the logic over", "PCIe while the PC runs")),
                 ("15.75", "GiB", ("of DDR4 written, read", "back, all correct"))]
ZU27DR = ("XCZU27DR", "Zynq UltraScale+ RFSoC", "Two tones of 125 and 375 MHz as pixel waves, and three measurements.",
          "125 and 375 MHz: the loopback test, in pixels", ".w{animation:run 6s steps(48) infinite}@keyframes run{to{transform:translateX(-48px)}}", waves)
ZU27DR_NUMBERS = [("375", "MHz", ("sent by a DAC, caught by", "an ADC, in the right bin")), ("10.3", "Gb/s", ("on each of 8 serial links,", "no bit errors seen")),
                  ("12/12", "", ("DDR4 training steps", "passed"))]
for wide, end in ((True, ""), (False, "-mobile")):
    panel(f"alivu13p{end}.svg", wide, *VU13P, 4 * (36.8 if wide else 72.7) + 27, VU13P_NUMBERS)
    panel(f"xczu27dr{end}.svg", wide, *ZU27DR, 119, ZU27DR_NUMBERS)
