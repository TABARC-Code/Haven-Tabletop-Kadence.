"""Build the Haven Tabletop Events Calendar brand guide PDF."""

from __future__ import annotations

from pathlib import Path
from textwrap import wrap

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "haven-tabletop-brand-guide-v1.pdf"

PAGE_W, PAGE_H = A4
INK = HexColor("#080808")
RED = HexColor("#EF2B12")
DEEP_RED = HexColor("#A91E0D")
PAPER = HexColor("#F3F0E9")
WHITE = HexColor("#FFFDF8")
GREY = HexColor("#A7A39C")
RULE = HexColor("#2B2B2B")
MID_GREY = HexColor("#67635D")

MARGIN = 44
CONTENT_W = PAGE_W - (MARGIN * 2)

pdfmetrics.registerFont(TTFont("HavenSans", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("HavenSansBold", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("HavenMono", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"))


def text_lines(text: str, font: str, size: float, max_width: float) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if pdfmetrics.stringWidth(candidate, font, size) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


class Guide:
    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.canvas = canvas.Canvas(str(path), pagesize=A4)
        self.canvas.setTitle("Haven Tabletop Events Calendar - Brand Guide")
        self.canvas.setAuthor("TABARC-Code")
        self.canvas.setSubject("Brand identity, interface, sponsorship and implementation guidance")
        self.canvas.setKeywords("Haven Tabletop, brand guide, WordPress, Kadence, events calendar")
        self.page = 0

    def new_page(self, title: str | None = None, dark: bool = False, section: str = "") -> None:
        if self.page:
            self.canvas.showPage()
        self.page += 1
        bg = INK if dark else PAPER
        fg = PAPER if dark else INK
        self.canvas.setFillColor(bg)
        self.canvas.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
        self.canvas.setFillColor(fg)
        self.canvas.setFont("HavenMono", 7)
        self.canvas.drawString(MARGIN, PAGE_H - 24, f"HAVEN TABLETOP / {section.upper()}")
        self.canvas.drawRightString(PAGE_W - MARGIN, 24, f"{self.page:02d}")
        if title:
            self.canvas.setFont("HavenSansBold", 28)
            for index, line in enumerate(text_lines(title, "HavenSansBold", 28, CONTENT_W)):
                self.canvas.drawString(MARGIN, PAGE_H - 78 - (index * 31), line)
        self.canvas.setStrokeColor(RED if dark else RULE)
        self.canvas.setLineWidth(1)
        self.canvas.line(MARGIN, 40, PAGE_W - MARGIN, 40)

    def heading(self, text: str, y: float, size: float = 18, colour=INK) -> float:
        self.canvas.setFillColor(colour)
        self.canvas.setFont("HavenSansBold", size)
        lines = text_lines(text, "HavenSansBold", size, CONTENT_W)
        for line in lines:
            self.canvas.drawString(MARGIN, y, line)
            y -= size * 1.12
        return y - 8

    def paragraph(
        self,
        text: str,
        y: float,
        width: float = CONTENT_W,
        x: float = MARGIN,
        size: float = 10.2,
        leading: float = 15,
        colour=INK,
        font: str = "HavenSans",
    ) -> float:
        self.canvas.setFillColor(colour)
        self.canvas.setFont(font, size)
        for line in text_lines(text, font, size, width):
            self.canvas.drawString(x, y, line)
            y -= leading
        return y - 7

    def bullet(self, text: str, y: float, x: float = MARGIN, width: float = CONTENT_W) -> float:
        self.canvas.setFillColor(RED)
        self.canvas.circle(x + 3, y + 3, 2.5, stroke=0, fill=1)
        return self.paragraph(text, y, width=width - 18, x=x + 16, size=9.5, leading=14)

    def label(self, text: str, x: float, y: float, colour=RED) -> None:
        self.canvas.setFillColor(colour)
        self.canvas.setFont("HavenMono", 7.5)
        self.canvas.drawString(x, y, text.upper())

    def save(self) -> None:
        self.canvas.save()


g = Guide(OUTPUT)

# 01 Cover
g.new_page(dark=True, section="Brand guide")
g.canvas.setFillColor(RED)
g.canvas.circle(PAGE_W - 96, PAGE_H - 120, 66, stroke=0, fill=1)
g.canvas.setFillColor(INK)
g.canvas.circle(PAGE_W - 96, PAGE_H - 120, 27, stroke=0, fill=1)
g.canvas.setStrokeColor(PAPER)
g.canvas.setLineWidth(4)
g.canvas.line(PAGE_W - 160, PAGE_H - 120, PAGE_W - 32, PAGE_H - 120)
g.canvas.line(PAGE_W - 96, PAGE_H - 184, PAGE_W - 96, PAGE_H - 56)
g.canvas.setFillColor(PAPER)
g.canvas.setFont("HavenSansBold", 43)
g.canvas.drawString(MARGIN, PAGE_H - 250, "HAVEN")
g.canvas.drawString(MARGIN, PAGE_H - 298, "TABLETOP")
g.canvas.setFont("HavenSans", 20)
g.canvas.drawString(MARGIN, PAGE_H - 336, "Events Calendar")
g.canvas.setFillColor(GREY)
g.canvas.setFont("HavenMono", 9)
g.canvas.drawString(MARGIN, 92, "BRAND SYSTEM / VERSION 1.0 / JULY 2026")
g.canvas.setFillColor(PAPER)
g.canvas.setFont("HavenSansBold", 13)
g.canvas.drawString(MARGIN, 66, "Find your next table.")

# 02 Brand foundation
g.new_page("A useful place to begin.", section="01 Brand foundation")
y = PAGE_H - 135
y = g.paragraph(
    "Haven Tabletop is a discovery service for people who want to play something face to face. "
    "It should feel like an independent culture magazine crossed with a reliable local listings guide: "
    "confident, nocturnal, practical and alive.",
    y,
    size=12,
    leading=18,
)
y -= 10
y = g.heading("The promise", y)
y = g.paragraph(
    "Credible tabletop events, organised clearly enough that somebody can decide where to go, "
    "what to play and whether the table suits them.",
    y,
)
y = g.heading("Working proposition", y)
for item in [
    "Name: Haven Tabletop Events Calendar",
    "Short name: Haven Tabletop",
    "Primary line: Find your next table.",
    "Operating idea: help players find games and help organisers fill tables.",
]:
    y = g.bullet(item, y)
y = g.heading("Character", y)
for word, note in [
    ("DIRECT", "Clear routes, dates and expectations."),
    ("CULTURED", "Editorial confidence without design-agency fog."),
    ("LOCAL", "Specific places, useful travel and access details."),
    ("OPEN", "Beginner-friendly language without sanding off the hobby."),
]:
    g.label(word, MARGIN, y)
    y = g.paragraph(note, y - 14, x=MARGIN + 78, width=CONTENT_W - 78)

# 03 Logo
g.new_page("Logo system.", section="02 Identity")
y = PAGE_H - 135
g.label("Placeholder mark", MARGIN, y)
y -= 20
box_y = y - 150
g.canvas.setFillColor(INK)
g.canvas.roundRect(MARGIN, box_y, CONTENT_W, 140, 10, stroke=0, fill=1)
cx, cy = MARGIN + 72, box_y + 70
g.canvas.setFillColor(RED)
g.canvas.circle(cx, cy, 37, stroke=0, fill=1)
g.canvas.setFillColor(INK)
g.canvas.circle(cx, cy, 15, stroke=0, fill=1)
g.canvas.setStrokeColor(PAPER)
g.canvas.setLineWidth(3)
g.canvas.line(cx - 37, cy, cx + 37, cy)
g.canvas.line(cx, cy - 37, cx, cy + 37)
g.canvas.setFillColor(PAPER)
g.canvas.setFont("HavenSansBold", 23)
g.canvas.drawString(MARGIN + 130, box_y + 79, "HAVEN TABLETOP")
g.canvas.setFillColor(GREY)
g.canvas.setFont("HavenMono", 8)
g.canvas.drawString(MARGIN + 132, box_y + 55, "EVENTS CALENDAR / PLACEHOLDER")
y = box_y - 30
y = g.paragraph(
    "This mark establishes the required footprint, contrast and meeting-point idea. It is not the final logo. "
    "The final identity needs a compact 24 px symbol, horizontal wordmark and square social avatar.",
    y,
)
y = g.heading("Clear space and minimum size", y)
g.canvas.setStrokeColor(RED)
g.canvas.setDash(3, 3)
g.canvas.rect(MARGIN, y - 92, 180, 72, stroke=1, fill=0)
g.canvas.setDash()
g.canvas.setFillColor(INK)
g.canvas.rect(MARGIN + 18, y - 74, 144, 36, stroke=0, fill=1)
g.canvas.setFillColor(PAPER)
g.canvas.setFont("HavenSansBold", 10)
g.canvas.drawCentredString(MARGIN + 90, y - 60, "HAVEN TABLETOP")
g.label("H clear space", MARGIN + 198, y - 58, colour=DEEP_RED)
g.label("Horizontal mark: 140 px minimum", MARGIN + 198, y - 76, colour=MID_GREY)
y -= 120
for item in [
    "Never stretch, skew, outline or add a drop shadow.",
    "Never place the mark directly over noisy imagery.",
    "Use the monochrome mark where red reproduction is unreliable.",
]:
    y = g.bullet(item, y)

# 04 Colour
g.new_page("Colour is punctuation.", section="03 Colour")
y = PAGE_H - 128
swatches = [
    ("HAVEN INK", "#080808", INK, PAPER),
    ("SIGNAL RED", "#EF2B12", RED, INK),
    ("DEEP RED", "#A91E0D", DEEP_RED, PAPER),
    ("PAPER", "#F3F0E9", PAPER, INK),
    ("CLEAN WHITE", "#FFFDF8", WHITE, INK),
    ("STUDIO GREY", "#A7A39C", GREY, INK),
    ("RULE", "#2B2B2B", RULE, PAPER),
]
sw_h = 62
for name, value, fill, fg in swatches:
    g.canvas.setFillColor(fill)
    g.canvas.roundRect(MARGIN, y - sw_h, CONTENT_W, sw_h - 5, 6, stroke=0, fill=1)
    g.canvas.setFillColor(fg)
    g.canvas.setFont("HavenSansBold", 11)
    g.canvas.drawString(MARGIN + 14, y - 29, name)
    g.canvas.setFont("HavenMono", 8)
    g.canvas.drawRightString(PAGE_W - MARGIN - 14, y - 29, value)
    y -= sw_h
y -= 12
y = g.paragraph(
    "Signal Red is the call to action, active state and editorial flare. It is not a general background colour. "
    "Most screens stay dark with warm pale type; larger pale sections create breathing room.",
    y,
)

# 05 Typography
g.new_page("Typography with a pulse.", section="04 Typography")
y = PAGE_H - 132
g.label("Display recommendation", MARGIN, y)
g.canvas.setFillColor(INK)
g.canvas.setFont("HavenSansBold", 35)
g.canvas.drawString(MARGIN, y - 48, "Space Grotesk")
g.canvas.setFillColor(MID_GREY)
g.canvas.setFont("HavenMono", 8)
g.canvas.drawString(MARGIN, y - 70, "500-700 / TIGHT TRACKING / FLUID SCALE")
y -= 108
g.label("Body and interface", MARGIN, y)
g.canvas.setFillColor(INK)
g.canvas.setFont("HavenSans", 25)
g.canvas.drawString(MARGIN, y - 38, "Inter keeps the machinery quiet.")
y -= 85
type_rows = [
    ("Hero", "52-144 px", "0.92-1.0", "Gather your party."),
    ("Page title", "44-80 px", "1.0", "Find games near you."),
    ("Section", "32-56 px", "1.05", "This week's adventures."),
    ("Body", "17-20 px", "1.5-1.65", "Dates, places and useful details."),
    ("Metadata", "12-14 px", "1.35", "SAT 18 JUL / 18:30"),
]
for role, size, leading, sample in type_rows:
    g.canvas.setStrokeColor(HexColor("#CBC6BD"))
    g.canvas.line(MARGIN, y + 8, PAGE_W - MARGIN, y + 8)
    g.canvas.setFillColor(MID_GREY)
    g.canvas.setFont("HavenMono", 7)
    g.canvas.drawString(MARGIN, y - 8, role.upper())
    g.canvas.drawString(MARGIN + 88, y - 8, size)
    g.canvas.drawString(MARGIN + 150, y - 8, f"LH {leading}")
    g.canvas.setFillColor(INK)
    g.canvas.setFont("HavenSansBold" if role != "Body" else "HavenSans", 13)
    g.canvas.drawString(MARGIN + 222, y - 8, sample)
    y -= 52
y -= 10
for item in [
    "Keep body lines near 60-72 characters.",
    "Uppercase belongs to short labels, not paragraphs.",
    "Self-host WOFF2 files; retain system fallbacks.",
]:
    y = g.bullet(item, y)

# 06 Layout
g.new_page("A grid that leaves room.", section="05 Layout")
y = PAGE_H - 132
g.canvas.setFillColor(INK)
g.canvas.roundRect(MARGIN, y - 240, CONTENT_W, 220, 9, stroke=0, fill=1)
grid_x = MARGIN + 20
grid_w = CONTENT_W - 40
gap = 5
col_w = (grid_w - 11 * gap) / 12
for index in range(12):
    g.canvas.setFillColor(HexColor("#25100D") if index % 2 else HexColor("#32130F"))
    x = grid_x + index * (col_w + gap)
    g.canvas.rect(x, y - 220, col_w, 180, stroke=0, fill=1)
g.canvas.setFillColor(RED)
g.canvas.rect(grid_x, y - 92, grid_w * 0.58, 34, stroke=0, fill=1)
g.canvas.setFillColor(PAPER)
g.canvas.rect(grid_x, y - 143, grid_w * 0.38, 9, stroke=0, fill=1)
g.canvas.rect(grid_x, y - 161, grid_w * 0.48, 9, stroke=0, fill=1)
g.canvas.setFillColor(GREY)
g.canvas.rect(grid_x + grid_w * 0.67, y - 202, grid_w * 0.27, 82, stroke=0, fill=1)
y -= 270
for item in [
    "Desktop: 12 columns. Mobile: four columns.",
    "Wide content: 1320 px. Reading content: around 760 px.",
    "Use generous black space, strong horizontal rules and occasional section numbers.",
    "Corners: 8-12 px. Pills are reserved for filters, tags and actions.",
    "Asymmetry may create energy; essential event facts remain predictable.",
]:
    y = g.bullet(item, y)

# 07 Components
g.new_page("The event card does the work.", section="06 Interface")
y = PAGE_H - 130
card_x, card_y, card_w, card_h = MARGIN, y - 260, CONTENT_W * 0.62, 245
g.canvas.setFillColor(INK)
g.canvas.roundRect(card_x, card_y, card_w, card_h, 9, stroke=0, fill=1)
g.canvas.setFillColor(RED)
g.canvas.setFont("HavenMono", 8)
g.canvas.drawString(card_x + 18, card_y + card_h - 27, "SAT 18 JUL / 18:30")
g.canvas.setFillColor(PAPER)
g.canvas.setFont("HavenSansBold", 19)
g.canvas.drawString(card_x + 18, card_y + card_h - 62, "Old Gods, New Trouble")
g.canvas.setFillColor(GREY)
g.canvas.setFont("HavenSans", 9)
for i, line in enumerate(["ROLEPLAYING / BEGINNER FRIENDLY", "GAMES HAVEN / NOTTINGHAM", "GBP 5 / 3 SPACES / STEP-FREE"]):
    g.canvas.drawString(card_x + 18, card_y + card_h - 92 - i * 18, line)
g.canvas.setFillColor(RED)
g.canvas.roundRect(card_x + 18, card_y + 22, 112, 32, 16, stroke=0, fill=1)
g.canvas.setFillColor(INK)
g.canvas.setFont("HavenSansBold", 9)
g.canvas.drawCentredString(card_x + 74, card_y + 33, "VIEW EVENT")
g.label("INFORMATION ORDER", card_x + card_w + 24, card_y + card_h - 18, colour=DEEP_RED)
order = ["1 Date and time", "2 Event title", "3 Game family/system", "4 Venue and area", "5 Cost, spaces, access", "6 One clear action"]
yy = card_y + card_h - 42
for item in order:
    yy = g.paragraph(item, yy, x=card_x + card_w + 24, width=CONTENT_W - card_w - 24, size=8.7, leading=13)
y = card_y - 28
y = g.heading("Interface rules", y)
for item in [
    "Colour never carries status by itself. Pair it with text.",
    "Touch targets are at least 44 by 44 px.",
    "Filters keep an ordinary text-entry route when geolocation is declined.",
    "Cards expose access details as facts, not buried prose.",
]:
    y = g.bullet(item, y)

# 08 Photography
g.new_page("Show play in progress.", section="07 Imagery")
y = PAGE_H - 132
panels = [
    ("HANDS", "Pieces moving, cards held, terrain measured."),
    ("SPACE", "A venue before play, with routes and scale visible."),
    ("DETAIL", "Character sheets, painted miniatures, practical kit."),
]
pw = (CONTENT_W - 20) / 3
for idx, (name, caption) in enumerate(panels):
    x = MARGIN + idx * (pw + 10)
    g.canvas.setFillColor(INK)
    g.canvas.roundRect(x, y - 205, pw, 190, 7, stroke=0, fill=1)
    g.canvas.setFillColor(HexColor("#2A0905"))
    g.canvas.circle(x + pw * 0.7, y - 95, pw * 0.35, stroke=0, fill=1)
    g.canvas.setFillColor(RED)
    g.canvas.rect(x + 14, y - 158, pw - 28, 5, stroke=0, fill=1)
    g.canvas.setFillColor(PAPER)
    g.canvas.setFont("HavenSansBold", 11)
    g.canvas.drawString(x + 14, y - 178, name)
    g.canvas.setFillColor(MID_GREY)
    g.canvas.setFont("HavenSans", 7.5)
    lines = text_lines(caption, "HavenSans", 7.5, pw - 28)
    for i, line in enumerate(lines[:2]):
        g.canvas.drawString(x + 14, y - 218 - i * 10, line)
y -= 260
y = g.paragraph(
    "Grade photographs towards deep black and warm red highlights while preserving skin tone, venue detail and the actual game. "
    "Avoid interchangeable dice-on-black stock imagery unless the dice genuinely matter to the event.",
    y,
)
y = g.heading("Graphic devices", y)
for item in [
    "Oversized cropped words.",
    "Fine grid lines and date numerals.",
    "Circular meeting-point marks.",
    "Controlled red light blooms.",
]:
    y = g.bullet(item, y)

# 09 Voice
g.new_page("Sound like somebody useful.", section="08 Voice")
y = PAGE_H - 132
left_w = (CONTENT_W - 20) / 2
g.label("USE", MARGIN, y, colour=DEEP_RED)
g.label("AVOID", MARGIN + left_w + 20, y, colour=MID_GREY)
use = [
    "Three seats left.",
    "New players welcome.",
    "Step-free entrance; accessible toilet.",
    "Bring a 1,000-point army.",
    "Ask the organiser before booking.",
]
avoid = [
    "An epic night awaits!",
    "Unleash your ultimate adventure.",
    "Fun for everyone.",
    "Accessibility available.",
    "Join our vibrant community today.",
]
yy = y - 28
for good, bad in zip(use, avoid):
    g.canvas.setFillColor(HexColor("#E3DED5"))
    g.canvas.roundRect(MARGIN, yy - 32, left_w, 38, 5, stroke=0, fill=1)
    g.canvas.roundRect(MARGIN + left_w + 20, yy - 32, left_w, 38, 5, stroke=0, fill=1)
    g.paragraph(good, yy - 7, x=MARGIN + 10, width=left_w - 20, size=8.7, leading=11)
    g.paragraph(bad, yy - 7, x=MARGIN + left_w + 30, width=left_w - 20, size=8.7, leading=11, colour=MID_GREY)
    yy -= 54
y = yy - 8
y = g.heading("Editorial rhythm", y)
y = g.paragraph(
    "Direct, informed and welcoming. Geek-literate without requiring a glossary. Local detail beats empty excitement. "
    "Use UK English and ordinary date formats: Saturday 18 July, 6.30 pm.",
    y,
)

# 10 Sponsor and ads
g.new_page("Sponsorship is not AdSense.", section="09 Commercial")
y = PAGE_H - 132
g.canvas.setFillColor(PAPER)
g.canvas.setStrokeColor(HexColor("#CFC9BF"))
g.canvas.roundRect(MARGIN, y - 105, CONTENT_W, 88, 7, stroke=1, fill=1)
g.label("SUPPORTED BY", MARGIN + 16, y - 47, colour=MID_GREY)
g.canvas.setFillColor(INK)
g.canvas.setFont("HavenSansBold", 19)
g.canvas.drawString(MARGIN + 130, y - 53, "SPONSOR LOGO / NAME")
g.canvas.setFont("HavenSans", 8)
g.canvas.drawString(MARGIN + 132, y - 70, "One brief statement and a relevant destination.")
y -= 135
y = g.heading("Homepage", y)
y = g.paragraph(
    "No AdSense. One directly managed sponsor block may sit below the complete header. "
    "It is labelled 'Supported by' and remains separate from search, navigation and event rankings.",
    y,
)
y = g.heading("Content views", y)
rows = [
    ("Blog article", "Header + one in-content unit"),
    ("Event page", "Header + one in-content unit"),
    ("Venue profile", "Header + one in-content unit"),
    ("Organiser profile", "Header + one in-content unit"),
    ("Contact / legal / shop", "No automatic adverts"),
]
for left, right in rows:
    g.canvas.setStrokeColor(HexColor("#CBC6BD"))
    g.canvas.line(MARGIN, y + 8, PAGE_W - MARGIN, y + 8)
    g.canvas.setFillColor(INK)
    g.canvas.setFont("HavenSansBold", 9)
    g.canvas.drawString(MARGIN, y - 8, left)
    g.canvas.setFont("HavenSans", 9)
    g.canvas.drawString(MARGIN + 185, y - 8, right)
    y -= 32
y -= 5
for item in [
    "Never disguise advertising as navigation or editorial content.",
    "Auto Ads must not recreate placements deliberately removed by the theme.",
    "Record direct sponsorship agreements and apply relevant UK disclosure rules.",
]:
    y = g.bullet(item, y)

# 11 Accessibility
g.new_page("Accessibility is part of the product.", section="10 Accessibility")
y = PAGE_H - 132
checks = [
    ("CONTRAST", "WCAG AA for text and controls. Grey is never used for essential small copy."),
    ("FOCUS", "A visible 3 px focus ring with sufficient offset."),
    ("TOUCH", "A minimum 44 by 44 px target, with space between actions."),
    ("MOTION", "Reduced-motion preferences remove decorative transitions."),
    ("ACCESS FACTS", "Step-free route, toilet, hearing and sensory notes appear where known."),
    ("DATES", "Use words and time context rather than ambiguous numeric dates."),
    ("STRUCTURE", "One H1, logical headings, labels on every field and useful errors."),
]
for index, (name, copy) in enumerate(checks, start=1):
    g.canvas.setFillColor(RED)
    g.canvas.setFont("HavenSansBold", 22)
    g.canvas.drawString(MARGIN, y, f"{index:02d}")
    g.label(name, MARGIN + 48, y + 5, colour=DEEP_RED)
    y = g.paragraph(copy, y - 16, x=MARGIN + 48, width=CONTENT_W - 48, size=9.4, leading=14)
    y -= 10

# 12 Implementation
g.new_page("Implementation and custody.", section="11 Handover")
y = PAGE_H - 132
y = g.heading("WordPress foundation", y)
for item in [
    "Kadence remains the updateable parent theme.",
    "Haven child theme 0.5.0 owns tokens, patterns and placement rules.",
    "Never edit distributed Kadence or Starter Templates files.",
    "Global colours and type belong in theme.json and the child stylesheet.",
]:
    y = g.bullet(item, y)
y = g.heading("Homepage sponsor", y)
for item in [
    "Appearance > Widgets > Homepage sponsor.",
    "One logo, short statement and ordinary link.",
    "Recommended logo maximum: 260 by 64 px.",
    "The block renders only on the front page.",
]:
    y = g.bullet(item, y)
y = g.heading("File set", y)
files = [
    "haven-tabletop-kadence-0.5.0.zip",
    "HOMEPAGE-MAP.md",
    "BRAND-GUIDE.md",
    "haven-tabletop-brand-guide-v1.pdf",
]
for filename in files:
    g.canvas.setFillColor(HexColor("#E2DDD4"))
    g.canvas.roundRect(MARGIN, y - 18, CONTENT_W, 26, 4, stroke=0, fill=1)
    g.canvas.setFillColor(INK)
    g.canvas.setFont("HavenMono", 8)
    g.canvas.drawString(MARGIN + 10, y - 8, filename)
    y -= 36
y -= 10
y = g.paragraph(
    "Reference direction: the high-contrast grid, oversized grotesk typography and red-lit atmosphere were informed by "
    "Pavel Lozovyi's KONTOUR STUDIOS concept project. Haven uses its own content model, components and identity.",
    y,
    size=8.5,
    leading=13,
    colour=MID_GREY,
)

g.save()
print(OUTPUT)
