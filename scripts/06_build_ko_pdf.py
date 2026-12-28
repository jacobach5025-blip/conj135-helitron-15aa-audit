#!/usr/bin/env python3
# 업데이트: 2026-12-28 17:55 KST
"""06_build_ko_pdf.py — Claude Conjecture #135 (Erebia disa Helitron 15-aa repeat code) 국문 PDF 빌더.

ReportLab으로 publish/conj135-helitron-15aa-audit/MANUSCRIPT_KO.pdf를 만든다.
입력: results/verified_numbers.json + figures/fig1–fig3 (*.png).
폰트: reports/assets/fonts/Noto*KR*.ttf.
모든 페이지(표지 포함)에 `업데이트: {UPDATE_TS}`가 들어간다.
"""
import os
import json

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
                                CondPageBreak, Table, TableStyle, Image, KeepTogether, Flowable,
                                NextPageTemplate)

UPDATE_TS = os.environ.get("CONJ135_UPDATE_TS") or "2026-12-28 17:55 KST"
VERSION = "v1.0.0"
DATADATE = "2026-12-28"

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
CHART_DIR = os.path.join(PKG, "figures")
DATA_PATH = os.path.join(PKG, "results", "verified_numbers.json")
OUT_PDF = os.path.join(PKG, "MANUSCRIPT_KO.pdf")

for name, fn in [
    ("NotoSansKR", "NotoSansKR-Regular.ttf"),
    ("NotoSansKR-Medium", "NotoSansKR-Medium.ttf"),
    ("NotoSansKR-Bold", "NotoSansKR-Bold.ttf"),
    ("NotoSerifKR-Regular", "NotoSerifKR-Regular.ttf"),
    ("NotoSerifKR-SemiBold", "NotoSerifKR-SemiBold.ttf"),
    ("NotoSerifKR-Bold", "NotoSerifKR-Bold.ttf"),
    ("NotoSerifKR-Black", "NotoSerifKR-Black.ttf"),
]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, fn)))
addMapping("NotoSansKR", 0, 0, "NotoSansKR")
addMapping("NotoSansKR", 1, 0, "NotoSansKR-Bold")
addMapping("NotoSansKR", 0, 1, "NotoSansKR")
addMapping("NotoSansKR", 1, 1, "NotoSansKR-Bold")
addMapping("NotoSerifKR", 0, 0, "NotoSerifKR-Regular")
addMapping("NotoSerifKR", 1, 0, "NotoSerifKR-Bold")

NAVY = HexColor("#1B2A41")
NAVY_SOFT = HexColor("#2C4360")
SLATE = HexColor("#54657A")
INK = HexColor("#1F2937")
MUTED = HexColor("#6B7A8C")
LIGHT = HexColor("#8A97A8")
RULE = HexColor("#CBD3DD")
RULE_LIGHT = HexColor("#E1E6EC")
PANEL = HexColor("#F4F7FA")
GOLD = HexColor("#C8A45C")
GOLD_DARK = HexColor("#8A6A2C")
GREEN = HexColor("#2B6654")
RED_DARK = HexColor("#8E4139")
TERRA = HexColor("#B05A3C")
TERRA_DARK = HexColor("#8D452C")
TEAL = HexColor("#1F6F8B")

W, H = A4
LM = 46
RM = 46
CONTENT_W = W - LM - RM

D = json.load(open(DATA_PATH))
RM_ = D["ranges_means"]
CMP = D["comparisons"]
CL = D["clash_analysis"]
MODELS = D["models"]
DV = D["delta_vs_apo"]
RT = D["ranking_score_inversion"]
SLIP = D["pos4_contact_slip"]
BP = D["base_pairing"]
P1 = D["phase1"]
DNA = D["dna"]
PROT = D["protein"]


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def R(cond, key, fmt="{:.2f}"):
    r = RM_[cond]["ranges"].get(key)
    if r is None:
        return "—"
    return f"{fmt.format(r[0])}–{fmt.format(r[1])}"


def MN(cond, key, fmt="{:.2f}"):
    v = RM_[cond]["means"].get(key)
    return "—" if v is None else fmt.format(v)


# ------------------------------------------------------------------ styles
S = {}
S["body"] = ParagraphStyle("body", fontName="NotoSansKR", fontSize=8.35, leading=13.05,
                           textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["abstract"] = ParagraphStyle("abstract", fontName="NotoSansKR", fontSize=8.15, leading=12.7,
                               textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["kw"] = ParagraphStyle("kw", fontName="NotoSansKR", fontSize=7.55, leading=11.3,
                         textColor=NAVY_SOFT, alignment=TA_LEFT, wordWrap="CJK")
S["ref"] = ParagraphStyle("ref", fontName="NotoSansKR", fontSize=6.2, leading=8.4,
                          textColor=INK, alignment=TA_LEFT, wordWrap="CJK", leftIndent=15,
                          firstLineIndent=-15, spaceAfter=1.3)
S["caption"] = ParagraphStyle("caption", fontName="NotoSansKR", fontSize=7.2, leading=10.0,
                              textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=4)
S["note"] = ParagraphStyle("note", fontName="NotoSansKR", fontSize=6.4, leading=8.9,
                           textColor=MUTED, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=6, spaceBefore=2.5)
S["figcap"] = ParagraphStyle("figcap", fontName="NotoSansKR", fontSize=7.15, leading=10.0,
                             textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceBefore=2.5, spaceAfter=5)
S["h1"] = ParagraphStyle("H1", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h1plain"] = ParagraphStyle("H1plain", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                              textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h2"] = ParagraphStyle("H2", fontName="NotoSerifKR-Bold", fontSize=11.6, leading=15.8,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=5.5, spaceAfter=2.1, alignment=TA_LEFT,
                         keepWithNext=1)
S["cell"] = ParagraphStyle("cell", fontName="NotoSansKR", fontSize=6.9, leading=9.55,
                           textColor=INK, wordWrap="CJK", alignment=TA_LEFT)
S["cellr"] = ParagraphStyle("cellr", parent=S["cell"], alignment=2)
S["cellh"] = ParagraphStyle("cellh", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=white, wordWrap="CJK", alignment=TA_LEFT)
S["cellf"] = ParagraphStyle("cellf", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=NAVY, wordWrap="CJK", alignment=TA_LEFT)


class Rule(Flowable):
    def __init__(self, width, thickness=1.0, color=GOLD, space_before=4, space_after=6, align="left"):
        Flowable.__init__(self)
        self.width = width
        self.thickness = thickness
        self.color = color
        self.sb = space_before
        self.sa = space_after
        self.align = align
        self.height = thickness + space_before + space_after

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(self.color)
        y = self.sa
        if self.align == "left":
            x = 0
        elif self.align == "center":
            x = (CONTENT_W - self.width) / 2.0
        else:
            x = CONTENT_W - self.width
        c.rect(x, y, self.width, self.thickness, fill=1, stroke=0)
        c.restoreState()


def P(text, style="body"):
    return Paragraph(text, S[style])


def h1(num, title, need=330):
    return [CondPageBreak(need),
            Paragraph(f'<font name="NotoSansKR-Bold" size="8" color="#C8A45C">{num}</font>',
                      ParagraphStyle("h1num", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                     textColor=GOLD, spaceAfter=1)),
            Paragraph(title, S["h1"]),
            Rule(64, 2.2, NAVY, 2, 10, "left")]


def h2(text):
    return [CondPageBreak(260), Paragraph(f'<font color="#C8A45C">▍</font> {text}', S["h2"])]


def make_table(data, widths, header=True, first_bold=True, font_size=7.4, leading=10.5,
               aligns=None, zebra=True, header_bg=NAVY, top_pad=1.8, bottom_pad=1.8, pad_lr=3.6):
    rows = []
    for i, row in enumerate(data):
        rr = []
        for j, val in enumerate(row):
            if isinstance(val, Paragraph):
                rr.append(val)
                continue
            if header and i == 0:
                st = S["cellh"]
            elif j == 0 and first_bold:
                st = S["cellf"]
            elif aligns and j < len(aligns) and aligns[j] == "r":
                st = S["cellr"]
            else:
                st = S["cell"]
            st = ParagraphStyle(st.name + "_x", parent=st, fontSize=font_size, leading=leading)
            rr.append(Paragraph(str(val), st))
        rows.append(rr)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad_lr),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad_lr),
        ("TOPPADDING", (0, 0), (-1, -1), top_pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), bottom_pad),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HexColor("#DCE2E9")),
        ("LINEABOVE", (0, 0), (-1, 0), 0.9, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.9, NAVY),
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ]
    if zebra and len(rows) > 2:
        for r in range(1, len(rows)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), HexColor("#F5F7FA")))
    if header:
        cmds.append(("LINEBELOW", (0, 0), (-1, 0), 0.9, NAVY))
    t.setStyle(TableStyle(cmds))
    return t


def table_block(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 8))
    return KeepTogether(items)


def table_split(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 6))
    return items


def figure_block(num, fname, caption, width=None):
    width = width or CONTENT_W
    path = os.path.join(CHART_DIR, fname)
    img = Image(path)
    ratio = img.imageHeight / img.imageWidth
    img.drawWidth = width
    img.drawHeight = width * ratio
    img.hAlign = "CENTER"
    return KeepTogether([
        Spacer(1, 4), img,
        Paragraph(f'<font color="#1B2A41"><b>그림 {num}.</b></font>  {caption} · 파일: <code>figures/{fname}</code>', S["figcap"]),
    ])


TITLE_KO = "Claude Conjecture #135 독립 컴퓨테이션 감사 — Erebia disa Helitron 15-aa 반복 코드와 AF3 15모델"


