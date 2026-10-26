"""
Batch run warcry card generator for 22 warbands with custom card size (68x95mm).
"""
import sys
import os

# Add the skill scripts directory to path
skill_dir = os.path.expanduser(r"~\.claude\skills\warcry-card-generator\scripts")
sys.path.insert(0, skill_dir)

import warband_pipeline as wp

# Monkey-patch generate_pdf to use custom card dimensions
_original_generate_pdf = wp.generate_pdf

def patched_generate_pdf(cards, icons_dir, output_path, warband_name):
    """Wrapper that patches card dimensions to 68x95mm before generating."""
    # We need to redefine the function with new dimensions
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.pdfgen import canvas as cv
    from reportlab.lib.utils import ImageReader

    PAGE_W, PAGE_H = A4
    CARD_W = 68 * mm  # +4mm
    CARD_H = 95 * mm  # +6mm
    COLS = 3
    ROWS = 3
    MARGIN_X = (PAGE_W - COLS * CARD_W) / (COLS + 1)
    MARGIN_Y = (PAGE_H - ROWS * CARD_H) / (ROWS + 1)
    BI = 2.5 * mm
    BI2 = 4 * mm
    CS = 7 * mm

    def draw_corner(c, x, y, fx=False, fy=False):
        c.saveState()
        c.translate(x, y)
        if fx: c.scale(-1, 1)
        if fy: c.scale(1, -1)
        s = CS / 40.0
        c.setStrokeColorRGB(0.16, 0.16, 0.16)
        p0 = c.beginPath(); p0.moveTo(2*s,2*s); p0.curveTo(2*s,20*s,20*s,20*s,20*s,20*s)
        p0.curveTo(2*s,20*s,2*s,20*s,2*s,38*s)
        c.setLineWidth(1); c.drawPath(p0,fill=0)
        p1 = c.beginPath(); p1.moveTo(2*s,2*s); p1.lineTo(12*s,2*s); c.setLineWidth(1.4); c.drawPath(p1)
        p2 = c.beginPath(); p2.moveTo(2*s,2*s); p2.lineTo(2*s,12*s); c.drawPath(p2)
        c.setFillColorRGB(0.16,0.16,0.16); c.circle(6*s,6*s,1.5*s,fill=1,stroke=0)
        c.setLineWidth(0.7)
        p3 = c.beginPath(); p3.moveTo(8*s,8*s); p3.curveTo(14*s,14*s,20*s,14*s,20*s,14*s); c.drawPath(p3)
        p4 = c.beginPath(); p4.moveTo(8*s,8*s); p4.curveTo(14*s,14*s,14*s,20*s,14*s,20*s); c.drawPath(p4)
        c.restoreState()

    ci = BI2 + 1 * mm

    def draw_card(c, cx, cy, card):
        # White bg
        c.setFillColorRGB(1,1,1)
        c.rect(cx,cy,CARD_W,CARD_H,fill=1,stroke=0)
        c.setStrokeColorRGB(0.16,0.16,0.16); c.setLineWidth(0.5)
        c.rect(cx+BI,cy+BI,CARD_W-2*BI,CARD_H-2*BI,fill=0,stroke=1)
        c.setLineWidth(0.3)
        c.rect(cx+BI2,cy+BI2,CARD_W-2*BI2,CARD_H-2*BI2,fill=0,stroke=1)
        # Corners
        draw_corner(c,cx+ci,cy+CARD_H-ci,fy=True)
        draw_corner(c,cx+CARD_W-ci,cy+CARD_H-ci,fx=True,fy=True)
        draw_corner(c,cx+ci,cy+ci)
        draw_corner(c,cx+CARD_W-ci,cy+ci,fx=True)

        cw = CARD_W - 14*mm
        ty = cy + CARD_H - 9*mm

        # Label
        lb = "HABILETE"
        c.setFont("Helvetica", 5); c.setFillColorRGB(0.5,0.5,0.5)
        lw = c.stringWidth(lb, "Helvetica", 5)
        c.drawString(cx+(CARD_W-lw)/2, ty, lb)
        ty -= 5*mm

        # Title (auto-shrink)
        c.setFillColorRGB(0,0,0)
        ts = 9
        while ts > 5:
            tw = c.stringWidth(card["name"], "Helvetica-Bold", ts)
            if tw <= cw: break
            ts -= 0.5
        c.setFont("Helvetica-Bold", ts)
        lines = []
        if c.stringWidth(card["name"], "Helvetica-Bold", ts) > cw:
            words = card["name"].split()
            line = ""
            for w in words:
                test = (line + " " + w).strip()
                if c.stringWidth(test, "Helvetica-Bold", ts) <= cw:
                    line = test
                else:
                    if line: lines.append(line)
                    line = w
            if line: lines.append(line)
        else:
            lines = [card["name"]]
        for l in lines:
            tw = c.stringWidth(l, "Helvetica-Bold", ts)
            c.drawString(cx+(CARD_W-tw)/2, ty, l); ty -= ts*0.35 + 2*mm

        # Type
        c.setFont("Helvetica-Bold", 7)
        aw = c.stringWidth(card["type"], "Helvetica-Bold", 7)
        c.drawString(cx+(CARD_W-aw)/2, ty, card["type"]); ty -= 4*mm

        # Body text (auto-shrink, centered)
        body = card.get("body", "")
        fs = 6.5
        while fs > 5:
            blines = []
            for word in body.split():
                if not blines: blines = [word]; continue
                test = blines[-1] + " " + word
                if c.stringWidth(test, "Helvetica", fs) <= cw:
                    blines[-1] = test
                else:
                    blines.append(word)
            lh = fs * 1.25
            total_h = len(blines) * lh
            # Check: icons area = ~14mm from bottom, so body must fit between ty and icon area
            available = ty - (cy + BI2 + 14*mm)
            if total_h <= available: break
            fs -= 0.25

        c.setFont("Helvetica", fs)
        lh = fs * 1.25
        total_h = len(blines) * lh
        # Icon area bottom
        icon_bottom = cy + BI2 + 14*mm
        available = ty - icon_bottom
        sy = ty - (available - total_h) / 2 - fs
        for l in blines:
            lw = c.stringWidth(l, "Helvetica", fs)
            c.drawString(cx+(CARD_W-lw)/2, sy, l); sy -= lh

        # Divider line
        dy = icon_bottom + 2*mm
        lw2 = CARD_W*0.4
        c.setStrokeColorRGB(0.7,0.7,0.7); c.setLineWidth(0.3)
        c.line(cx+(CARD_W-lw2)/2,dy,cx+(CARD_W+lw2)/2,dy)

        # Icons
        icons = card.get("icons", [])
        if icons:
            ni = len(icons)
            isz = 10*mm if ni <= 2 else 9*mm
            gap = 2*mm
            tw2 = ni*isz+(ni-1)*gap; ix = cx+(CARD_W-tw2)/2; iy = cy+BI2+1.5*mm
            for fname in icons:
                fpath = os.path.join(icons_dir, fname)
                if os.path.exists(fpath):
                    try:
                        ir = ImageReader(fpath)
                        c.drawImage(ir, ix, iy, isz, isz, preserveAspectRatio=True, mask='auto')
                    except: pass
                ix += isz + gap

    c = cv.Canvas(output_path, pagesize=A4)
    cpp = COLS*ROWS
    for i, card in enumerate(cards):
        if i > 0 and i % cpp == 0:
            c.showPage()
        idx = i % cpp; col = idx % COLS; row = (ROWS-1)-(idx//COLS)
        cx = MARGIN_X + col*(CARD_W+MARGIN_X)
        cy = MARGIN_Y + row*(CARD_H+MARGIN_Y)
        draw_card(c, cx, cy, card)
    c.save()
    return len(cards)

# Apply the patch
wp.generate_pdf = patched_generate_pdf

# All 22 warband URLs
URLS = [
    "https://www.warcrier.net/docs/warbands/chaos/helsmiths-of-hashut",
    "https://www.warcrier.net/docs/warbands/chaos/iron-golem",
    "https://www.warcrier.net/docs/warbands/chaos/maggotkin-of-nurgle-rotbringers",
    "https://www.warcrier.net/docs/warbands/chaos/skaven",
    "https://www.warcrier.net/docs/warbands/chaos/slaves-to-darkness",
    "https://www.warcrier.net/docs/warbands/death/flesh-eater-courts",
    "https://www.warcrier.net/docs/warbands/death/nighthaunt",
    "https://www.warcrier.net/docs/warbands/death/ossiarch-bonereapers",
    "https://www.warcrier.net/docs/warbands/death/soulblight-gravelords",
    "https://www.warcrier.net/docs/warbands/destruction/ironjawz",
    "https://www.warcrier.net/docs/warbands/destruction/gloomspite-gitz",
    "https://www.warcrier.net/docs/warbands/destruction/ogor-mawtribes",
    "https://www.warcrier.net/docs/warbands/order/blacktalons",
    "https://www.warcrier.net/docs/warbands/order/kharadron-overlords",
    "https://www.warcrier.net/docs/warbands/order/seraphon",
    "https://www.warcrier.net/docs/warbands/order/stormcast-eternals-questor-soulsworn",
    "https://www.warcrier.net/docs/warbands/order/stormcast-eternals-ruination-chamber",
    "https://www.warcrier.net/docs/warbands/order/stormcast-eternals-sacrosanct-chamber",
    "https://www.warcrier.net/docs/warbands/order/stormcast-eternals-thunderstrike-stormcasts",
    "https://www.warcrier.net/docs/warbands/order/stormcast-eternals-vanguard-auxiliary-chamber",
    "https://www.warcrier.net/docs/warbands/order/stormcast-eternals-warrior-chamber",
    "https://www.warcrier.net/docs/warbands/order/fyreslayers",
]

if __name__ == "__main__":
    results = []
    errors = []
    for url in URLS:
        try:
            pdf = wp.run_pipeline(url)
            results.append(pdf)
        except Exception as e:
            errors.append((url, str(e)))
            import traceback
            traceback.print_exc()

    print(f"\n{'='*60}")
    print(f"BATCH COMPLETE: {len(results)} succeeded, {len(errors)} failed")
    if errors:
        print("Failures:")
        for url, err in errors:
            print(f"  {url}: {err}")
    print(f"{'='*60}")
