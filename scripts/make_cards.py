"""프로필 README에 들어가는 SVG 카드(라이트/다크)를 만드는 스크립트.

사용법: python scripts/make_cards.py  →  assets/ 폴더에 *-light.svg, *-dark.svg 생성
글꼴은 보는 사람 컴퓨터의 시스템 글꼴을 쓰므로, 글자 폭은 대략적인 추정값으로 배치한다.
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

SANS = ("-apple-system, BlinkMacSystemFont, 'Pretendard Variable', Pretendard, "
        "'Segoe UI', 'Apple SD Gothic Neo', 'Noto Sans KR', 'Malgun Gothic', sans-serif")
MONO = ("ui-monospace, SFMono-Regular, Menlo, Consolas, 'Apple SD Gothic Neo', "
        "'Noto Sans KR', 'Malgun Gothic', monospace")

# ---------------------------------------------------------------- 색상 테마
THEMES = {
    "light": dict(
        bg="#ffffff", card="#f8fafc", border="#e2e8f0", text="#0f172a", sub="#475569",
        muted="#94a3b8", accent="#0d9488", accent_soft="#ccfbf1", warn="#d97706",
        warn_soft="#fef3c7", chip="#ffffff", chip_border="#cbd5e1",
        grad_a="#ecfeff", grad_b="#fff7ed", panel="#ffffff", screen="#0f172a",
        ok="#16a34a", btn="#ffffff", btn_text="#0f172a", btn_border="#cbd5e1",
    ),
    "dark": dict(
        bg="#0d1117", card="#161b22", border="#30363d", text="#e6edf3", sub="#9da7b3",
        muted="#6e7681", accent="#2dd4bf", accent_soft="#134e4a", warn="#fbbf24",
        warn_soft="#422006", chip="#0d1117", chip_border="#30363d",
        grad_a="#0b2a2e", grad_b="#2a1f0b", panel="#0d1117", screen="#010409",
        ok="#3fb950", btn="#161b22", btn_text="#e6edf3", btn_border="#30363d",
    ),
}


def tw(text, size, bold=False):
    """글자 폭 대략 계산 (한글은 거의 정사각형, 영문은 좁게)."""
    w = 0.0
    for ch in text:
        if "\uac00" <= ch <= "\ud7a3":
            w += 0.88
        elif ch == " ":
            w += 0.28
        elif ch.isupper():
            w += 0.64
        elif ch.isalnum():
            w += 0.55
        else:
            w += 0.36
    return w * size * (1.06 if bold else 1.0)


def t(x, y, s, size, fill, weight=400, family=SANS, anchor="start", ls=0):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" '
            f'letter-spacing="{ls}">{escape(s)}</text>')


def chip(x, y, label, c, kind="plain", size=12, h=24):
    """둥근 태그 하나를 그리고 (svg, 폭)을 돌려준다."""
    w = tw(label, size) + 22
    if kind == "accent":
        fill, stroke, col = c["accent"], c["accent"], "#ffffff" if c is THEMES["light"] else "#04201d"
    elif kind == "warn":
        fill, stroke, col = c["warn_soft"], c["warn"], c["warn"]
    elif kind == "soft":
        fill, stroke, col = c["accent_soft"], c["accent_soft"], c["accent"]
    else:
        fill, stroke, col = c["chip"], c["chip_border"], c["sub"]
    svg = (f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{h}" rx="{h/2}" fill="{fill}" '
           f'stroke="{stroke}"/>' + t(x + w / 2, y + h / 2 + size * 0.36, label, size, col,
                                      600 if kind != "plain" else 500, anchor="middle"))
    return svg, w


def chips(x, y, labels, c, kind="plain", gap=6, size=12, h=24):
    out = []
    for lab in labels:
        s, w = chip(x, y, lab, c, kind, size, h)
        out.append(s)
        x += w + gap
    return "".join(out), x


def svg_doc(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">{body}</svg>\n')


def save(name, fn):
    for mode, c in THEMES.items():
        (OUT / f"{name}-{mode}.svg").write_text(fn(c), encoding="utf-8")


# ---------------------------------------------------------------- 헤더
def header(c):
    W, H = 860, 240
    b = [f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
         f'<stop offset="0" stop-color="{c["grad_a"]}"/><stop offset="1" stop-color="{c["grad_b"]}"/>'
         f'</linearGradient></defs>',
         f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="url(#g)" stroke="{c["border"]}"/>']
    b.append(t(40, 58, "BACKEND · AI SERVICE DEVELOPER", 12, c["accent"], 700, MONO, ls=1.5))
    b.append(t(40, 112, "김석범", 46, c["text"], 800))
    b.append(t(40 + tw("김석범", 46, True) + 14, 112, "Kim Seokbeom", 19, c["sub"], 500))
    b.append(t(40, 146, "영상 AI를 현장에서 쓰이는 실시간 서비스로 만듭니다.", 17, c["text"], 600))
    s, _ = chips(40, 166, ["Computer Vision"], c, "accent")
    b.append(s)
    s, _ = chips(40 + tw("Computer Vision", 12) + 28, 166,
                 ["Model Serving", "Async Backend", "IoT"], c)
    b.append(s)
    b.append(t(40, 216, "협성대학교 컴퓨터공학과 · 2027.02 졸업 예정  |  KH정보교육원 AI 부트캠프",
               12.5, c["sub"], 500))

    # 오른쪽: 미니 관제 화면
    px, py, pw, ph = 572, 26, 262, 188
    b.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="{c["panel"]}" '
             f'stroke="{c["border"]}"/>')
    b.append(f'<circle cx="{px+18}" cy="{py+20}" r="4" fill="#ef4444"/>')
    b.append(t(px + 28, py + 24, "LIVE", 10.5, c["text"], 700, MONO))
    b.append(t(px + pw - 14, py + 24, "CAM 02 · 실시간 관제", 10.5, c["muted"], 500, anchor="end"))
    # 카메라 화면
    sx, sy, sw, sh = px + 14, py + 36, 132, 138
    b.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="8" fill="{c["screen"]}"/>')
    for i in range(1, 4):  # 바닥 원근선
        b.append(f'<line x1="{sx}" y1="{sy+sh-12*i}" x2="{sx+sw}" y2="{sy+sh-12*i}" '
                 f'stroke="#1e293b" stroke-width="1"/>')
    cx = sx + sw / 2
    # 사람 (관절 스켈레톤)
    pts = dict(head=(cx, sy + 40), neck=(cx, sy + 54), hip=(cx, sy + 92),
               lh=(cx - 20, sy + 76), rh=(cx + 22, sy + 70), lf=(cx - 14, sy + 124),
               rf=(cx + 14, sy + 124))
    bone = "#5eead4"
    for a, z in [("neck", "hip"), ("neck", "lh"), ("neck", "rh"), ("hip", "lf"), ("hip", "rf")]:
        b.append(f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[z][0]}" y2="{pts[z][1]}" '
                 f'stroke="{bone}" stroke-width="2.4" stroke-linecap="round"/>')
    for k, (x, y) in pts.items():
        if k != "head":
            b.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#f8fafc"/>')
    b.append(f'<circle cx="{cx}" cy="{sy+42}" r="8" fill="none" stroke="{bone}" stroke-width="2.2"/>')
    b.append(f'<path d="M{cx-10} {sy+36} Q{cx} {sy+24} {cx+10} {sy+36} Z" fill="#facc15"/>')  # 안전모
    # 탐지 박스
    b.append(f'<rect x="{cx-17}" y="{sy+18}" width="34" height="24" fill="none" stroke="#22c55e" '
             f'stroke-width="1.6"/>')
    b.append(f'<rect x="{cx-17}" y="{sy+6}" width="62" height="13" fill="#22c55e"/>')
    b.append(t(cx - 13, sy + 16, "helmet 0.89", 8.5, "#052e16", 700, MONO))
    # 상태 목록
    rx = sx + sw + 12
    rows = [("안전모", "착용", c["ok"]), ("자세", "정상", c["ok"]),
            ("작업자", "식별됨", c["accent"]), ("심박", "82 bpm", c["sub"])]
    for i, (k, v, col) in enumerate(rows):
        yy = sy + 14 + i * 34
        b.append(t(rx, yy, k, 10, c["muted"], 500))
        b.append(f'<circle cx="{rx+3}" cy="{yy+13}" r="3" fill="{col}"/>')
        b.append(t(rx + 11, yy + 17, v, 12, c["text"], 700))
    return svg_doc(W, H, "".join(b))


# ---------------------------------------------------------------- 버튼
ICONS = {
    "projects": lambda col: (f'<rect x="0" y="0" width="6" height="6" rx="1.5" fill="{col}"/>'
                             f'<rect x="8" y="0" width="6" height="6" rx="1.5" fill="{col}"/>'
                             f'<rect x="0" y="8" width="6" height="6" rx="1.5" fill="{col}"/>'
                             f'<rect x="8" y="8" width="6" height="6" rx="1.5" fill="{col}" opacity=".45"/>'),
    "stack": lambda col: (f'<path d="M7 0 L14 3.5 L7 7 L0 3.5 Z" fill="{col}"/>'
                          f'<path d="M0 7 L7 10.5 L14 7" fill="none" stroke="{col}" stroke-width="1.6"/>'
                          f'<path d="M0 10.5 L7 14 L14 10.5" fill="none" stroke="{col}" stroke-width="1.6"/>'),
    "awards": lambda col: (f'<path d="M7 0 L8.9 4.6 L14 5 L10.1 8.2 L11.3 13.2 L7 10.5 L2.7 13.2 '
                           f'L3.9 8.2 L0 5 L5.1 4.6 Z" fill="{col}"/>'),
    "repo": lambda col: (f'<path d="M2 1 h8 a2 2 0 0 1 2 2 v10 h-9 a1.5 1.5 0 0 1 0 -3 h9" fill="none" '
                         f'stroke="{col}" stroke-width="1.7" stroke-linejoin="round"/>'),
}


def button(label, icon, primary=False):
    def fn(c):
        w = int(tw(label, 14, True) + 58)
        fill = c["accent"] if primary else c["btn"]
        stroke = c["accent"] if primary else c["btn_border"]
        col = ("#ffffff" if c is THEMES["light"] else "#04201d") if primary else c["btn_text"]
        ic = c["accent"] if not primary else col
        body = (f'<rect x="0.5" y="0.5" width="{w-1}" height="39" rx="20" fill="{fill}" stroke="{stroke}"/>'
                f'<g transform="translate(20 13)">{ICONS[icon](ic)}</g>'
                + t(42, 25, label, 14, col, 650))
        return svg_doc(w, 40, body)
    return fn


# ---------------------------------------------------------------- 프로젝트 카드
def project(num, kicker, title, tags, lines, tech, metrics, emoji):
    def fn(c):
        W, H = 860, 196
        b = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="{c["card"]}" '
             f'stroke="{c["border"]}"/>',
             f'<rect x="0.5" y="24" width="4" height="{H-48}" rx="2" fill="{c["accent"]}"/>']
        b.append(f'<rect x="28" y="28" width="52" height="52" rx="14" fill="{c["accent_soft"]}"/>')
        b.append(t(54, 63, emoji, 26, c["text"], anchor="middle"))
        b.append(t(98, 42, f"{num} · {kicker}", 11.5, c["accent"], 700, MONO, ls=1.2))
        b.append(t(98, 72, title, 23, c["text"], 800))
        s, _ = chips(98 + tw(title, 23, True) + 12, 54, tags, c, "warn", size=11.5, h=22)
        b.append(s)
        for i, ln in enumerate(lines):
            b.append(t(98, 104 + i * 22, ln, 14, c["sub"], 500))
        s, _ = chips(98, 152, tech, c, size=11.5, h=23)
        b.append(s)
        # 지표 패널
        mx, my, mw, mh = 640, 22, 198, H - 44
        b.append(f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="12" fill="{c["panel"]}" '
                 f'stroke="{c["border"]}"/>')
        for i, (val, unit, cap) in enumerate(metrics):
            yy = my + 50 + i * 72
            if i:
                b.append(f'<line x1="{mx+18}" y1="{yy-44}" x2="{mx+mw-18}" y2="{yy-44}" '
                         f'stroke="{c["border"]}"/>')
            size = 32 if i == 0 else 26
            b.append(t(mx + 20, yy, val, size, c["accent"] if i == 0 else c["text"], 800))
            b.append(t(mx + 24 + tw(val, size, True), yy, unit, 13, c["sub"], 700))
            b.append(t(mx + 20, yy + 20, cap, 11.5, c["muted"], 500))
        return svg_doc(W, H, "".join(b))
    return fn


def mini(kicker, title, lines, tech, metric, emoji):
    def fn(c):
        W, H = 420, 176
        b = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="{c["card"]}" '
             f'stroke="{c["border"]}"/>']
        b.append(f'<rect x="22" y="22" width="40" height="40" rx="11" fill="{c["accent_soft"]}"/>')
        b.append(t(42, 50, emoji, 20, c["text"], anchor="middle"))
        b.append(t(74, 36, kicker, 10.5, c["accent"], 700, MONO, ls=1))
        b.append(t(74, 60, title, 18, c["text"], 800))
        for i, ln in enumerate(lines):
            b.append(t(22, 92 + i * 20, ln, 13, c["sub"], 500))
        s, _ = chips(22, 134, tech, c, size=11, h=22)
        b.append(s)
        val, cap = metric
        b.append(t(W - 22, 44, val, 22, c["accent"], 800, anchor="end"))
        b.append(t(W - 22, 62, cap, 10.5, c["muted"], 500, anchor="end"))
        return svg_doc(W, H, "".join(b))
    return fn


# ---------------------------------------------------------------- 기술 스택
def stack(c):
    rows = [
        ("AI · Vision", ["PyTorch", "YOLO11", "YOLO-Pose", "InsightFace", "OpenCV", "scikit-learn",
                         "Hugging Face"]),
        ("Backend", ["Python", "FastAPI", "Django", "DRF", "Celery", "WebSocket", "Java"]),
        ("Data · Infra", ["PostgreSQL", "Redis", "Docker Compose", "Linux", "Multi-GPU", "pytest"]),
        ("App · IoT", ["Android", "CameraX", "Raspberry Pi Pico W", "BLE", "C"]),
    ]
    W, H = 860, 40 + len(rows) * 46
    b = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="{c["card"]}" '
         f'stroke="{c["border"]}"/>']
    for i, (lab, items) in enumerate(rows):
        y = 26 + i * 46
        if i:
            b.append(f'<line x1="24" y1="{y-11}" x2="{W-24}" y2="{y-11}" stroke="{c["border"]}"/>')
        b.append(t(28, y + 18, lab, 12, c["accent"], 700, MONO))
        s, _ = chips(170, y + 2, items[:1], c, "soft", size=12.5, h=26)
        b.append(s)
        s, _ = chips(170 + tw(items[0], 12.5) + 30, y + 2, items[1:], c, size=12.5, h=26)
        b.append(s)
    return svg_doc(W, H, "".join(b))


# ---------------------------------------------------------------- 수상
def award(c):
    W, H = 860, 118
    b = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="{c["card"]}" '
         f'stroke="{c["border"]}"/>',
         f'<rect x="24" y="26" width="64" height="64" rx="16" fill="{c["warn_soft"]}"/>',
         t(56, 70, "🏆", 30, c["text"], anchor="middle"),
         t(108, 42, "2026.11.28 · AWARD", 11.5, c["warn"], 700, MONO, ls=1),
         t(108, 70, "(사)한국정보기술전략혁신학회 제13회 동계학술대회 우수상", 19, c["text"], 800),
         t(108, 95, "「AI 영상 분석과 IoT 센서를 연계한 산업안전 모니터링 시스템의 설계 및 구현」 · 공동저자",
           13, c["sub"], 500)]
    return svg_doc(W, H, "".join(b))


# ---------------------------------------------------------------- 생성
save("header", header)
save("btn-projects", button("Projects", "projects"))
save("btn-stack", button("Tech Stack", "stack"))
save("btn-awards", button("Awards", "awards"))
save("btn-repo", button("GitHub 저장소", "repo"))

save("project-safety", project(
    "01", "AI VISION · IOT · GRADUATION PROJECT", "산업안전 모니터링 시스템", ["조장", "학회 우수상"],
    ["CCTV 영상 AI와 스마트 안전모 센서로 작업자의 위험을 실시간 감지합니다.",
     "안전모 미착용 · 쓰러짐 · 미등록 출입자를 잡아 관제 화면과 작업자 앱에 알립니다."],
    ["YOLO11", "YOLO-Pose", "InsightFace", "FastAPI", "Android", "Pico W"],
    [("84.1", "%", "안전모 탐지 mAP50 (YOLO11)"), ("4", "GPU", "실시간 다중 GPU 추론")], "🦺"))

save("project-action", project(
    "02", "ACTION RECOGNITION · WEB SERVICE", "Vision Action Platform", ["백엔드 · DB"],
    ["영상 업로드나 IP Webcam으로 사람마다 17가지 동작을 인식하고,",
     "결과를 저장해 관리자 대시보드로 보여 주는 웹 서비스입니다."],
    ["Django", "DRF", "Celery", "Redis", "PostgreSQL", "FastAPI", "Docker"],
    [("88.2", "%", "처음 보는 사람 동작 정확도"), ("27", "개", "자동 테스트 통과")], "🎬"))

save("project-bean", project(
    "03", "IMAGE CLASSIFICATION · MODEL SERVING", "콩잎 병해 분류 서비스", [],
    ["ResNet-18을 Fine-tuning해 콩잎 병해 3종을 분류하고,",
     "같은 모델을 동기 API와 비동기(Celery) API로 서빙해 성능을 비교했습니다."],
    ["PyTorch", "ResNet-18", "FastAPI", "Celery", "Redis", "PostgreSQL"],
    [("96.9", "%", "Test 정확도 (기준선 71.9%)"), ("22.6", "ms", "동기 API 응답 (캐시 2.2ms)")], "🌱"))

save("mini-fire", mini(
    "HACKATHON · SEMI", "FIRE-EVAC AI",
    ["YOLO로 화재를 감지하고 Dijkstra 최단경로로", "안전한 대피 경로를 스마트폰에 실시간 안내"],
    ["FastAPI", "YOLO", "WebSocket"], ("실시간", "WebSocket 경로 안내"), "🔥"))

save("mini-pose", mini(
    "TRAINING PIPELINE", "포즈 기반 동작 분류",
    ["직접 촬영한 17개 동작 Keypoint 데이터로", "사람 단위 교차검증 동작 분류 모델 학습"],
    ["YOLO11-Pose", "scikit-learn", "uv"], ("90.6%", "사람 교차검증 정확도"), "🧍"))

save("stack", stack)
save("award", award)
print("done:", len(list(OUT.glob("*.svg"))), "files")
