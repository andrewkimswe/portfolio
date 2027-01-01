# 김지원 · 반도체 MES 개발자

Wavice에서 RF 반도체 제조실행시스템(MES)을 개발하고 운영합니다. 웨이퍼 3장 중 1장만 재작업할 때, 또는 자재 100개 중 30개만 취소할 때 **무엇을 바꾸고 어떤 이력을 남겨야 하는지** 설계합니다.

[한 장 요약](https://andrewkimswe.github.io/assets/portfolio/Jiwon-Kim-MES-Profile.pdf) · [포트폴리오 PDF](./Portfolio.pdf) · [웹 포트폴리오](https://andrewkimswe.github.io/projects.html) · [LinkedIn](https://www.linkedin.com/in/jiwon-kim-867334285/)

## [RF 반도체 MES 개발과 운영](./Semiconductor-MES.md)

**Wavice Inc.** · Software Engineer · 2026.09 – 현재

C# · .NET Framework · WinForms · DevExpress · SQL Server

| 현장에서 만난 문제 | 구현과 검증 |
| --- | --- |
| [한 장의 재작업만 편집 화면에서 빠진 이유](https://andrewkimswe.github.io/posts/mes-wafer-rework.html) | 선택한 웨이퍼의 경로를 조회하고 다른 두 장의 실적이 유지되는지 확인했습니다. |
| [출고한 100개 중 30개만 취소하기](https://andrewkimswe.github.io/posts/mes-shared-issue.html) | 공유 출고 건에서 남은 투입량을 대조했습니다. 1,200건의 시험에서 재고 불일치가 900건에서 0건으로 줄었습니다. |
| [동시 채번과 웨이퍼 맵 저장 실패](https://andrewkimswe.github.io/posts/mes-sql-concurrency.html) | 두 세션의 작업자 코드 등록 600건에서 충돌이 293건에서 0건으로 줄었습니다. 맵 교체 실패 시험은 60회 모두 원본 좌표를 보존했습니다. |
| [공정 시간이 겹칠 때의 집계](https://andrewkimswe.github.io/posts/mes-fab-time.html) | 웨이퍼별로 작업 구간을 먼저 병합해 중복 집계를 막았습니다. |
| [배포와 모니터링](https://andrewkimswe.github.io/projects.html#operations) | 8명 개발팀의 Git 협업 방식 표준화를 주도했습니다. 서버 9대의 점검과 알림을 자동화해 일일 수동 점검 공수를 93% 줄였습니다. |

재고·채번·맵 보존 수치는 격리된 SQL Server에서 가상 데이터로 검증한 결과입니다. 93%는 운영 환경의 일일 수동 점검 공수 절감률입니다.

### [직접 실행하는 SQL 예제](./examples/README.md)

가상 데이터로 만든 [웨이퍼 작업 시간 집계](./examples/fab-active-minutes.sql)와 [자재 대조](./examples/reconcile-materials.sql)를 Python과 SQLite로 확인할 수 있습니다. 별도 패키지나 사내 데이터가 필요 없습니다.

```sh
python3 -m unittest discover -s examples -p 'test_*.py' -v
```

## 대학 시절 창업 · JoyCrew

- **JoyLab** · 창업자 · 법인 유지 2025.09 – 2026.08
- **JoyCrew · 홍익챌린지** · 프로젝트 2025.08 – 2025.12

두 기업에서 시범 운영한 리워드 서비스의 Java·Spring Boot 백엔드와 AWS 인프라를 담당했습니다. 회사에서 지급한 포인트와 동료에게 받은 포인트의 사용 범위가 달라 총 잔액과 선물 한도를 분리했습니다.

[지갑 정책 코드](https://github.com/JoyCrew/backend/blob/318e3bd11d975d3bc338b3ae8fda5c5701e8c2cc/src/main/java/com/joycrew/backend/entity/Wallet.java#L44-L126) · [회사별 조회와 잠금](https://github.com/JoyCrew/backend/blob/318e3bd11d975d3bc338b3ae8fda5c5701e8c2cc/src/main/java/com/joycrew/backend/repository/WalletRepository.java#L11-L21) · [서비스 소개](https://andrewkimswe.github.io/projects.html#joycrew)
