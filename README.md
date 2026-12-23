<picture><source media="(max-width: 767px)" srcset="assets/hero-mobile.svg"/><img src="assets/hero.svg" width="100%" alt="김석범, 신입 AI·백엔드 개발자. 영상 AI 모델을 학습시켜 서비스로 만들고, 얼마나 정확하고 얼마나 버티는지 직접 잽니다."/></picture>

협성대학교 컴퓨터공학과 2027년 2월 졸업 예정입니다. 연락은 <a href="mailto:tjrqja1206@naver.com">tjrqja1206@naver.com</a>으로 부탁드립니다.

## 프로젝트

<p align="center">
<a href="https://github.com/Geontaek-O/IndustrialSafetySystem"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-safety-dark.png"/><img src="assets/card-safety-light.png" width="418" alt="산업안전 모니터링 시스템. 졸업작품 조장, AI 담당. 학술대회 우수상, 안전모 탐지 mAP50 0.84"/></picture></a>
<a href="https://github.com/ariuck/group_3"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-kimchi-dark.png"/><img src="assets/card-kimchi-light.png" width="418" alt="조각김치 이물 검출. 6인 팀, AI 실험·DB·배포 담당. 팀 최종 모델의 이물 5종 검출 82.4%에서 87.3%로 향상"/></picture></a>
<a href="https://github.com/tjrqja021206-a11y/ai_dash"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-action-dark.png"/><img src="assets/card-action-light.png" width="418" alt="17개 동작 인식 웹 서비스. 팀 프로젝트, 모델 학습·백엔드 담당. 처음 보는 사람 정확도 90.6%, 웹캠 80.0%에서 87.8%로 향상"/></picture></a>
<a href="https://github.com/tjrqja021206-a11y/bean-leaf-resnet18-fastapi"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-bean-dark.png"/><img src="assets/card-bean-light.png" width="418" alt="콩잎 병해 분류 API. 개인 프로젝트. Test 정확도 71.9%에서 96.9%로 향상, 캐시 응답 2.2 ms"/></picture></a>
</p>

<sub>카드를 누르면 저장소로 이동합니다. 동작 인식 화면은 예시 데이터로 실행한 것입니다.</sub>

## 문제를 이렇게 풀었습니다

### 서버를 늘려도 느리던 검사, 막힌 곳을 찾아 완료 시간 22% 단축

김치 사진이 초당 3장씩 들어오자 대기열이 129건까지 쌓였습니다. 작업 프로세스(Worker)를 4개에서 8개로 늘려도 처리량은 초당 2.26건에서 2.24건으로 그대로였고, 기다리는 자리만 대기열에서 AI 서버 앞으로 옮겨 갔습니다. 쿠버네티스에서 AI 서버를 2개로 늘리자 같은 요청의 평균 완료 시간이 15.6초에서 12.1초로 줄었습니다. 초당 3장은 아직 감당하지 못해, 다음 후보는 GPU 추론입니다.

