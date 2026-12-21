"""README.md를 만든다. 이미지는 make_cards.py로 먼저 생성."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GH = "https://github.com/tjrqja021206-a11y"
LINK = {
    "safety": "https://github.com/Geontaek-O/IndustrialSafetySystem",
    "action": f"{GH}/ai_dash",
    "bean": f"{GH}/bean-leaf-resnet18-fastapi",
    "pose": f"{GH}/subject10",
}


def pic(name, alt, width="100%", href=None):
    tag = (f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg"/>'
           f'<img src="assets/{name}-light.svg" width="{width}" alt="{alt}"/></picture>')
    return f'<a href="{href}">{tag}</a>' if href else tag


ROWS = [
    ("🦺", "산업안전 모니터링 시스템", "safety",
     "<code>YOLO11</code> 안전모 탐지 모델 학습 · <code>YOLO-Pose</code> 관절로 쓰러짐/넘어짐 판별 · "
     "<code>InsightFace</code> 얼굴 등록과 실시간 식별 · FastAPI 2-서버 + 비동기 워커 · GTX 1080 4장 GPU 분산",
     "고개 숙임을 쓰러짐으로 오판 → 자세 판정 보정<br/>MJPEG 지연 → <code>TCP_NODELAY</code> · 추론/송출 속도 분리<br/>"
     "얼굴 오인식 → 사람별 임계값 · 최근 식별 캐시",
     "mAP50 <b>0.841</b> · Precision 0.891<br/>🏆 학술대회 <b>우수상</b>"),
    ("🎬", "Vision Action Platform", "action",
     "Django + DRF API → Celery · Redis 대기열 → FastAPI 추론(YOLO11n-Pose · ByteTrack · RF) → PostgreSQL · "
     "관리자 대시보드 · Docker Compose 5개 서비스",
     "웹캠 저FPS에서 오답 → 학습 FPS로 시간 보간<br/>휴대폰 회전 영상 → 카메라별 회전 설정 + 실시간 미리보기",
     "처음 보는 사람 <b>88.2%</b><br/>요청 접수 0.28초 · 테스트 27개"),
    ("🌱", "콩잎 병해 분류 서비스", "bean",
     "ResNet-18에서 한 번에 한 가지씩 바꿔 4개 모델 비교 · sha256 기반 Redis 캐시 · 동기/비동기 API 같은 조건 측정",
     "분류 헤드만 학습해 정확도 71.9%<br/>→ 전체 Fine-tuning으로 +25.0%p",
     "Test <b>96.9%</b><br/>동기 22.6ms · 캐시 2.2ms"),
    ("🧍", "포즈 기반 동작 분류", "pose",
     "17개 동작 직접 촬영 → YOLO Pose Keypoint 추출 → 창 · 클립 Feature 설계 → 사람 단위 교차검증으로 모델 비교",
     "같은 사람이 학습·시험에 섞이는 문제<br/>→ 사람 단위로 나눠 평가",
     "클립 정확도 <b>90.6%</b><br/>(우연 수준 5.9%)"),
]

table = ['<table>',
         '<tr><th align="left">프로젝트</th><th align="left">내가 만든 것</th>'
         '<th align="left">부딪힌 문제 → 해결</th><th align="left">결과</th></tr>']
for emo, name, key, did, fix, res in ROWS:
    table.append(f'<tr><td nowrap>{emo} <a href="{LINK[key]}"><b>{name}</b></a></td>'
                 f'<td>{did}</td><td>{fix}</td><td nowrap>{res}</td></tr>')
table.append('</table>')

md = f"""<!-- GitHub Profile README · 이미지: scripts/make_cards.py · 이 파일: scripts/make_readme.py -->

{pic("hero", "김석범 Kim Seokbeom — Backend · AI Service Developer. 영상 AI 모델을 FastAPI · Django · Celery로 실시간 서비스까지")}

<br/>

## 👷 Featured Projects

{pic("card-safety", "산업안전 모니터링 시스템 · 조장 · 안전모 탐지 mAP50 84.1%", "49%", LINK["safety"])} {pic("card-action", "Vision Action Platform · 백엔드 · 처음 보는 사람 정확도 88.2%", "49%", LINK["action"])}
{pic("card-bean", "콩잎 병해 분류 서비스 · Test 정확도 96.9%", "49%", LINK["bean"])} {pic("card-pose", "포즈 기반 동작 분류 · 사람 교차검증 정확도 90.6%", "49%", LINK["pose"])}

<sub>카드를 누르면 저장소로 이동합니다 · 🔥 그 밖에: SEMI 해커톤 <b>FIRE-EVAC AI</b> (YOLO 화재 감지 + Dijkstra 대피 경로를 WebSocket으로 실시간 안내)</sub>

### 🔍 프로젝트에서 내가 한 일

{chr(10).join(table)}

<br/>

## 🧰 Tech Stack

{pic("skills", "AI · Vision: PyTorch, YOLO11, YOLO-Pose, InsightFace, OpenCV, scikit-learn / Backend: Python, Java, FastAPI, Django, DRF, Celery, WebSocket / Data · Infra: PostgreSQL, Redis, Docker Compose, Linux, Multi-GPU, pytest / App · IoT: Android, CameraX, Raspberry Pi Pico W, BLE, C, Git")}

<br/>

## 🛣️ Journey

{pic("timeline", "2021.03 협성대 컴퓨터공학과 입학 → 2026.01 졸업작품 시작 → 2026.07 KH AI 부트캠프 → 2026.11 학술대회 우수상 → 2027.02 졸업 예정")}

<sub>🏆 「AI 영상 분석과 IoT 센서를 연계한 산업안전 모니터링 시스템의 설계 및 구현」 — (사)한국정보기술전략혁신학회 제13회 동계학술대회 우수상 (2026.11.28)</sub>
"""
(ROOT / "README.md").write_text(md, encoding="utf-8")
print("README written")
