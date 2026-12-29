#!/usr/bin/env python3
# 업데이트: 2026-12-29 10:00 KST
"""06_build_ko_pdf.py — Claude Conjecture #135 (Erebia disa Helitron 15-aa repeat code) 국문 PDF 빌더.

ReportLab으로 publish/conj135-helitron-15aa-audit/MANUSCRIPT_KO.pdf를 만든다.
입력: results/verified_numbers.json + results/independent_audit_v1_1_0.json + results/boltz2_sensitivity_v1_2_0.json + figures/*.png.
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

UPDATE_TS = os.environ.get("CONJ135_UPDATE_TS") or "2026-12-29 10:00 KST"
VERSION = "v1.2.0"
DATADATE = "2026-12-29"

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
CHART_DIR = os.path.join(PKG, "figures")
DATA_PATH = os.path.join(PKG, "results", "verified_numbers.json")
AUD_PATH = os.path.join(PKG, "results", "independent_audit_v1_1_0.json")
B2_PATH = os.path.join(PKG, "results", "boltz2_sensitivity_v1_2_0.json")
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
AUD = json.load(open(AUD_PATH))
B2 = json.load(open(B2_PATH))
B2M = B2["models"]
B2S = B2["summary"]
B2CE = B2["cross_engine"]
B2TH = B2["threshold_counts"]
B2DV = B2["direction_verification"]
B2RUNS = B2["engine"]["runs"]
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
    c.drawRightString(W - LM, H - 70, f"데이터 기준일 {DATADATE} (KST) · {VERSION} 로컬 개정판(미배포) · v1.0.0 DOI 10.5281/zenodo.25711857")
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
                 "— “Phase 1 33/33→24/24 · DNA 연관 예측 구조 변화(탐색적) · native vs G/C 비분리 · 전역 has_clash 0.0 하 국소 중첩 10/10 · ranking 순위–계면 불일치”")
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
         "apo 64.7–65.4 → Δ +8.44 / +9.72\nDNA 연관 예측 구조 변화 (AA_PAE 19.6–21.4→6.9–7.3 Å)", TEAL),
        ("chain-pair ipTM / PAE A→B", "0.06–0.08 | 0.07–0.08",
         "PAE A→B 중앙값 26.6–28.4 | 26.4–28.0 Å\n탐색적 기술통계 31지표 분리 0 — 염기 특이 판독 비분리", SLATE),
        ("has_clash = 0.0 vs <2.0 Å", "10/10 DNA 모델 <2.0 Å",
         "143쌍 · 53쌍 <1.5 Å · 최소 0.38 Å\n전역 충돌 플래그 임계치 이하 국소 중첩", TERRA),
        ("ranking_score 역전", "apo m0 0.45 이 최고",
         "native 최고 0.40 · G/C 교환 최고 0.37\n공식 산식상 순위–계면 지표 불일치(결함 아님)", RED_DARK),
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
                 "“정확한 주장은 ‘E. disa에서 H→G/N→C 규칙이 33/33(중복 제거 24/24)으로 재현되고, AF3는 75-aa 배열의")
    c.drawString(LM + 18, H - 561,
                 "DNA 연관 예측 구조 변화를 G/C 염기와 무관하게 보인다는 것까지’다. native와 G/C 교환은 31개 지표에서 분리되지 않았고(탐색적 기술통계),")
    c.drawString(LM + 18, H - 574,
                 "canonical register는 10개 DNA 모델 중 0개에서만 재현된다. 전역 has_clash=0.0은 겹침 없음이 아니다.”  — Ⅳ장")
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
        ("Phase 1 코드 33/33", "재현 · 상관 (인과 아님)", "5 family·7좌표 33/33 → 중복 제거 24/24\n공동유전 배제 실패 p=0.25 · Thr7 0건", GREEN),
        ("DNA 연관 예측 구조 변화", "탐색적 기술통계(단일 seed)", "Cα pLDDT 64.7–65.4→72.4–75.3\nAA_PAE 19.6–21.4→6.9–7.3 Å", TEAL),
        ("염기 특이 판독 / register", "미지지 (비분리)", "31지표 분리 0 · canonical 0/10\npos4 canonical 접촉 2/50", TERRA),
        ("has_clash=0 / ranking", "임계치 이하 국소 중첩 · 순위–계면 불일치", "10/10 <2.0 Å (143쌍, 0.38 Å)\napo m0 0.45 > 복합체 0.40", RED_DARK),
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
    c.setFont("NotoSansKR-Medium", 6.6)
    c.drawString(LM + 4, 89, "v1.2.0 로컬 개정판(미배포 · v1.0.0 DOI 10.5281/zenodo.25711857) — 컴퓨테이션 · 동료심사 전 · 습식 실험 없음 · Gilboda (@gilboda1), Ph.D.")
    c.setFillColor(GOLD_DARK)
    c.setFont("NotoSansKR-Bold", 5.9)
    c.drawString(LM + 4, 72,
                 f"업데이트: {UPDATE_TS}  ·  버전 {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  선행 감사 0팀  ·  v1.2.0 local (Cross-engine) · v1.0.0 DOI 10.5281/zenodo.25711857")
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
    c.drawString(LM, H - 46, "Claude Conjecture #135 독립 감사 · Erebia disa Helitron 15-aa 반복 코드 · AF3 3조건 15모델 · Boltz-2 Cross-engine sensitivity (v1.2.0)")
    c.drawRightString(W - RM, H - 46, f"PREPRINT · 업데이트 {UPDATE_TS}")
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.6)
    c.line(LM, H - 54, W - RM, H - 54)
    c.line(LM, 46, W - RM, 46)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 5.9)
    c.drawString(LM, 33,
                 f"업데이트: {UPDATE_TS}  ·  {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  v1.2.0 로컬 개정판(미배포) · v1.0.0 공개 DOI 10.5281/zenodo.25711857  ·  AF3 Terms 적용  ·  의료 조언 아님")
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
        "<b>단일 seed 의사반복(초록 최상단).</b> 각 AF3 조건은 seed 1개(조건당 5 diffusion samples = 실질 n=1/조건, 조건·seed 효과 미분리)다. "
        "따라서 아래의 5-vs-5·15-vs-15·0/31 표기는 모두 <b>탐색적 기술통계(exploratory descriptive separation)</b>이며 확증적 추론이 아니다.", "abstract"))
    st.append(P(
        "<b>배경.</b> Claude Conjecture #135(버전 2, 2026-12-17T16:20:17Z; <code>conjectures.claude.com/genome-gazing/135</code>; "
        "<code>content_sha256 9bfca3e5…c69c95</code>; status conjecture/Open)는 «일부 곤충 Helitron transposase가 15-aa 반복 단위의 "
        "네 번째 잔기(His/Asn)와 4-bp 반복의 세 번째 염기(G/C) 사이의 모듈러 코드로 자기 transposon의 5′ 말단을 읽을 수 있다»고 제안한다"
        "(His→G, Asn→C; unit position 7이 Thr인 Asn은 G로 간주; 마지막 unit을 첫 repeat에 정렬)[1]. 이 감사는 1단계(공개 기록 재검증)와 "
        "2단계(AlphaFold Server v3로 <i>Erebia disa</i> 대표 family FamA_1의 75-aa 반복 배열을 자기 5′ 반복 dsDNA 2종 및 apo와 비교)로 나뉜다.", "abstract"))
    st.append(P(
        f"<b>Phase 1.</b> <i>E. disa</i> GCA_964271725.1(584.06 Mb, 주석 0)에서 6-frame ORF 330,957개, Pfam PF14214 "
        f"<i>Helitron_like_N</i> hmmsearch 81 hit, P-앵커 15-aa 배열 보유 ORF 14개(원시 16 − 비-P-앵커 3-unit 2개; §2.6)를 회수했다. "
        f"5 family·7좌표에서 같은 좌표계의 5′ 4-bp 반복 배열을 실측하고 규칙(마지막 unit ↔ 첫 repeat)을 적용해 "
        f"<b>{P1['matched_positions']}/{P1['total_units']}({100 * P1['match_rate']:.0f}%) 일치</b>를 재유도했다 — 대표 FamA_1: units "
        f"`PQSNRKAVQQYTAAH` … `PQVHRECVSRYSKTH`(pos4 N,H,N,H,H) ↔ 반복 `CTGACTGACTCACTGACTCA`(3번째 염기 G,G,C,G,C). "
        f"동일 사본 9자리(27.3%) 중복 제거 후 <b>24/24(5 family)</b>. 원문 컨센서스 코어 `VKKYQQKH`는 축자 0건(완화 6-frame 정규식 "
        f"<i>E. disa</i> 35 / <i>Bupalus piniaria</i> 31 hit, ≥9/15 0건). 검색한 공개 인덱스에서 선행 독립 감사는 <b>0팀</b>(범위 한정, 우선권 주장 아님). "
        f"템플릿 순환성 없음: <i>E. disa</i> UniProt 0·AFDB 0; PDB Helitron transposase는 7LCC 하나(110–1495만 모델, N-말단 1–109 미해상); "
        f"STPR/FMBP-1(5D23·5D2Q·5D2S)은 23-aa 반복의 모양(shape) 판독 선례로 서열 비상동. <b>독립 통계감사(2026-12-28):</b> "
        f"n_eff 21.35/7.51/4.56/1.56–2.34; Thr7 예외 적용 0건·미검증; G/C 고정 사후 보정 p 0.000025–0.002000; 완전 일치 우연 확률은 "
        f"1/40,000(중복 제거+G/C 고정)에서 길이·G 개수별 전체 배열 교환 <b>p=0.25</b>까지 — <b>공동유전 배제 실패</b>. "
        f"<i>B. piniaria</i> 교차종 재현성 미입증(대표 `CCGGGGGGCC`는 회문 → 7/10 양방향, 원형 이동 최고 9/10, p=0.2619/0.3000; "
        f"5 ORF 합산 제안 17/33 &lt; 역순 19/33 &lt; 무조건 G 26/33, p=0.4107; 별도 장독해 14/17과 구분).", "abstract"))
    st.append(P(
        f"<b>Phase 2 (3조건 × 5모델 = 15모델, 전부 템플릿-프리; 조건당 seed 1개, 단일 seed 의사반복).</b> (1) <b>DNA 연관 예측 구조 변화:</b> 단백질 Cα pLDDT가 apo "
        f"{R('apo', 'plddt_protein_CA')}에서 native {R('native', 'plddt_protein_CA')}(Δ {DV['plddt_protein_CA']['native']:+.2f}), "
        f"G/C 교환 {R('gcex', 'plddt_protein_CA')}(Δ {DV['plddt_protein_CA']['gcex']:+.2f})로 올랐고, 단백질 내 PAE 중앙값은 "
        f"{R('apo', 'pae_median_AA', '{:.1f}')} Å에서 {R('native', 'pae_median_AA', '{:.1f}')} / {R('gcex', 'pae_median_AA', '{:.1f}')} Å로 내려갔다"
        f"(Δ {DV['pae_median_AA']['native']:+.2f} / {DV['pae_median_AA']['gcex']:+.2f} Å). pTM {R('apo', 'ptm')} → {R('native', 'ptm')} / {R('gcex', 'ptm')}. "
        f"네 지표 모두 표본 수준 5-vs-5 분리(탐색적 기술통계; 교환가능성 가정 시에만 정확 순열확률 1/252). (2) <b>염기 특이 판독 없음:</b> native와 G/C 교환은 분리되지 않는다 — chain-pair ipTM A–B/A–C "
        f"{R('native', 'pair_iptm_A_B')} vs {R('gcex', 'pair_iptm_A_B')}; PAE A→B 중앙값 {R('native', 'pae_median_A_to_B', '{:.1f}')} vs "
        f"{R('gcex', 'pae_median_A_to_B', '{:.1f}')} Å; <b>비교한 31개 지표 중 완전 분리는 0개</b>, G/C 교환의 Cα pLDDT 평균이 오히려 약간 높다"
        f"({MN('gcex', 'plddt_protein_CA')} vs {MN('native', 'plddt_protein_CA')}; native 우세 2/25 교차쌍). pos4 접촉 미끄러짐 지도에서 canonical "
        f"register(잔기 4↔top 29, 19↔25, 34↔21, 49↔17, 64↔13)는 <b>DNA 모델 0/10</b>에서만 재현되고, canonical 3번째 염기 위치 접촉(<4 Å)은 "
        f"{SLIP['totals']['n_canonical_contact']}/50, top-strand 기준 코드 일치는 {SLIP['totals']['n_code_match_top_strand']}/50이다. "
        f"(3) <b><code>has_clash = 0.0</code>(전역 충돌 플래그):</b> AF3 전역 기준(체인 50% 초과 또는 100개 초과 충돌 원자)의 플래그가 15/15 모델에서 0.0인데, "
        f"10/10 DNA 모델에 단백질–DNA 중원자 <2.0 Å 쌍이 있다({CL['total_sub2_pairs']}쌍; {CL['total_sub15_pairs']}쌍 <1.5 Å; 최소 0.38 Å; native 2–54쌍, G/C 교환 2–10쌍) — "
        f"<b>전역 충돌 플래그 임계치 이하의 국소 중첩</b>. (4) <b><code>ranking_score</code> 역전(순위–계면 지표 불일치):</b> DNA 없는 apo m0(0.45)가 모든 DNA 복합체(native 최고 0.40, G/C 교환 최고 0.37)보다 높다 — "
        f"공식 산식 <code>0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code>에서 예상되는 순위–계면 지표 불일치(알고리즘 결함 아님).", "abstract"))
    st.append(P(
        f"<b>Cross-engine sensitivity analysis (v1.2.0 보충자료 — Boltz-2 Scientific 5 vs 5; 탐색적 기술통계, 추론적 p값 없음).</b> 같은 세 서열을 두 번째 엔진 "
        f"Boltz-2(boltz-community 2.10.12; Boltz-2 Scientific 프리셋: <code>diffusion_samples=5</code>, <code>recycling_steps=5</code>, <code>use_potentials=True</code>, <code>step_scale=1.638</code>[기본 1.5]; "
        f"<code>--seed</code> 미설정; <code>--use_msa_server</code> → query-only 단일서열 MSA; DNA 서열당 1회 실행)로 돌렸다. m0–m4는 <code>confidence_score</code> 내림차순 신뢰도 순위(대응표본 아님). "
        f"<code>pair_chains_iptm</code>/<code>pair_chains_pae</code> 방향 인덱싱을 원시 배열과 v2.10.12 소스로 검증한 뒤, <b>가닥평균 pair-ipTM</b>(<code>pair_chains_iptm[0][1]</code>·<code>[0][2]</code> 평균) 중앙값 <b>0.594</b>(native) vs <b>0.803</b>(G/C 교환), "
        f"<b>평균 PAE</b>(A행 블록) 중앙값 <b>14.29 vs 7.38 Å</b>, <b>PAE 최소 두 정의</b>(① 가닥별 최솟값 평균 <b>7.205 vs 3.155 Å</b>; ② 두 A행 블록 전역 최솟값 <b>7.09 vs 3.06 Å</b>)를 얻었다. "
        f"ipTM 중첩 임계값(3자리 표기값) ≥0.75 2/5 vs 5/5 · ≥0.80 2/5 vs 3/5 · ≥0.82 2/5 vs 1/5(역전; 비반올림 0.81986 → 1/5 vs 1/5 동률). 분포는 중첩(native 표본 2개가 G/C 교환 범위에 들어옴). "
        f"단백질–DNA 중원자 <b>&lt;2.0 Å 접촉 0/10 모델·0쌍(최소 2.40–2.44 Å)</b> vs AF3 10/10·143쌍(0.38 Å) — <b><code>use_potentials=True</code> 조건이므로 순수 정확도 비교 아님</b>. "
        f"AF3 비교값(같은 정의): 가닥평균 pair-ipTM 0.070 vs 0.070, 평균 PAE 25.37 vs 25.94 Å, PAE 최소① 13.40 vs 13.70 Å, ② 13.2 vs 13.6 Å, Cα pLDDT 중앙값 73.91 vs 74.89(Boltz-2 41.1 vs 44.4 — query-only MSA와 겹치지만 AF3 내부 MSA 깊이는 미확인이라 MSA 부족만으로 단정하지 않음). "
        f"“In one query-only Boltz-2 run per DNA sequence, the G/C-exchanged construct showed a higher median strand-averaged pair-ipTM (0.803 vs 0.594) and lower median mean PAE (7.38 vs 14.29 Å) than the native construct. "
        f"The score distributions overlapped, with two native samples achieving comparably high interface confidence. These observations do not establish differential binding affinity or base-specific recognition.” "
        f"<b>본 절은 독립적인 구조 검증이 아닌 엔진 선택의 민감도 분석</b>이며, 두 엔진의 계면 신뢰도 결과는 같지 않다.", "abstract"))
    st.append(P(
        "<b>결론.</b> 정확한 주장은 «<i>E. disa</i>에서 서열 규칙 H→G/N→C가 33/33(중복 제거 24/24)으로 재현되며(상관이며 인과 증명 아님), AF3 75-aa 단편은 "
        "dsDNA와 함께 Cα pLDDT +8.4~+9.7·단백질 내 PAE −13.6 Å의 <b>DNA 연관 예측 구조 변화</b>(예측 신뢰도 상승)를 보이지만 <b>세 번째 염기 종류와 무관</b>하고, "
        "염기 특이 판독이나 canonical register는 이 단편·단일 seed 설계에서 검출되지 않는다»까지다. <b>권고 결론:</b> “<i>E. disa에서 관찰된 완전한 서열 대응은 단순 염기 조성에 따른 무작위 기대를 크게 초과하였다. 그러나 패밀리 수준의 계통적 비독립성과 제한된 교차종 재현성으로 인해 직접적인 분자 인식 기전은 확정되지 않았다.</i>” "
        "습식 실험 없음, 동료심사 전. 미실행 대조 3종(reversed, unit-swap, H↔N mutant)과 전장 transposase는 범위 밖임을 명시한다.", "abstract"))
    st.append(P(
        "<b>키워드:</b> Claude Conjecture #135 · <i>Erebia disa</i> · Helitron transposase · 15-aa 반복 단위 · PF14214 · 4-bp 반복 · "
        "H→G/N→C 코드 · AlphaFold 3 · AlphaFold Server · 템플릿-프리 · G/C 교환 대조 · apo 기저 · 구조 감사", "kw"))
    st.append(Spacer(1, 8))

    docinfo = [
        ["항목", "값"],
        ["제목", "Claude Conjecture #135 독립 컴퓨테이션 감사 — Erebia disa Helitron 15-aa 반복 코드와 AF3 15모델: native · G/C 교환 dsDNA vs apo (template-free) + v1.2.0 Cross-engine sensitivity analysis (Boltz-2 Scientific 5 vs 5)"],
        ["저자 · ORCID", "Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561"],
        ["버전 · 자원 유형", f"{VERSION} · <b>프리프린트(Preprint)</b> — 컴퓨테이션 기반, 동료심사 전, 습식 실험 없음 · <b>로컬 개정판(미배포)</b> · 저장소 <code>publish/conj135-helitron-15aa-audit/</code>"],
        ["상태 · DOI", "<b>v1.2.0 로컬 개정판</b>(v1.1.0 독립 통계감사 + 피어리뷰 Major Revision 용어·통계 표준 + 2026-12-29 <i>Cross-engine sensitivity analysis</i> — Boltz-2 Scientific 5 vs 5) — <b>원격 미배포(push·Release·tag·Zenodo·새 DOI 없음)</b>. v1.0.0 공개 기록: GitHub Release v1.0.0(id 500604461) · Zenodo record 25711857 · Version DOI 10.5281/zenodo.25711857 · Concept DOI 10.5281/zenodo.25711856. 동반 방법론 프리프린트: DOI 10.5281/zenodo.25705162 (참조 문헌 [2])"],
        ["<b>업데이트</b>", f"<b>업데이트: {UPDATE_TS}</b>"],
        ["데이터 기준일", "2026-12-29 (KST): Phase 1 공개 스냅샷(12-28 16:55 KST) + AF3 3작업 출력 저장(12-28 17:19–17:36 KST) + v1.1.0 독립 통계감사 + <b>v1.2.0 Boltz-2 Scientific 5 vs 5</b>(12-29 07:58–08:08 KST; 원시 출력 <code>data/boltz2/</code>)"],
        ["독립 감사 (v1.1.0)", "2026-12-28 독립 통계감사: 5 family·7좌표, 33/33 → 중복 제거 <b>24/24</b> (9자리, 27.3%); n_eff 21.35/7.51/4.56/1.56–2.34; Thr7 예외 0건·미검증; 우연 확률 1/40,000 → 길이·G 개수별 배열 교환 <b>p=0.25</b> (공동유전 배제 실패); <i>B. piniaria</i> 미입증(회문·17/33 vs 26/33); 16 vs 14 ORF·4/7 해소"],
        ["Cross-engine (v1.2.0)", "<b>Cross-engine sensitivity analysis — Boltz-2 Scientific 5 vs 5</b> (boltz-community 2.10.12; Colab Tesla T4; <code>diffusion_samples=5</code>, <code>recycling_steps=5</code>, <code>use_potentials=True</code>, <code>step_scale=1.638</code> [기본 1.5], <code>--seed</code> 미설정, <code>--use_msa_server</code> → <b>query-only 단일서열 MSA(고유 서열 1개)</b>, DNA 서열당 1회 실행; m0–m4는 <code>confidence_score</code> 내림차순 순위 — 대응표본·추론적 p값 없음). 사슬쌍 ipTM 방향 검증: <code>pair_chains_iptm[0][1]</code> = B행×A열(A를 DNA-B 프레임에서 채점), <code>pair_chains_pae[0][1]</code> = A행×B열(DNA-B를 A에 정렬해 채점). 가닥평균 pair-ipTM 중앙값 <b>0.594 (native) vs 0.803 (G/C 교환)</b>; 평균 PAE 중앙값 <b>14.29 vs 7.38 Å</b>; PAE 최소 ① 가닥별 최솟값 평균 <b>7.205 vs 3.155 Å</b>, ② 두 A행 블록 전역 최솟값 <b>7.09 vs 3.06 Å</b>; ipTM 중첩 임계값(3자리 표기값) ≥0.75 2/5 vs 5/5 · ≥0.80 2/5 vs 3/5 · ≥0.82 2/5 vs 1/5(역전; 비반올림 0.81986은 1/5 vs 1/5 동률); <b>&lt;2.0 Å 중원자 접촉 0/10 모델·0쌍, min d 2.40–2.44 Å</b> (AF3 10/10·143쌍, 0.38 Å) — <b><code>use_potentials=True</code> 조건이므로 순수 정확도 비교 아님</b>."],
        ["난제", "Claude Conjecture <b>#135</b> · 버전 2 (2026-12-17T16:20:17Z) · <b>conjecture (Open)</b> · <code>content_sha256 9bfca3e5…c69c95</code> · 관련 133, 23, 21, 51"],
        ["대표 단백질", "FamA_1 75-aa unit array (5 × 15 aa; <i>E. disa</i> GCA_964271725.1; ORF <code>OZ186320.1|-|2|5650704|5651738</code>, 1034 aa; array aa 428–502) · pos4 잔기 4 N, 19 H, 34 N, 49 H, 64 H · 코드 예측 3번째 염기(5′→3′) GGCGC"],
        ["대표 DNA", "40-bp dsDNA: 5′ flank <code>GCTGCTCGTG</code> + 20-nt 반복 + 3′ flank <code>TTGATCACCT</code> — native 반복 <code>CTGACTGACTCACTGACTCA</code>(3번째 GGCGC) · G/C 교환 반복 <code>CTCACTCACTGACTCACTGA</code>(3번째 CCGCG) · bottom = reverse complement"],
        ["AF3 입력", "제출 3작업 JSON(v3, dialect <code>alphafoldserver</code>, 전부 <code>useStructureTemplate: false</code> — <b>추론 시 템플릿 차단(MSA·학습 기억은 유지)</b>): native(<b>135001</b>), G/C 교환(<b>135002</b>), apo(<b>135006</b>) — 각 5 diffusion samples = <b>15모델</b>, <b>단일 seed 의사반복</b>(실질 n=1/조건, 조건·seed 효과 미분리). 미실행 3종: reversed 135003, unit-swap 135004, H↔N mutant 135005(<code>inputs/not_executed/</code>)"],
        ["템플릿", "<b>3개 출력 폴더 모두 <code>templates/</code> 없음; 15/15 mmCIF에서 <code>_ma_template</code> 행 0</b>"],
        ["체인 귀속 (모델별 검증)", "<b>A = 75-aa 단백질 · B = 40-nt DNA top · C = 40-nt DNA bottom</b>(DNA 작업) — 제출 순서 그대로, <b>AF3 체인 재배치 없음</b>; 40/40 Watson–Crick 염기쌍 형성"],
        ["라이선스", "문서·표·그림·스크립트·파생 데이터 CC BY 4.0 (<code>LICENSE</code>, <code>LICENSE-DATA</code>) · AF3 파생 지표는 AlphaFold Server Output Terms of Use(<code>terms_of_use.md</code>)"],
        ["정직성 고지", "검색된 공개 인덱스에서 #135 선행 감사 0팀(우선권 주장 아님); 습식 실험 없음; <b>단일 seed 의사반복(탐색적 기술통계)</b>; 31지표 표본 수준 분리 0; canonical register 0/10; <code>has_clash = 0.0</code>은 전역 충돌 플래그(체인 50% 초과 또는 100개 초과 충돌 원자)이며 임계치 이하 국소 중첩(10/10 DNA 모델 &lt;2.0 Å, 143쌍)을 배제하지 않음; ranking_score는 순위–계면 지표 불일치(고유 apex 아님 = apo 우선); 미실행 대조 3종; 원문 전 게놈 통계 미재현; 공동유전 배제 실패 p=0.25; Thr7 미검증; <i>B. piniaria</i> 미입증; 선택 편향 크기 미확정"],
    ]
    st.append(table_block(1, "문서 정보", make_table(docinfo, [82, 421], font_size=6.8, leading=9.0)))

    verhist = [
        ["버전", "작성일 · 업데이트", "내용"],
        ["<b>v1.2.0</b>", f"2026-12-29<br/><b>업데이트: {UPDATE_TS}</b>",
         "<b>로컬 개정판(미배포; push/Release/tag/Zenodo/새 DOI 없음)</b> — v1.1.0 및 v1.0.0 공개 기록(Version DOI 10.5281/zenodo.25711857) 기준. "
         "<b>보충자료 절 <i>Cross-engine sensitivity analysis</i> 추가</b>: Boltz-2 Scientific 5 vs 5(boltz-community 2.10.12; query-only 단일서열 MSA; "
         "<code>use_potentials=True</code>; <code>step_scale=1.638</code>; <code>--seed</code> 미설정; m0–m4 신뢰도 순위·추론적 p값 없음). "
         "원시 <code>confidence_*.json</code>·<code>pae_*.npz</code>·PDB에서 직접 재검산해 <b>pair_chains_iptm / pair_chains_pae 방향 인덱싱</b>을 확정 "
         "(<code>pair_chains_iptm[0][1]</code> = B행×A열, <code>pair_chains_pae[0][1]</code> = A행×B열; 소스 코드 + 원시 배열 10/10 모델 대조), "
         "<b>PAE 최소 두 정의 분리</b>(① 가닥별 최솟값 평균 7.205 / 3.155 Å; ② 두 A행 블록 전역 최솟값 7.09 / 3.06 Å), "
         "가닥평균 pair-ipTM 중앙값 <b>0.594 vs 0.803</b>, 평균 PAE <b>14.29 vs 7.38 Å</b>, <b>&lt;2.0 Å 중원자 접촉 0/10·0쌍(min 2.40–2.44 Å)</b>, "
         "ipTM 중첩 임계값(≥0.75 2/5 vs 5/5 · ≥0.80 2/5 vs 3/5 · ≥0.82 2/5 vs 1/5 역전) 명시. <code>results/boltz2_sensitivity_v1_2_0.json/.csv</code>, "
         "<code>data/boltz2/</code>, <code>figures/fig_boltz2_sensitivity.png/.pdf</code>, <code>scripts/analyze_boltz2_sensitivity.py</code>·<code>08_make_fig4_boltz2_sensitivity.py</code> 추가. "
         "AF3 원시 수치·CSV·그림 1–3·<code>data/phase1/</code>은 동결(변조 없음)."],
        ["<b>v1.1.0</b>", f"2026-12-28<br/><b>업데이트: 2026-12-28 22:00 KST</b>",
         "<b>로컬 개정판(미배포; push/Release/tag/Zenodo/새 DOI 없음)</b> — v1.0.0 공개 기록(Version DOI 10.5281/zenodo.25711857) 기준. "
         "<b>축 1</b> 2026-12-28 독립 통계감사 반영: 5 family·7좌표(33/33 → 중복 제거 <b>24/24</b>), n_eff 21.35/7.51/4.56/1.56–2.34, "
         "Thr7 예외 0건·미검증(사후 보정 p 0.000025–0.002000), 우연 확률 1/40,000 → 길이·G 개수별 배열 교환 <b>p=0.25</b>(공동유전 배제 실패), "
         "역순/이동 대조 15/33·11/33·11/33, <i>B. piniaria</i> 미입증(회문 7/10·원형 이동 9/10·p=0.2619/0.3000·5 ORF 합산 17/33 vs 26/33·p=0.4107), "
         "16 vs 14 ORF·4/7 재현성 잡음 해소. <b>축 2</b> 피어리뷰 Major Revision 표준: 초록 최상단 단일 seed 의사반복(실질 n=1/조건) 명시, "
         "5/5·15/15·0/31은 탐색적 기술통계로 격하, <i>DNA 연관 예측 구조 변화</i>·예측 신뢰도 상승/하락·계면 예측 신뢰도 용어, "
         "<code>has_clash</code> 전역 정의 명시·국소 중첩 표현, <code>ranking_score</code> 공식 산식·순위–계면 지표 불일치, <code>useStructureTemplate: false</code> 추론 시 템플릿 차단(MSA·학습 기억 유지). "
         "AF3 원시 수치·CSV·그림·<code>data/phase1/</code> JSON은 v1.0.0 동결(변조 없음); <code>results/independent_audit_v1_1_0.json</code> 추가."],
        ["<b>v1.0.0</b>", "2026-12-28<br/>업데이트: 2026-12-28 18:20 KST<br/>(빌드 17:55 KST)",
         "초기 공개 프리프린트(v1.0.0; GitHub Release id 500604461; Zenodo record 25711857; Version DOI 10.5281/zenodo.25711857). "
         "Phase 1 재검증 스냅샷(<i>E. disa</i> GCA_964271725.1; 330,957 ORF → 81 PF14214 hit → 14 P-앵커 배열 ORF → 5 family·7좌표 33/33; 선행 감사 0팀). "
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
        "<b>주장하는 것:</b> (i) 서열 수준 H→G/N→C 규칙이 <i>E. disa</i> 7좌표에서 33/33(중복 제거 24/24, 5 family)으로 성립한다; (ii) AF3에서 native와 G/C 교환 dsDNA가 "
        "세 번째 염기 종류와 무관하게 유사한 예측 구조·신뢰도를 보인다(탐색적 기술통계, 단일 seed 의사반복); (iii) 전역 <code>has_clash = 0.0</code> 플래그가 10/10 DNA 모델의 2.0 Å 미만 "
        "국소 중첩과 공존한다(전역 충돌 플래그 임계치 이하); (iv) AF3 <code>ranking_score</code>가 DNA 없는 apo 모델을 1위로 채점한다(순위–계면 지표 불일치). "
        "<b>주장하지 않는 것:</b> 코드의 반증, 33/33 상관의 인과성(공동유전 배제 실패 p=0.25), 염기 특이적 결합, 습식 결합, 우선권.", "body"))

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
        ["P-앵커 15-aa period-15 배열 보유 ORF (원시 16 − 비-P-앵커 3-unit 2; §2.6.5)", "14"],
        ["5′ 4-bp 반복 배열까지 짝지어진 좌표 (5 family)", "7"],
        ["단위 ↔ 반복 일치 (원시)", f"<b>{P1['matched_positions']}/{P1['total_units']} ({100 * P1['match_rate']:.0f}%)</b>"],
        ["동일 사본 9자리(27.3%) 중복 제거 후 일치", "<b>24/24 (5 family)</b>"],
    ]
    st.extend(table_split(4, "Phase 1 게놈 스캔 퍼널 (<i>E. disa</i>)", make_table(t_funnel, [280, 223], font_size=6.6, leading=8.8)))
    st.append(P(
        "원문 컨센서스 코어 <code>VKKYQQKH</code>(<code>PEV[H/N]RAAVKKYQQKH</code>)는 <i>E. disa</i>·<i>B. piniaria</i>에서 축자 일치 0건이다"
        "(코돈 변성 정규식 0 hit; 완화 6-frame 정규식 <code>[VILM][RK][RK][YF][QE][QE][RK][HKRN]</code>으로 <i>E. disa</i> 35·<i>B. piniaria</i> 31 "
        "무작위 수준 hit, ≥9/15 0건). <i>E. disa</i>의 unit은 발산형이다(예 <code>PQSNRKAVQQYTAAH</code>, <code>PQVHQEAVQRYTVTH</code>). "
        "<i>B. piniaria</i>(GCA_977969895.1; ORF 385,375 · PF14214 45 hit · 배열 ORF 18개)의 unit은 컨센서스에 더 가깝지만"
        "(<code>PEVHRESVKKYTSSK</code> 등) 교차종 재현성은 <b>미입증</b>이다 — 대표 예측 <code>CCGGGGGGCC</code>는 회문(원방향=역순 7/10, 원형 이동 최고 9/10, G/C 고정 p=0.2619, 원형 이동 p=0.3000), 18 ORF 중 동일 길이 중복 제거 5 ORF 합산 제안 17/33 &lt; 역순 19/33 &lt; 무조건 G 26/33 (조성 기대 15.5/33, 합산 조건부 p=0.4107; 원 가설 별도 장독해 14/17과 구분).", "body"))

    st.extend(h2("2.3 33/33 H→G / N→C 코드 매트릭스 — 중복 제거 24/24 병기"))
    tmat = [["Family", "ORF (chrom|strand|frame|aa0|aa1)", "ORF aa", "units", "pos4 (N→C)", "예측 3′ (5′→3′)", "관측 3′ (5′→3′)", "일치"]]
    for f in P1["families"]:
        tmat.append([f"<b>{f['id']}</b>", f"<code>{esc(f['orf'])}</code>", str(f["orf_len_aa"]), str(f["n_units"]),
                     f["pos4_NtoC"], f"<b>{f['predicted_3rd_5to3']}</b>", f"<b>{f['observed_3rd_5to3']}</b>", f"<b>{f['match']}</b>"])
    tmat.append(["<b>합계</b>", "", "", f"<b>{P1['total_units']}</b>", "", "", "", f"<b>{P1['matched_positions']}/{P1['total_units']} (100%)</b>"])
    st.extend(table_split(5, "Phase 1 코드 매트릭스 — 5 family / 7좌표 33/33 (A·B 동일 사본 9자리 제외 시 24/24); 스냅샷에서 재유도",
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
        "<b>단백질–DNA 인식의 증거가 아니다</b>(원문도 같은 한계 명시). (v) 독립 감사: 동일 사본(A 2좌표·B 2좌표) 9자리(27.3%)를 제거하면 <b>24/24 (5 family)</b>; n_eff 민감도 21.35/7.51/4.56/1.56–2.34; Thr7 예외 적용 0건(*E. disa* 33단위, *B. piniaria* 115단위); 길이·G 개수별 전체 배열 교환에서 가능한 배정 4가지 → <b>p=0.25</b>로 공동유전 배제 실패.", "body"))

    st.extend(h2("2.4 템플릿 순환성 — 없음"))
    t_tc = [
        ["항목", "상태"],
        ["UniProt <i>E. disa</i> (taxon 1664817)", "<b>0 entries</b> → 이 서열에 대한 AFDB 모델 없음"],
        ["PDB 'Helitron transposase'", "<b>7LCC</b> 하나(박쥐 Helraiser + LTS, cryo-EM 3.66 Å) — 모델 잔기 <b>110–1495</b>, N-말단 <b>1–109 미해상</b>(STPR-유사 영역)"],
        ["STPR/FMBP-1 선례", "<b>5D23</b>(1.95 Å, 13-bp) · <b>5D2Q</b>(2.40 Å, 20-bp) · <b>5D2S</b>(2.20 Å, 18-bp): 23-aa 반복(2-aa linker + 21-aa helix), 반복당 4 bp, 주로 major groove를 따라 <b>모양(shape)</b> 판독; 15-aa unit과 서열 비상동"],
        ["판정", "템플릿 순환성 없음(AF3 <code>useStructureTemplate: false</code> = <b>추론 시 템플릿 차단, MSA·학습 기억은 유지</b>; <code>templates/</code> 0개; 15/15 mmCIF <code>_ma_template</code> 0행)"],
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
        "모든 proteinChain <code>useStructureTemplate: false</code> — <b>추론 시 템플릿 차단(MSA·학습 기억은 유지)</b> · name/stem <code>[A-Za-z0-9_]+</code> · DNA 두 체인은 reverse complement. "
        "Phase 1 입력 검증 6/6 유효, 오류 0(<code>data/phase1/inputs_validation.json</code>). 조건당 seed 1개(5 diffusion samples = 실질 n=1/조건, 조건·seed 효과 미분리)이며 모든 5/5·15/15·0/31 표기는 탐색적 기술통계다.", "body"))
    st.append(Spacer(1, 4))

    # ================= 2.6 독립 통계감사 (v1.1.0) =================
    st.extend(h2("2.6 독립 통계감사(2026-12-28) — 공통조상·과적합·우연 확률·교차종"))
    st.append(P(
        "2026-12-28 독립 수리·통계 감사(GitHub v1.0.0 JSON 6종 재계산)의 검증 수치를 정확히 반영한다(<code>results/independent_audit_v1_1_0.json</code>). "
        "원시 스냅샷 <code>data/phase1/</code>은 변조하지 않았다.", "body"))
    t_fam = [
        ["패밀리", "좌표", "관측 패턴", "동일 사본"],
        ["<b>A</b>", "2", "<code>GGCGC</code>", "예 — FamA_1·FamA_2 단백질·DNA 배열 완전 동일"],
        ["<b>B</b>", "2", "<code>GGCG</code>", "예 — FamB_1·FamB_2 단백질·DNA 배열 완전 동일"],
        ["<b>C</b>", "1", "<code>GCGCC</code>", "—"],
        ["<b>G</b>", "1", "<code>GCCGC</code>", "—"],
        ["<b>F</b>", "1", "<code>CCGGG</code>", "—"],
    ]
    st.extend(table_split("2.6-1", "패밀리 5개·좌표 7개 (4·7번 잔기 제외 유사도; A·B 사본 완전 동일)", make_table(t_fam, [50, 40, 70, 313], font_size=6.2, leading=8.3)))
    st.append(P(
        "• <b>중복 제거:</b> 처음 33/33 → 동일 사본 9자리(27.3%; A 5 + B 4) 중복 제거 후 <b>24/24 (5 family)</b> 병기.<br/>"
        "• <b>n_eff 민감도:</b> 동일 사본만 완전상관 <b>21.35</b> · family 내 추가 상관 0.5 <b>7.51</b> · family=1사건 <b>4.56</b> · 공통 진화 가지 반영 <b>1.56–2.34</b> (실제 계통 독립 사건 수는 현 자료로 확정 불가).", "body"))
    t_neff = [
        ["상관관계 가정", "n_eff"],
        ["동일 사본만 완전상관", "21.35"],
        ["family 내 추가 상관 0.5", "7.51"],
        ["family 전체가 하나의 사건", "4.56"],
        ["공통 진화 가지까지 반영한 모형", "1.56–2.34"],
    ]
    st.extend(table_split("2.6-2", "유효 표본 수(n_eff) 민감도", make_table(t_neff, [330, 143], font_size=6.3, leading=8.4)))
    t_thr = [
        ["항목", "결과"],
        ["Thr7 예외 규칙(Asn→G) 적용 사례", "<b><i>E. disa</i> 33단위 0건 · <i>B. piniaria</i> 115단위 0건</b> → 예외 삭제해도 33/33 유지(예외 규칙 자체는 <b>미검증</b>)"],
        ["기본 규칙 (G/C 고정 사후 보정 p)", "0.000025"],
        ["Thr7 예외 선택", "0.000025"],
        ["다른 14위치 × 20잔기 예외", "0.000025"],
        ["모든 이진 대응표", "0.000075"],
        ["양방향 정렬", "0.000150"],
        ["양방향 + 전체 공통 이동", "0.002000"],
    ]
    st.extend(table_split("2.6-3", "Thr7 예외 규칙 과적합 감사 — 패밀리별 G/C 개수 고정 조건부", make_table(t_thr, [185, 288], font_size=6.0, leading=8.0)))
    t_chance = [
        ["귀무모형", "완전 일치 확률"],
        ["독립 33회 이진 시행", "1/8,589,934,592"],
        ["7좌표별 G/C 비율 고정", "1/1,600,000"],
        ["중복 제거 + G/C 비율 고정", "1/40,000"],
        ["4-bp 모티프 배경까지 고정", "1/5,760"],
        ["패밀리별 독립 원형 이동", "1/2,500"],
        ["모든 패밀리 공통 원형 이동", "1/20"],
        ["길이별 패밀리 전체 배열 교환", "1/24"],
        ["길이·G 개수별 전체 배열 교환 (A↔F, C↔G, B 고정 → 4가지)", "<b>1/4 (p = 0.25)</b>"],
    ]
    st.extend(table_split("2.6-4", "<i>E. disa</i> 33/33의 귀무모형별 완전 일치 확률", make_table(t_chance, [330, 143], font_size=6.0, leading=8.0)))
    t_ctrl = [
        ["정렬 방식", "전체", "중복 제거"],
        ["원래 방향", "33/33", "24/24"],
        ["역순", "15/33", "10/24"],
        ["왼쪽 1칸 이동", "11/33", "8/24"],
        ["오른쪽 1칸 이동", "11/33", "8/24"],
    ]
    st.extend(table_split("2.6-5", "역순·이동 대조 (원시·중복 제거)", make_table(t_ctrl, [233, 120, 120], font_size=6.2, leading=8.2)))
    t_bp = [
        ["항목", "결과"],
        ["대표 7/10", "예측 <code>CCGGGGGGCC</code> = <b>회문(palindrome)</b> → 역순도 7/10; 원형 이동 최고 <b>9/10</b>; G/C 고정 정확검정 p=0.2619; 원형 이동 p=0.3000"],
        ["18 ORF 중 동일 길이 중복 제거 5 ORF 합산", "제안 코드 <b>17/33</b> &lt; 역순 <b>19/33</b> &lt; <b>무조건 G 26/33</b> (조성 기반 무작위 기대 15.5/33; 합산 조건부 p=0.4107)"],
        ["원 가설의 별도 장독해 14/17", "별도 자료로 구분"],
    ]
    st.extend(table_split("2.6-6", "<i>B. piniaria</i> 교차종 재현성 — 미입증", make_table(t_bp, [150, 323], font_size=5.9, leading=7.9)))
    st.append(P(
        "<b>판정:</b> 단순 G/C 우연설은 조건부 기각되고 위치 특이 순서 대응은 강하나, <b>공동유전 가설 배제에는 통계적 검정력 부족(p=0.25)</b>; Thr7 예외 규칙은 미검증; "
        "<i>B. piniaria</i> 교차종 코드 보존은 미입증; 직접적인 단백질-DNA 판독은 미입증.", "body"))
    st.append(P(
        "<b>2.6.5 내부 재현성 잡음 해소(16 vs 14 ORF · 4/7):</b> 초기 <code>array_loci_analysis.json</code>(08 스캔)은 <b>16</b> 후보 ORF를 나열하며, 이 중 비-P-앵커 3-unit 후보 2개"
        "(<code>OZ186311.1|+|2|2479737|2481458</code>, <code>OZ186327.1|+|1|2025496|2027419</code>; <code>TSIGGNPISRYGIPE…</code>)를 제외한 <b>14 P-앵커 ORF</b>가 보고서 수치다(7 최종좌표 + 7 미확정 배열). "
        "초기 엄격 <code>CT[GC]A</code> 반복 목록에서 최종 DNA 전체가 그대로 일치하는 것은 <b>4/7</b>(FamA_1, FamA_2, FamB_1, FamB_2)이며, FamC·FamG·FamF는 <code>TTCA</code>/<code>GTCA</code>로 부분만 포착했다. "
        "최종 7좌표 단위 절단은 모두 초기 offset 절단과 다르다(+5/+7/−5 aa, FamC 4-unit 절단). 경계 재정렬과 반복 정의 변경으로 설명되나 전체 선별 이력 복원 불가로 선택 편향 크기는 <b>미확정</b>. "
        "원시 JSON은 변조하지 않았고 상세는 <code>docs/phase1-audit-2026-12-28.md</code> §10 부록에 있다.", "body"))
    st.append(P(
        "<b>권고 결론(정확히 유지):</b> “<i>E. disa에서 관찰된 완전한 서열 대응은 단순 염기 조성에 따른 무작위 기대를 크게 초과하였다. "
        "그러나 패밀리 수준의 계통적 비독립성과 제한된 교차종 재현성으로 인해 직접적인 분자 인식 기전은 확정되지 않았다.</i>”", "body"))
    st.append(Spacer(1, 4))

    # ================= Ⅲ. Phase 2 =================
    st.extend(h1("Ⅲ", "Phase 2 — AF3 3조건 × 5모델 = 15모델 (전부 템플릿-프리)"))
    st.extend(h2("3.1 체인 검증 · 템플릿-프리 · DNA 이중가닥"))
    st.append(P(
        "모든 모델은 출력 mmCIF와 full-data JSON에서 검증했다(입력 순서를 가정하지 않음): <b>chain A</b> Cα 서열 = 75-aa FamA_1 배열(75), "
        "<b>chain B</b> P 서열 = 40-nt DNA top, <b>chain C</b> P 서열 = 40-nt DNA bottom(DNA 작업); 토큰 수 A=75, B=40, C=40(DNA 작업)/A=75(apo); "
        "원자 수 A=628(15/15). 출력 체인 순서는 3개 작업 모두 제출 순서와 같다(<b>AF3 체인 재배치 없음</b>). "
        "템플릿-프리: 작업 요청 3/3 <code>useStructureTemplate: false</code> — <b>추론 시 템플릿 차단(MSA·학습 기억은 유지)</b>, <code>templates/</code> 디렉터리 0개, <b>15/15 mmCIF에서 <code>_ma_template</code> 행 0</b>. "
        f"DNA 이중가닥 무결성: 10/10 DNA 모델에서 40/40 Watson–Crick 염기쌍 형성(염기 최소 거리 {BP['native']['mean_min_base_dist_range']} Å native, "
        f"{BP['gcex']['mean_min_base_dist_range']} Å G/C 교환), B–C chain-pair ipTM {R('native', 'pair_iptm_B_C')} / {R('gcex', 'pair_iptm_B_C')}, "
        f"PAE 최소 B→C {R('native', 'pae_min_B_to_C')} / {R('gcex', 'pae_min_B_to_C')} Å.", "body"))

    st.extend(h2("3.2 DNA 연관 예측 구조 변화 (apo → +DNA; 탐색적 기술통계)"))
    t_fold = [
        ["지표 (5모델 범위)", "N native dsDNA", "G G/C 교환 dsDNA", "A apo", "Δ vs apo (N / G)", "apo 대비 표본 수준 분리"],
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
        sep = "기술적 5-vs-5" if both else "아니오(겹침; apo m0 0.45)"
        if key == "plddt_protein_CA":
            t_fold.append([f"<b>{lab}</b>", f"<b>{R('native', key, fmt)}</b>", f"<b>{R('gcex', key, fmt)}</b>", f"<b>{R('apo', key, fmt)}</b>", f"<b>{dv}</b>", sep])
        elif key == "pae_median_AA":
            t_fold.append([f"<b>{lab}</b>", f"<b>{R('native', key, fmt)}</b>", f"<b>{R('gcex', key, fmt)}</b>", f"<b>{R('apo', key, fmt)}</b>", f"<b>{dv}</b>", sep])
        elif key == "ptm":
            t_fold.append([f"<b>{lab}</b>", f"<b>{R('native', key, fmt)}</b>", f"<b>{R('gcex', key, fmt)}</b>", f"<b>{R('apo', key, fmt)}</b>", f"<b>{dv}</b>", sep])
        else:
            t_fold.append([lab, R('native', key, fmt), R('gcex', key, fmt), R('apo', key, fmt), dv, sep])
    st.extend(table_split(8, "apo 대비 DNA 연관 예측 구조 변화 — 조건별 5모델 범위와 Δ (탐색적 기술통계)",
                          make_table(t_fold, [88, 66, 66, 62, 78, 143], font_size=6.1, leading=8.2)))
    st.append(P(
        f"두 dsDNA 조건 모두 5모델에서 apo 대비 <b>DNA 연관 예측 구조 변화</b>(예측 신뢰도 상승)를 보인다(Cα pLDDT +{DV['plddt_protein_CA']['native']:.2f} / +{DV['plddt_protein_CA']['gcex']:.2f}; "
        f"PAE 중앙값 {DV['pae_median_AA']['native']:+.2f} / {DV['pae_median_AA']['gcex']:+.2f} Å; pTM +{DV['ptm']['native']:.3f} / +{DV['ptm']['gcex']:.3f}). "
        "표본 수준 5-vs-5 분리는 pLDDT(Cα/all)·PAE 중앙값·pTM에서 보이며(교환가능성 가정 시에만 정확 순열확률 단측 1/252), "
        "조건당 seed가 하나(5 diffusion samples = 실질 n=1/조건, 조건·seed 효과 미분리)이므로 <b>탐색적 기술통계(exploratory descriptive separation)</b>로만 읽는다.", "body"))

    st.extend(h2("3.3 native vs G/C 교환 — 염기 특이 판독 비분리 (탐색적 기술통계)"))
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
    st.extend(table_split(9, "native vs G/C 교환 — 비교한 31개 지표 중 완전 5-vs-5 분리 0개 (탐색적 기술통계)",
                          make_table(t_cmp, [180, 95, 95, 83], font_size=6.1, leading=8.2)))
    st.append(P(
        f"모든 범위가 겹친다. G/C 교환 DNA의 예측 신뢰도·계면 지표가 native 이상으로 높다(평균 Cα pLDDT {MN('gcex', 'plddt_protein_CA')} vs {MN('native', 'plddt_protein_CA')}; "
        f"native 우세 2/25 교차쌍; 접촉 &lt;4 Å 평균 {MN('native', 'contacts_lt4', '{:.1f}')} vs {MN('gcex', 'contacts_lt4', '{:.1f}')}). "
        "단백질–DNA 계면 예측 신뢰도(chain-pair ipTM)는 두 조건 모두 0.06–0.08로 낮고 반올림 안에서 같으며, DNA 이중가닥 자체는 B–C ipTM 0.31–0.36으로 높다.", "body"))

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

    st.extend(h2("3.5 전역 has_clash = 0.0 플래그 vs 2.0 Å 미만 국소 중첩 — 전역 충돌 플래그 임계치 이하의 국소 중첩 (DNA 10/10 모델)"))
    t_cl = [["조건", "has_clash=0", "min&lt;2.0 Å 모델", "min&lt;1.5 Å 모델", "쌍 &lt;2.0 Å", "쌍 &lt;1.5 Å", "최소 거리 (Å)", "모델당 쌍"]]
    for cond, nm in [("native", "native"), ("gcex", "G/C 교환"), ("apo", "apo")]:
        b = CL["by_condition"][cond]
        mr = "–".join(f"{x:.2f}" for x in b["min_prot_dna_dist_range"]) if b["min_prot_dna_dist_range"] else "—"
        pr = "–".join(f"{x:.0f}" for x in b["sub2_pairs_range"]) if b["sub2_pairs_range"] else "—"
        t_cl.append([nm, f"{b['n_models_has_clash_0']}/{b['n_models']}", f"{b['n_models_min_dist_lt2']}/{b['n_models']}",
                     f"{b['n_models_min_dist_lt1_5']}/{b['n_models']}", str(b["sub2_pairs_total"]), str(b["sub15_pairs_total"]), mr, pr])
    t_cl.append(["<b>합계</b>", f"<b>{CL['n_models_has_clash_0']}/15</b>", f"<b>{CL['n_models_min_dist_lt2']}/10 DNA</b>",
                 f"<b>{CL['n_models_min_dist_lt1_5']}/10 DNA</b>", f"<b>{CL['total_sub2_pairs']}</b>", f"<b>{CL['total_sub15_pairs']}</b>", "0.38", "2–54"])
    st.append(P(
        "<b><code>has_clash</code> 공식 정의:</b> AF3 <code>has_clash</code>는 <b>전역 충돌 플래그</b>로, 한 체인의 잔기 50% 초과 또는 100개 초과 충돌 원자를 기준으로 한다. "
        "15/15 모델의 0.0은 이 전역 임계치를 넘지 않았다는 뜻일 뿐이며, 아래 2.0 Å 미만 <b>국소 중첩(전역 충돌 플래그 임계치 이하)</b>을 배제하지 못한다.", "body"))
    st.extend(table_split(11, "전역 has_clash 플래그 vs 재계산 단백질–DNA 중원자 국소 중첩", make_table(t_cl, [48, 44, 58, 58, 46, 44, 62, 43], font_size=6.0, leading=8.0)))
    top_res = ", ".join(f"res {r}({n}쌍)" for r, n in CL["sub2_pair_residue_top"][:8])
    ex = "; ".join(f"{e['protein_res']} {e['protein_aa']}–{e['dna_chain']}{e['dna_res']} {e['dna_comp']} {e['dist']} Å" for e in CL["sub2_residue_top_examples"][:3])
    st.append(P(
        f"겹침 다발 잔기: {top_res}. 예: {ex}. <code>has_clash</code> 플래그는 15/15 모델에서 0.0인데, 이는 전역 임계치를 넘지 않았다는 뜻이며 임계치 이하 국소 중첩들을 배제하지 못한다.", "body"))

    st.extend(h2("3.6 ranking_score 역전 — 순위–계면 지표 불일치(알고리즘 결함 아님)"))
    t_rk = [["조건", "m0", "m1", "m2", "m3", "m4", "최고"]]
    for cond, nm in [("apo", "apo"), ("native", "native"), ("gcex", "G/C 교환")]:
        v = [x["ranking_score"] for x in RT["by_condition"][cond]]
        t_rk.append([nm] + [f"{x:.2f}" for x in v] + [f"<b>{max(v):.2f}</b>"])
    st.extend(table_split(12, "AF3 ranking_score (조건별 5모델)", make_table(t_rk, [60, 60, 60, 60, 60, 60, 86], font_size=6.5, leading=8.6)))
    st.append(P(
        f"15개 모델 전체에서 가장 높은 <code>ranking_score</code>는 DNA 없는 <b>apo m0({RT['apo_m0_ranking_score']:.2f})</b>이며, "
        f"native 최고(0.40)·G/C 교환 최고(0.37)보다 높다. apo m0는 DNA 복합체 {RT['n_dna_models_beaten_by_apo_m0']}/{RT['n_dna_models']}개를 앞선다. "
        "공식 산식 <code>ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code>에서 apo는 pTM·fraction_disordered가 높아 생기는 "
        "<b>예상된 순위–계면 지표 불일치(알고리즘 결함 아님)</b>이며, 계면 지표(chain-pair ipTM·PAE)는 별도로 보고한다. ranking 기반 모델 선택은 리간드 없는 모델을 고르게 된다.", "body"))
    st.append(Spacer(1, 4))

    # ================= figures =================
    st.extend(h1("Ⅲ-그림", "그림 1–3"))
    st.append(figure_block(1, "fig1_code_matrix_33of33.png",
                           "Phase 1 코드 매트릭스(5 family·7좌표 33/33), 반복 배열과 세 번째 염기, 게놈 스캔 퍼널, 검증 요약(선행 감사 0·템플릿 순환성 0·B. piniaria 부분)."))
    st.append(figure_block(2, "fig2_apo_vs_dna_15models.png",
                           "apo vs native vs G/C 교환 — A Cα pLDDT · B 단백질 내 PAE 중앙값 · C pTM · D chain-pair ipTM · E PAE A→가닥 · F DNA pLDDT (15모델)."))
    st.append(figure_block(3, "fig3_clash_ranking_pos4_slip.png",
                           "전역 has_clash 플래그 vs 임계치 이하 국소 중첩(A) · ranking_score 역전(B) · pos4 접촉 미끄러짐 지도(C). (그림 파일은 v1.0.0 동결)"))

    # ================= 보충자료 S1 (v1.2.0, Boltz-2) =================
    st.extend(h1("Ⅲ-S", "보충자료 S1 — Cross-engine sensitivity analysis (Boltz-2 Scientific 5 vs 5; v1.2.0)"))
    st.append(P(
        "<b>이 절의 성격.</b> v1.2.0에서 추가한 <b>교차엔진 민감도 분석(Cross-engine sensitivity analysis)</b>이다. 2026-12-29 독립 감사(조건부 GO — 보충자료 수준 편입 승인, 핵심 결론 승격 보류)를 반영해, "
        "AF3 감사(§3)와 같은 세 서열(A 75-aa FamA_1 배열 · B 40-nt DNA top · C 40-nt DNA bottom)을 두 번째 구조예측 엔진 <b>Boltz-2</b>로 돌린 결과를 원시 출력에서 직접 재검산한 것이다. "
        "<b>독립적인 구조 검증이 아니며</b>, 엔진 선택에 따른 결과의 강건성·민감도를 보이는 보충자료다. 아래 수치는 모두 <b>탐색적 기술통계</b>이며 추론적 p값은 없다.", "body"))
    st.extend(h2("S1.1 무엇을 돌렸나 — 파라미터 · 조건"))
    st.append(P(
        "<b>엔진·실행</b>: Boltz-2 (boltz-community 2.10.12; boltz2nb 2.1.4; Colab Tesla T4 15.6 GB), 2026-12-29 07:58 KST(G/C 교환; UTC 2026-12-28T22:58:23Z) · 08:08 KST(native; UTC 23:08:39Z). "
        "사슬 A = FamA_1 75-aa 배열, B/C = 각 40-nt top/bottom 가닥(AF3 입력과 동일; native 반복 <code>CTGACTGACTCACTGACTCA</code> 3번째 GGCGC, G/C 교환 <code>CTCACTCACTGACTCACTGA</code> 3번째 CCGCG). "
        "<b>Boltz-2 Scientific 프리셋</b>: <code>diffusion_samples=5</code>, <code>recycling_steps=5</code>, <code>sampling_steps=200</code>, <code>step_scale=1.638</code>, <code>max_msa_seqs=8192</code>, "
        "<code>subsample_msa=True</code>(<code>num_subsampled_msa=1024</code>), <code>msa_pairing_strategy=greedy</code>, <code>max_parallel_samples=5</code>, <code>write_full_pae=True</code>, <code>output_format=pdb</code>, "
        "<code>--use_msa_server</code>, <code>use_potentials=True</code>; <code>--seed</code> 미설정(Boltz-2 기본값); 템플릿 항목 없음 → <b>DNA 서열당 5모델(5 vs 5)</b>.", "body"))
    st.append(P(
        "<b>모든 수치와 함께 반드시 병기하는 조건</b>: (i) <code>step_scale=1.638</code> (Boltz-2 기본 1.5와 다름); (ii) <b><code>use_potentials=True</code></b> — 추론 시물리적 potentials가 개입하므로 아래 <code>&lt;2.0 Å</code> 충돌 결과는 AF3(potentials 없음)와의 <b>순수 정확도 비교로 해석하면 안 된다</b>; "
        "(iii) <code>--use_msa_server</code>가 단일서열 입력에서 <b>query 서열만 반환</b>(MSA CSV에 동일 query 행 2개 = <b>고유 서열 1개; query-only 단일서열 MSA</b>); (iv) DNA 서열당 1회 실행·명시적 random seed 없음 → 확산 표본 5개는 생물학적 반복이 아님; "
        "(v) <b>모델 m0–m4는 <code>confidence_score</code> 내림차순 정렬</b>(두 조건 모두 단조 비증가 확인) — 모델 번호는 신뢰도 순위이며 조건 간 대응표본이 아니므로 <b>대응표본 비교·추론적 p값 없음</b>; (vi) Boltz-2 apo 실행 없음 → apo 비교 없음. "
        "초기 1-샘플 탐색 실행(<code>recycling_steps=3</code>, <code>diffusion_samples=1</code>, <code>use_potentials=False</code>; native 1 + G/C 교환 2회)은 <code>data/boltz2/exploratory_1samp/</code>에 기록만 하고 아래 비교에서 제외했다.", "body"))
    st.extend(h2("S1.2 방향 인덱싱 검증 — pair_chains_iptm vs pair_chains_pae"))
    st.append(P(
        "같은 JSON 안에서 <code>pair_chains_iptm</code>과 <code>pair_chains_pae</code>의 인덱스 관습이 <b>서로 반대</b>다. Boltz-community 2.10.12(<code>src/boltz/model/layers/confidence_utils.py</code>)의 <code>compute_ptms</code>는 사슬쌍 마스크를 "
        "<code>(asym_id[:, None, :] == idx1) * (asym_id[:, :, None] == idx2)</code> — <b>열 = chain idx1, 행 = chain idx2</b> — 로 만들고, PAE 행렬은 <b>행 = 정렬 기준(aligned) 토큰, 열 = 채점(scored) 토큰</b>이다. "
        "따라서 <b><code>pair_chains_iptm[0][1]</code>은 내부적으로 B행 × A열 = DNA 사슬 B 프레임에서 채점한 단백질 A의 iPTM</b>이다. 반면 <code>compute_pae_summaries</code>는 "
        "<code>(asym_id.unsqueeze(-1) == idx1)</code>[행] × <code>(asym_id.unsqueeze(-2) == idx2)</code>[열]이므로 <b><code>pair_chains_pae[0][1]</code>은 A행 × B열 = 단백질 A에 정렬했을 때 DNA B의 접촉가중 평균 PAE</b>(통상적인 A→B PAE 방향)다. "
        "즉 같은 <code>[0][1]</code> 항목이 두 행렬에서 서로 반대 정렬 프레임을 가리킨다.", "body"))
    st.append(P(
        f"<b>원시 배열 재검산(10모델 전수)</b>: (a) PAE 행렬에서 Boltz <code>tm_function</code>과 같은 d0 = 1.24·(155−15)<sup>1/3</sup>−1.8 = 4.6387로 계산한 순서형 iPTM 근사값은 "
        f"B/C행×A열이 A행×B/C열보다 <b>10/10 모델</b>에서 크며, 이는 <code>pair_chains_iptm[0][1] &gt; [1][0]</code> 및 <code>[0][2] &gt; [2][0]</code>와 <b>10/10 모델</b>에서 같은 순서다 "
        f"(기대값 PAE로 계산하면 절대 iPTM은 낮게 나오므로 방향 판별에만 사용). (b) 구조 기반 접촉 프록시(잔기–뉴클레오타이드 중원자 거리 &lt;8 Å)로 재계산한 접촉가중 평균 PAE는 A행 블록과 <b>10/10 모델</b>에서 일치한다 "
        f"(직접 A행 배정 평균 |Δ| = {B2DV['empirical_pae_contact_proxy']['mean_abs_diff_if_direct']:.2f} Å vs 전치 배정 {B2DV['empirical_pae_contact_proxy']['mean_abs_diff_if_transposed']:.2f} Å). "
        "아래 표기의 내부 프레임: <b>가닥평균 pair-ipTM</b> = <code>pair_chains_iptm[0][1]</code>·<code>[0][2]</code> 평균(DNA B/C 프레임에서 채점한 단백질 A); "
        "<b>평균 PAE</b> = A행 블록 <code>pae[A→B]</code>·<code>pae[A→C]</code> 평균(단백질 A에 정렬해 DNA를 채점); PAE 최솟값도 같은 A행 블록을 쓴다.", "body"))
    st.extend(h2("S1.3 모델별 결과·요약 통계 (Boltz-2 Scientific 5 vs 5)"))
    st.append(P(
        f"조건별 5모델 중앙값(범위는 표 S1-1): <b>가닥평균 pair-ipTM</b> native <b>{B2S['native']['strand_avg_pair_iptm']['median']:.3f}</b> ({B2S['native']['strand_avg_pair_iptm']['min']:.3f}–{B2S['native']['strand_avg_pair_iptm']['max']:.3f}) vs G/C 교환 <b>{B2S['gcex']['strand_avg_pair_iptm']['median']:.3f}</b> ({B2S['gcex']['strand_avg_pair_iptm']['min']:.3f}–{B2S['gcex']['strand_avg_pair_iptm']['max']:.3f}); "
        f"<b>평균 PAE(A행 블록)</b> <b>{B2S['native']['mean_pae_A_rows']['median']:.2f} Å</b> ({B2S['native']['mean_pae_A_rows']['min']:.2f}–{B2S['native']['mean_pae_A_rows']['max']:.2f}) vs <b>{B2S['gcex']['mean_pae_A_rows']['median']:.2f} Å</b> ({B2S['gcex']['mean_pae_A_rows']['min']:.2f}–{B2S['gcex']['mean_pae_A_rows']['max']:.2f}).", "body"))
    st.append(P(
        f"<b>PAE 최솟값 — 두 정의를 분리 표기</b>: ① <b>가닥별 최솟값 산술평균</b>(모델별 <code>min pae[A→B]</code>와 <code>min pae[A→C]</code>의 평균)의 중앙값 <b>{B2S['native']['pae_min_strand_avg']['median']:.3f} Å vs {B2S['gcex']['pae_min_strand_avg']['median']:.3f} Å</b>; "
        f"② <b>두 A행 블록 전체(<code>pae[A→B] ∪ pae[A→C]</code>) 전역 최솟값</b>의 중앙값 <b>{B2S['native']['pae_min_block_global']['median']:.2f} Å vs {B2S['gcex']['pae_min_block_global']['median']:.2f} Å</b>. "
        f"(반대 방향 <code>pae[B→A]</code>·<code>pae[C→A]</code>까지 합친 4블록 합집합은 {B2S['native']['pae_min_four_block_global']['median']:.2f} vs {B2S['gcex']['pae_min_four_block_global']['median']:.2f} Å.)", "body"))
    st.append(P(
        f"<b>기타(중앙값)</b>: 단백질 평균 Cα pLDDT <b>{B2S['native']['plddt_CA_mean']['median']:.1f}</b> (native; {B2S['native']['plddt_CA_mean']['min']:.1f}–{B2S['native']['plddt_CA_mean']['max']:.1f}) vs <b>{B2S['gcex']['plddt_CA_mean']['median']:.1f}</b> (G/C 교환; {B2S['gcex']['plddt_CA_mean']['min']:.1f}–{B2S['gcex']['plddt_CA_mean']['max']:.1f}); "
        f"<code>confidence_score</code> {B2S['native']['confidence_score']['median']:.3f} vs {B2S['gcex']['confidence_score']['median']:.3f}; "
        f"<b>단백질–DNA 중원자 &lt;2.0 Å 접촉: 0/10 모델·0쌍</b>(최소 거리 <b>{B2CE['boltz2_clash_pooled']['min_dist'][0]:.2f}–{B2CE['boltz2_clash_pooled']['min_dist'][1]:.2f} Å</b>; native {B2CE['boltz2']['native']['min_dist_range'][0]:.2f}–{B2CE['boltz2']['native']['min_dist_range'][1]:.2f}, G/C 교환 {B2CE['boltz2']['gcex']['min_dist_range'][0]:.2f}–{B2CE['boltz2']['gcex']['min_dist_range'][1]:.2f}); "
        f"2.0–3.5 Å 접촉 {B2S['native']['contacts_2_3p5']['median']:.0f} vs {B2S['gcex']['contacts_2_3p5']['median']:.0f}; &lt;4.0 Å 쌍 {B2S['native']['contacts_lt4']['median']:.0f} vs {B2S['gcex']['contacts_lt4']['median']:.0f}. "
        f"반대 방향(<code>pair_chains_iptm[1][0]</code>·<code>[2][0]</code>) 중앙값은 {B2S['native']['reverse_strand_avg_pair_iptm']['median']:.3f} vs {B2S['gcex']['reverse_strand_avg_pair_iptm']['median']:.3f}이며 CSV/JSON에 양쪽 모두 기록했다.", "body"))
    t_b2 = [["조건", "m", "conf", "pTM", "ipTM", "가닥평균\npair-ipTM", "평균 PAE\n(Å)", "PAE 최소①\n(Å)", "PAE 최소②\n(Å)", "Cα\npLDDT", "<2 Å", "2–3.5 Å", "<4 Å", "min d\n(Å)", "PAE A→B\n평균 (Å)", "PAE A→C\n평균 (Å)"]]
    for r in B2M:
        t_b2.append([r["short"], str(r["model"]), f"{r['confidence_score']:.3f}", f"{r['ptm']:.3f}", f"{r['iptm']:.3f}",
                     f"{r['strand_avg_pair_iptm']:.3f}", f"{r['mean_pae_A_rows']:.2f}", f"{r['pae_min_strand_avg']:.3f}",
                     f"{r['pae_min_block_global']:.2f}", f"{r['plddt_CA_mean']:.1f}", str(r["contacts_lt2"]),
                     str(r["contacts_2_3p5"]), str(r["contacts_lt4"]), f"{r['min_prot_dna_dist']:.2f}",
                     f"{r['mean_pae_A_to_B']:.2f}", f"{r['mean_pae_A_to_C']:.2f}"])
    st.extend(table_split("S1-1", "Boltz-2 Scientific 5 vs 5 모델별 값 (B2-N = native, B2-G = G/C 교환; m = confidence_score 순위; data/boltz2/에서 재계산)",
                          make_table(t_b2, [21, 12, 25, 24, 24, 32, 28, 29, 29, 24, 18, 25, 20, 24, 28, 28], font_size=5.6, leading=7.4)))
    st.append(Spacer(1, 4))
    st.extend(h2("S1.4 분포 중첩 — 중첩 임계값과 고신뢰 native 표본 2개"))
    st.append(P(
        "신뢰도 순위로 정렬한 가닥평균 pair-ipTM(3자리 표기)은 native 0.820, 0.835, 0.594, 0.588, 0.521; G/C 교환 0.841, 0.810, 0.803, 0.784, 0.765이다. "
        "<b>native 표본 2개(m0 0.8199, m1 0.8349)가 G/C 교환 분포(0.7646–0.8409) 안에 들어와</b> 교환군 5개 중 3개보다 높다. "
        "중첩 임계값별 개수(가닥평균 pair-ipTM, 3자리 표기값 기준): <b>≥0.75 → 2/5 vs 5/5 · ≥0.80 → 2/5 vs 3/5 · ≥0.82 → 2/5 vs 1/5(순서 역전)</b>. "
        "단 비반올림 값(0.81986)으로 판정하면 ≥0.82는 1/5 vs 1/5(동률)이고, 두 가닥 값의 모델별 최댓값을 쓰면 2/5 vs 1/5다. "
        "따라서 중앙값 차이는 주로 <b>native의 낮은 점수 표본 3개(m2–m4)</b>에서 나오며, 두 분포의 위쪽 끝 사이에 간극이 있는 것은 아니다. "
        "이것은 한 번의 실행에서 나타난 <b>신뢰도 점수의 이질성</b>으로만 기술하며, 어떤 물리적 결합 상태나 확률도 여기서 추론하지 않는다.", "body"))
    th3 = B2TH["rounded_3dp_as_tabulated"]
    t_th = [["임계값 (가닥평균 pair-ipTM)", "native", "G/C 교환", "비고"],
            ["≥0.75", f"{th3['ge_0.75']['native_n']}/5", f"{th3['ge_0.75']['gcex_n']}/5", "native m0·m1"],
            ["≥0.80", f"{th3['ge_0.80']['native_n']}/5", f"{th3['ge_0.80']['gcex_n']}/5", "native m0·m1 / G/C m0·m2·m4"],
            ["≥0.82 (3자리 표기값)", f"{th3['ge_0.82']['native_n']}/5", f"{th3['ge_0.82']['gcex_n']}/5", "순서 역전"],
            ["≥0.82 (비반올림 0.81986)", "1/5", "1/5", "동률(m1 vs m0)"]]
    st.extend(table_split("S1-2", "ipTM 중첩 임계값 분포 (Boltz-2 Scientific 5 vs 5; 추론적 검정 아님)",
                          make_table(t_th, [150, 70, 70, 173], font_size=6.2, leading=8.3)))
    st.append(P(
        "<b>권고 영문 문장(원문 그대로)</b>: “In one query-only Boltz-2 run per DNA sequence, the G/C-exchanged construct showed a higher median strand-averaged pair-ipTM (0.803 vs 0.594) "
        "and lower median mean PAE (7.38 vs 14.29 Å) than the native construct. The score distributions overlapped, with two native samples achieving comparably high interface confidence. "
        "These observations do not establish differential binding affinity or base-specific recognition.”", "body"))
    st.append(P(
        "<b>한국어 해석</b>: 단일서열 조건의 Boltz-2 예측에서 G/C 교환군은 native보다 높은 사슬쌍 ipTM 중앙값과 낮은 평균 PAE 중앙값을 나타냈다. "
        "두 조건의 점수 분포는 중첩되었으며 native에서도 두 모델이 유사하게 높은 인터페이스 신뢰도를 나타냈다. 이러한 관찰만으로 결합 친화도의 차이나 염기 특이적 인식을 확립할 수 없다.", "body"))
    st.extend(h2("S1.5 AF3 감사와의 교차 비교 (같은 정의로 재계산)"))
    st.append(P(
        "변경하지 않은 AF3 원시 <code>full_data</code> PAE 행렬로 같은 양을 재계산했다(표 S1-3). AF3 가닥평균 pair-ipTM 중앙값은 native·G/C 교환 모두 "
        f"{B2CE['af3']['native']['strand_avg_pair_iptm']['median']:.3f}(범위 {B2CE['af3']['native']['strand_avg_pair_iptm']['min']:.2f}–{B2CE['af3']['native']['strand_avg_pair_iptm']['max']:.2f}; ≥0.75 0/5), "
        f"평균 PAE(A행 블록) {B2CE['af3']['native']['mean_pae_A_rows']['median']:.2f} vs {B2CE['af3']['gcex']['mean_pae_A_rows']['median']:.2f} Å, "
        f"PAE 최소① {B2CE['af3']['native']['pae_min_strand_avg']['median']:.2f} vs {B2CE['af3']['gcex']['pae_min_strand_avg']['median']:.2f} Å · ② {B2CE['af3']['native']['pae_min_block_global']['median']:.1f} vs {B2CE['af3']['gcex']['pae_min_block_global']['median']:.1f} Å, "
        f"Cα pLDDT 중앙값 {B2CE['af3']['native']['plddt_CA']['median']:.2f} vs {B2CE['af3']['gcex']['plddt_CA']['median']:.2f}이다.", "body"))
    st.append(P(
        f"<b>&lt;2.0 Å 중원자 접촉</b>: AF3 <b>10/10 모델·{B2CE['af3_clash_pooled']['total_sub2_pairs']}쌍</b> ({B2CE['af3_clash_pooled']['total_sub15_pairs']}쌍 &lt;1.5 Å; 최소 {B2CE['af3_clash_pooled']['min_dist'][0]:.2f} Å; native {B2CE['af3']['native']['sub2_pairs_total']}쌍, G/C 교환 {B2CE['af3']['gcex']['sub2_pairs_total']}쌍) "
        f"vs Boltz-2 <b>0/10 모델·0쌍</b>(최소 {B2CE['boltz2_clash_pooled']['min_dist'][0]:.2f}–{B2CE['boltz2_clash_pooled']['min_dist'][1]:.2f} Å). "
        "<b>단, Boltz-2는 <code>use_potentials=True</code>로 돌렸고 AF3는 아니므로 이 차이를 두 엔진의 순수 정확도 비교로 해석하면 안 된다.</b>", "body"))
    st.append(P(
        "두 엔진은 계면 신뢰도 요약의 방향과 크기가 다르다: AF3에서는 native와 G/C 교환이 31개 비교 지표에서 분리되지 않았으나(pair-ipTM 0.06–0.08), "
        "이번 Boltz-2 단일서열 실행(DNA 서열당 1회)에서는 G/C 교환군의 중앙값이 더 높다. Boltz-2 모델의 절대 pLDDT(Cα 39.5–45.0 vs AF3 72.4–75.3)가 매우 낮은 것은 "
        "query-only 단일서열 MSA 조건과 겹치지만, AlphaFold Server가 실제 사용한 내부 MSA 깊이는 이 감사에서 확인되지 않았으므로(내보낸 AF3 a3m에는 paired 445행·unpaired 1013행) "
        "pLDDT 격차를 MSA 부족만으로 단정하지 않는다 — 엔진 보정 차이도 기여할 수 있다. 국소 pLDDT와 사슬 간 ipTM은 서로 다른 양이며 논리적 충돌 없이 공존할 수 있다. "
        "두 엔진이 이 점에서 다르므로 이 절은 <b>엔진 선택의 민감도 분석</b>이며, 독립적인 구조 검증도 아니고 두 엔진이 동일한 구조적 결론에 이른다는 뜻도 아니다.", "body"))
    ce = B2CE
    t_ce = [["지표 (같은 정의로 재계산)", "AF3\nnative", "AF3\nG/C 교환", "Boltz-2\nnative", "Boltz-2\nG/C 교환"]]
    t_ce.append(["가닥평균 pair-ipTM 중앙값", f"{ce['af3']['native']['strand_avg_pair_iptm']['median']:.3f}", f"{ce['af3']['gcex']['strand_avg_pair_iptm']['median']:.3f}",
                 f"{ce['boltz2']['native']['strand_avg_pair_iptm']['median']:.3f}", f"{ce['boltz2']['gcex']['strand_avg_pair_iptm']['median']:.3f}"])
    t_ce.append(["평균 PAE (A행 블록), Å", f"{ce['af3']['native']['mean_pae_A_rows']['median']:.2f}", f"{ce['af3']['gcex']['mean_pae_A_rows']['median']:.2f}",
                 f"{ce['boltz2']['native']['mean_pae_A_rows']['median']:.2f}", f"{ce['boltz2']['gcex']['mean_pae_A_rows']['median']:.2f}"])
    t_ce.append(["PAE 최소① 가닥별 최솟값 평균, Å", f"{ce['af3']['native']['pae_min_strand_avg']['median']:.2f}", f"{ce['af3']['gcex']['pae_min_strand_avg']['median']:.2f}",
                 f"{ce['boltz2']['native']['pae_min_strand_avg']['median']:.3f}", f"{ce['boltz2']['gcex']['pae_min_strand_avg']['median']:.3f}"])
    t_ce.append(["PAE 최소② A행 블록 전역 최솟값, Å", f"{ce['af3']['native']['pae_min_block_global']['median']:.1f}", f"{ce['af3']['gcex']['pae_min_block_global']['median']:.1f}",
                 f"{ce['boltz2']['native']['pae_min_block_global']['median']:.2f}", f"{ce['boltz2']['gcex']['pae_min_block_global']['median']:.2f}"])
    t_ce.append(["Cα pLDDT 중앙값", f"{ce['af3']['native']['plddt_CA']['median']:.2f}", f"{ce['af3']['gcex']['plddt_CA']['median']:.2f}",
                 f"{ce['boltz2']['native']['plddt_CA']['median']:.1f}", f"{ce['boltz2']['gcex']['plddt_CA']['median']:.1f}"])
    t_ce.append(["&lt;2.0 Å 접촉 모델 / 쌍", f"{ce['af3']['native']['n_models_min_lt2']}/5 · {ce['af3']['native']['sub2_pairs_total']}쌍",
                 f"{ce['af3']['gcex']['n_models_min_lt2']}/5 · {ce['af3']['gcex']['sub2_pairs_total']}쌍",
                 f"{ce['boltz2']['native']['n_models_min_lt2']}/5 · {ce['boltz2']['native']['sub2_pairs_total']}쌍",
                 f"{ce['boltz2']['gcex']['n_models_min_lt2']}/5 · {ce['boltz2']['gcex']['sub2_pairs_total']}쌍"])
    t_ce.append(["최소 중원자 거리 범위, Å", f"{ce['af3']['native']['min_dist_range'][0]:.2f}–{ce['af3']['native']['min_dist_range'][1]:.2f}",
                 f"{ce['af3']['gcex']['min_dist_range'][0]:.2f}–{ce['af3']['gcex']['min_dist_range'][1]:.2f}",
                 f"{ce['boltz2']['native']['min_dist_range'][0]:.2f}–{ce['boltz2']['native']['min_dist_range'][1]:.2f}",
                 f"{ce['boltz2']['gcex']['min_dist_range'][0]:.2f}–{ce['boltz2']['gcex']['min_dist_range'][1]:.2f}"])
    st.extend(table_split("S1-3", "AF3 vs Boltz-2 — 같은 정의로 재계산한 교차 비교 (AF3는 potentials 없음; Boltz-2는 use_potentials=True — &lt;2 Å 비교는 순수 정확도 비교 아님)",
                          make_table(t_ce, [160, 78, 78, 78, 78], font_size=6.2, leading=8.3)))
    st.append(Spacer(1, 4))
    st.extend(h2("S1.6 이 관찰이 확립하지 않는 것 · 추가 대조 권고"))
    st.append(P(
        "이 관찰은 결합 친화도의 차이나 염기 특이적 인식을 확립하지 않는다. G/C 교환 구성이 더 유리하다거나, 결합이 더 강하다거나, 어떤 결합확률이나 자유에너지 상의 안정성이 있다는 뜻이 아니며, "
        "점수 이질성에서 두 가지 물리적 결합 상태를 추론하지 않는다. 또한 #135 가설에 대한 반박도 아니다(친화도 측정 없음; 75-aa 단편; 서열당 1회 실행; apo 실행 없음; seed 반복 없음). "
        "2026-12-29 독립 감사가 권고한 미실행 대조: 독립 random seed 반복(재현성 주장 시 최상 우선), Boltz-2 apo(이 엔진에서 DNA 연관 주장 시 필요), AT-only(낮은 우선순위).", "body"))
    st.append(figure_block(4, "fig_boltz2_sensitivity.png",
                           "Cross-engine sensitivity analysis — (A) AF3 vs Boltz-2 가닥평균 pair-ipTM과 중첩 임계값 · (B) 평균 PAE(A행 블록) · (C) PAE 최소 두 정의 · (D) &lt;2.0 Å 중원자 접촉(AF3 10/10·143쌍 vs Boltz-2 0/10·0쌍; use_potentials=True 조건)."))

    # ================= Ⅳ. 논의 =================
    st.extend(h1("Ⅳ", "논의와 정직한 해석"))
    st.append(P(
        "1. <b>서열 규칙은 이 표본에서 실제이지만 상관이며, 공동유전은 배제되지 않는다.</b> <i>E. disa</i> 7좌표·5 family 33/33을 게놈에서 독립 재유도해 확인했고, A·B 동일 사본 9자리(27.3%)를 제거하면 <b>24/24(5 family)</b>다. 독립 감사는 단순 G/C 우연설을 조건부 기각하고 위치 특이 순서 대응을 강하게 지지하나(e.g. 1/40,000 중복 제거+G/C 고정), 길이·G 개수별 전체 배열 교환에서는 가능한 배정이 4가지뿐이라 <b>p=0.25</b>로 <b>공동유전 가설 배제에 실패</b>한다(통계적 검정력 부족). n_eff 민감도 21.35/7.51/4.56/1.56–2.34; Thr7 예외는 0건 적용·미검증; <i>B. piniaria</i> 교차종 재현성은 미입증(회문·17/33 vs 26/33).", "body"))
    st.append(P(
        "2. <b>AF3는 75-aa 배열의 DNA 연관 예측 구조 변화를 보인다.</b> dsDNA를 넣으면 Cα pLDDT 64.7–65.4 → 72.4–74.5 / 74.1–75.3, 단백질 내 PAE 중앙값 "
        "19.6–21.4 → 6.9–7.2 / 6.9–7.3 Å, pTM 0.25–0.27 → 0.31–0.32로 예측 신뢰도가 상승한다(조건당 5모델 전부, 표본 수준 분리). "
        "조건당 seed가 1개(5 diffusion samples = 실질 n=1/조건, 조건·seed 효과 미분리)라 <b>탐색적 기술통계</b>이며, ‘배열이 dsDNA와 함께 예측 신뢰도 상승을 보인다’는 약한 진술만 지지한다.", "body"))
    st.append(P(
        "3. <b>염기 특이 판독은 검출되지 않는다(탐색적 기술통계).</b> 코드가 제안대로 읽힌다면 native dsDNA가 G/C 교환 dsDNA보다 canonical register에서 우선해야 한다. "
        "실제로는 31개 지표 어디에서도 두 조건이 분리되지 않고, G/C 교환의 평균 Cα pLDDT가 오히려 약간 높으며, canonical register는 0/10 모델에서만 "
        "재현된다. pos4 잔기가 canonical 3번째 염기 위치를 접촉한 경우는 50쌍 중 2쌍, 코드 일치는 top-strand 기준 1/50(native)·contacted base 기준 "
        "2/50(native 1 + G/C 교환 1, 반대 가닥)이다. 펩타이드는 groove에 앉지만 모델마다 register가 미끄러지고 극성이 뒤집힌다 — STPR 모양 판독 "
        "선례(5D23/5D2Q/5D2S)와 일관되며, 이 75-aa 단편에서 염기 특이 판독과는 일관되지 않는다.", "body"))
    st.append(P(
        "4. <b>이것이 반증은 아닌 이유.</b> 모델링한 단편은 75 aa(5 units)뿐이고, 전장 FamA_1 ORF는 1034 aa(FamA_2는 1863 aa로 PIF1 helicase "
        "도메인과 동일 배열을 가짐)다. 조건당 seed가 하나이고 6종 설계 중 3종만 실행했다(역순·unit-swap·H↔N 치환 135003–135005 미실행). "
        "AF3는 결합 친화도를 보고하지 않으며 결합을 증명하지도 반증하지도 않는다. dsDNA도 40 bp(20-bp 반복)로 짧고, 습식 실험 데이터는 없다.", "body"))
    st.append(P(
        "5. <b>방법론적 발견.</b> (i) <code>has_clash = 0.0</code>은 전역 충돌 플래그(체인 50% 초과 또는 100개 초과 충돌 원자) 기준이며 15/15 모델에서 반환되었지만, "
        "10/10 DNA 모델에 2.0 Å 미만 단백질–DNA 중원자 겹침이 있다(143쌍, 53쌍 &lt;1.5 Å, 최소 0.38 Å) — 전역 충돌 플래그 임계치 이하의 국소 중첩이다. (ii) <code>ranking_score</code>는 "
        "DNA 없는 apo m0(0.45)에서 가장 높다 — 공식 산식 <code>0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code>상 예상되는 순위–계면 지표 불일치(알고리즘 결함 아님)다. "
        "(iii) 조성·구조만 같은 염기 교환 대조 없이 DNA 연관 예측 구조 변화만 보았다면 오도되었을 것이다 — G/C 교환 대조도 같은 크기의 예측 신뢰도 상승을 보인다. "
        "(iv) <code>useStructureTemplate: false</code>는 추론 시 템플릿 차단일 뿐 MSA·학습 기억은 유지된다.", "body"))
    st.append(P(
        "6. <b>교차엔진 민감도(v1.2.0, Boltz-2 Scientific 5 vs 5; 보충자료 S1).</b> 같은 세 서열에서 Boltz-2 Scientific 실행(query-only MSA, DNA 서열당 5 확산 표본, "
        "<code>use_potentials=True</code>, <code>step_scale=1.638</code>, confidence 순위 모델, seed 미설정)은 G/C 교환 구성에 대해 더 높은 가닥평균 pair-ipTM 중앙값(0.803 vs 0.594)과 "
        "더 낮은 평균 PAE 중앙값(7.38 vs 14.29 Å)을 보였고, &lt;2.0 Å 접촉은 0/10 모델(최소 2.40–2.44 Å)이었다. 그러나 점수 분포는 중첩하고(native 표본 2개가 G/C 교환 범위에 들어옴), "
        "중첩 임계값별 개수는 임계값에 따라 달라지며(≥0.75 2/5 vs 5/5; ≥0.80 2/5 vs 3/5; 3자리 표기값 ≥0.82 2/5 vs 1/5 — 비반올림은 1/5 vs 1/5 동률), "
        "같은 JSON 안에서 <code>pair_chains_iptm</code>과 <code>pair_chains_pae</code>의 인덱스 방향이 반대다(원시 배열과 v2.10.12 소스로 검증; §S1.2). "
        "따라서 엔진 선택이 AF3(native·G/C 교환 분리 안 됨)와 다른 계면 신뢰도 결과를 낳는다 — 엔진 선택의 민감도 분석이며, 독립적인 구조 검증도 아니고 결합 친화도 차이나 염기 특이적 인식을 확립하지 않는다.", "body"))

    # ================= Ⅴ. 한계 =================
    st.extend(h1("Ⅴ", "한계와 자기반증"))
    st.append(P(
        "1. 대표 1종·1 family(FamA_1, 75 aa)만 모델링; 전장 transposase와 다른 종/family는 미모델링.<br/>"
        "2. <b>단일 seed 의사반복:</b> 조건당 seed 1개(5 diffusion samples = 실질 n=1/조건, 조건·seed 효과 미분리), 생물학적 반복 아님; 모든 5/5·15/15·0/31 표기는 <b>탐색적 기술통계(exploratory descriptive separation)</b>이며 확증적 유의성 주장 없음.<br/>"
        "3. 준비한 6조건 중 3조건만 실행; 역순·unit-swap·H↔N 치환 대조는 NOT EXECUTED로 패키지.<br/>"
        "4. 40-bp dsDNA(20-bp 반복 + 양쪽 flank 10 bp); 더 긴 DNA나 전장 transposon end라면 register가 달라질 수 있음.<br/>"
        "5. AF3 출력은 친화도를 측정하지 않음 — 음성 판독이 원문을 반증하지 않고, 양성 판독도 결합을 증명하지 않는다.<br/>"
        "6. 원문의 전 게놈 통계(90/156, 52/79, 88/107 등) 미재현; <i>B. piniaria</i> 교차종 재현성 미입증 — 대표 <code>CCGGGGGGCC</code>는 회문(원방향=역순 7/10, 원형 이동 최고 9/10, G/C 고정 p=0.2619, 원형 이동 p=0.3000), 5 ORF 합산 제안 17/33 &lt; 역순 19/33 &lt; 무조건 G 26/33(p=0.4107); 별도 장독해 14/17과 구분.<br/>"
        "7. 선행 감사 검색은 지정 공개 인덱스 범위(GitHub code 401 미인증; OpenAlex q2–q4 HTTP 429).<br/>"
        "8. <b>계통 비독립·유효 표본 수:</b> A·B 동일 사본 9/33(27.3%) 제거 후 24/24(5 family); n_eff 21.35/7.51/4.56/1.56–2.34; 길이·G 개수별 배열 교환 <b>p=0.25</b>로 공동유전 배제 실패.<br/>"
        "9. <b>Thr7 예외 규칙 미검증:</b> 적용 0건(*E. disa* 33단위, *B. piniaria* 115단위); 사후 보정 p 0.000025–0.002000.<br/>"
        "10. <b>선택 편향 크기 미확정:</b> 초기 16 ORF vs 보고서 14 P-앵커 ORF(비-P-앵커 3-unit 2개 제외), 초기 CT 목록과 최종 DNA 전체 일치 4/7; 원시 JSON 변조 없음.<br/>"
        "11. 습식 실험 없음; 동료심사 전; <b>v1.2.0 로컬 개정판</b>(v1.1.0 독립 통계감사 + v1.2.0 Cross-engine sensitivity analysis; v1.0.0 공개 DOI 10.5281/zenodo.25711857; Concept DOI 10.5281/zenodo.25711856; 새 DOI 없음). AF3 원시 좌표 재배포 없음.<br/>"
        "12. <b>Boltz-2 교차엔진 민감도(v1.2.0) 한계:</b> DNA 서열당 1회 실행·명시적 random seed 없음(확산 표본 5개, m0–m4 신뢰도 순위 — 대응표본 아님; 추론적 p값 없음); query-only 단일서열 MSA(고유 서열 1개); "
        "<code>use_potentials=True</code>·<code>step_scale=1.638</code>(기본 1.5); Boltz-2 apo 실행 없음; 독립 seed 반복 없음; AF3–Boltz-2 &lt;2.0 Å 충돌 차이는 potentials 설정이 교란변수; 엔진 간 절대 pLDDT 차이는 크고 AF3의 내부 MSA 깊이는 미확인(내보낸 a3m: paired 445행·unpaired 1013행).", "body"))

    # ================= Ⅵ. 재현 =================
    st.extend(h1("Ⅵ", "재현과 파일 목록"))
    st.append(P(
        "<code>cd publish/conj135-helitron-15aa-audit</code><br/>"
        "<code>python3 scripts/01_analyze_af3_15models.py --af3-root ../../research/conjecture-135</code><br/>"
        "<code>python3 scripts/02_make_fig1_code_matrix.py</code> · <code>03_make_fig2_apo_vs_dna.py</code> · <code>04_make_fig3_clash_ranking_pos4_slip.py</code><br/>"
        "<code>python3 scripts/analyze_boltz2_sensitivity.py</code> · <code>08_make_fig4_boltz2_sensitivity.py</code><br/>"
        f"<code>CONJ135_UPDATE_TS=\"2026-12-29 10:00 KST\" python3 scripts/05_write_manuscript_md.py</code> · <code>06_build_ko_pdf.py</code><br/>"
        "<code>python3 scripts/07_verify_package.py --write-manifest</code>", "body"))
    t_files = [
        ["경로", "내용"],
        ["<code>results/verified_numbers.json</code>", "v1.0.0 동결 — 15모델 전체 값·범위·비교·Δ·clash·ranking 역전·접촉 미끄러짐·염기쌍·Phase 1 재검증"],
        ["<code>results/independent_audit_v1_1_0.json</code>", "v1.1.0 독립 통계감사 수치 (family 좌표·중복 24/24·n_eff·Thr7·우연 확률·대조·<i>B. piniaria</i>·16/14·4/7)"],
        ["<code>results/boltz2_sensitivity_v1_2_0.json</code> · <code>.csv</code>", "v1.2.0 Cross-engine sensitivity analysis — Boltz-2 Scientific 5 vs 5 모델별·요약 값, 정의, 방향 인덱싱 검증, AF3 비교, 임계값 분포 (data/boltz2/에서 재계산)"],
        ["<code>results/af3_15model_table.csv</code>", "15모델 표"],
        ["<code>results/pos4_contact_slip_map.csv</code>", "50행 pos4 최근접 염기/접촉 표"],
        ["<code>results/per_residue_plddt_min_dist.csv</code>", "75잔기 pLDDT·최소 거리 프로파일"],
        ["<code>results/sha256_manifest.txt</code>", "패키지 전 파일(.git·manifest 제외) SHA-256"],
        ["<code>inputs/</code> · <code>inputs/not_executed/</code>", "실행 3종 JSON + 메타·FASTA · 미실행 3종 JSON + <code>EXECUTION_STATUS.json</code>"],
        ["<code>data/phase1/</code>", "Phase 1 스냅샷 8종 (families, hits, validation, prior audit, summary 등)"],
        ["<code>data/boltz2/</code>", "v1.2.0 경량 원시 Boltz-2 출력: <code>sci5/</code>(5 vs 5: run_context·status·confidence JSON·PAE/pLDDT NPZ·gzipped PDB·query-only MSA CSV) · <code>exploratory_1samp/</code>(1-샘플 탐색 3회) · README"],
        ["<code>docs/phase1-audit-2026-12-28.md</code>", "Phase 1 감사 보고서 + v1.1.0 부록(16 vs 14 ORF · 4/7 해소)"],
        ["<code>figures/</code>", "그림 4장 (300 dpi PNG + PDF; 그림 1–3은 v1.0.0 동결, <code>fig_boltz2_sensitivity</code>는 v1.2.0 추가)"],
        ["<code>scripts/</code>", "재현·검증 스크립트 9종 + README (<code>analyze_boltz2_sensitivity.py</code>·<code>08_make_fig4_boltz2_sensitivity.py</code>는 v1.2.0 추가)"],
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
        "[10] Passaro, S., Corso, G., Wohlwend, J. et al. — <i>Boltz-2: Towards Accurate and Efficient Binding Affinity Prediction</i>, bioRxiv, 18 Jun 2025, DOI 10.1101/2025.06.14.659707; Boltz-community 2.10.12 (Novel-Therapeutics/boltz-community, tag v2.10.12, MIT licence).",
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
        ["B1", "서열 규칙 H→G/N→C (<i>E. disa</i>)", "7좌표 재유도", "33/33 (100%) → 중복 제거 <b>24/24</b> (5 family); 단순 G/C 우연 조건부 기각", "<b>재현(상관)</b>"],
        ["B2", "컨센서스 <code>VKKYQQKH</code> 축자 존재", "6-frame 검색", "0건; 완화 hit 35/31, ≥9/15 0", "<b>부재(발산형)</b>"],
        ["B3", "선행 독립 감사", "6개 공개 인덱스", "0팀(범위 한정); code 401·OpenAlex 429", "<b>0팀</b>"],
        ["B4", "템플릿 순환성", "UniProt/AFDB/PDB", "UniProt 0·AFDB 0; 7LCC N-말단 미해상", "<b>없음</b>"],
        ["B5", "AF3가 75-aa 배열의 DNA 연관 예측 구조 변화를 보인다", "apo vs +DNA (표본 수준 5-vs-5)", f"Cα +{DV['plddt_protein_CA']['native']:.2f}/+{DV['plddt_protein_CA']['gcex']:.2f}; PAE −13.6 Å; 탐색적 기술통계(단일 seed)", "<b>지지(탐색적)</b>"],
        ["B6", "염기 특이 판독 (native > G/C 교환)", "31지표 표본 수준 분리", "완전분리 0; G/C 교환 pLDDT 약간 높음", "<b>미지지</b>"],
        ["B7", "canonical register / pos4 판독", "접촉 지도", "register 0/10; canonical 접촉 2/50; 코드일치 1/50", "<b>미지지</b>"],
        ["B8", "<code>has_clash = 0.0</code> = 겹침 없음", "전역 플래그 정의·중원자 거리 재계산", "전역 기준(체인 50% 초과 또는 100개 초과 원자); 10/10 &lt;2.0 Å; 143쌍; 53쌍 &lt;1.5 Å; 최소 0.38 Å — 임계치 이하 국소 중첩", "<b>플래그 한계</b>"],
        ["B9", "ranking_score가 최적 모델을 고른다", "15모델 순위·공식 산식", "apo m0 0.45 > native 0.40 > G/C 0.37 — 순위–계면 지표 불일치(결함 아님)", "<b>불일치</b>"],
        ["B10", "생체 내 코드 인식", "—", "습식 없음; 단일 seed(탐색적 기술통계); 3조건만; 미실행 대조 3종", "<b>미결</b>"],
        ["B11", "공동유전 가설 배제", "길이·G 개수별 배열 교환 (4가지)", "13·33/33 우연 확률 1/40,000 → <b>p=0.25</b>; n_eff 21.35/7.51/4.56/1.56–2.34", "<b>배제 실패</b>"],
        ["B12", "Thr7 예외 규칙(Asn→G)", "적용 사례·사후 탐색 보정", "0건(*E. disa* 33단위·*B. piniaria* 115단위); 예외 삭제해도 33/33; 보정 p 0.000025–0.002000", "<b>미검증</b>"],
        ["B13", "<i>B. piniaria</i> 교차종 코드 보존", "회문·원형 이동·5 ORF 합산", "회문 7/10(양방향)=원형 이동 9/10; p=0.2619/0.3000; 5 ORF 합산 17/33 &lt; 역순 19/33 &lt; 무조건 G 26/33 (p=0.4107)", "<b>미입증</b>"],
        ["B14", "내부 재현성(16 vs 14 ORF · 4/7)", "원시 JSON 직접 확인", "16 − 비-P-앵커 3-unit 2 = 14; 4/7 전체 일치; 7/7 단위 절단 차이; 선택 편향 크기 미확정", "<b>해소·미확정</b>"],
        ["B15", "Boltz-2 교차엔진 민감도 (v1.2.0)", "원시 confidence·PAE·PDB 재계산 (5 vs 5)", "가닥평균 pair-ipTM 0.594 vs 0.803; 평균 PAE 14.29 vs 7.38 Å; PAE 최소① 7.205 vs 3.155 Å · ② 7.09 vs 3.06 Å; 분포 중첩(native 2/5); <2.0 Å 0/10·0쌍 (use_potentials=True)", "<b>민감도 분석(탐색적)</b>"],
        ["B16", "Boltz-2 결과의 결합 친화도·염기 특이 인식 해석", "조건·설계 검토", "query-only MSA; DNA 서열당 1회·seed 없음; m0–m4 신뢰도 순위; apo 없음; potentials=True — 차이 미확립", "<b>해석 불가·미결</b>"],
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
        "• <b>탐색적 기술통계(exploratory descriptive separation)</b> — 단일 seed 의사반복(조건당 5 diffusion samples = 실질 n=1/조건, 조건·seed 효과 미분리)의 표본 수준 분리; 확증적 유의성 아님. 교환가능성 가정 시에만 정확 순열확률 단측 1/252.<br/>"
        "• <b><code>has_clash</code> 공식 정의</b> — 전역 충돌 플래그: 한 체인 잔기 50% 초과 또는 100개 초과 충돌 원자. 0.0은 이 전역 임계치를 넘지 않았다는 뜻이며, 임계치 이하 국소 중첩을 배제하지 않음.<br/>"
        "• <b><code>ranking_score</code> 공식 산식</b> — 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash. apo 우선은 순위–계면 지표 불일치(알고리즘 결함 아님).<br/>"
        "• <b><code>useStructureTemplate: false</code></b> — 추론 시 템플릿 차단(MSA·학습 기억은 유지).<br/>"
        "• <b>n_eff</b> — 계통적 유효 표본 수 민감도(21.35/7.51/4.56/1.56–2.34).<br/>"
        "• <b>Boltz-2 (v1.2.0)</b> — boltz-community 2.10.12; Scientific 프리셋(<code>diffusion_samples=5</code>, <code>recycling_steps=5</code>, <code>use_potentials=True</code>, <code>step_scale=1.638</code>); <code>--seed</code> 미설정(모델 m0–m4는 <code>confidence_score</code> 순위); query-only 단일서열 MSA. <b>가닥평균 pair-ipTM</b> = <code>pair_chains_iptm[0][1]</code>·<code>[0][2]</code> 평균(B행/C행×A열 — 단백질 A를 DNA 프레임에서 채점); <b>평균 PAE</b> = A행 블록(<code>pae[A→B]</code>·<code>pae[A→C]</code>, DNA를 단백질 A에 정렬해 채점); <b>PAE 최소①</b> = 가닥별 최솟값 평균, <b>②</b> = 두 A행 블록 전역 최솟값.<br/>"
        "• <b>미입증/미확인</b> — <i>B. piniaria</i> 교차종 재현성(회문 7/10, 17/33 vs 26/33), Thr7 예외 규칙, 직접 분자 인식 기전.", "body"))

    st.append(Spacer(1, 8))
    st.append(Rule(CONTENT_W, 0.8, RULE, 2, 4, "left"))
    st.append(P(
        f"<i>업데이트: {UPDATE_TS} · {VERSION} 로컬 개정판(미배포; v1.0.0 공개 DOI 10.5281/zenodo.25711857 기준, 새 DOI 없음) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 · "
        "AF3 지표는 <code>scripts/01_analyze_af3_15models.py</code>가 <code>results/verified_numbers.json</code>으로, v1.1.0 독립 감사 수치는 <code>results/independent_audit_v1_1_0.json</code>으로, v1.2.0 Cross-engine sensitivity analysis 수치는 <code>scripts/analyze_boltz2_sensitivity.py</code>가 <code>results/boltz2_sensitivity_v1_2_0.json</code>·<code>.csv</code>로 기록.</i>", "note"))
    return st


def main():
    doc = PaperDoc(OUT_PDF)
    story = build_story()
    doc.build(story)
    print("wrote", OUT_PDF, os.path.getsize(OUT_PDF), "bytes")


if __name__ == "__main__":
    main()
