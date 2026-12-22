import os, math, random
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(__file__), '..', 'assets')
BG, LINE, GRID = (19, 19, 19), (44, 44, 44), (30, 30, 30)
WHITE, GREY, DIM = (245, 245, 245), (160, 160, 160), (95, 95, 95)
GREEN, ORANGE, LIGHT = (34, 197, 94), (217, 101, 30), (229, 231, 235)

def font(size, bold=False):
    s = 'Bold' if bold else 'Regular'
    return ImageFont.truetype(f'/usr/share/fonts/truetype/liberation/LiberationMono-{s}.ttf', size)

def save(frames, name, dur):
    frames[0].save(os.path.join(OUT, name), save_all=True, append_images=frames[1:], duration=dur, loop=0)

def panel(w, h, grid=False):
    im = Image.new('RGB', (w, h), BG); d = ImageDraw.Draw(im)
    if grid:
        for x in range(0, w, 30): d.line((x, 0, x, h), fill=GRID)
        for y in range(0, h, 30): d.line((0, y, w, y), fill=GRID)
    d.rectangle((0, 0, w - 1, h - 1), outline=LINE)
    return im, d

def welcome():
    text, f, frames, durs = "Welcome to my GitHub!", font(46, True), [], []
    def render(n, cursor):
        im, d = panel(720, 140, grid=True)
        x0 = (720 - f.getlength(text)) / 2
        d.text((x0, 44), text[:n], font=f, fill=WHITE)
        if cursor:
            x = x0 + f.getlength(text[:n]) + 4; d.rectangle((x, 48, x + 14, 88), fill=WHITE)
        return im
    for n in range(len(text) + 1):
        frames.append(render(n, True)); durs.append(80)
    for i in range(8):
        frames.append(render(len(text), i % 2 == 0)); durs.append(500)
    save(frames, 'welcome.gif', durs)

def badges():
    for name, label in (('coffee', 'POWERED BY COFFEE'), ('code', 'NO SLEEP, JUST CODE')):
        f = font(11, True); w = int(f.getlength(label)) + 28; frames = []
        for dot in (ORANGE, DIM):
            im, d = panel(w, 20); d.ellipse((8, 7, 13, 12), fill=dot)
            d.text((20, 10), label, font=f, fill=WHITE, anchor='lm'); frames.append(im)
        save(frames, f'b_{name}.gif', 800)

for fn in (welcome, badges):
    fn(); print('ok', fn.__name__)
