"""프로필 README용 SVG 이미지(라이트/다크)를 만드는 스크립트.

사용법: python scripts/make_cards.py  →  assets/ 폴더에 *-light.svg, *-dark.svg 생성
글꼴은 보는 사람의 시스템 글꼴을 쓰므로 글자 폭은 추정값으로 배치한다.
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

SANS = ("-apple-system, BlinkMacSystemFont, 'Pretendard Variable', Pretendard, 'Segoe UI', "
        "'Apple SD Gothic Neo', 'Noto Sans KR', 'Malgun Gothic', sans-serif")
MONO = ("ui-monospace, SFMono-Regular, Menlo, Consolas, 'Apple SD Gothic Neo', 'Noto Sans KR', "
        "'Malgun Gothic', monospace")

# 남색 + 안전 노랑 테마
THEMES = {
    "light": dict(bg="#ffffff", card="#ffffff", border="#dbe1ea", text="#111827", sub="#4b5563",
                  muted="#9ca3af", navy="#1e3a8a", yellow="#f59e0b", yellow_soft="#fef3c7",
                  chip="#f3f4f6", chip_text="#374151", line="#e5e7eb", term="#0b1220",
                  term_border="#1f2a44"),
    "dark": dict(bg="#0d1117", card="#161b22", border="#30363d", text="#e6edf3", sub="#9da7b3",
                 muted="#6e7681", navy="#93c5fd", yellow="#fbbf24", yellow_soft="#3a2a06",
                 chip="#21262d", chip_text="#c9d1d9", line="#30363d", term="#010409",
                 term_border="#30363d"),
}


def tw(s, size, bold=False):
    """글자 폭 대략 계산 (한글은 거의 정사각형, 영문은 좁게)."""
    w = 0.0
    for ch in s:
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


def t(x, y, s, size, fill, weight=400, family=SANS, anchor="start", ls=0, opacity=1):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}" opacity="{opacity}">'
            f'{escape(s)}</text>')


def doc(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">{body}</svg>\n')


def save(name, fn):
    for mode, c in THEMES.items():
        (OUT / f"{name}-{mode}.svg").write_text(fn(c), encoding="utf-8")


def tags(x, y, labels, fill, color, size=11, h=22, gap=5, maxx=None):
    """네모난 기술 태그를 한 줄로 그린다 (maxx를 넘으면 생략)."""
    out = []
    for lab in labels:
        w = tw(lab, size) + 18
        if maxx and x + w > maxx:
            break
        out.append(f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{h}" rx="5" fill="{fill}"/>'
                   + t(x + w / 2, y + h / 2 + size * 0.36, lab, size, color, 600, anchor="middle"))
        x += w + gap
    return "".join(out)


# ---------------------------------------------------------------- 헤더: 터미널
def header(c):
    W, H = 860, 250
    b = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="{c["term"]}" '
         f'stroke="{c["term_border"]}"/>',
         f'<rect x="0.5" y="0.5" width="{W-1}" height="34" rx="14" fill="#111a2e"/>',
         f'<rect x="0.5" y="20" width="{W-1}" height="15" fill="#111a2e"/>']
    for i, col in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        b.append(f'<circle cx="{22+i*18}" cy="18" r="5.5" fill="{col}"/>')
    b.append(t(W / 2, 23, "seokbeom@safety-lab: ~", 12, "#8b9bb4", 500, MONO, anchor="middle"))

    # (프롬프트 여부, 내용, 출력 색) — 출력 줄은 명령 바로 아래에 붙인다
    lines = [
        (True, "whoami", None),
        (False, "김석범 (Kim Seokbeom) — Backend · AI Service Developer", "#f8fafc"),
        (True, "cat focus.txt", None),
        (False, "영상 AI 모델을 FastAPI · Django · Celery로 실시간 서비스까지", "#fbbf24"),
        (True, "ls ./now", None),
        (False, "graduation_2027-02/   kh_ai_bootcamp/   job_search.md", "#7dd3fc"),
    ]
    y = 68
    for is_cmd, s, col in lines:
        if is_cmd:
            b.append(t(30, y, "~ $", 14, "#34d399", 700, MONO))
            b.append(t(66, y, s, 14, "#e2e8f0", 600, MONO))
            y += 24
        else:
            big = col == "#f8fafc"
            fam = MONO if s.startswith("graduation") else SANS
            b.append(t(30, y, s, 16 if big else 14.5, col, 800 if big else 600, fam))
            y += 32
    b.append(t(30, y, "~ $", 14, "#34d399", 700, MONO))
    b.append(f'<rect x="66" y="{y-13}" width="9" height="16" fill="#e2e8f0"><animate '
             f'attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/></rect>')

    # 오른쪽 사실 카드 3개
    facts = [("EDU", "협성대 컴퓨터공학", "2027.02 졸업 예정"),
             ("TRAINING", "KH정보교육원", "AI 부트캠프 2026.07~"),
             ("AWARD", "학술대회 우수상", "2026.11 · 공동저자")]
    for i, (k, v, s) in enumerate(facts):
        fx, fy = 640, 50 + i * 64
        b.append(f'<rect x="{fx}" y="{fy}" width="196" height="54" rx="9" fill="#111a2e" '
                 f'stroke="#1f2a44"/>')
        b.append(f'<rect x="{fx}" y="{fy}" width="4" height="54" rx="2" fill="#fbbf24"/>')
        b.append(t(fx + 16, fy + 18, k, 9.5, "#fbbf24", 700, MONO, ls=1.2))
        b.append(t(fx + 16, fy + 35, v, 13, "#f8fafc", 700))
        b.append(t(fx + 16, fy + 48, s, 10.5, "#8b9bb4", 500))
    return doc(W, H, "".join(b))


# ---------------------------------------------------------------- 프로젝트: 세로 카드
BANDS = {
    "kimchi": ("#e03131", "#9b1c1c"),
    "action": ("#3b5bdb", "#1e3a8a"),
    "bean": ("#16a34a", "#166534"),
    "pose": ("#475569", "#1e293b"),
}


def card(key, emoji, kicker, title, role, desc, tech, metric, metric_cap, sub_metric):
    def fn(c):
        W, H = 420, 318
        a, z = BANDS[key]
        stripes = "".join(f'<path d="M{W-150+i*22} 0 l-40 122 h10 l40 -122 z" fill="#ffffff" '
                          f'opacity="0.09"/>' for i in range(8))  # 안전 테이프 느낌 줄무늬
        b = [f'<defs><linearGradient id="g{key}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" '
             f'stop-color="{a}"/><stop offset="1" stop-color="{z}"/></linearGradient>'
             f'<clipPath id="k{key}"><rect x="0" y="0" width="{W}" height="{H}" rx="14"/></clipPath>'
             f'</defs>',
             f'<g clip-path="url(#k{key})"><rect width="{W}" height="{H}" fill="{c["card"]}"/>'
             f'<rect width="{W}" height="122" fill="url(#g{key})"/>{stripes}</g>',
             f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="none" '
             f'stroke="{c["border"]}"/>']
        b.append(t(24, 54, emoji, 30, "#ffffff"))
        b.append(f'<rect x="24" y="84" width="{tw(role, 11.5, True)+18:.1f}" height="22" rx="11" '
                 f'fill="#ffffff" opacity="0.22"/>')
        b.append(t(33, 99, role, 11.5, "#ffffff", 700))
        b.append(t(W - 24, 64, metric, 40, "#ffffff", 800, anchor="end"))
        b.append(t(W - 24, 86, metric_cap, 11.5, "#ffffff", 700, anchor="end", opacity=0.95))
        b.append(t(W - 24, 104, sub_metric, 11, "#ffffff", 500, anchor="end", opacity=0.8))
        b.append(t(24, 152, kicker, 10.5, c["navy"], 700, MONO, ls=1.2))
        b.append(t(24, 180, title, 21, c["text"], 800))
        for i, ln in enumerate(desc):
            b.append(t(24, 208 + i * 20, ln, 13, c["sub"], 500))
        b.append(f'<line x1="24" y1="262" x2="{W-24}" y2="262" stroke="{c["line"]}"/>')
        b.append(tags(24, 276, tech, c["chip"], c["chip_text"], maxx=W - 20))
        return doc(W, H, "".join(b))
    return fn


# ---------------------------------------------------------------- 기술 스택: 4열 매트릭스
def stack(c):
    cols = [
        ("AI · VISION", ["PyTorch", "YOLO11 / YOLO-Pose", "InsightFace", "OpenCV", "scikit-learn"]),
        ("BACKEND", ["Python · Java", "FastAPI", "Django · DRF", "Celery", "WebSocket"]),
        ("DATA · INFRA", ["PostgreSQL", "Redis", "Docker Compose", "Linux · Multi-GPU", "pytest"]),
        ("APP · IOT", ["Android · CameraX", "Raspberry Pi Pico W", "BLE 센서", "C", "Git · GitHub"]),
    ]
    W, H = 860, 236
    cw = (W - 40) / 4
    b = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="{c["card"]}" '
         f'stroke="{c["border"]}"/>']
    for i, (head, items) in enumerate(cols):
        x = 20 + i * cw
        if i:
            b.append(f'<line x1="{x}" y1="24" x2="{x}" y2="{H-24}" stroke="{c["line"]}"/>')
        b.append(f'<rect x="{x+16}" y="26" width="22" height="4" rx="2" fill="{c["yellow"]}"/>')
        b.append(t(x + 16, 52, head, 11.5, c["navy"], 800, MONO, ls=1.4))
        for j, it in enumerate(items):
            y = 86 + j * 30
            b.append(f'<rect x="{x+16}" y="{y-9}" width="6" height="6" rx="1" fill="{c["yellow"]}"/>')
            b.append(t(x + 30, y - 1, it, 13.5, c["text"], 600 if j == 0 else 500))
    return doc(W, H, "".join(b))


# ---------------------------------------------------------------- 타임라인
def timeline(c):
    items = [
        ("2021.03", "협성대 컴퓨터공학과", "입학 · 과대표 3년"),
        ("2026.01", "졸업작품 시작", "산업안전 시스템 · 조장"),
        ("2026.07", "KH AI 부트캠프", "이물 검출 · 동작 인식"),
        ("2026.11", "학술대회 우수상", "한국정보기술전략혁신학회"),
        ("2027.02", "졸업 예정", "Backend · AI 개발자로"),
    ]
    W, H = 860, 170
    b = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="{c["card"]}" '
         f'stroke="{c["border"]}"/>']
    x0, x1, ly = 90, W - 90, 72
    step = (x1 - x0) / (len(items) - 1)
    b.append(f'<line x1="{x0}" y1="{ly}" x2="{x1}" y2="{ly}" stroke="{c["line"]}" stroke-width="3" '
             f'stroke-dasharray="6 5"/>')
    b.append(f'<line x1="{x0}" y1="{ly}" x2="{x0+step*3}" y2="{ly}" stroke="{c["yellow"]}" '
             f'stroke-width="3"/>')
    for i, (d, head, s) in enumerate(items):
        x = x0 + i * step
        hl = i == 3
        b.append(t(x, ly - 22, d, 11.5, c["navy"], 700, MONO, anchor="middle"))
        if hl:
            b.append(f'<circle cx="{x}" cy="{ly}" r="14" fill="{c["yellow_soft"]}"/>')
        b.append(f'<circle cx="{x}" cy="{ly}" r="7" fill="{c["yellow"] if i <= 3 else c["card"]}" '
                 f'stroke="{c["yellow"]}" stroke-width="2.5"/>')
        b.append(t(x, ly + 40, ("🏆 " if hl else "") + head, 14, c["text"], 800, anchor="middle"))
        b.append(t(x, ly + 60, s, 11, c["sub"], 500, anchor="middle"))
    return doc(W, H, "".join(b))


# ---------------------------------------------------------------- 대표 프로젝트: 가로 카드
def wide(colors, emoji, big, big_cap, big_sub, foot, kicker, title, role, desc, stats, tech):
    def fn(c):
        W, H = 860, 264
        a, z = colors
        stripes = "".join(f'<path d="M{-60+i*26} {H} l90 -{H} h10 l-90 {H} z" fill="#ffffff" '
                          f'opacity="0.08"/>' for i in range(12))
        b = [f'<defs><linearGradient id="gw" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/>'
             f'<stop offset="1" stop-color="{z}"/></linearGradient>'
             f'<clipPath id="kw"><rect x="0" y="0" width="{W}" height="{H}" rx="14"/></clipPath>'
             f'<clipPath id="kb"><rect x="0" y="0" width="250" height="{H}"/></clipPath></defs>',
             f'<g clip-path="url(#kw)"><rect width="{W}" height="{H}" fill="{c["card"]}"/>'
             f'<rect width="250" height="{H}" fill="url(#gw)"/>'
             f'<g clip-path="url(#kb)">{stripes}</g></g>',
             f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{c["border"]}"/>']
        # 왼쪽 띠: 대표 지표
        b.append(f'<rect x="24" y="24" width="104" height="24" rx="12" fill="#ffffff" opacity="0.22"/>')
        b.append(t(76, 40, "★ 대표 프로젝트", 11.5, "#ffffff", 800, anchor="middle"))
        b.append(t(24, 92, emoji, 32, "#ffffff"))
        b.append(t(24, 150, big, 42, "#ffffff", 800))
        b.append(t(24, 172, big_cap, 12, "#ffffff", 700, opacity=0.95))
        b.append(t(24, 192, big_sub, 11, "#ffffff", 500, opacity=0.85))
        b.append(f'<line x1="24" y1="212" x2="226" y2="212" stroke="#ffffff" opacity="0.3"/>')
        b.append(t(24, 236, foot, 13, "#ffffff", 800))
        # 오른쪽 내용
        x = 280
        b.append(t(x, 46, kicker, 10.5, c["navy"], 700, MONO, ls=1.2))
        b.append(t(x, 78, title, 23, c["text"], 800))
        b.append(f'<rect x="{x}" y="92" width="{tw(role, 11.5, True)+20:.1f}" height="22" rx="11" '
                 f'fill="{c["yellow_soft"]}"/>')
        b.append(t(x + 10, 107, role, 11.5, c["yellow"] if c is THEMES["dark"] else "#b45309", 700))
        for i, ln in enumerate(desc):
            b.append(t(x, 142 + i * 21, ln, 13.5, c["sub"], 500))
        sx = x
        for v, k in stats:
            b.append(t(sx, 210, v, 24, c["text"], 800))
            b.append(t(sx + tw(v, 24, True) + 6, 210, k, 11.5, c["sub"], 600))
            sx += tw(v, 24, True) + tw(k, 11.5) + 34
        b.append(f'<line x1="{x}" y1="224" x2="{W-24}" y2="224" stroke="{c["line"]}"/>')
        b.append(tags(x, 232, tech, c["chip"], c["chip_text"], maxx=W - 20))
        return doc(W, H, "".join(b))
    return fn


# ---------------------------------------------------------------- 팀 프로젝트: 얇은 가로 카드
def slim(colors, emoji, kicker, title, role, desc, stats, link_text):
    def fn(c):
        W, H = 860, 150
        a, z = colors
        b = [f'<defs><linearGradient id="gs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/>'
             f'<stop offset="1" stop-color="{z}"/></linearGradient>'
             f'<clipPath id="ks"><rect x="0" y="0" width="{W}" height="{H}" rx="14"/></clipPath></defs>',
             f'<g clip-path="url(#ks)"><rect width="{W}" height="{H}" fill="{c["card"]}"/>'
             f'<rect width="96" height="{H}" fill="url(#gs)"/></g>',
             f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{c["border"]}"/>',
             t(48, 86, emoji, 34, "#ffffff", anchor="middle")]
        x = 122
        b.append(t(x, 38, kicker, 10.5, c["navy"], 700, MONO, ls=1.2))
        b.append(t(x, 66, title, 21, c["text"], 800))
        rx = x + tw(title, 21, True) + 12
        b.append(f'<rect x="{rx}" y="50" width="{tw(role, 11, True)+20:.1f}" height="22" rx="11" '
                 f'fill="{c["chip"]}"/>')
        b.append(t(rx + 10, 65, role, 11, c["chip_text"], 700))
        for i, ln in enumerate(desc):
            b.append(t(x, 94 + i * 20, ln, 13, c["sub"], 500))
        b.append(t(x, 136, link_text, 11.5, c["navy"], 700, MONO))
        # 오른쪽 숫자
        for i, (v, k) in enumerate(stats):
            sx = 560 + i * 96
            b.append(f'<rect x="{sx}" y="34" width="86" height="82" rx="10" fill="{c["chip"]}"/>')
            b.append(t(sx + 43, 74, v, 24, c["text"], 800, anchor="middle"))
            b.append(t(sx + 43, 96, k, 11, c["sub"], 600, anchor="middle"))
        return doc(W, H, "".join(b))
    return fn


# ---------------------------------------------------------------- 생성
save("feature-safety", wide(
    ("#f59e0b", "#b45309"), "🦺", "84.1%", "안전모 탐지 mAP50 (YOLO11)", "AI 파트 직접 구현 · 3인 팀 조장",
    "🏆 학술대회 우수상", "GRADUATION PROJECT · AIoT · 2026.01-06", "산업안전 모니터링 시스템",
    "조장 · AI 파트 (안전모 · 자세 · 얼굴 인식)",
    ["CCTV 영상 AI와 스마트 안전모 센서로 작업자의 위험을 실시간으로 감지하고,",
     "안전모 미착용 · 쓰러짐 · 미등록 출입을 관제 화면과 작업자 앱에 알리는 플랫폼"],
    [("3", "AI 모델"), ("4", "GPU 분산 추론"), ("2", "FastAPI 서버")],
    ["YOLO11", "YOLO-Pose", "InsightFace", "FastAPI", "Android", "Pico W", "BLE"]))
save("card-foreign", card(
    "kimchi", "🥬", "TEAM PROJECT · AI SERVING", "조각김치 이물 검출 서비스", "AI 모델 개선 · DB",
    ["YOLO 이물 검출로 OK · NG · 판정보류를 내리고", "교대별 품질 대시보드까지 End-to-End 서비스"],
    ["YOLO11", "WBF", "Django", "Celery", "PostgreSQL"],
    "4 → 45", "갈변 사진 검출 (총 48장)", "조합 검출기 ens_v8 · mAP50-95 0.866"))
save("card-action", card(
    "action", "🎬", "ACTION RECOGNITION · WEB", "Vision Action Platform", "백엔드 · DB",
    ["영상 · IP Webcam 입력으로 사람별 17가지 동작 인식,", "결과 저장과 관리자 대시보드까지 웹 서비스로"],
    ["Django", "DRF", "Celery", "PostgreSQL", "Docker"],
    "88.2%", "처음 보는 사람 정확도", "자동 테스트 27개 통과"))
save("card-bean", card(
    "bean", "🌱", "CLASSIFICATION · SERVING", "콩잎 병해 분류 서비스", "모델 학습 · 서빙",
    ["ResNet-18 Fine-tuning으로 병해 3종 분류,", "동기 · 비동기(Celery) API 성능을 같은 조건에서 비교"],
    ["PyTorch", "FastAPI", "Celery", "Redis", "PostgreSQL"],
    "96.9%", "Test 정확도 (기준 71.9%)", "동기 응답 22.6ms · 캐시 2.2ms"))
save("card-pose", card(
    "pose", "🧍", "TRAINING PIPELINE", "포즈 기반 동작 분류", "데이터 촬영 · 학습",
    ["직접 촬영한 17개 동작 Keypoint 데이터로", "사람 단위 교차검증 동작 분류 모델 학습"],
    ["YOLO11-Pose", "scikit-learn", "pandas", "uv"],
    "90.6%", "사람 교차검증 정확도", "17개 동작 · 5명 데이터"))
save("team-vibesec", slim(
    ("#7c3aed", "#4c1d95"), "🛡️", "TEAM PROJECT · HS PROJECT SEMESTER 2026-2", "VibeSec", "3인 팀원",
    ["AI로 만든 코드의 보안 취약점을 정적 분석 + Claude로", "판정하고 고친 코드까지 추천하는 웹 서비스 · 배포 운영 중"],
    [("18", "취약점 유형"), ("29", "REST API"), ("543", "테스트")], "▶ vibesec.online"))
save("skills", stack)
save("timeline", timeline)
print("done:", len(list(OUT.glob("*.svg"))), "files")
