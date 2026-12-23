<div align="center">

### 김석범 · Kim Seokbeom

산업 현장의 문제를 해결하는 **Vision AI · Backend** 개발자

`Python` `Java` `C` · `PyTorch` `YOLO11` · `FastAPI` `Django` · `PostgreSQL` `SQLite` · `HTML` `CSS` `JavaScript`

<sub>협성대학교 컴퓨터공학과 · 2027.02 졸업 예정 &nbsp;|&nbsp; KH정보교육원 비솔 AI 캠퍼스</sub>

<a href="mailto:tjrqja1206@naver.com">tjrqja1206@naver.com</a>

</div>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/n-summary-dark.svg"/><img src="assets/n-summary-light.svg" width="100%" alt="프로젝트 7개 (팀 6 · 개인 1) · 학회 수상 1회 · 안전모 탐지 mAP50 0.84 · 2027.02 졸업 예정"/></picture>

<br/>

## Projects

<a href="https://github.com/Geontaek-O/IndustrialSafetySystem"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/n-safety-dark.svg"/><img src="assets/n-safety-light.svg" width="100%" alt="대표 프로젝트 · 팀(3인, 조장) 산업안전 모니터링 시스템 · 안전모 탐지 Val mAP50 0.84 · 거리 시험 안전모 60/60 · 이름 30/30 · 학술대회 우수상"/></picture></a>

<a href="https://github.com/ariuck/group_3"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/n-kimchi-dark.svg"/><img src="assets/n-kimchi-light.svg" width="100%" alt="01 팀(6인) · 조각김치 이물 검출 AI · 갈변 mAP50-95 0.13 → 0.28 (Val, seed 3회 평균)"/></picture></a>

<a href="https://github.com/tjrqja021206-a11y/ai_dash"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/n-action-dark.svg"/><img src="assets/n-action-light.svg" width="100%" alt="02 팀 · 17개 동작 인식 웹 서비스 · 웹캠 조건 정확도 0.800 → 0.878"/></picture></a>

<a href="https://vibesec.online"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/n-vibesec-dark.svg"/><img src="assets/n-vibesec-light.svg" width="100%" alt="03 팀 · VibeSec · AI 코드 보안 점검 웹 서비스 · 테스트 543개 · 취약점 18종 · vibesec.online"/></picture></a>

<a href="https://github.com/tjrqja021206-a11y/subject10"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/n-pose-dark.svg"/><img src="assets/n-pose-light.svg" width="100%" alt="04 팀 · 포즈 기반 동작 분류 · 사람 교차검증 정확도 90.6%"/></picture></a>

<a href="https://github.com/tjrqja021206-a11y/bean-leaf-resnet18-fastapi"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/n-bean-dark.svg"/><img src="assets/n-bean-light.svg" width="100%" alt="05 개인 · 콩잎 병해 분류 서비스 · Test 정확도 96.9% · 캐시 응답 2.2ms"/></picture></a>

<sub>카드를 누르면 저장소(VibeSec은 서비스)로 이동합니다 &nbsp;·&nbsp; 그 밖에: SEMI 해커톤 팀 프로젝트 FIRE-EVAC AI (2026.06)</sub>

<br/>

## What I Did

팀 프로젝트에서는 **제가 직접 한 부분만** 적었습니다. 수치는 각 저장소의 학습 로그 · 평가 기록과 같습니다.