[부하 시험 기록](https://github.com/ariuck/group_3/blob/main/docs/10_시스템모니터링및최적화보고서.md) | [쿠버네티스 실험 기록](https://github.com/ariuck/group_3/blob/main/docs/12_서비스배포및운영보고서.md)

### 분석 중에 서버가 꺼져도 이어지는 작업

동작 인식 서비스에서 분석 도중 처리 서버를 강제로 끄자, 작업이 '처리 중'에 멈춘 채 삭제도 되지 않았습니다. 처리하는 동안 10초마다 생존 신호를 남기고, 1분 넘게 끊긴 작업은 다시 대기열에 넣도록 바꿨습니다. 늦게 돌아온 서버가 새 결과를 덮어쓰지 못하도록 시도 번호도 확인합니다. 서비스 전체를 띄워 놓고 강제로 끄는 시험을 코드를 올릴 때마다 자동으로 실행합니다.

[다른 방법과 비교한 설계 기록](https://github.com/tjrqja021206-a11y/ai_dash/blob/main/docs/설계기록.md)

### 웹캠에서만 틀리던 모델, 정확도 80.0%에서 87.8%로

웹캠에서는 밀치기를 샷건으로 판단했습니다. 학습 영상은 초당 60장인데 웹캠은 15장이라, 같은 동작이 네 배 빠르게 계산되고 있었습니다. 좌표를 학습 때와 같은 간격으로 맞추고, 새로 촬영하는 대신 기존 영상 255개를 웹캠 조건으로 변형해 다시 학습했습니다. 학습에 없던 사람으로만 시험한 결과입니다.

[원인을 찾은 과정](https://github.com/tjrqja021206-a11y/ai_dash#문제-해결)

### 다른 작업자의 이름이 붙던 얼굴 인식, 8초 동안 확인하고 결정

한 장면의 점수만 믿은 것이 원인이었습니다. 사람마다 다른 기준값을 쓰고, 2위 후보와의 점수 차이를 함께 보고, 8초 동안의 결과를 투표로 모아 이름을 정하도록 바꿨습니다. 근거가 부족하면 이름 대신 미식별자로 남깁니다. 1, 5, 10 m 거리 시험에서 이름을 30번 중 30번 맞게 표시했습니다(실내, 등록자 1명).

[문제 해결 기록](https://github.com/Geontaek-O/IndustrialSafetySystem/blob/main/docs/13_트러블슈팅.md)

### 비동기가 빠를 것이라는 예상, 재 보니 반대

콩잎 20장을 한꺼번에 보냈을 때 모두 끝나기까지 동기 방식은 285 ms, 비동기 방식은 744 ms가 걸렸습니다. 추론이 17 ms로 짧아서 작업을 넘기고 결과를 다시 확인하는 시간이 더 컸습니다. 비동기는 추론이 무겁거나 요청이 오래 몰릴 때 쓰는 것이 맞다고 결론 내렸습니다.

[성능 비교 보고서](https://github.com/tjrqja021206-a11y/bean-leaf-resnet18-fastapi/blob/main/reports/06_성능비교_보고서.md)

## 맡은 일과 결과

| 프로젝트 | 맡은 일 | 결과 |
|---|---|---|
| [산업안전&nbsp;모니터링](https://github.com/Geontaek-O/IndustrialSafetySystem)<br/><sub>2026.01&nbsp;\~&nbsp;06,&nbsp;3인&nbsp;팀&nbsp;조장</sub> | 안전모 사진 라벨링과 YOLO11 학습, 쓰러짐·떨어짐 판정, 얼굴 등록과 실시간 식별 | 안전모 탐지 mAP50 **0.84**<br/>학술대회 **우수상** |
| [조각김치&nbsp;이물&nbsp;검출](https://github.com/ariuck/group_3)<br/><sub>2026.10&nbsp;\~&nbsp;12,&nbsp;6인&nbsp;팀</sub> | 이물 합성과 모델 결합 실험, 운영 DB와 데이터 마트, 부하 시험, 쿠버네티스 배포 | 팀 최종 모델의 이물 5종 mAP50-95 82.4% → **87.3%**<br/><sub>처음 보는 사진 81장. 갈변은 5.6%로 아직 찾지 못합니다.</sub> |
| [17개&nbsp;동작&nbsp;인식](https://github.com/tjrqja021206-a11y/ai_dash)<br/><sub>2026.11, 팀</sub> | 관절 특징 설계와 모델 학습, Django API와 DB, 작업 자동 복구, 추론 속도 개선 | 처음 보는 사람 **90.6%**<br/>영상 한 건 분석 10.75초 → **2.60초**<br/><sub>GPU 없이 CPU 4코어, 3.7초 영상</sub> |
| [콩잎&nbsp;병해&nbsp;분류](https://github.com/tjrqja021206-a11y/bean-leaf-resnet18-fastapi)<br/><sub>2026.11, 개인</sub> | 모델 4개 비교, 동기·비동기 API, Redis 캐시, 성능 측정 | Test 정확도 71.9% → **96.9%**<br/>응답 22.6 ms → 캐시 **2.2 ms** |

## 사용 기술

<picture><source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="assets/stack-mobile-dark.svg"/><source media="(max-width: 767px)" srcset="assets/stack-mobile-light.svg"/><source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg"/><img src="assets/stack-light.svg" width="100%" alt="AI: Python, PyTorch, YOLO11, OpenCV, scikit-learn. 백엔드: FastAPI, Django·DRF, Celery, Redis. 데이터: PostgreSQL, MySQL, SQLite, pandas. 배포·운영: Docker, Kubernetes, Prometheus, Grafana, GitHub Actions. 화면·언어: JavaScript, HTML·CSS, Figma, Java, C"/></picture>

## 학력과 활동

| 기간 | 내용 |
|---|---|
| 2021.03 \~ 2027.02 | 협성대학교 컴퓨터공학과 (졸업 예정), 2\~4학년 과대표 |
| 2026.07 \~ 2027.02 | KH정보교육원 AI 부트캠프 (비솔 AI 캠퍼스) |
| 2026.11 | (사)한국정보기술전략혁신학회 제13회 동계학술대회 **우수상**<br/><sub>「AI 영상 분석과 IoT 센서를 연계한 산업안전 모니터링 시스템의 설계 및 구현」</sub> |
| 2027.03 목표 | 정보처리기사, ADsP 준비 중 |
