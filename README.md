<!-- GitHub Profile README · 카드 이미지는 scripts/make_cards.py, 이 파일은 scripts/make_readme.py로 만든다 -->

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg"/><img src="assets/header-light.svg" width="100%" alt="김석범 Kim Seokbeom — 영상 AI를 현장에서 쓰이는 실시간 서비스로 만드는 Backend · AI 개발자"/></picture>

<a href="#-projects"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-projects-dark.svg"/><img src="assets/btn-projects-light.svg" height="36" alt="Projects"/></picture></a> <a href="#-tech-stack"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-stack-dark.svg"/><img src="assets/btn-stack-light.svg" height="36" alt="Tech Stack"/></picture></a> <a href="#-awards"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-awards-dark.svg"/><img src="assets/btn-awards-light.svg" height="36" alt="Awards"/></picture></a>

</div>

<br/>

## 🚀 Projects

<a href="https://github.com/Geontaek-O/IndustrialSafetySystem"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/project-safety-dark.svg"/><img src="assets/project-safety-light.svg" width="100%" alt="01 산업안전 모니터링 시스템 (조장 · 졸업작품 · 학회 우수상): CCTV 영상 AI와 스마트 안전모 센서로 작업자 위험을 실시간 감지. 안전모 탐지 mAP50 84.1%, 4 GPU 실시간 추론"/></picture></a>

<a href="https://github.com/Geontaek-O/IndustrialSafetySystem"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-repo-dark.svg"/><img src="assets/btn-repo-light.svg" height="36" alt="GitHub 저장소"/></picture></a>

<details>
<summary><b>자세히 보기</b></summary>
<br/>
<table>
<tr><td width="90" nowrap><b>역할</b></td><td><b>조장</b> · 3인 팀 · AI 파트 직접 구현 (안전모 탐지 모델 학습 · 자세 인식 · 얼굴 등록과 실시간 식별)</td></tr>
<tr><td nowrap><b>문제</b></td><td>산업 현장의 안전모 미착용 · 쓰러짐 · 미등록 인원 출입을 사람이 CCTV로 계속 지켜보기 어려움</td></tr>
<tr><td nowrap><b>한 일</b></td><td><code>YOLO11</code> 안전모 탐지 커스텀 학습 · <code>YOLO-Pose</code> 관절로 쓰러짐 / 넘어짐 판별 · <code>InsightFace</code> 얼굴 등록과 실시간 식별 · Hungarian 알고리즘 트랙 매칭 · <b>FastAPI 2-서버</b>(실시간 / 메인) + 비동기 워커 · GTX 1080 <b>4장 GPU 분산 추론</b> · Android 작업자 앱(CameraX 얼굴 등록, 심박 경보) · Pico W 스마트 안전모(BLE 센서)</td></tr>
<tr><td nowrap><b>결과</b></td><td>안전모 탐지 Precision <b>0.891</b> · Recall 0.771 · mAP50 <b>0.841</b> · mAP50-95 0.515 · (사)한국정보기술전략혁신학회 동계학술대회 <b>우수상</b></td></tr>
<tr><td nowrap><b>트러블슈팅</b></td><td>고개 숙임을 쓰러짐으로 오판 → 자세 판정 규칙 보정 · MJPEG 영상 지연 → <code>TCP_NODELAY</code> 적용, 추론과 프레임 송출 속도 분리 · 얼굴 오인식 → 사람별 임계값 보정, 최근 식별 캐시, 위반 알림 중복 방지</td></tr>
</table>
</details>

<br/>

<a href="https://github.com/tjrqja021206-a11y/ai_dash"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/project-action-dark.svg"/><img src="assets/project-action-light.svg" width="100%" alt="02 Vision Action Platform (백엔드 · DB): 영상과 IP Webcam으로 사람마다 17가지 동작을 인식하는 웹 서비스. 처음 보는 사람 정확도 88.2%, 자동 테스트 27개 통과"/></picture></a>

<a href="https://github.com/tjrqja021206-a11y/ai_dash"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-repo-dark.svg"/><img src="assets/btn-repo-light.svg" height="36" alt="GitHub 저장소"/></picture></a>

