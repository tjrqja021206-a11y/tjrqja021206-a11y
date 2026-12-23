<div align="center">

### 김석범 · Kim Seokbeom

산업 현장의 문제를 해결하는 **Vision AI · Backend** 개발자

<sub>협성대학교 컴퓨터공학과 · 2027.02 졸업 예정 &nbsp;|&nbsp; KH정보교육원 비솔 AI 캠퍼스 &nbsp;|&nbsp; <a href="mailto:tjrqja1206@naver.com">tjrqja1206@naver.com</a></sub>

<a href="https://github.com/Geontaek-O/IndustrialSafetySystem"><picture><source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="assets/p-safety-dark.svg"/><source media="(max-width: 767px)" srcset="assets/p-safety-light.svg"/><source media="(prefers-color-scheme: dark)" srcset="assets/p-safety-wide-dark.svg"/><img src="assets/p-safety-wide-light.svg" width="556" alt="산업안전 모니터링 · 졸업작품 조장 · 안전모 탐지 mAP50 0.84 · 학술대회 우수상"/></picture></a>
<a href="https://github.com/ariuck/group_3"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/p-kimchi-dark.svg"/><img src="assets/p-kimchi-light.svg" width="276" alt="조각김치 이물 검출 · 팀 · 팀 최종 모델의 이물 5종 mAP50-95 82.4%에서 87.3%로 개선"/></picture></a>
<a href="https://github.com/tjrqja021206-a11y/ai_dash"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/p-action-dark.svg"/><img src="assets/p-action-light.svg" width="276" alt="17개 동작 인식 웹 서비스 · 팀 · 모델 학습과 백엔드 · 처음 보는 사람 정확도 90.6% · 웹캠 조건 80.0%에서 87.8%로 개선"/></picture></a>
<a href="https://github.com/tjrqja021206-a11y/bean-leaf-resnet18-fastapi"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/p-bean-dark.svg"/><img src="assets/p-bean-light.svg" width="276" alt="콩잎 병해 분류 서비스 · 개인 · Test 정확도 96.9%"/></picture></a>
<a href="https://vibesec.online"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/p-vibesec-dark.svg"/><img src="assets/p-vibesec-light.svg" width="276" alt="VibeSec · 팀원 · AI 코드 보안 점검 웹 서비스 · 자동 테스트 543개"/></picture></a>

<sub>카드를 누르면 저장소(VibeSec은 서비스)로 이동합니다</sub>

</div>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/n-summary-dark.svg"/><img src="assets/n-summary-light.svg" width="100%" alt="프로젝트 6개 (팀 5 · 개인 1) · 학회 수상 1회 · 안전모 탐지 mAP50 0.84 · 2027.02 졸업 예정"/></picture>

<br/>

## What I Did

팀 프로젝트에서는 **제가 직접 한 부분만** 적었습니다. 수치는 각 저장소의 학습 로그 · 평가 기록과 같습니다.