def draw_cover(c, doc):
    c.saveState()
    c.setFillColor(HexColor("#FBFAF7"))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.rect(0, H - 10, W, 12, fill=1, stroke=0)
    c.rect(0, 0, 7, H, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.4)
    c.drawString(LM + 4, H - 70, "RESEARCH PAPER · PREPRINT", charSpace=2.0)
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 7.2)
    c.drawRightString(W - LM, H - 70, f"데이터 기준일 {DATADATE} (KST) · {VERSION} · 로컬 빌드(미투고 · DOI pending)")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, H - 84, W - LM, H - 84)

    c.setFillColor(NAVY)
    c.roundRect(LM + 4, H - 126, 500, 22, 2, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("NotoSansKR-Bold", 6.5)
    c.drawCentredString(LM + 4 + 250, H - 119.5,
                        "CLAUDE CONJECTURE #135  ·  EREBIA DISA HELITRON 15-AA REPEAT CODE  ·  AF3 3 CONDITIONS × 5 MODELS = 15  ·  TEMPLATE-FREE")

    c.setFillColor(NAVY)
    c.setFont("NotoSerifKR-Black", 22.4)
    c.drawString(LM + 2, H - 188, "Claude Conjecture #135")
    c.setFont("NotoSerifKR-Black", 18.2)
    c.drawString(LM + 2, H - 224, "독립 컴퓨테이션 감사 — Erebia disa")
    c.drawString(LM + 2, H - 256, "Helitron 15-aa 반복 코드의 AF3 15모델")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Medium", 7.0)
    c.drawString(LM + 4, H - 280,
                 "FamA_1 75 aa (5 × 15-aa units; pos4 N,H,N,H,H) × 40-bp 5′ 반복 dsDNA 2종(native · G/C 교환) + apo  —  반복 CTGACTGACTCACTGACTCA, 3번째 염기 GGCGC")
    c.setFillColor(TERRA_DARK)
    c.setFont("NotoSansKR-Medium", 6.3)
    c.drawString(LM + 4, H - 297,
                 "— “Phase 1 코드 33/33 재현 · DNA 유도 폴딩은 15/15 명확 · 그러나 native vs G/C 교환 비분리 · has_clash 모순 10/10 · ranking_score 역전”")
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.4)
    c.drawString(LM + 4, H - 314,
                 "체인 검증(15/15): A = 75-aa 단백질 · B = 40-nt DNA top · C = 40-nt DNA bottom — AF3 체인 재배치 없음 · 템플릿 0(15/15 _ma_template = 0)")
    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 332, 54, 2.4, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 352, "핵심 수치 — AF3 3조건 × 5모델 = 15모델 (전수 재계산)", charSpace=0.6)

    px, py, pw, ph = LM + 4, H - 508, W - 2 * LM - 8, 124
    c.setFillColor(white)
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.7)
    c.roundRect(px, py, pw, ph, 3, fill=1, stroke=1)
    stats = [
        ("A 단백질 Cα pLDDT", "72.4–74.5 | 74.1–75.3",
         "apo 64.7–65.4 → Δ +8.44 / +9.72\nDNA 유도 폴딩 (AA_PAE 19.6–21.4→6.9–7.3 Å)", TEAL),
        ("chain-pair ipTM / PAE A→B", "0.06–0.08 | 0.07–0.08",
         "PAE A→B 중앙값 26.6–28.4 | 26.4–28.0 Å\n31개 지표 완전분리 0 — 염기 특이 판독 비분리", SLATE),
        ("has_clash = 0.0 vs <2.0 Å", "10/10 DNA 모델 <2.0 Å",
         "143쌍 · 53쌍 <1.5 Å · 최소 0.38 Å\nnative 2–54쌍 · G/C 교환 2–10쌍", TERRA),
        ("ranking_score 역전", "apo m0 0.45 이 최고",
         "native 최고 0.40 · G/C 교환 최고 0.37\nDNA 없는 apo 모델이 전체 1위", RED_DARK),
    ]
    colw = pw / 4.0
    for i, (nm, val, sub, col) in enumerate(stats):
        cx = px + colw * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, py + 12, cx, py + ph - 12)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 5.8)
        c.drawString(cx + 7, py + ph - 20, nm)
        c.setFillColor(NAVY)
        c.setFont("NotoSerifKR-Bold", 9.2 if len(val) > 17 else 10.6)
        c.drawString(cx + 6, py + ph - 49, val)
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR", 4.4)
        for k, line in enumerate(sub.split("\n")):
            c.drawString(cx + 7, py + ph - 66 - k * 8.5, line)
        c.setFillColor(col)
        c.rect(cx + 7, py + 14, 28, 1.8, fill=1, stroke=0)

    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 588, 2.2, 44, fill=1, stroke=0)
    c.setFillColor(HexColor("#33465C"))
    c.setFont("NotoSerifKR-Regular", 7.0)
    c.drawString(LM + 18, H - 548,
                 "“정확한 주장은 ‘E. disa에서 H→G/N→C 규칙이 33/33으로 재현되고, AF3는 75-aa 배열이 dsDNA 위에서 G/C 염기와 무관하게")
    c.drawString(LM + 18, H - 561,
                 "같은 폴딩을 한다는 것까지’다. native와 G/C 교환은 31개 지표 어디에서도 분리되지 않았고(ipTM·PAE·pLDDT 겹침),")
    c.drawString(LM + 18, H - 574,
                 "canonical register는 10개 DNA 모델 중 0개에서만 재현된다. has_clash=0.0은 겹침이 없음이 아니다.”  — Ⅳ장")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 6.4)
    c.drawString(LM + 18, H - 588, "본 논문 Ⅳ장 논의 요지")

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 604, "가설 판정 한눈에", charSpace=0.6)
    vx, vy, vw, vh = LM + 4, H - 670, W - 2 * LM - 8, 56
    c.setFillColor(PANEL)
    c.setStrokeColor(RULE_LIGHT)
    c.roundRect(vx, vy, vw, vh, 2, fill=1, stroke=1)
    verdicts = [
        ("Phase 1 코드 33/33", "재현 · 상관 (인과 아님)", "5 family · 7좌표 · 33/33 (100%)\n컨센서스 VKKYQQKH 축자 0건(발산형)", GREEN),
        ("DNA 유도 폴딩", "재현 (가설, 단일 seed)", "Cα pLDDT 64.7–65.4→72.4–75.3\nAA_PAE 19.6–21.4→6.9–7.3 Å", TEAL),
        ("염기 특이 판독 / register", "미지지 (비분리)", "31지표 완전분리 0 · canonical 0/10\npos4 canonical 접촉 2/50", TERRA),
        ("has_clash=0 / ranking", "모순 · 역전 적발", "10/10 <2.0 Å (143쌍, 0.38 Å)\napo m0 0.45 > 복합체 0.40", RED_DARK),
    ]
    vw4 = vw / 4.0
    for i, (h, deg, verdict, col) in enumerate(verdicts):
        cx = vx + vw4 * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, vy + 8, cx, vy + vh - 8)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.4)
        c.drawString(cx + 8, vy + vh - 14, h)
        c.setFillColor(NAVY)
        c.setFont("NotoSansKR-Medium", 6.2)
        c.drawString(cx + 8, vy + vh - 27, deg)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 4.9)
        for k, line in enumerate(verdict.split("\n")):
            c.drawString(cx + 8, vy + 17 - k * 7.2, line)

    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, 172, W - LM, 172)
    meta = [
        ("데이터 기준일", "2026-12-28 (KST)", LM + 4),
        ("작성일", "2026-12-28", LM + 104),
        ("업데이트", UPDATE_TS, LM + 176),
        ("버전", VERSION, LM + 340),
        ("작성", "Gilboda (@gilboda1), Ph.D.", LM + 394),
    ]
    for lab, val, x in meta:
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR-Bold", 6.2)
        c.drawString(x, 152, lab)
        c.setFillColor(GOLD_DARK if lab == "업데이트" else NAVY)
        c.setFont("NotoSansKR-Bold" if lab == "업데이트" else "NotoSansKR-Medium", 6.8 if lab != "작성" else 6.0)
        c.drawString(x, 135, val)
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR-Bold", 6.6)
    c.drawString(LM + 4, 106, "문서 성격 · 자원 유형")
    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Medium", 7.2)
    c.drawString(LM + 4, 89, "로컬 프리프린트 패키지(Preprint, 미투고 · DOI pending) — 컴퓨테이션 · 동료심사 전 · 습식 실험 없음 · 작성: Gilboda (@gilboda1), Ph.D.")
    c.setFillColor(GOLD_DARK)
    c.setFont("NotoSansKR-Bold", 5.9)
    c.drawString(LM + 4, 72,
                 f"업데이트: {UPDATE_TS}  ·  버전 {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  선행 감사 0팀(검색된 공개 인덱스)  ·  local build / DOI pending")
    c.setStrokeColor(RULE_LIGHT)
    c.line(LM + 4, 56, W - LM, 56)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 5.9)
    c.drawString(LM + 4, 40,
                 "모든 수치는 scripts/01_analyze_af3_15models.py로 원시 AF3 출력에서 재계산 · AF3 출력은 Output Terms 적용 (좌표 재배포 없음)")
    c.drawRightString(W - LM, 40, "2026 © Gilboda")
    c.restoreState()


def _header_footer(c, doc):
    if doc.page == 1:
        return
    c.saveState()
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.2)
    c.drawString(LM, H - 46, "Claude Conjecture #135 독립 감사 · Erebia disa Helitron 15-aa 반복 코드 · AF3 3조건 15모델")
    c.drawRightString(W - RM, H - 46, f"PREPRINT · 업데이트 {UPDATE_TS}")
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.6)
    c.line(LM, H - 54, W - RM, H - 54)
    c.line(LM, 46, W - RM, 46)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 5.9)
    c.drawString(LM, 33,
                 f"업데이트: {UPDATE_TS}  ·  {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  로컬 패키지(미투고 · DOI pending)  ·  AF3 Terms 적용  ·  의료 조언 아님")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Bold", 7.7)
    c.drawRightString(W - RM, 32.5, f"{doc.page:02d}")
    c.restoreState()


class PaperDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                 leftMargin=LM, rightMargin=RM, topMargin=68, bottomMargin=62,
                                 title=TITLE_KO,
                                 author="Gilboda (@gilboda1), Ph.D.",
                                 subject="Claude Conjecture #135 독립 감사 — Erebia disa Helitron 15-aa repeat code, AF3 3 conditions x 5 models = 15 models",
                                 keywords="Claude Conjecture 135; Erebia disa; Helitron; 15-aa repeat; PF14214; AlphaFold 3; template-free; G/C exchange; apo",
                                 creator="Gilboda (@gilboda1), Ph.D.")
        frame_cover = Frame(LM, 56, CONTENT_W, H - 112, id="cover", leftPadding=0, rightPadding=0,
                            topPadding=0, bottomPadding=0)
        frame_body = Frame(LM, 56, CONTENT_W, H - 56 - 56, id="body", leftPadding=0, rightPadding=0,
                           topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame_cover], onPage=draw_cover),
            PageTemplate(id="body", frames=[frame_body], onPage=_header_footer),
        ])


