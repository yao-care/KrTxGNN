---
layout: default
title: Digoxin
parent: 모델 예측만 (L5)
nav_order: 279
evidence_level: L5
indication_count: 4
monitor_inn: "DIGOXIN"
predicted_indications: ["duodenal obstruction", "duodenal ulcer (disease)", "duodenogastric reflux", "hypoalphalipoproteinemia"]
last_modified_at: 2026-11-24
description: "Digoxin: 예측 신규 적응증 십이지장 폐쇄 (근거 수준 L5). 기존 적응증: 1. 울혈성심부전(폐부종, 심장천식 등 포함) : 판막질환, 고혈압, 허혈성심질환(심근경색, 협심증 등)…"
---

# Digoxin
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
{: .fs-6 .fw-300 }

---

## 목차
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## 약사 평가 보고서

</div>

## Digoxin: 심부전·심방세동에서 십이지장 폐쇄로
{: .text-alpha }

## 한 문장 요약

이 보고서에 사용된 데이터에는 디곡신의 기존 허가 적응증 문구가 담겨 있지 않고, 허가 문서 링크만 확인됩니다. TxGNN 모델은 **십이지장 폐쇄(Duodenal Obstruction)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험과 문헌은 **0건**입니다. 모델 예측만 있는 단계(L5)입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 울혈성심부전(폐부종, 심장천식 등 포함) : 판막질환, 고혈압, 허혈성심질환(심근경색, 협심증 등), 선천성심질환, 폐성심(폐혈전, 색전증, 폐기종, 폐섬유증)에 의한 것. 2. 심방세동·조동에 의한 빈맥, 발작성심방성빈맥 3. 기타 심질환(심막염, 심근질환 등)… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199200648/EE)) |
| 예측 신규 적응증 | 십이지장 폐쇄 |
| TxGNN 예측 점수 | 0.9970 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 4건) |
| 허가증 수 | 4건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Digoxin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “디곡신의 모든 작용은 Na-K ATPase에 대한 효과를 통해 매개된다. '나트륨 펌프'라고 불리는 이 효소는 나트륨 이온을 세포 밖으로, 칼륨 이온을 세포 안으로 이동시킴으로써 전신에 걸쳐 세포 내 환경을 유지하는 역할을 한다.” 영어 원문: "All of digoxin’s actions are mediated through its effects on Na-K ATPase. This enzyme, the “sodium pump,” is responsible for maintaining the intracellular milieu throughout the body by moving sodium ions out of and potassium ions into cells." ([DailyMed: Lanoxin (digoxin) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ec84cac-6ecc-43dc-8006-6ccc029e2707), 버전 2025-10-17; 확인일 2026-11-19). 일반적으로 디곡신은 Na+/K+-ATPase를 억제하여 심근 수축력을 높이고 미주신경 작용을 나타내는 강심배당체로 알려져 있습니다. 다만 이는 이번에 정리된 데이터로 확인된 내용이 아니며, 이 작용이 기계적 십이지장 폐쇄의 완화와 연결된다는 근거는 어디에도 없습니다.

오히려 디곡신은 오심, 구토, 식욕부진 같은 위장관 이상반응을 일으킬 수 있어 증상을 악화시킬 가능성이 있습니다. 0.997이라는 높은 예측 점수는 모델 계산값일 뿐, 이를 뒷받침하는 임상시험이나 문헌이 없습니다.

참고로 TxGNN이 제시한 다른 후보(십이지장 궤양 0.9959, 십이지장위 역류 0.9953, 저알파지단백혈증 0.9920)도 모두 L5이며 기전적 연결 근거가 없습니다. 십이지장 궤양에서 검색된 문헌 1편(PMID 14664653)은 프로톤펌프억제제의 약리를 다룬 리뷰로, 디곡신과 무관해 근거로 인정하지 않습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199200648 | 제일제약디곡신주사액(수출용) | 무색 투명한 액이 든 갈색 투명한 앰플주사제 | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199200648/EE) | 유효 |
| 196300001 | 디고신정(디곡신) | 흰색의 원형정제이다. | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196300001/EE) | 유효 |
| 196300035 | 아주디곡신주사액 | 약간 점조한 무색 액체가 충진된 무색투명 앰플제 | 아주약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196300035/EE) | 유효 |
| 199102792 | 카데프엘릭서(디곡신) | 미황색의 엘릭서제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199102792/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

허가사항의 경고·금기 정보는 이번 데이터에 포함되어 있지 않으므로 허가사항을 참조하세요.

- **지식 그래프상 금기 관계**: 지식 그래프(PrimeKG)에 금기로 기록된 질환은 신장 질환, 저칼륨증, 고칼슘혈증, 심근경색, 방실차단, 동기능부전증후군, 심실세동, 비대심근병증, 울프-파킨슨-화이트 증후군, 심근염, 갑상선기능저하증 등입니다. 이는 허가 문서의 금기 문구가 아닌 지식 그래프의 관계입니다.
- **약물 상호작용**: 100건이 조회되었습니다. 주요 항목은 다음과 같습니다.
  - 중등도: 아카보오스, 라베프라졸, 독시사이클린, 에피네프린, 하이드로코르티손, 메트포르민, 암포테리신 B, 부프로피온, 덱사메타손, 아스피린 등
  - 경미: 알비글루타이드, 아트로핀, 히오시아민, 글리코피로늄
- 치료역이 좁은 약물이므로 병용약 검토가 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
십이지장 폐쇄를 직접 다룬 임상시험과 문헌이 없고 기전적 연결도 확인되지 않아 모델 예측 단계(L5)에 머뭅니다. 위장관 이상반응 가능성과 좁은 치료역을 고려하면 현재로서는 진행 근거가 부족합니다.

**진행하려면 필요한 것:**
- 한국 허가 문서에서 허가 적응증, 경고, 금기 확인
- 디곡신의 작용 기전 데이터 확보 및 십이지장 폐쇄와의 기전 연결 분석
- 십이지장 폐쇄를 직접 다룬 전임상·임상 연구 탐색
- 시판 현황(취소 여부) 확인

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Lanoxin (digoxin) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ec84cac-6ecc-43dc-8006-6ccc029e2707) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