<table>
<tr><th align="left" width="170">프로젝트</th><th align="left" width="230">내가 한 일</th><th align="left" width="280">문제 → 원인 → 해결</th><th align="left" width="200">검증 결과</th></tr>
<tr><td><a href="https://github.com/Geontaek-O/IndustrialSafetySystem"><b>산업안전 모니터링 시스템</b></a><br/><sub>팀 3인 · 조장<br/>2026.01–06</sub></td><td>Roboflow 라벨링 · YOLO11 안전모 학습 · YOLO-Pose 쓰러짐 판정 · InsightFace 얼굴 식별·등록</td><td>고개 숙임을 떨어짐으로 오판 → 관절 판정 조건 보정<br/>원거리 오인식 → 등록자별 기준 · 8초 동안의 결과로 투표</td><td>Val mAP50 <b>0.84</b><br/>1·5·10m 시험: 안전모 <b>60/60</b>, 이름 <b>30/30</b> <sub>(실내, 등록자 1명)</sub><br/>자동 시험 <b>68건</b> · 팀 논문 학회 우수상</td></tr>
<tr><td><a href="https://github.com/ariuck/group_3"><b>조각김치 이물 검출 AI</b></a><br/><sub>팀 6인<br/>2026.10–12</sub></td><td>4K 사진 220장 라벨링 · 이물 합성 증강 · 모델 결합 실험 · 운영 DB(SQLite→PostgreSQL) · Data Mart 대시보드 · 부하 시험 · 쿠버네티스 배포 · <a href="https://www.figma.com/design/l6y6xXDBbAqLZx05B7PQYF">Figma</a> 화면 설계</td><td>사진이 몰리면 대기열이 쌓임 → Worker를 4개에서 8개로 늘려도 그대로, AI 서버가 병목 → AI 서버를 2개로 늘려 완료 시간 15.6 → 12.1초</td><td>팀 최종 모델의 이물 5종 mAP50-95<br/>82.4% → <b>87.3%</b><br/><sub>처음 보는 사진 81장. 갈변은 5.6%로 아직 찾지 못함</sub></td></tr>
<tr><td><a href="https://github.com/tjrqja021206-a11y/ai_dash"><b>17개 동작 인식 웹 서비스</b></a><br/><sub>팀 · 모델 학습 · 백엔드<br/>2026.11</sub></td><td>동작 촬영 · Keypoint 추출 · Feature 설계 · 모델 비교와 재학습 · Django · DRF 백엔드와 DB · Celery 비동기 분석과 자동 복구</td><td>같은 사람이 학습 · 시험에 섞임 → 사람 단위로 나눠 평가<br/>웹캠 오분류 → 낮은 FPS · 화면 회전 · 정지 구간 3가지 원인 재현 → FPS 보간 · 증강 재학습<br/>분석 중 서버가 꺼지면 작업이 멈춤 → 생존 신호와 시도 번호로 자동 복구</td><td>처음 보는 사람 정확도 <b>90.6%</b> <sub>(우연 5.9%)</sub><br/>웹캠 조건 0.800 → <b>0.878</b><br/>영상 분석 10.75 → <b>2.60초</b> <sub>(CPU 4코어)</sub><br/><sub>사람 교차검증 · 자동 시험 94건</sub></td></tr>
<tr><td><a href="https://github.com/tjrqja021206-a11y/bean-leaf-resnet18-fastapi"><b>콩잎 병해 분류 서비스</b></a><br/><sub>개인<br/>2026.11</sub></td><td>ResNet-18 모델 4개 비교 · Redis 캐시 · 동기/비동기(Celery) API</td><td>헤드만 학습한 기준선 71.9% → 전체 Fine-tuning · Validation으로만 모델 선택</td><td>Test <b>96.9%</b> (128장)<br/>캐시 응답 22.6 → <b>2.2ms</b> · 기능 시험 23건</td></tr>
</table>

<sub>그 밖에: SEMI 해커톤 팀 프로젝트 FIRE-EVAC AI (2026.06)</sub>

<br/>

## Tech Stack

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/n-stack-dark.svg"/><img src="assets/n-stack-light.svg" width="100%" alt="Language: Python, Java, C, SQL / AI · Vision: PyTorch, YOLO11, YOLO-Pose, InsightFace, OpenCV, scikit-learn, Roboflow / Backend: FastAPI, Django, DRF, Celery, WebSocket, REST API / Frontend: HTML, CSS, JavaScript, Chart.js, Figma / Data · Infra: PostgreSQL, SQLite, Redis, Pandas, Docker, Kubernetes, Grafana, Linux / App · IoT: Android, CameraX, Raspberry Pi Pico W, BLE, Git"/></picture>

<br/>

## CS Fundamentals

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/n-cs-dark.svg"/><img src="assets/n-cs-light.svg" width="100%" alt="전공 학습: 자료구조·객체지향(Java·C, 스택·큐·트리, 상속·다형성) / 데이터베이스(ERD, 정규화, 트랜잭션·SQL) / 컴퓨터 네트워크(TCP/IP·OSI 7계층, TCP·UDP, 스위치·라우터) / 정보보안(웹 보안 OWASP, 암호, 악성코드·IDS/IPS) · 정보처리기사·ADsP 2027.03 취득 예정"/></picture>

<br/>

## Journey

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/n-journey-dark.svg"/><img src="assets/n-journey-light.svg" width="100%" alt="2021.03 협성대 컴퓨터공학과 입학 → 2026.01 졸업작품 시작 → 2026.07 KH AI 부트캠프 → 2026.11 학술대회 우수상 → 2027.02 졸업 예정"/></picture>

<sub>「AI 영상 분석과 IoT 센서를 연계한 산업안전 모니터링 시스템의 설계 및 구현」 — (사)한국정보기술전략혁신학회 제13회 동계학술대회 우수상 (2026.11.28)</sub>