# ------------------------------------------------------------------ content
def build_story():
    st = []
    st.append(NextPageTemplate("body"))
    st.append(Spacer(1, 1))
    st.append(PageBreak())

    # ================= abstract =================
    st.append(Paragraph('<font name="NotoSansKR-Bold" size="8" color="#8C6A2C">ABSTRACT · 초록</font>',
                        ParagraphStyle("ab_label", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                       textColor=GOLD_DARK, spaceAfter=2)))
    st.append(Paragraph("초록", S["h1plain"]))
    st.append(Rule(64, 2.2, NAVY, 2, 9, "left"))
    st.append(P(
        "<b>배경.</b> Claude Conjecture #135(버전 2, 2026-12-17T16:20:17Z; <code>conjectures.claude.com/genome-gazing/135</code>; "
        "<code>content_sha256 9bfca3e5…c69c95</code>; status conjecture/Open)는 «일부 곤충 Helitron transposase가 15-aa 반복 단위의 "
        "네 번째 잔기(His/Asn)와 4-bp 반복의 세 번째 염기(G/C) 사이의 모듈러 코드로 자기 transposon의 5′ 말단을 읽을 수 있다»고 제안한다"
        "(His→G, Asn→C; unit position 7이 Thr인 Asn은 G로 간주; 마지막 unit을 첫 repeat에 정렬)[1]. 이 감사는 1단계(공개 기록 재검증)와 "
        "2단계(AlphaFold Server v3로 <i>Erebia disa</i> 대표 family FamA_1의 75-aa 반복 배열을 자기 5′ 반복 dsDNA 2종 및 apo와 비교)로 나뉜다.", "abstract"))
    st.append(P(
        f"<b>Phase 1.</b> <i>E. disa</i> GCA_964271725.1(584.06 Mb, 주석 0)에서 6-frame ORF 330,957개, Pfam PF14214 "
        f"<i>Helitron_like_N</i> hmmsearch 81 hit, 15-aa 배열 보유 ORF 14개를 회수했다. 5 family·7좌표에서 같은 좌표계의 5′ 4-bp 반복 배열을 "
        f"실측하고 규칙(마지막 unit ↔ 첫 repeat)을 적용해 <b>{P1['matched_positions']}/{P1['total_units']}({100 * P1['match_rate']:.0f}%) 일치</b>를 "
        f"재유도했다 — 대표 FamA_1: units `PQSNRKAVQQYTAAH` … `PQVHRECVSRYSKTH`(pos4 N,H,N,H,H) ↔ 반복 `CTGACTGACTCACTGACTCA`(3번째 염기 G,G,C,G,C). "
        f"원문 컨센서스 코어 `VKKYQQKH`는 축자 0건(완화 6-frame 정규식 <i>E. disa</i> 35 / <i>Bupalus piniaria</i> 31 hit, ≥9/15 0건; "
        f"<i>B. piniaria</i> 반복 일치는 부분 7/10으로 미확인 표시). 검색한 공개 인덱스에서 선행 독립 감사는 <b>0팀</b>(범위 한정, 우선권 주장 아님). "
        f"템플릿 순환성 없음: <i>E. disa</i> UniProt 0·AFDB 0; PDB Helitron transposase는 7LCC 하나(110–1495만 모델, N-말단 1–109 미해상); "
        f"STPR/FMBP-1(5D23·5D2Q·5D2S)은 23-aa 반복의 모양(shape) 판독 선례로 서열 비상동.", "abstract"))
    st.append(P(
        f"<b>Phase 2 (3조건 × 5모델 = 15모델, 전부 템플릿-프리; 조건당 seed 1개).</b> (1) <b>DNA 유도 폴딩:</b> 단백질 Cα pLDDT가 apo "
        f"{R('apo', 'plddt_protein_CA')}에서 native {R('native', 'plddt_protein_CA')}(Δ {DV['plddt_protein_CA']['native']:+.2f}), "
        f"G/C 교환 {R('gcex', 'plddt_protein_CA')}(Δ {DV['plddt_protein_CA']['gcex']:+.2f})로 올랐고, 단백질 내 PAE 중앙값은 "
        f"{R('apo', 'pae_median_AA', '{:.1f}')} Å에서 {R('native', 'pae_median_AA', '{:.1f}')} / {R('gcex', 'pae_median_AA', '{:.1f}')} Å로 내려갔다"
        f"(Δ {DV['pae_median_AA']['native']:+.2f} / {DV['pae_median_AA']['gcex']:+.2f} Å). pTM {R('apo', 'ptm')} → {R('native', 'ptm')} / {R('gcex', 'ptm')}. "
        f"네 지표 모두 apo 대비 5-vs-5 완전 분리. (2) <b>염기 특이 판독 없음:</b> native와 G/C 교환은 분리되지 않는다 — chain-pair ipTM A–B/A–C "
        f"{R('native', 'pair_iptm_A_B')} vs {R('gcex', 'pair_iptm_A_B')}; PAE A→B 중앙값 {R('native', 'pae_median_A_to_B', '{:.1f}')} vs "
        f"{R('gcex', 'pae_median_A_to_B', '{:.1f}')} Å; <b>비교한 31개 지표 중 완전 분리는 0개</b>, G/C 교환의 Cα pLDDT 평균이 오히려 약간 높다"
        f"({MN('gcex', 'plddt_protein_CA')} vs {MN('native', 'plddt_protein_CA')}; native 우세 2/25 교차쌍). pos4 접촉 미끄러짐 지도에서 canonical "
        f"register(잔기 4↔top 29, 19↔25, 34↔21, 49↔17, 64↔13)는 <b>DNA 모델 0/10</b>에서만 재현되고, canonical 3번째 염기 위치 접촉(<4 Å)은 "
        f"{SLIP['totals']['n_canonical_contact']}/50, top-strand 기준 코드 일치는 {SLIP['totals']['n_code_match_top_strand']}/50이다. "
        f"(3) <b><code>has_clash = 0.0</code> 모순:</b> 15/15 모델이 0.0인데 10/10 DNA 모델에 단백질–DNA 중원자 <2.0 Å 쌍이 있다"
        f"({CL['total_sub2_pairs']}쌍; {CL['total_sub15_pairs']}쌍 <1.5 Å; 최소 0.38 Å; native 2–54쌍, G/C 교환 2–10쌍). "
        f"(4) <b><code>ranking_score</code> 역전:</b> DNA 없는 apo m0(0.45)가 모든 DNA 복합체(native 최고 0.40, G/C 교환 최고 0.37)보다 높다.", "abstract"))
    st.append(P(
        "<b>결론.</b> 정확한 주장은 «<i>E. disa</i>에서 서열 규칙 H→G/N→C가 33/33으로 재현되며(상관이며 인과 증명 아님), AF3 75-aa 단편은 "
        "dsDNA 존재에 의해 Cα pLDDT +8.4~+9.7·단백질 내 PAE −13.6 Å의 유도 폴딩을 보이지만 <b>세 번째 염기 종류와 무관</b>하게 접히고, "
        "염기 특이 판독이나 canonical register는 이 단편·단일 seed 설계에서 검출되지 않는다»까지다. 습식 실험 없음, 동료심사 전. "
        "미실행 대조 3종(reversed, unit-swap, H↔N mutant)과 전장 transposase는 범위 밖임을 명시한다.", "abstract"))
    st.append(Spacer(1, 2))
    st.append(P(
        "<b>키워드:</b> Claude Conjecture #135 · <i>Erebia disa</i> · Helitron transposase · 15-aa 반복 단위 · PF14214 · 4-bp 반복 · "
        "H→G/N→C 코드 · AlphaFold 3 · AlphaFold Server · 템플릿-프리 · G/C 교환 대조 · apo 기저 · 구조 감사", "kw"))
    st.append(Spacer(1, 8))

    docinfo = [
        ["항목", "값"],
        ["제목", "Claude Conjecture #135 독립 컴퓨테이션 감사 — Erebia disa Helitron 15-aa 반복 코드와 AF3 15모델: native · G/C 교환 dsDNA vs apo (template-free)"],
        ["저자 · ORCID", "Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561"],
        ["버전 · 자원 유형", f"{VERSION} · <b>프리프린트(Preprint)</b> — 컴퓨테이션 기반, 동료심사 전, 습식 실험 없음 · 로컬 git 저장소 <code>publish/conj135-helitron-15aa-audit/</code>"],
        ["상태 · DOI", "로컬 preprint 빌드 — 단일 로컬 커밋; <b>외부 push·Release·Zenodo·DOI 없음</b> (local build / DOI pending). 동반 방법론 프리프린트: DOI 10.5281/zenodo.25705162 (참조 문헌 [2])"],
        ["<b>업데이트</b>", f"<b>업데이트: {UPDATE_TS}</b>"],
        ["데이터 기준일", "2026-12-28 (KST): Phase 1 공개 스냅샷(16:55 KST) + AF3 3작업 출력 저장(17:19–17:36 KST)"],
        ["난제", "Claude Conjecture <b>#135</b> · 버전 2 (2026-12-17T16:20:17Z) · <b>conjecture (Open)</b> · <code>content_sha256 9bfca3e5…c69c95</code> · 관련 133, 23, 21, 51"],
        ["대표 단백질", "FamA_1 75-aa unit array (5 × 15 aa; <i>E. disa</i> GCA_964271725.1; ORF <code>OZ186320.1|-|2|5650704|5651738</code>, 1034 aa; array aa 428–502) · pos4 잔기 4 N, 19 H, 34 N, 49 H, 64 H · 코드 예측 3번째 염기(5′→3′) GGCGC"],
        ["대표 DNA", "40-bp dsDNA: 5′ flank <code>GCTGCTCGTG</code> + 20-nt 반복 + 3′ flank <code>TTGATCACCT</code> — native 반복 <code>CTGACTGACTCACTGACTCA</code>(3번째 GGCGC) · G/C 교환 반복 <code>CTCACTCACTGACTCACTGA</code>(3번째 CCGCG) · bottom = reverse complement"],
        ["AF3 입력", "제출 3작업 JSON(v3, dialect <code>alphafoldserver</code>, 전부 <code>useStructureTemplate: false</code>): native(<b>135001</b>), G/C 교환(<b>135002</b>), apo(<b>135006</b>) — 각 5모델 = <b>15모델</b>. 미실행 3종: reversed 135003, unit-swap 135004, H↔N mutant 135005(<code>inputs/not_executed/</code>)"],
        ["템플릿", "<b>3개 출력 폴더 모두 <code>templates/</code> 없음; 15/15 mmCIF에서 <code>_ma_template</code> 행 0</b>"],
        ["체인 귀속 (모델별 검증)", "<b>A = 75-aa 단백질 · B = 40-nt DNA top · C = 40-nt DNA bottom</b>(DNA 작업) — 제출 순서 그대로, <b>AF3 체인 재배치 없음</b>; 40/40 Watson–Crick 염기쌍 형성"],
        ["라이선스", "문서·표·그림·스크립트·파생 데이터 CC BY 4.0 (<code>LICENSE</code>, <code>LICENSE-DATA</code>) · AF3 파생 지표는 AlphaFold Server Output Terms of Use(<code>terms_of_use.md</code>)"],
        ["정직성 고지", "검색된 공개 인덱스에서 #135 선행 감사 0팀(우선권 주장 아님); 습식 실험 없음; 단일 seed(의사반복); 31지표 완전분리 0; canonical register 0/10; <code>has_clash = 0.0</code>은 겹침 없음이 아님(10/10 DNA 모델 &lt;2.0 Å); ranking_score apo 우선; 미실행 대조 3종; 원문 전 게놈 통계 미재현"],
    ]
    st.append(table_block(1, "문서 정보", make_table(docinfo, [82, 421], font_size=6.8, leading=9.0)))

    verhist = [
        ["버전", "작성일 · 업데이트", "내용"],
        ["<b>v1.0.0</b>", f"2026-12-28<br/><b>업데이트: {UPDATE_TS}</b>",
         "초기 빌드(로컬 전용 패키지, <code>publish/conj135-helitron-15aa-audit/</code>; 미투고 · DOI pending). "
         "Phase 1 재검증 스냅샷(<i>E. disa</i> GCA_964271725.1; 330,957 ORF → 81 PF14214 hit → 14 배열 ORF → 5 family·7좌표 33/33; 선행 감사 0팀). "
         "<b>AF3 3조건 × 5모델 = 15모델</b>(native 135001; G/C 교환 135002; apo 135006) — 전부 <code>useStructureTemplate: false</code>, "
         "<code>_ma_template</code> 0행; 출력 mmCIF·토큰 수로 체인 귀속 확인. 미실행 입력 3종은 NOT EXECUTED 표시. "
         "전 지표 원시 출력에서 재계산 → <code>results/verified_numbers.json</code> (+ CSV 3종). 그림 1–3(300 dpi PNG+PDF), 15모델 전체 표(부록 A), 주장별 판정표(부록 B), 용어(부록 C), 국문 PDF."],
        ["—", f"<b>{UPDATE_TS}</b>",
         "문서 최종 업데이트 시각 — 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·본 버전 이력에 동일 기재. ORCID 0009-0007-7658-6561; AF3 3조건(15모델) 실행 명시."],
    ]
    st.append(table_block(2, "버전 이력", make_table(verhist, [40, 102, 361], font_size=6.8, leading=9.0)))

    # ================= Ⅰ. 서론 =================
    st.extend(h1("Ⅰ", "서론"))
    st.extend(h2("1.1 난제 #135와 원문이 주장하는 것"))
    st.append(P(
        "Claude Conjecture #135(Anthropic, 버전 2, 2026-12-17T16:20:17Z; <code>conjectures.claude.com/genome-gazing/135</code>; "
        "status conjecture/Open; <code>content_sha256 9bfca3e5d8f76bd7e9775f4d219f36831129a93ce93dbd75be4f350d96c69c95</code>, 32,442 B)는 "
        "«일부 곤충 Helitron transposase가 transposon 5′ 말단을 모듈러 코드로 인식할 수 있다»고 적는다[1]. 15-aa 반복 단위의 컨센서스는 "
        "<code>PEV[H/N]RAAVKKYQQKH</code>이며, 마지막 unit을 첫 4-bp repeat에 정렬했을 때 네 번째 잔기 His가 세 번째 염기 G로, Asn이 C로 "
        "대응한다(unit position 7이 Thr인 Asn은 G로 간주). 원문은 홀드아웃 156 family 중 90 예측(셔플 21, 역순 17), 2026 어셈블리 79 family 중 52, "
        "길이 일치 109 family 중 70, 종간 쌍 107쌍 중 88 같은 방향, 전체 유전체 1,075 intact copy 중 55% 일치 등을 보고했고, ESMFold2로 "
        "자연 배열 10개를 역순·G/C 교환 대조와 함께 모델링했다고 적으나 결과 수치는 보고하지 않았다[1].", "body"))
    st.extend(h2("1.2 이 감사의 범위 — 무엇을 주장하고 무엇을 주장하지 않는가"))
    st.append(P(
        "이 감사는 2단계다. <b>Phase 1</b>은 공개 기록을 게놈 서열에서 독립 재검증하고(선행 감사·템플릿 순환성 포함), <b>Phase 2</b>는 "
        "AlphaFold Server v3로 <i>E. disa</i> 대표 family FamA_1의 75-aa 반복 배열을 (N) 자기 5′ 반복 dsDNA, (G) 같은 조성·구조의 "
        "G/C 교환 dsDNA(모든 반복의 세 번째 염기 반전), (A) DNA 없는 apo와 비교한다. 원문의 전 게놈 통계는 재계산하지 않았고, 한 대표 "
        "좌표의 구조 검증만 수행했다. Phase 1이 준비한 대조 3종(역순 배열, unit-swap, H↔N 치환)은 실행하지 않았으며 <code>inputs/not_executed/</code>에 "
        "NOT EXECUTED로 표시해 두었다.", "body"))
    st.append(P(
        "<b>주장하는 것:</b> (i) 서열 수준 H→G/N→C 규칙이 <i>E. disa</i> 7좌표에서 33/33으로 성립한다; (ii) AF3에서 native와 G/C 교환 dsDNA가 "
        "세 번째 염기 종류와 무관하게 같은 폴딩·같은 신뢰도로 모델링된다; (iii) <code>has_clash = 0.0</code>이 10/10 DNA 모델의 2.0 Å 미만 겹침을 "
        "가린다; (iv) AF3 <code>ranking_score</code>가 DNA 없는 apo 모델을 1위로 채점한다. <b>주장하지 않는 것:</b> 코드의 반증, 33/33 상관의 인과성, "
        "염기 특이적 결합, 습식 결합, 우선권.", "body"))

    # ================= Ⅱ. Phase 1 =================
    st.extend(h1("Ⅱ", "Phase 1 — 공개 기록 재검증 (2026-12-28)"))
    st.extend(h2("2.1 선행 독립 감사 — 0 (범위 한정)"))
    t_prior = [
        ["소스", "쿼리 / 범위", "결과"],
        ["DataCite", "6쿼리(`\"Claude Conjecture 135\"`, `\"genome-gazing/135\"` 등)", "전부 0 (스윕 97건 중 #135/Helitron 0)"],
        ["Zenodo API", "`\"Claude Conjecture 135\"`", "0"],
        ["GitHub", "`claude conjecture` repo 127개 + `genome-gazing` 9개 전수", "0 · issues 0 · code 검색 401(미인증, 미확인)"],
        ["Europe PMC", "3쿼리", "0 (리뷰 PPR1400184 1건은 감사 아님)"],
        ["Crossref", "쿼리", "0 (Helraiser/7LCC 배경논문뿐)"],
        ["OpenAlex", "q1 HTTP 200 total 0; q2–q4 HTTP 429", "0 / 429 기록만"],
        ["웹 검색", "2회 쿼리", "0 (그랜트 미러·LessWrong Elo 언급만)"],
    ]
    st.extend(table_split(3, "선행 독립 감사 라이브 확인 (2026-12-28 16:20–16:45 KST)", make_table(t_prior, [52, 215, 236], font_size=6.4, leading=8.6)))
    st.append(P("판정: 검색한 공개 인덱스 범위에서 선행 전담 감사 <b>0건</b>(우선권 주장 아님). GitHub code 검색은 미인증 401로 미확인, OpenAlex q2–q4는 HTTP 429로 기록만 남겼다.", "body"))

    st.extend(h2("2.2 게놈 서열 회수 — E. disa GCA_964271725.1"))
    t_funnel = [
        ["단계", "값"],
        ["게놈", "<i>Erebia disa</i> GCA_964271725.1 · 584.06 Mb · 46 서열 · 주석 없음"],
        ["6-frame ORF (≥100 aa)", "330,957"],
        ["Pfam PF14214(<i>Helitron_like_N</i>) hmmsearch hit (E ≤ 1e-3)", "81"],
        ["15-aa period-15 배열 보유 ORF", "14"],
        ["5′ 4-bp 반복 배열까지 짝지어진 좌표 (5 family)", "7"],
        ["단위 ↔ 반복 일치", f"<b>{P1['matched_positions']}/{P1['total_units']} ({100 * P1['match_rate']:.0f}%)</b>"],
    ]
    st.extend(table_split(4, "Phase 1 게놈 스캔 퍼널 (<i>E. disa</i>)", make_table(t_funnel, [280, 223], font_size=6.6, leading=8.8)))
    st.append(P(
        "원문 컨센서스 코어 <code>VKKYQQKH</code>(<code>PEV[H/N]RAAVKKYQQKH</code>)는 <i>E. disa</i>·<i>B. piniaria</i>에서 축자 일치 0건이다"
        "(코돈 변성 정규식 0 hit; 완화 6-frame 정규식 <code>[VILM][RK][RK][YF][QE][QE][RK][HKRN]</code>으로 <i>E. disa</i> 35·<i>B. piniaria</i> 31 "
        "무작위 수준 hit, ≥9/15 0건). <i>E. disa</i>의 unit은 발산형이다(예 <code>PQSNRKAVQQYTAAH</code>, <code>PQVHQEAVQRYTVTH</code>). "
        "<i>B. piniaria</i>(GCA_977969895.1; ORF 385,375 · PF14214 45 hit · 배열 ORF 18개)의 unit은 컨센서스에 더 가깝지만"
        "(<code>PEVHRESVKKYTSSK</code> 등) 이번 패스의 반복 배열 일치는 부분(대표 7/10)이라 <b>[미확인]</b>으로 표기한다.", "body"))

    st.extend(h2("2.3 33/33 H→G / N→C 코드 매트릭스"))
    tmat = [["Family", "ORF (chrom|strand|frame|aa0|aa1)", "ORF aa", "units", "pos4 (N→C)", "예측 3′ (5′→3′)", "관측 3′ (5′→3′)", "일치"]]
    for f in P1["families"]:
        tmat.append([f"<b>{f['id']}</b>", f"<code>{esc(f['orf'])}</code>", str(f["orf_len_aa"]), str(f["n_units"]),
                     f["pos4_NtoC"], f"<b>{f['predicted_3rd_5to3']}</b>", f"<b>{f['observed_3rd_5to3']}</b>", f"<b>{f['match']}</b>"])
    tmat.append(["<b>합계</b>", "", "", f"<b>{P1['total_units']}</b>", "", "", "", f"<b>{P1['matched_positions']}/{P1['total_units']} (100%)</b>"])
    st.extend(table_split(5, "Phase 1 코드 매트릭스 — 5 family / 7좌표, 33/33 일치 (스냅샷에서 본 스크립트로 재유도)",
                          make_table(tmat, [42, 128, 33, 26, 46, 48, 48, 53], font_size=5.8, leading=7.8)))
    st.append(P(
        f"대표 FamA_1(AF3 입력; ORF <code>OZ186320.1|-|2|5650704|5651738</code>, 1034 aa; array aa 428–502; + strand 좌표 2,201,111–2,201,131):<br/>"
        f"• 단백질 75 aa: <code>{PROT['sequence']}</code><br/>"
        f"• units(N→C): U1 <code>{PROT['units'][0]}</code> · U2 <code>{PROT['units'][1]}</code> · U3 <code>{PROT['units'][2]}</code> · "
        f"U4 <code>{PROT['units'][3]}</code> · U5 <code>{PROT['units'][4]}</code><br/>"
        f"• 반복 배열(top 5′→3′): 5′ flank <code>{DNA['native']['flank5']}</code> + <code>{DNA['native']['repeat']}</code> + 3′ flank "
        f"<code>{DNA['native']['flank3']}</code>; 세 번째 염기(top 13, 17, 21, 25, 29) = <b>{DNA['native']['third_bases_5to3']}</b><br/>"
        f"• G/C 교환 반복: <code>{DNA['gcex']['repeat']}</code>(세 번째 염기 <b>{DNA['gcex']['third_bases_5to3']}</b>) — 조성·flank·길이 동일.", "body"))
    st.append(P(
        "<b>Phase 1의 자기반증.</b> (i) 표본은 <i>E. disa</i> 1종(<i>B. piniaria</i>는 부분)이며 원문의 전 게놈 통계(90/156 등)는 재계산하지 않았다. "
        "(ii) exon-less/exon-bearing 구분 없이 완전 intact ORF만 사용했다. (iii) repeat 수 = unit 수인 경우만 일치로 세었다(원문은 repeat = unit + 1까지 허용). "
        "(iv) 33/33 일치의 단순 우연 확률은 2^-33 수준이지만, 반복 배열과 단위가 같은 계통에서 공동유전(coinheritance)될 수 있어 "
        "<b>단백질–DNA 인식의 증거가 아니다</b>(원문도 같은 한계 명시).", "body"))

    st.extend(h2("2.4 템플릿 순환성 — 없음"))
    t_tc = [
        ["항목", "상태"],
        ["UniProt <i>E. disa</i> (taxon 1664817)", "<b>0 entries</b> → 이 서열에 대한 AFDB 모델 없음"],
        ["PDB 'Helitron transposase'", "<b>7LCC</b> 하나(박쥐 Helraiser + LTS, cryo-EM 3.66 Å) — 모델 잔기 <b>110–1495</b>, N-말단 <b>1–109 미해상</b>(STPR-유사 영역)"],
        ["STPR/FMBP-1 선례", "<b>5D23</b>(1.95 Å, 13-bp) · <b>5D2Q</b>(2.40 Å, 20-bp) · <b>5D2S</b>(2.20 Å, 18-bp): 23-aa 반복(2-aa linker + 21-aa helix), 반복당 4 bp, 주로 major groove를 따라 <b>모양(shape)</b> 판독; 15-aa unit과 서열 비상동"],
        ["판정", "템플릿 순환성 없음(AF3 <code>useStructureTemplate: false</code>; <code>templates/</code> 0개; 15/15 mmCIF <code>_ma_template</code> 0행)"],
    ]
    st.extend(table_split(6, "템플릿 순환성·도메인 상태", make_table(t_tc, [92, 411], font_size=6.3, leading=8.4)))
    st.append(P(
        "STPR 선례에서 얻는 경고: all-alpha 반복 배열은 염기 종류와 무관하게 <b>모양만으로</b> dsDNA의 major groove에 앉을 수 있다. "
        "그래서 이 감사는 native dsDNA 외에 조성·구조가 같고 세 번째 염기만 반전한 G/C 교환 DNA 대조와 apo 기저를 함께 설계했다.", "body"))

    st.extend(h2("2.5 AF3 입력 설계 — 6종 생성, 3종 실행·3종 미실행"))
    t_in = [
        ["키", "seed", "파일", "토큰", "설계", "상태"],
        ["<b>N</b>", "135001", "<code>af3_135_native_array_native_dsDNA.json</code>", "155", "FamA_1 75 aa + native dsDNA(3번째 GGCGC = 코드)", "<b>실행</b> (<code>af3_native_native/</code>)"],
        ["<b>G</b>", "135002", "<code>af3_135_native_array_GCexchanged_dsDNA.json</code>", "155", "FamA_1 75 aa + G/C 교환 dsDNA(3번째 CCGCG ≠ 코드)", "<b>실행</b> (<code>af3_native_GCexchanged/</code>)"],
        ["<b>A</b>", "135006", "<code>af3_135_native_array_apo.json</code>", "75", "FamA_1 75 aa 단독(apo)", "<b>실행</b> (<code>af3_native_apo/</code>)"],
        ["—", "135003", "<code>not_executed/af3_135_reversed_array_native_dsDNA.json</code>", "155", "배열 역순(U5→U1) + native dsDNA", "<b>미실행</b>"],
        ["—", "135004", "<code>not_executed/af3_135_unitswap_array_native_dsDNA.json</code>", "155", "unit-swap [U2,U1,U4,U3,U5] + native dsDNA", "<b>미실행</b>"],
        ["—", "135005", "<code>not_executed/af3_135_HNmutant_array_native_dsDNA.json</code>", "155", "H↔N 치환 배열 + native dsDNA", "<b>미실행</b>"],
    ]
    st.extend(table_split(7, "AF3 v3 입력 6종 — 실행 3종(155/155/75 tokens)과 미실행 3종",
                          make_table(t_in, [18, 32, 150, 26, 142, 135], font_size=5.8, leading=7.7)))
    st.append(P(
        "공통 형식: top-level 1-element list · <code>dialect: alphafoldserver</code> · <code>version 3</code> · <code>modelSeeds</code> 문자열 1개 · "
        "모든 proteinChain <code>useStructureTemplate: false</code> · name/stem <code>[A-Za-z0-9_]+</code> · DNA 두 체인은 reverse complement. "
        "Phase 1 입력 검증 6/6 유효, 오류 0(<code>data/phase1/inputs_validation.json</code>).", "body"))
    st.append(Spacer(1, 4))

    # ================= Ⅲ. Phase 2 =================
    st.extend(h1("Ⅲ", "Phase 2 — AF3 3조건 × 5모델 = 15모델 (전부 템플릿-프리)"))
    st.extend(h2("3.1 체인 검증 · 템플릿-프리 · DNA 이중가닥"))
    st.append(P(
        "모든 모델은 출력 mmCIF와 full-data JSON에서 검증했다(입력 순서를 가정하지 않음): <b>chain A</b> Cα 서열 = 75-aa FamA_1 배열(75), "
        "<b>chain B</b> P 서열 = 40-nt DNA top, <b>chain C</b> P 서열 = 40-nt DNA bottom(DNA 작업); 토큰 수 A=75, B=40, C=40(DNA 작업)/A=75(apo); "
        "원자 수 A=628(15/15). 출력 체인 순서는 3개 작업 모두 제출 순서와 같다(<b>AF3 체인 재배치 없음</b>). "
        "템플릿-프리: 작업 요청 3/3 <code>useStructureTemplate: false</code>, <code>templates/</code> 디렉터리 0개, <b>15/15 mmCIF에서 <code>_ma_template</code> 행 0</b>. "
        f"DNA 이중가닥 무결성: 10/10 DNA 모델에서 40/40 Watson–Crick 염기쌍 형성(염기 최소 거리 {BP['native']['mean_min_base_dist_range']} Å native, "
        f"{BP['gcex']['mean_min_base_dist_range']} Å G/C 교환), B–C chain-pair ipTM {R('native', 'pair_iptm_B_C')} / {R('gcex', 'pair_iptm_B_C')}, "
        f"PAE 최소 B→C {R('native', 'pae_min_B_to_C')} / {R('gcex', 'pae_min_B_to_C')} Å.", "body"))

    st.extend(h2("3.2 DNA 유도 폴딩 (apo → +DNA)"))
    t_fold = [
        ["지표 (5모델 범위)", "N native dsDNA", "G G/C 교환 dsDNA", "A apo", "Δ vs apo (N / G)", "apo 대비 분리"],
    ]
    sep_pair = CMP["native_vs_apo"]
    sep_pair_g = CMP["gcex_vs_apo"]
    rows_def = [
        ("plddt_protein_CA", "단백질 Cα pLDDT", "{:.2f}", f"{DV['plddt_protein_CA']['native']:+.2f} / {DV['plddt_protein_CA']['gcex']:+.2f}"),
        ("plddt_protein_all", "단백질 all-atom pLDDT", "{:.2f}", f"{DV['plddt_protein_all']['native']:+.2f} / {DV['plddt_protein_all']['gcex']:+.2f}"),
        ("pae_median_AA", "단백질 내 PAE 중앙값 (Å)", "{:.1f}", f"{DV['pae_median_AA']['native']:+.2f} / {DV['pae_median_AA']['gcex']:+.2f} Å"),
        ("ptm", "pTM", "{:.2f}", f"{DV['ptm']['native']:+.3f} / {DV['ptm']['gcex']:+.3f}"),
        ("ranking_score", "ranking_score", "{:.2f}", f"{DV['ranking_score']['native']:+.3f} / {DV['ranking_score']['gcex']:+.3f}"),
    ]
    for key, lab, fmt, dv in rows_def:
        both = sep_pair[key]["complete_separation"] and sep_pair_g[key]["complete_separation"]
        sep = "예 5-vs-5" if both else "아니오(겹침; apo m0 0.45)"
        if key == "plddt_protein_CA":
            t_fold.append([f"<b>{lab}</b>", f"<b>{R('native', key, fmt)}</b>", f"<b>{R('gcex', key, fmt)}</b>", f"<b>{R('apo', key, fmt)}</b>", f"<b>{dv}</b>", sep])
        elif key == "pae_median_AA":
            t_fold.append([f"<b>{lab}</b>", f"<b>{R('native', key, fmt)}</b>", f"<b>{R('gcex', key, fmt)}</b>", f"<b>{R('apo', key, fmt)}</b>", f"<b>{dv}</b>", sep])
        elif key == "ptm":
            t_fold.append([f"<b>{lab}</b>", f"<b>{R('native', key, fmt)}</b>", f"<b>{R('gcex', key, fmt)}</b>", f"<b>{R('apo', key, fmt)}</b>", f"<b>{dv}</b>", sep])
        else:
            t_fold.append([lab, R('native', key, fmt), R('gcex', key, fmt), R('apo', key, fmt), dv, sep])
    st.extend(table_split(8, "apo 대비 DNA 유도 폴딩 — 조건별 5모델 범위와 Δ",
                          make_table(t_fold, [88, 66, 66, 62, 78, 143], font_size=6.1, leading=8.2)))
    st.append(P(
        f"두 dsDNA 조건 모두 5/5 모델에서 apo 대비 배열을 접는다(Cα pLDDT +{DV['plddt_protein_CA']['native']:.2f} / +{DV['plddt_protein_CA']['gcex']:.2f}; "
        f"PAE 중앙값 {DV['pae_median_AA']['native']:+.2f} / {DV['pae_median_AA']['gcex']:+.2f} Å; pTM +{DV['ptm']['native']:.3f} / +{DV['ptm']['gcex']:.3f}). "
        "완전 5-vs-5 분리는 pLDDT(Cα/all)·PAE 중앙값·pTM에서 성립한다(교환가능성 가정 시 정확 순열확률 단측 1/252). 조건당 seed가 하나라 "
        "5모델은 의사반복이며 기술적 기술(descriptive)로만 읽는다.", "body"))

    st.extend(h2("3.3 native vs G/C 교환 — 염기 특이 판독 비분리"))
    t_cmp = [["지표 (5모델 범위)", "N native dsDNA", "G G/C 교환 dsDNA", "N > G (25 교차쌍)"]]
    for key, lab, fmt in [
        ("pair_iptm_A_B", "chain-pair ipTM A–B (단백질–top)", "{:.2f}"),
        ("pair_iptm_A_C", "chain-pair ipTM A–C (단백질–bottom)", "{:.2f}"),
        ("pair_iptm_B_C", "chain-pair ipTM B–C (DNA 두 가닥)", "{:.2f}"),
        ("pae_min_A_to_B", "PAE 최소 A→B (Å)", "{:.1f}"),
        ("pae_median_A_to_B", "PAE 중앙값 A→B (Å)", "{:.1f}"),
        ("pae_min_A_to_C", "PAE 최소 A→C (Å)", "{:.1f}"),
        ("pae_median_A_to_C", "PAE 중앙값 A→C (Å)", "{:.1f}"),
        ("plddt_protein_CA", "단백질 Cα pLDDT", "{:.2f}"),
        ("plddt_protein_all", "단백질 all-atom pLDDT", "{:.2f}"),
        ("plddt_dna_all", "DNA all-atom pLDDT", "{:.2f}"),
        ("contacts_lt4", "단백질–DNA 원자쌍 &lt;4.0 Å", "{:.0f}"),
        ("contacts_lt2", "단백질–DNA 원자쌍 &lt;2.0 Å", "{:.0f}"),
        ("min_prot_dna_dist", "최소 단백질–DNA 거리 (Å)", "{:.2f}"),
        ("n_contact_res", "접촉 잔기 &lt;4.0 Å", "{:.0f}"),
        ("n_contact_top_repeat", "접촉 반복배열 뉴클레오타이드(top 11–30)", "{:.0f}"),
        ("n_pos4_canonical_contact", "pos4 canonical 3번째 염기 접촉 (<4 Å)", "{:.0f}"),
    ]:
        c = CMP["native_vs_gcex"][key]
        t_cmp.append([lab, R('native', key, fmt), R('gcex', key, fmt), f"{c['n_cross_pairs_a_gt_b']}/25"])
    st.extend(table_split(9, "native vs G/C 교환 — 비교한 31개 지표 중 완전 5-vs-5 분리 0개",
                          make_table(t_cmp, [180, 95, 95, 83], font_size=6.1, leading=8.2)))
    st.append(P(
        f"모든 범위가 겹친다. G/C 교환 DNA는 native 이상으로 잘 결합·폴딩한다(평균 Cα pLDDT {MN('gcex', 'plddt_protein_CA')} vs {MN('native', 'plddt_protein_CA')}; "
        f"native 우세 2/25 교차쌍; 접촉 &lt;4 Å 평균 {MN('native', 'contacts_lt4', '{:.1f}')} vs {MN('gcex', 'contacts_lt4', '{:.1f}')}). "
        "단백질–DNA chain-pair ipTM은 두 조건 모두 0.06–0.08로 낮고 반올림 안에서 같으며, DNA 이중가닥 자체는 B–C ipTM 0.31–0.36으로 높다.", "body"))

    st.extend(h2("3.4 pos4(His/Asn) 접촉 미끄러짐 지도"))
    st.append(P(
        "다섯 개 pos4 잔기(4 N, 19 H, 34 N, 49 H, 64 H)마다 가장 가까운 DNA 염기(측쇄 중원자 vs 염기 고리 원자, 양 가닥)를 top-strand 좌표로 "
        "사상했다. 코드에 의한 canonical 정렬은 잔기 4(U1)↔repeat 5 top 29, 19(U2)↔25, 34(U3)↔21, 49(U4)↔17, 64(U5)↔13이다. "
        "전체 50행 표는 <code>results/pos4_contact_slip_map.csv</code> 및 그림 3C.", "body"))
    t_slip = [["모델", "최근접 top 위치 (4,19,34,49,64)", "canonical 대비 offset", "기울기", "극성", "canonical 접촉", "코드일치(top/접촉염기)"]]
    for k, v in SLIP["per_model"].items():
        cond, mm = k.rsplit("_m", 1)
        pol = "역평행" if v["polarity"] == "antiparallel_to_top_strand" else "평행"
        t_slip.append([f"{cond} m{mm}", str(v["nearest_top_positions"]).replace(" ", ""), str(v["offsets_vs_canonical"]).replace(" ", ""),
                       f"{v['slope']:+.2f}", pol, str(v["n_canonical_contact"]), f"{v['n_code_match_top_strand']} / {v['n_code_match_contacted_base']}"])
    st.extend(table_split(10, "pos4 접촉 미끄러짐 지도 — canonical = [29,25,21,17,13]; 기울기는 unit index에 대한 최근접 위치 회귀(nt/unit)",
                          make_table(t_slip, [52, 118, 120, 40, 42, 44, 37], font_size=5.9, leading=7.9)))
    tot = SLIP["totals"]
    st.append(P(
        f"10개 DNA 모델·50개 pos4 잔기–모델 쌍 중 canonical 3번째 염기 위치를 접촉(&lt;4.0 Å)한 것은 <b>{tot['n_canonical_contact']}/50</b>뿐이다"
        "(native m2 N4 2.92 Å; G/C 교환 m4 N34 3.82 Å). top-strand 염기 기준 코드 일치는 "
        f"<b>{tot['n_code_match_top_strand']}/50</b>(native m2 N4 하나), 접촉한 염기 기준은 <b>{tot['n_code_match_contacted_base']}/50</b>"
        "(native m2 N4; G/C 교환 m4 N34는 반대 가닥 C)다. register는 canonical 대비 0–20 nt 미끄러지고 극성이 뒤집힌다"
        f"(평행 {tot['n_models_parallel_to_top_strand']} / 역평행 {tot['n_models_antiparallel_to_top_strand']}; native 역평행 4+평행 1, "
        "G/C 교환 역평행 1+평행 4). canonical register를 재현한 모델은 <b>0/10</b>이며, 한 모델 안에서도 잔기마다 접촉 염기가 미끄러진다.", "body"))

    st.extend(h2("3.5 has_clash = 0.0 vs 2.0 Å 미만 겹침 — 10/10 DNA 모델 모순"))
    t_cl = [["조건", "has_clash=0", "min&lt;2.0 Å 모델", "min&lt;1.5 Å 모델", "쌍 &lt;2.0 Å", "쌍 &lt;1.5 Å", "최소 거리 (Å)", "모델당 쌍"]]
    for cond, nm in [("native", "native"), ("gcex", "G/C 교환"), ("apo", "apo")]:
        b = CL["by_condition"][cond]
        mr = "–".join(f"{x:.2f}" for x in b["min_prot_dna_dist_range"]) if b["min_prot_dna_dist_range"] else "—"
        pr = "–".join(f"{x:.0f}" for x in b["sub2_pairs_range"]) if b["sub2_pairs_range"] else "—"
        t_cl.append([nm, f"{b['n_models_has_clash_0']}/{b['n_models']}", f"{b['n_models_min_dist_lt2']}/{b['n_models']}",
                     f"{b['n_models_min_dist_lt1_5']}/{b['n_models']}", str(b["sub2_pairs_total"]), str(b["sub15_pairs_total"]), mr, pr])
    t_cl.append(["<b>합계</b>", f"<b>{CL['n_models_has_clash_0']}/15</b>", f"<b>{CL['n_models_min_dist_lt2']}/10 DNA</b>",
                 f"<b>{CL['n_models_min_dist_lt1_5']}/10 DNA</b>", f"<b>{CL['total_sub2_pairs']}</b>", f"<b>{CL['total_sub15_pairs']}</b>", "0.38", "2–54"])
    st.extend(table_split(11, "has_clash 플래그 vs 재계산 단백질–DNA 중원자 겹침", make_table(t_cl, [48, 44, 58, 58, 46, 44, 62, 43], font_size=6.0, leading=8.0)))
    top_res = ", ".join(f"res {r}({n}쌍)" for r, n in CL["sub2_pair_residue_top"][:8])
    ex = "; ".join(f"{e['protein_res']} {e['protein_aa']}–{e['dna_chain']}{e['dna_res']} {e['dna_comp']} {e['dist']} Å" for e in CL["sub2_residue_top_examples"][:3])
    st.append(P(
        f"겹침 다발 잔기: {top_res}. 예: {ex}. <code>has_clash</code> 플래그는 15/15 모델에서 0.0이며 이 겹침들을 포착하지 못한다.", "body"))

    st.extend(h2("3.6 ranking_score 역전 — DNA 없는 apo 모델이 1위"))
    t_rk = [["조건", "m0", "m1", "m2", "m3", "m4", "최고"]]
    for cond, nm in [("apo", "apo"), ("native", "native"), ("gcex", "G/C 교환")]:
        v = [x["ranking_score"] for x in RT["by_condition"][cond]]
        t_rk.append([nm] + [f"{x:.2f}" for x in v] + [f"<b>{max(v):.2f}</b>"])
    st.extend(table_split(12, "AF3 ranking_score (조건별 5모델)", make_table(t_rk, [60, 60, 60, 60, 60, 60, 86], font_size=6.5, leading=8.6)))
    st.append(P(
        f"15개 모델 전체에서 가장 높은 <code>ranking_score</code>는 DNA 없는 <b>apo m0({RT['apo_m0_ranking_score']:.2f})</b>이며, "
        f"native 최고(0.40)·G/C 교환 최고(0.37)보다 높다. apo m0는 DNA 복합체 {RT['n_dna_models_beaten_by_apo_m0']}/{RT['n_dna_models']}개를 앞선다. "
        "ranking 기반 모델 선택은 리간드 없는 모델을 고르게 된다.", "body"))
    st.append(Spacer(1, 4))

    # ================= figures =================
    st.extend(h1("Ⅲ-그림", "그림 1–3"))
    st.append(figure_block(1, "fig1_code_matrix_33of33.png",
                           "Phase 1 코드 매트릭스(5 family·7좌표 33/33), 반복 배열과 세 번째 염기, 게놈 스캔 퍼널, 검증 요약(선행 감사 0·템플릿 순환성 0·B. piniaria 부분)."))
    st.append(figure_block(2, "fig2_apo_vs_dna_15models.png",
                           "apo vs native vs G/C 교환 — A Cα pLDDT · B 단백질 내 PAE 중앙값 · C pTM · D chain-pair ipTM · E PAE A→가닥 · F DNA pLDDT (15모델)."))
    st.append(figure_block(3, "fig3_clash_ranking_pos4_slip.png",
                           "has_clash 모순(A) · ranking_score 역전(B) · pos4 접촉 미끄러짐 지도(C)."))

    # ================= Ⅳ. 논의 =================
    st.extend(h1("Ⅳ", "논의와 정직한 해석"))
    st.append(P(
        "1. <b>서열 규칙은 이 표본에서 실제이지만 상관이다.</b> <i>E. disa</i> 7좌표·5 family에서 33/33 일치를 게놈에서 독립 재유도해 원문의 "
        "패턴을 확인했다. 그러나 반복 배열과 단백질 단위는 같은 locus에 있으므로 공동유전만으로도 같은 상관이 생길 수 있다(원문도 명시).", "body"))
    st.append(P(
        "2. <b>AF3는 75-aa 배열의 DNA 유도 폴딩을 모델링한다.</b> dsDNA를 넣으면 Cα pLDDT 64.7–65.4 → 72.4–74.5 / 74.1–75.3, 단백질 내 PAE 중앙값 "
        "19.6–21.4 → 6.9–7.2 / 6.9–7.3 Å, pTM 0.25–0.27 → 0.31–0.32로 조건당 5/5 모델이 접힌다. 이는 ‘배열이 dsDNA에 의해 유도되는 폴드를 가진다’는 "
        "약한 진술만 지지한다.", "body"))
    st.append(P(
        "3. <b>염기 특이 판독은 검출되지 않는다.</b> 코드가 제안대로 읽힌다면 native dsDNA가 G/C 교환 dsDNA보다 canonical register에서 우선해야 한다. "
        "실제로는 31개 지표 어디에서도 두 조건이 분리되지 않고, G/C 교환의 평균 Cα pLDDT가 오히려 약간 높으며, canonical register는 0/10 모델에서만 "
        "재현된다. pos4 잔기가 canonical 3번째 염기 위치를 접촉한 경우는 50쌍 중 2쌍, 코드 일치는 top-strand 기준 1/50(native)·contacted base 기준 "
        "2/50(native 1 + G/C 교환 1, 반대 가닥)이다. 펩타이드는 groove에 앉지만 모델마다 register가 미끄러지고 극성이 뒤집힌다 — STPR 모양 판독 "
        "선례(5D23/5D2Q/5D2S)와 일관되며, 이 75-aa 단편에서 염기 특이 판독과는 일관되지 않는다.", "body"))
    st.append(P(
        "4. <b>이것이 반증은 아닌 이유.</b> 모델링한 단편은 75 aa(5 units)뿐이고, 전장 FamA_1 ORF는 1034 aa(FamA_2는 1863 aa로 PIF1 helicase "
        "도메인과 동일 배열을 가짐)다. 조건당 seed가 하나이고 6종 설계 중 3종만 실행했다(역순·unit-swap·H↔N 치환 135003–135005 미실행). "
        "AF3는 결합 친화도를 보고하지 않으며 결합을 증명하지도 반증하지도 않는다. dsDNA도 40 bp(20-bp 반복)로 짧고, 습식 실험 데이터는 없다.", "body"))
    st.append(P(
        "5. <b>방법론적 발견.</b> (i) <code>has_clash = 0.0</code>이 15/15 모델에서 반환되었지만 10/10 DNA 모델에 2.0 Å 미만 단백질–DNA 중원자 겹침이 "
        "있다(143쌍, 53쌍 &lt;1.5 Å, 최소 0.38 Å) — 이 플래그는 ‘겹침 없음’의 근거가 될 수 없다. (ii) <code>ranking_score</code>는 DNA 없는 apo m0(0.45)에서 "
        "가장 높다 — 다른 감사에서 지적된 ranking 함정과 같은 역전이다. (iii) 조성·구조만 같은 염기 교환 대조 없이 DNA 유도 폴딩만 보았다면 오도되었을 "
        "것이다 — G/C 교환 대조도 똑같이 접힌다.", "body"))

    # ================= Ⅴ. 한계 =================
    st.extend(h1("Ⅴ", "한계와 자기반증"))
    st.append(P(
        "1. 대표 1종·1 family(FamA_1, 75 aa)만 모델링; 전장 transposase와 다른 종/family는 미모델링.<br/>"
        "2. 조건당 seed 1개 — 조건당 5모델은 의사반복이며 생물학적 반복이 아니다; 완전 분리 시 정확 순열확률 이상의 유의성 주장 없음.<br/>"
        "3. 준비한 6조건 중 3조건만 실행; 역순·unit-swap·H↔N 치환 대조는 NOT EXECUTED로 패키지.<br/>"
        "4. 40-bp dsDNA(20-bp 반복 + 양쪽 flank 10 bp); 더 긴 DNA나 전장 transposon end라면 register가 달라질 수 있음.<br/>"
        "5. AF3 출력은 친화도를 측정하지 않음 — 음성 판독이 원문을 반증하지 않고, 양성 판독도 결합을 증명하지 않는다.<br/>"
        "6. 원문의 전 게놈 통계(90/156, 52/79, 88/107 등) 미재현; <i>B. piniaria</i> 일치 부분(7/10)은 [미확인].<br/>"
        "7. 선행 감사 검색은 지정 공개 인덱스 범위(GitHub code 401 미인증; OpenAlex q2–q4 HTTP 429).<br/>"
        "8. 습식 실험 없음; 동료심사 전; 로컬 프리프린트 빌드(DOI pending). AF3 원시 좌표 재배포 없음.", "body"))

    # ================= Ⅵ. 재현 =================
    st.extend(h1("Ⅵ", "재현과 파일 목록"))
    st.append(P(
        "<code>cd publish/conj135-helitron-15aa-audit</code><br/>"
        "<code>python3 scripts/01_analyze_af3_15models.py --af3-root ../../research/conjecture-135</code><br/>"
        "<code>python3 scripts/02_make_fig1_code_matrix.py</code> · <code>03_make_fig2_apo_vs_dna.py</code> · <code>04_make_fig3_clash_ranking_pos4_slip.py</code><br/>"
        f"<code>CONJ135_UPDATE_TS=\"2026-12-28 17:55 KST\" python3 scripts/05_write_manuscript_md.py</code> · <code>06_build_ko_pdf.py</code><br/>"
        "<code>python3 scripts/07_verify_package.py --write-manifest</code>", "body"))
    t_files = [
        ["경로", "내용"],
        ["<code>results/verified_numbers.json</code>", "15모델 전체 값·범위·비교·Δ·clash·ranking 역전·접촉 미끄러짐·염기쌍·Phase 1 재검증"],
        ["<code>results/af3_15model_table.csv</code>", "15모델 표"],
        ["<code>results/pos4_contact_slip_map.csv</code>", "50행 pos4 최근접 염기/접촉 표"],
        ["<code>results/per_residue_plddt_min_dist.csv</code>", "75잔기 pLDDT·최소 거리 프로파일"],
        ["<code>results/sha256_manifest.txt</code>", "패키지 전 파일(.git·manifest 제외) SHA-256"],
        ["<code>inputs/</code> · <code>inputs/not_executed/</code>", "실행 3종 JSON + 메타·FASTA · 미실행 3종 JSON + <code>EXECUTION_STATUS.json</code>"],
        ["<code>data/phase1/</code>", "Phase 1 스냅샷 8종 (families, hits, validation, prior audit, summary 등)"],
        ["<code>docs/phase1-audit-2026-12-28.md</code>", "Phase 1 감사 보고서"],
        ["<code>figures/</code>", "그림 3장 (300 dpi PNG + PDF)"],
        ["<code>scripts/</code>", "재현·검증 스크립트 7종 + README"],
    ]
    st.extend(table_split(13, "패키지 파일 목록", make_table(t_files, [170, 333], font_size=6.3, leading=8.4)))

    # ================= Ⅶ. 참고문헌 =================
    st.extend(h1("Ⅶ", "참고문헌"))
    refs = [
        "[1] Anthropic — Claude Conjectures — Conjecture #135: <i>Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code</i>, Version 2, 17 Dec 2026, https://conjectures.claude.com/genome-gazing/135 (content_sha256 9bfca3e5…c69c95).",
        "[2] Gilboda (@gilboda1), Ph.D. — <i>Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus</i>, v1.0.0, 2026-12-28, DOI 10.5281/zenodo.25705162.",
        "[3] Gilboda (@gilboda1), Ph.D. — <i>#135 곤충 Helitron 15-aa 반복 단위 코드 — 1단계 정밀 해부 (Phase 1 Audit)</i>, 2026-12-28, docs/phase1-audit-2026-12-28.md.",
        "[4] Abramson, J. et al. — Accurate structure prediction of biomolecular interactions with AlphaFold 3, Nature 630, 493–500 (2024).",
        "[5] Google DeepMind — AlphaFold Server Output Terms of Use, terms_of_use.md, https://alphafoldserver.com/output-terms.",
        "[6] Grabundzija, I. et al. — A Helitron transposon reconstructed from bats reveals a novel mechanism of genome shuffling in eukaryotes, Nat. Commun. 7, 10716 (2016) (Helraiser; PDB 7LCC).",
        "[7] Yu, B. et al. — Structural basis of DNA recognition by the FMBP-1 STPR domain, Nucleic Acids Res. (2016) (PDB 5D23, 5D2Q, 5D2S).",
        "[8] NCBI Datasets — Erebia disa GCA_964271725.1; Bupalus piniaria GCA_977969895.1.",
        "[9] Pfam — PF14214 Helitron_like_N (Pfam 36.0; Helitron_like_N.hmm).",
    ]
    for r in refs:
        st.append(Paragraph(esc(r).replace("&lt;i&gt;", "<i>").replace("&lt;/i&gt;", "</i>"), S["ref"]))
    st.append(Spacer(1, 6))

    # ================= 부록 A =================
    st.extend(h1("부록 A", "15모델 전체 표"))
    t_all = [["C", "m", "seed", "pTM", "ipTM", "rank", "clash", "Cα pLDDT", "all pLDDT", "AA_PAE", "A–B ipTM", "A–C ipTM", "PAE A→B med/min", "DNA pLDDT", "<4 Å", "<2 Å", "min Å", "pos4 can"]]
    for r in MODELS:
        g = lambda k, fmt="{:.2f}": "—" if r.get(k) is None else fmt.format(r.get(k))
        t_all.append([r["short"], str(r["model"]), r["seed"], f"{r['ptm']:.2f}", g("iptm"), f"{r['ranking_score']:.2f}", f"{r['has_clash']:.1f}",
                      f"{r['plddt_protein_CA']:.2f}", f"{r['plddt_protein_all']:.2f}", f"{r['pae_median_AA']:.1f}",
                      g("pair_iptm_A_B"), g("pair_iptm_A_C"), f"{g('pae_median_A_to_B', '{:.1f}')}/{g('pae_min_A_to_B', '{:.1f}')}",
                      g("plddt_dna_all"), g("contacts_lt4", "{:.0f}"), g("contacts_lt2", "{:.0f}"), g("min_prot_dna_dist"), g("n_pos4_canonical_contact", "{:.0f}")])
    st.extend(table_split("A1", "AF3 15모델 전체 지표 (C = N native · G G/C 교환 · A apo; seed N 135001 · G 135002 · A 135006; pos4 can = pos4 canonical 접촉 수 &lt;4 Å)",
                          make_table(t_all, [15, 11, 27, 22, 22, 23, 22, 34, 34, 30, 30, 30, 52, 30, 22, 22, 26, 30], font_size=5.0, leading=6.8)))
    st.append(Spacer(1, 6))

    # ================= 부록 B =================
    st.extend(h1("부록 B", "주장별 판정표"))
    t_verdict = [
        ["#", "주장 / 검사 항목", "검사", "결과", "판정"],
        ["B1", "서열 규칙 H→G/N→C (<i>E. disa</i>)", "7좌표 재유도", "33/33 (100%), 5 family", "<b>재현(상관)</b>"],
        ["B2", "컨센서스 <code>VKKYQQKH</code> 축자 존재", "6-frame 검색", "0건; 완화 hit 35/31, ≥9/15 0", "<b>부재(발산형)</b>"],
        ["B3", "선행 독립 감사", "6개 공개 인덱스", "0팀(범위 한정); code 401·OpenAlex 429", "<b>0팀</b>"],
        ["B4", "템플릿 순환성", "UniProt/AFDB/PDB", "UniProt 0·AFDB 0; 7LCC N-말단 미해상", "<b>없음</b>"],
        ["B5", "AF3가 75-aa 배열을 dsDNA에 접는다", "apo vs +DNA (5-vs-5)", f"Cα +{DV['plddt_protein_CA']['native']:.2f}/+{DV['plddt_protein_CA']['gcex']:.2f}; PAE −13.6 Å; 분리", "<b>지지(가설)</b>"],
        ["B6", "염기 특이 판독 (native > G/C 교환)", "31지표 5-vs-5", "완전분리 0; G/C 교환 pLDDT 약간 높음", "<b>미지지</b>"],
        ["B7", "canonical register / pos4 판독", "접촉 지도", "register 0/10; canonical 접촉 2/50; 코드일치 1/50", "<b>미지지</b>"],
        ["B8", "<code>has_clash = 0.0</code> = 겹침 없음", "중원자 거리 재계산", "10/10 &lt;2.0 Å; 143쌍; 53쌍 &lt;1.5 Å; 최소 0.38 Å", "<b>반박(플래그 한계)</b>"],
        ["B9", "ranking_score가 최적 모델을 고른다", "15모델 순위", "apo m0 0.45 > native 0.40 > G/C 0.37", "<b>역전 적발</b>"],
        ["B10", "생체 내 코드 인식", "—", "습식 없음; 단일 seed; 3조건만; 미실행 대조 3종", "<b>미결</b>"],
    ]
    st.extend(table_split("B1", "주장별 판정표 — 지지/미지지/미결을 분리",
                          make_table(t_verdict, [24, 104, 64, 194, 91], font_size=6.0, leading=8.1)))
    st.append(Spacer(1, 6))

    # ================= 부록 C =================
    st.extend(h1("부록 C", "용어"))
    st.append(P(
        "• <b>ipTM / pTM / PAE / pLDDT</b> — AlphaFold 3 인터페이스 예측 TM-점수, 예측 TM-점수, 예측 정렬 오차(Å; 최소·중앙값 병기), 잔기별 신뢰도(0–100).<br/>"
        "• <b>N / G / A</b> — native dsDNA(135001), G/C 교환 dsDNA(135002), apo(135006).<br/>"
        "• <b>unit</b> — 15-aa 반복 단위(5 units: U1–U5 = 잔기 1–15, 16–30, 31–45, 46–60, 61–75); <b>pos4</b> = 각 unit의 네 번째 잔기(4 N, 19 H, 34 N, 49 H, 64 H).<br/>"
        "• <b>top-strand 좌표</b> — chain B(40 nt) 5′→3′의 1–40; 5′ flank 1–10, 4-bp 반복 배열 11–30, 3′ flank 31–40; 세 번째 염기 위치 13, 17, 21, 25, 29. chain C의 k번 뉴클레오타이드는 top 좌표 41−k에 대응.<br/>"
        "• <b>canonical register</b> — 코드 규칙(마지막 unit ↔ 첫 repeat)에 의한 정렬: 잔기 4↔top 29, 19↔25, 34↔21, 49↔17, 64↔13.<br/>"
        "• <b>미끄러짐(slip)</b> — 각 pos4 잔기의 최근접 염기 top 좌표가 canonical에서 벗어난 정도; 기울기는 unit index에 대한 회귀(nt/unit), 부호가 극성(평행/역평행).<br/>"
        "• <b>완전 분리</b> — 두 조건의 5모델 범위가 겹치지 않음; 교환가능성 가정에서 정확 순열확률 단측 1/252.<br/>"
        "• <b>[미확인]</b> — 이 패키지에서 확보·검증하지 못한 값(예 <i>B. piniaria</i> 반복 일치 7/10).", "body"))

    st.append(Spacer(1, 8))
    st.append(Rule(CONTENT_W, 0.8, RULE, 2, 4, "left"))
    st.append(P(
        f"<i>업데이트: {UPDATE_TS} · {VERSION} (로컬 빌드; DOI pending) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 · "
        "AF3 지표는 <code>scripts/01_analyze_af3_15models.py</code>가 <code>results/verified_numbers.json</code>으로 재계산.</i>", "note"))
    return st


def main():
    doc = PaperDoc(OUT_PDF)
    story = build_story()
    doc.build(story)
    print("wrote", OUT_PDF, os.path.getsize(OUT_PDF), "bytes")


if __name__ == "__main__":
    main()
