#!/usr/bin/env python3
"""The World Today — Sunday 29 November 2026.

make.fun news-image-20261129 entry. Draws one 1024x1024 newspaper-style
summary image of the day's world news. Standard library only.
Run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from press import Canvas

PAPER = bytes((248, 243, 227))
INK = bytes((20, 20, 20))
NAVY = bytes((18, 32, 54))
RED = bytes((192, 39, 45))
TEAL = bytes((13, 102, 102))
GOLD = bytes((176, 128, 20))
SLATE = bytes((70, 80, 95))
CREAM = bytes((255, 250, 238))
SKY = bytes((168, 200, 224))
SAND = bytes((222, 205, 165))
GREEN = bytes((46, 110, 60))
ORANGE = bytes((224, 122, 32))
GREY = bytes((120, 120, 120))
LIGHT = bytes((234, 226, 200))
SEA = bytes((36, 92, 140))

M = 32          # page margin
W = 1024
CW = W - 2 * M  # content width = 960


def school_blast(s, x, y):
    # schoolhouse with a burst at its corner; box is 320x250
    s.rect(x + 30, y + 110, 190, 110, SAND)
    s.tri(x + 20, y + 110, x + 230, y + 110, x + 125, y + 60, RED)
    s.rect(x + 118, y + 160, 16, 60, NAVY)               # door
    for i in range(3):
        s.rect(x + 45 + i * 55, y + 130, 26, 22, SKY)    # windows
    s.line(x + 125, y + 60, x + 125, y + 28, INK, 3)     # flag pole
    s.rect(x + 125, y + 28, 30, 16, TEAL)                # flag
    s.rect(x + 10, y + 220, 300, 6, SLATE)               # ground
    s.burst(x + 245, y + 95, 52, ORANGE, GOLD)           # explosion
    s.disc(x + 268, y + 55, 16, GREY)                    # smoke
    s.disc(x + 288, y + 38, 11, GREY)
    s.disc(x + 225, y + 48, 10, GREY)


def warship(s, x, y):
    # warship listing on the sea, drone above; box is 400x100
    s.rect(x, y + 74, 400, 26, SEA)
    for wx in range(x + 6, x + 394, 30):
        s.line(wx, y + 80, wx + 12, y + 86, SKY, 3)
    s.rect(x + 60, y + 46, 240, 28, NAVY)                # hull
    s.tri(x + 300, y + 46, x + 300, y + 74, x + 348, y + 74, NAVY)  # bow
    s.rect(x + 180, y + 18, 70, 28, NAVY)                # superstructure
    s.rect(x + 192, y + 24, 14, 12, CREAM)
    s.rect(x + 214, y + 24, 14, 12, CREAM)
    s.line(x + 215, y + 18, x + 215, y + 2, INK, 3)      # mast
    s.rect(x + 90, y + 30, 60, 16, SLATE)                # gun deck
    s.line(x + 150, y + 34, x + 176, y + 24, INK, 4)     # gun barrel
    # naval drone: small X with a dot
    dx, dy = x + 36, y + 14
    s.line(dx - 10, dy - 10, dx + 10, dy + 10, RED, 4)
    s.line(dx - 10, dy + 10, dx + 10, dy - 10, RED, 4)
    s.disc(dx, dy, 5, INK)
    s.line(dx + 14, dy + 8, x + 96, y + 44, RED, 2)      # approach line


def clinic(s, x, y):
    # clinic block with a red cross and a strike flash; box is 400x100
    s.rect(x + 90, y + 26, 220, 62, CREAM)
    s.frame(x + 90, y + 26, 220, 62, NAVY, 3)
    s.rect(x + 80, y + 16, 240, 12, NAVY)                # roof slab
    s.rect(x + 188, y + 36, 24, 42, RED)                 # cross vertical
    s.rect(x + 179, y + 45, 42, 24, RED)                 # cross horizontal
    s.rect(x + 110, y + 40, 26, 20, SKY)
    s.rect(x + 264, y + 40, 26, 20, SKY)
    s.rect(x + 60, y + 88, 280, 5, SLATE)                # ground
    s.burst(x + 336, y + 30, 30, ORANGE, GOLD)           # strike flash


def nuclear(s, x, y):
    # cooling tower with steam and an atom mark; box is 400x100
    s.tri(x + 120, y + 92, x + 210, y + 92, x + 196, y + 30, SLATE)
    s.tri(x + 120, y + 92, x + 134, y + 30, x + 196, y + 30, SLATE)
    s.rect(x + 132, y + 22, 66, 10, NAVY)                # tower lip
    s.disc(x + 165, y + 12, 9, GREY)                     # steam
    s.disc(x + 182, y + 6, 7, GREY)
    s.rect(x + 80, y + 92, 240, 5, SLATE)                # ground
    # atom: nucleus + two orbit rings
    ax, ay = x + 300, y + 52
    s.ring(ax, ay, 34, TEAL, 3)
    s.ring(ax, ay, 20, TEAL, 3)
    s.disc(ax, ay, 7, RED)
    s.disc(ax + 34, ay, 5, GOLD)
    s.disc(ax - 14, ay + 15, 5, GOLD)


def ballot(s, x, y):
    # ballot box, paper and a queue of voters; box is 400x100
    s.rect(x + 150, y + 40, 110, 52, NAVY)               # box
    s.rect(x + 186, y + 34, 38, 8, INK)                  # slot
    s.rect(x + 192, y + 8, 26, 28, CREAM)                # paper
    s.frame(x + 192, y + 8, 26, 28, SLATE, 2)
    s.line(x + 197, y + 22, x + 203, y + 29, GREEN, 4)   # check
    s.line(x + 203, y + 29, x + 214, y + 14, GREEN, 4)
    for i in range(3):                                   # voter queue
        hx = x + 40 + i * 34
        s.disc(hx, y + 58, 9, GOLD)
        s.rect(hx - 8, y + 68, 16, 24, TEAL)
    s.rect(x + 20, y + 92, 360, 5, SLATE)                # ground


def panel(s, x, y, w, h, kicker, head, sub, art):
    s.frame(x, y, w, h, INK, 3)
    art(s, x + 16, y + 14)
    ty = y + 128
    s.text(x + 16, ty, kicker, 1, RED)
    ty += 14
    ty = s.para(x + 16, ty, head, 2, INK, w - 32, leading=20)
    ty += 4
    s.para(x + 16, ty, sub, 1, SLATE, w - 32, leading=11)


def build():
    s = Canvas(W, W, PAPER)

    # masthead
    s.rect(M, 26, CW, 5, INK)
    s.text_c(W // 2, 40, "THE WORLD TODAY", 7, NAVY)
    s.text_c(W // 2, 98, "SUNDAY 29 NOVEMBER 2026", 2, RED)
    s.rect(M, 120, CW, 3, INK)
    s.rect(M, 127, CW, 1, INK)

    # lead story
    ly = 140
    s.frame(M, ly, CW, 310, INK, 3)
    s.text(M + 16, ly + 14, "LEAD STORY", 2, RED)
    s.text(M + 16, ly + 36, "SCHOOL BLAST KILLS 7", 4, INK)
    s.text(M + 16, ly + 68, "IN AFGHANISTAN", 4, INK)
    s.para(M + 16, ly + 110,
           "An explosion at a middle school in eastern Afghanistan "
           "killed at least seven students and wounded more than "
           "ninety on Sunday, officials said.",
           2, SLATE, 560, leading=20)
    s.text(M + 16, ly + 250, "EASTERN AFGHANISTAN - REUTERS", 1, GOLD)
    school_blast(s, M + 610, ly + 30)

    # grid: two rows of two
    gy1, gy2 = 466, 732
    pw, ph = 464, 250
    panel(s, M, gy1, pw, ph, "BLACK SEA WAR",
          "UKRAINE DRONES SINK RUSSIAN WARSHIP",
          "Kyiv says naval drones sank the warship Merkury off "
          "Benghazi; the Russian flotilla turned back.",
          warship)
    panel(s, M + 496, gy1, pw, ph, "GAZA",
          "TWO MEDICS KILLED IN CLINIC STRIKE",
          "Doctors Without Borders says an Israeli strike killed "
          "two of its staff at a clinic in Gaza.",
          clinic)
    panel(s, M, gy2, pw, ph, "TAIWAN",
          "VOTERS DROP NUCLEAR-FREE POLICY",
          "A referendum held with local elections cleared its "
          "threshold, opening the way to restart reactors.",
          nuclear)
    panel(s, M + 496, gy2, pw, ph, "SOUTH SUDAN",
          "FIRST VOTER REGISTRATION CLOSES",
          "Registration for the first elections since independence "
          "closed; polling is set for February 2027.",
          ballot)

    # footer ticker
    s.rect(M, 994, CW, 2, INK)
    s.text_c(W // 2, 1002,
             "ALSO TODAY: COP31 TALKS FAIL ON FOSSIL-FUEL WORDING - "
             "5.0 QUAKE RATTLES LOS ANGELES - UK NET MIGRATION "
             "LOWEST SINCE 1997",
             1, SLATE)
    return s


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    build().save_png(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
