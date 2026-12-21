<div align="center">

### 김석범 · Kim Seokbeom

영상 AI 모델을 **FastAPI · Django · Celery**로 실시간 서비스까지 만드는 Backend · AI 개발자

`Python` `Java` `C` · `FastAPI` `Django` · `HTML` `CSS` `JavaScript` · `PyTorch` `YOLO`

<sub>협성대학교 컴퓨터공학과 · 2027.02 졸업 예정 &nbsp;|&nbsp; KH정보교육원 AI 부트캠프</sub>

</div>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/m-summary-dark.svg"/><img src="assets/m-summary-light.svg" width="100%" alt="프로젝트 7개 (팀 6 · 개인 1) · 학회 수상 1회 · 대표 지표 안전모 탐지 mAP50 84.1% · 2027.02 졸업 예정"/></picture>

<br/>

## Projects

<a href="https://github.com/Geontaek-O/IndustrialSafetySystem"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/m-safety-dark.svg"/><img src="assets/m-safety-light.svg" width="100%" alt="대표 프로젝트 · 팀(3인, 조장) 산업안전 모니터링 시스템 · 안전모 탐지 mAP50 84.1% · 학술대회 우수상"/></picture></a>

<a href="https://github.com/ariuck/group_3"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/m-kimchi-dark.svg"/><img src="assets/m-kimchi-light.svg" width="100%" alt="01 팀 · 조각김치 이물 검출 서비스 · 조합 검출기 ens_v8로 갈변 사진 검출 4/48 → 45/48"/></picture></a>

<a href="https://github.com/tjrqja021206-a11y/ai_dash"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/m-action-dark.svg"/><img src="assets/m-action-light.svg" width="100%" alt="02 팀 · Vision Action Platform · 처음 보는 사람 동작 정확도 88.2% · 자동 테스트 27개"/></picture></a>

<a href="https://vibesec.online"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/m-vibesec-dark.svg"/><img src="assets/m-vibesec-light.svg" width="100%" alt="03 팀 · VibeSec · AI 코드 보안 점검 웹 서비스 · 테스트 543개 · 취약점 18종 · vibesec.online"/></picture></a>

<a href="https://github.com/tjrqja021206-a11y/subject10"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/m-pose-dark.svg"/><img src="assets/m-pose-light.svg" width="100%" alt="04 팀 · 포즈 기반 동작 분류 · 사람 교차검증 정확도 90.6%"/></picture></a>

<a href="https://github.com/tjrqja021206-a11y/bean-leaf-resnet18-fastapi"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/m-bean-dark.svg"/><img src="assets/m-bean-light.svg" width="100%" alt="05 개인 · 콩잎 병해 분류 서비스 · Test 정확도 96.9% · 동기 응답 22.6ms"/></picture></a>

<sub>카드를 누르면 저장소(VibeSec은 서비스)로 이동합니다 &nbsp;·&nbsp; 팀 Figma: <a href="https://www.figma.com/design/l6y6xXDBbAqLZx05B7PQYF">조각김치 이물 검출</a> &nbsp;·&nbsp; 그 밖에: SEMI 해커톤 팀 프로젝트 FIRE-EVAC AI</sub>

<br/>

## What I Did

<table>
<tr><th align="left" width="210">프로젝트</th><th align="left">내가 만든 것</th><th align="left">문제 → 해결</th></tr>
<tr><td><a href="https://github.com/Geontaek-O/IndustrialSafetySystem"><b>산업안전 모니터링 시스템</b></a><br/><sub>팀 3인 · 조장</sub></td><td>YOLO11 안전모 탐지 학습 · YOLO-Pose 쓰러짐 판별 · InsightFace 얼굴 식별 · FastAPI 2-서버 · GPU 4장 분산</td><td>쓰러짐 오탐(고개 숙임) → 자세 판정 보정 · 영상 지연 → <code>TCP_NODELAY</code></td></tr>
<tr><td><a href="https://github.com/ariuck/group_3"><b>조각김치 이물 검출 서비스</b></a><br/><sub>팀</sub></td><td>평균 모델 × 네 방향 뒤집기 → WBF로 합친 조합 검출기 <code>ens_v8</code> · 운영 DB 구현과 PostgreSQL 전환 · Lakehouse 관리자 대시보드 · 라벨링 도구 Zoom/Pan/Undo</td><td>작은 갈변 반점 미검출 → 갈변 전담 모델 결합 · 추론 중 DB 잠금 → 서빙 흐름 수정</td></tr>
<tr><td><a href="https://github.com/tjrqja021206-a11y/ai_dash"><b>Vision Action Platform</b></a><br/><sub>팀 · 백엔드</sub></td><td>Django · DRF API → Celery · Redis 대기열 → FastAPI 추론 → PostgreSQL · 관리자 대시보드</td><td>저FPS 웹캠 오답 → 학습 FPS로 시간 보간 · 회전 영상 → 카메라별 회전 + 미리보기</td></tr>
<tr><td><a href="https://github.com/tjrqja021206-a11y/subject10"><b>포즈 기반 동작 분류</b></a><br/><sub>팀</sub></td><td>17개 동작 촬영 → Keypoint 추출 → Feature 설계 → 모델 비교</td><td>같은 사람이 학습 · 시험에 섞임 → 사람 단위로 나눠 평가</td></tr>
<tr><td><a href="https://github.com/tjrqja021206-a11y/bean-leaf-resnet18-fastapi"><b>콩잎 병해 분류 서비스</b></a><br/><sub>개인</sub></td><td>ResNet-18 모델 4개 비교 · Redis 캐시 · 동기/비동기 API 같은 조건 측정</td><td>헤드만 학습해 71.9% → 전체 Fine-tuning으로 +25.0%p</td></tr>
</table>

<br/>

## Tech Stack

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/m-stack3-dark.svg"/><img src="assets/m-stack3-light.svg" width="100%" alt="Language: Python, Java, C / Frontend: HTML, CSS, JavaScript, Chart.js / AI · Vision: PyTorch, YOLO11, YOLO-Pose, InsightFace, OpenCV, scikit-learn / Backend: Python, Java, FastAPI, Django, DRF, Celery, WebSocket / Data · Infra: PostgreSQL, Redis, Docker Compose, Linux, Multi-GPU, pytest / App · IoT: Android, CameraX, Raspberry Pi Pico W, BLE, C, Git"/></picture>

<br/>

## Journey

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/m-journey-dark.svg"/><img src="assets/m-journey-light.svg" width="100%" alt="2021.03 협성대 컴퓨터공학과 입학 → 2026.01 졸업작품 시작 → 2026.07 KH AI 부트캠프 → 2026.11 학술대회 우수상 → 2027.02 졸업 예정"/></picture>

<sub>「AI 영상 분석과 IoT 센서를 연계한 산업안전 모니터링 시스템의 설계 및 구현」 — (사)한국정보기술전략혁신학회 제13회 동계학술대회 우수상 (2026.11.28)</sub>