<table>
<tr><th align="left" width="170">프로젝트</th><th align="left">내가 한 일</th><th align="left">문제 → 원인 → 해결</th><th align="left" width="200">검증 결과</th></tr>
<tr><td><a href="https://github.com/Geontaek-O/IndustrialSafetySystem"><b>산업안전 모니터링 시스템</b></a><br/><sub>팀 3인 · 조장<br/>2026.01–06</sub></td><td>Roboflow 라벨링 · YOLO11 안전모 학습 · YOLO-Pose 쓰러짐 판정 · InsightFace 얼굴 식별·등록</td><td>고개 숙임을 떨어짐으로 오판 → 관절 판정 조건 보정<br/>원거리 오인식 → 등록자별 기준 · 12회 누적 판정</td><td>Val mAP50 <b>0.84</b><br/>1·5·10m 시험: 안전모 <b>60/60</b>, 이름 <b>30/30</b><br/>자동 시험 <b>68건</b> · 팀 논문 학회 우수상</td></tr>
<tr><td><a href="https://github.com/ariuck/group_3"><b>조각김치 이물 검출 AI</b></a><br/><sub>팀 6인<br/>2026.10–12</sub></td><td>4K 사진 220장 라벨링 · 이물 합성 증강 · 모델 결합 실험 · 운영 DB(SQLite→PostgreSQL) · Data Mart 대시보드 · <a href="https://www.figma.com/design/l6y6xXDBbAqLZx05B7PQYF">Figma</a> 화면 설계</td><td>갈변 검출 저조 → 학습(잎 전체)·평가(작은 반점) 크기 차이 발견 → 작은 이물 합성<br/>모델 3개 결합(0.800)은 처리 시간 3배(74→226ms)라 기본 모델에서 제외</td><td>갈변 mAP50-95 0.13 → <b>0.28</b><br/>전체 0.753 → <b>0.775</b><br/><sub>Val · seed 3회 평균</sub></td></tr>
<tr><td><a href="https://github.com/tjrqja021206-a11y/ai_dash"><b>17개 동작 인식 웹 서비스</b></a><br/><sub>팀 · 백엔드<br/>2026.11</sub></td><td>Django · DRF 백엔드와 DB · Celery 비동기 분석 · 동작 모델 재학습</td><td>웹캠 오분류 → 낮은 FPS · 화면 회전 · 정지 구간 3가지 원인 재현 → FPS 보간 · 증강 재학습</td><td>웹캠 조건 정확도 0.800 → <b>0.878</b><br/>ECE 0.462 → <b>0.011</b> · GPU 9.0 → <b>4.3초</b><br/><sub>처음 보는 사람 교차검증 · 테스트 27개</sub></td></tr>
<tr><td><a href="https://github.com/tjrqja021206-a11y/subject10"><b>포즈 기반 동작 분류</b></a><br/><sub>팀<br/>2026.11</sub></td><td>17개 동작 촬영 → Keypoint 추출 → Feature 설계 → 모델 비교</td><td>같은 사람이 학습 · 시험에 섞임 → 사람 단위로 나눠 평가</td><td>클립 정확도 <b>90.6%</b><br/><sub>사람 교차검증 · 우연 수준 5.9%</sub></td></tr>
<tr><td><a href="https://github.com/tjrqja021206-a11y/bean-leaf-resnet18-fastapi"><b>콩잎 병해 분류 서비스</b></a><br/><sub>개인<br/>2026.11</sub></td><td>ResNet-18 모델 4개 비교 · Redis 캐시 · 동기/비동기(Celery) API</td><td>헤드만 학습한 기준선 71.9% → 전체 Fine-tuning · Validation으로만 모델 선택</td><td>Test <b>96.9%</b> (128장)<br/>캐시 응답 22.6 → <b>2.2ms</b> · 기능 시험 23건</td></tr>
</table>

<br/>

## Tech Stack

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/n-stack-dark.svg"/><img src="assets/n-stack-light.svg" width="100%" alt="Language: Python, Java, C, SQL / AI · Vision: PyTorch, YOLO11, YOLO-Pose, InsightFace, OpenCV, scikit-learn, Roboflow / Backend: FastAPI, Django, DRF, Celery, WebSocket, REST API / Frontend: HTML, CSS, JavaScript, Chart.js, Figma / Data · Infra: PostgreSQL, SQLite, Redis, Pandas, Docker, Linux / App · IoT: Android, CameraX, Raspberry Pi Pico W, BLE, Git"/></picture>

<br/>

## CS Fundamentals

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/n-cs-dark.svg"/><img src="assets/n-cs-light.svg" width="100%" alt="전공 학습: 자료구조·객체지향(Java·C, 스택·큐·트리, 상속·다형성) / 데이터베이스(ERD, 정규화, 트랜잭션·SQL) / 컴퓨터 네트워크(TCP/IP·OSI 7계층, TCP·UDP, 스위치·라우터) / 정보보안(웹 보안 OWASP, 암호, 악성코드·IDS/IPS) · 정보처리기사·ADsP 2027.03 취득 예정"/></picture>

<br/>

## Journey

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/n-journey-dark.svg"/><img src="assets/n-journey-light.svg" width="100%" alt="2021.03 협성대 컴퓨터공학과 입학 → 2026.01 졸업작품 시작 → 2026.07 KH AI 부트캠프 → 2026.11 학술대회 우수상 → 2027.02 졸업 예정"/></picture>

<sub>「AI 영상 분석과 IoT 센서를 연계한 산업안전 모니터링 시스템의 설계 및 구현」 — (사)한국정보기술전략혁신학회 제13회 동계학술대회 우수상 (2026.11.28)</sub>