<details>
<summary><b>자세히 보기</b></summary>
<br/>
<table>
<tr><td width="90" nowrap><b>역할</b></td><td><b>백엔드</b> · Django · DB 담당</td></tr>
<tr><td nowrap><b>문제</b></td><td>학습된 동작 인식 모델을 브라우저에서 쓸 수 있는 서비스로 만들고, 오래 걸리는 영상 분석을 요청과 분리</td></tr>
<tr><td nowrap><b>한 일</b></td><td><b>Django + DRF</b> 로그인 · 작업 관리 → <b>Celery · Redis</b> 대기열 → <b>FastAPI</b> 추론(<code>YOLO11n-Pose</code> + ByteTrack + Random Forest) → <b>PostgreSQL</b> 저장 · Chart.js 관리자 대시보드 · IP Webcam 실시간 미리보기 · Skeleton Overlay 결과 영상 · Docker Compose 서비스 5개</td></tr>
<tr><td nowrap><b>결과</b></td><td>처음 보는 사람 동작 정확도 <b>88.2%</b> · 웹캠 15fps 조건 80.0% → <b>87.8%</b>(증강 재학습) · 분석 요청 접수 <b>0.28초</b> · GPU 추론 9.0초 → <b>4.3초</b> · 자동 테스트 <b>27개</b> 통과</td></tr>
<tr><td nowrap><b>한계</b></td><td>학습 데이터가 5명 · 한 장소라 다른 사람 · 장소 · 카메라 각도에서는 성능이 떨어질 수 있음 · 실제 휴대폰 촬영 검증이 더 필요</td></tr>
</table>
</details>

<br/>

<a href="https://github.com/tjrqja021206-a11y/bean-leaf-resnet18-fastapi"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/project-bean-dark.svg"/><img src="assets/project-bean-light.svg" width="100%" alt="03 콩잎 병해 분류 서비스: ResNet-18 Fine-tuning, 동기 · 비동기 API 성능 비교. Test 정확도 96.9%, 동기 응답 22.6ms"/></picture></a>

<a href="https://github.com/tjrqja021206-a11y/bean-leaf-resnet18-fastapi"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-repo-dark.svg"/><img src="assets/btn-repo-light.svg" height="36" alt="GitHub 저장소"/></picture></a>

<details>
<summary><b>자세히 보기</b></summary>
<br/>
<table>
<tr><td width="90" nowrap><b>문제</b></td><td>분류 헤드만 학습한 기준선의 Test 정확도 71.9%</td></tr>
<tr><td nowrap><b>한 일</b></td><td><code>ResNet-18</code>에서 한 번에 한 가지씩 바꿔 모델 4개 비교 · Validation 최고 모델 채택 · 이미지 sha256 기반 Redis 캐시 · 동기 / 비동기(Celery) API를 같은 조건에서 측정</td></tr>
<tr><td nowrap><b>결과</b></td><td>Test 정확도 71.9% → <b>96.9%</b>(+25.0%p, 128장) · 동기 응답 <b>22.6ms</b> · 캐시 HIT <b>2.2ms</b> · 비동기 접수 8.5ms / 최종 63.4ms · 실환경 기능 시험 <b>23건 PASS</b>(worker 중단 · 복구 포함)</td></tr>
</table>
</details>

<br/>

## 🧩 More

<a href="https://github.com/tjrqja021206-a11y/subject10"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/mini-pose-dark.svg"/><img src="assets/mini-pose-light.svg" width="49%" alt="포즈 기반 동작 분류 학습 파이프라인: 직접 촬영한 17개 동작 Keypoint 데이터로 학습, 사람 교차검증 정확도 90.6%"/></picture></a> <picture><source media="(prefers-color-scheme: dark)" srcset="assets/mini-fire-dark.svg"/><img src="assets/mini-fire-light.svg" width="49%" alt="FIRE-EVAC AI (SEMI 해커톤): YOLO 화재 감지와 Dijkstra 최단경로로 대피 경로를 WebSocket으로 실시간 안내"/></picture>

<sub>📁 동작 데이터셋: <a href="https://github.com/tjrqja021206-a11y/motion-capture">motion-capture</a> · 학습 코드: <a href="https://github.com/tjrqja021206-a11y/subject10">subject10</a></sub>

<br/>

## 🛠 Tech Stack

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg"/><img src="assets/stack-light.svg" width="100%" alt="AI · Vision: PyTorch, YOLO11, YOLO-Pose, InsightFace, OpenCV, scikit-learn, Hugging Face / Backend: Python, FastAPI, Django, DRF, Celery, WebSocket, Java / Data · Infra: PostgreSQL, Redis, Docker Compose, Linux, Multi-GPU, pytest / App · IoT: Android, CameraX, Raspberry Pi Pico W, BLE, C"/></picture>

<br/>

## 🏆 Awards

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/award-dark.svg"/><img src="assets/award-light.svg" width="100%" alt="2026.11.28 (사)한국정보기술전략혁신학회 제13회 동계학술대회 우수상 — AI 영상 분석과 IoT 센서를 연계한 산업안전 모니터링 시스템의 설계 및 구현"/></picture>
