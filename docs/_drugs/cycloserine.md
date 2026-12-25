---
layout: default
title: Cycloserine
parent: 모델 예측만 (L5)
nav_order: 241
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Cycloserine: 예측 신규 적응증 과민성 장 증후군 (irritable bowel syndrome) (근거 수준 L5). 기존 적응증: ○ 유효균종 결핵균 ○ 적응증 결핵"
monitor_inn: "CYCLOSERINE"
predicted_indications: ["irritable bowel syndrome", "acne (disease)", "gastroparesis (disease)", "conjunctivitis", "insomnia (disease)", "pharyngitis", "nasal cavity disease"]
---

# Cycloserine
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Cycloserine: 결핵 치료제에서 과민성 장 증후군으로
{: .text-alpha }

## 한 문장 요약

Cycloserine은 항결핵제로 사용되는 약물로, 한국에서 시판되고 있습니다.
TxGNN 모델은 **과민성 장 증후군(irritable bowel syndrome)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다.
따라서 이 예측은 모델 예측 단계에 머물러 있습니다.

<!-- review:begin kr-lic-20261105-cycloserine-2 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Cycloserine은 항결핵제로 사용되는 약물로, 한국에서 7건의 허가증이 유효한 상태로 시판되고 있습니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-cycloserine-2 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 유효균종 결핵균 ○ 적응증 결핵 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196400099/EE)) |
| 예측 신규 적응증 | 과민성 장 증후군 (irritable bowel syndrome) |
| TxGNN 예측 점수 | 0.9995 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 6건 / 전체 7건) |
| 허가증 수 | 7건 (유효 6건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Cycloserine 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “사이클로세린의 항균 활성은 그람양성균 및 그람음성균의 감수성 균주에서 세포벽 합성을 억제함으로써 나타난다.” 영어 원문: "The antibacterial activity of Cycloserine results from inhibition of cell-wall synthesis in susceptible strains of gram-positive and gram-negative bacteria." ([DailyMed: cycloserine prescribing information, Dr. Reddys Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8e7e2665-7a3d-3f54-9f92-5fe845f02ef9), 버전 2024-07-30; 확인일 2026-11-19). 일반적으로 알려진 바에 따르면, cycloserine은 D-알라닌 유사체로 세균의 alanine racemase와 D-alanine ligase를 억제하여 세포벽 합성을 방해합니다. 또한 NMDA 수용체 글리신 결합 부위의 부분 작용제로 작용합니다.

과민성 장 증후군과의 연관성은 장내 미생물 조절이나 장관 NMDA 신호전달을 통한 가설 수준에 불과합니다. 제공된 데이터로는 이를 뒷받침할 수 없으며, 기존 적응증(결핵)과 신규 적응증 간의 유사성 분석도 아직 수행되지 않았습니다.

<!-- review:begin kr-lic-20261105-cycloserine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “그 외 큐로스캡슐(유영제약), 이텍스시클로세린캡슐(테라젠이텍스) 등 총 7건이 모두 단일제로 유효하며, 대부분 수출용입니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-cycloserine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 196400099 | 크로세린캡슐250밀리그램(시클로세린)(수출명 : Dong-A Cycloserine 250mg) | 상은 핑크색, 하는 백색인 캅셀 | 동아에스티(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196400099/EE) | 유효 |
| 201504836 | 핀세리캡슐(시클로세린)(수출용) | 상부 분홍색 하부 흰색의 경질캡슐 | 경진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201504836/EE) | 유효 |
| 201500394 | 시클린캡슐(시클로세린)(수출용)(수출명: Korus Cycloserine Cap.250mg) | 백색의 분말 또는 결정성 가루가 충진된 상부 녹색, 하부 백색의 경질캡슐… | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201500394/EE) | 유효 |
| 201505062 | 싸인세린캡슐(시클로세린)(수출용) | 흰색-엷은 황색 분말을 함유하는 상부 핑크색, 하부 흰색의 경질 캡슐제 | (주)에이프로젠바이오로직스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201505062/EE) | 유효 |
| 201505075 | 싸이세린캡슐(시클로세린)(수출용) | 흰색 가루가 든 상부 분홍색, 하부 흰색인 경질캡슐제 | (주)하원제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201505075/EE) | 유효 |

위 표는 허가 7건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-cycloserine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cycloserine의 자료에는 허가 7건이 있고, 그중 6건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M020076]시클로세린 | 6 |
| 업체 | 동아에스티(주) | 1 |
| 업체 | 경진제약(주) | 1 |
| 업체 | 한국코러스(주) | 1 |
| 업체 | (주)에이프로젠바이오로직스 | 1 |
| 업체 | (주)하원제약 | 1 |
| 업체 | 그 밖에 1종 | 1 |
| 제형 구성 | 단일제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 6건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cycloserine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 11건이 확인되었습니다.
  - 주요(Major): Bupropion, Ethanol, Iohexol, Iopamidol
  - 중등도(Moderate): Picosulfuric acid, Polyethylene glycol(전해질 포함), Sodium sulfate, Caffeine, Dicoumarol, Warfarin, Lindane
- **지식그래프상 금기 질환** (허가사항 문구가 아닌 모델 지식그래프 기반): 간질, 불안장애, 신경증, 기분부전장애, 신장 질환, 정신병적 장애, 조현정동장애, 조현병양 장애, 정신질환, 물질 남용/의존, 비타민 B12 결핍, 거대적아구성 빈혈, 철적아구성 빈혈 등

허가사항상의 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
과민성 장 증후군에 대한 예측은 TxGNN 점수(0.9995)만 높을 뿐, 임상시험과 문헌 근거가 전혀 없는 L5 수준입니다. 또한 cycloserine은 중추신경계 부작용 위험이 있는 2차 항결핵제이므로, 기능성 장질환에 사용할 때의 위험-이익 균형이 불리할 수 있습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증) 문서 확보 및 분석 (현재 진행을 막는 핵심 공백)
- 작용 기전(MOA) 데이터 보완 (DrugBank 조회)
- 과민성 장 증후군과의 기전적 연관성에 대한 전임상 또는 문헌 근거 확보
- 정신신경계 부작용 및 금기 질환(간질, 정신질환, 신장 질환 등)에 대한 안전성 평가

---

**참고: 다른 예측 적응증**

| 순위 | 적응증 | TxGNN 점수 | 근거 수준 | 비고 |
|------|--------|-----------|----------|------|
| 2 | 여드름 | 0.9991 | L5 | 근거 없음. 신경독성으로 위험-이익 불리 |
| 3 | 위마비 | 0.9966 | L5 | 기전적 근거 없음 |
| 4 | 결막염 | 0.9927 | L5 | 1963년 일반 항생제 리뷰 1건뿐이며 특이 근거 아님 |
| 5 | 불면증 | 0.9921 | L4 | 문헌은 cycloserine이 불면증·정신병을 *유발*한 사례로, 치료 근거가 아닌 안전성 신호 |
| 6 | 인두염 | 0.9901 | L5 | 근거 없음 |
| 7 | 비강 질환 | 0.9901 | L5 | 관련 없는 비강 병원체(리노스포리디움) 증례만 검색됨 |

모든 예측 적응증이 Hold 판정입니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “그 외 큐로스캡슐(유영제약), 이텍스시클로세린캡슐(테라젠이텍스) 등 총 7건이 모두 단일제로 유효하며, 대부분 수출용입니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-24 | 삭제: “7건의 허가증이 유효한 상태로” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: cycloserine prescribing information, Dr. Reddys Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8e7e2665-7a3d-3f54-9f92-5fe845f02ef9) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 6건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

