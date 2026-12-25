---
layout: default
title: Meloxicam
parent: 모델 예측만 (L5)
nav_order: 499
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-25
description: "Meloxicam: 예측 신규 적응증 말단중간이형성증, Hunter-Thompson형 (acromesomelic dysplasia… (근거 수준 L5). 기존 적응증: 1. 통증과 운동실조를 수반하는 골관절염(퇴행관절염)의 급성악화시 단기간의 증상치료 2. 류마티스관절염의…"
monitor_inn: "MELOXICAM"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "rheumatoid nodulosis", "WHIM syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
---

# Meloxicam
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## Meloxicam: 비스테로이드 소염진통제에서 말단중간이형성증 헌터-톰슨형으로
{: .text-alpha }

## 한 문장 요약

Meloxicam은 COX-2 선호적 비스테로이드 소염진통제(NSAID)로, 한국에서 허가를 받아 시판 중입니다(허가 건수와 상태는 빠른 개요 참조).
TxGNN 모델은 **말단중간이형성증, Hunter-Thompson형(acromesomelic dysplasia, Hunter-Thompson type)**에 효과가 있을 수 있다고 예측하지만, 이 예측을 지지하는 **임상시험은 0건, 문헌도 0편**이며 모델 예측만 존재합니다.

<!-- review:begin kr-lic-20261125c-meloxicam-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “한국에서 20건의 허가를 받아 시판 중입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-meloxicam-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 통증과 운동실조를 수반하는 골관절염(퇴행관절염)의 급성악화시 단기간의 증상치료 2. 류마티스관절염의 증상치료 3. 강직척추염의 증상치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200402675/EE)) |
| 예측 신규 적응증 | 말단중간이형성증, Hunter-Thompson형 (acromesomelic dysplasia, Hunter-Thompson type) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Meloxicam 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “멜록시캄은 진통, 항염 및 해열 특성을 갖는다. Zybic™의 작용 기전은 다른 NSAID와 마찬가지로 완전히 밝혀지지 않았으나, 사이클로옥시게나제(COX-1 및 COX-2)의 억제를 포함한다.” 영어 원문: "Meloxicam has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of Zybic™, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Zybic (meloxicam) prescribing information, Redmont Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a1c2d65f-ebb1-48bf-8fa1-c216f7d570ec), 버전 2026-09-25; 확인일 2026-11-19). 알려진 정보에 따르면 Meloxicam은 COX-2 선호적 NSAID로, 프로스타글란딘 매개 염증과 통증을 줄이는 약물입니다.

헌터-톰슨형 말단중간이형성증은 CDMP1/GDF5 기능상실 변이로 골격 발달이 저해되는 희귀 유전질환입니다. Meloxicam은 GDF5/BMP 신호전달이나 연골 형성과 알려진 연관성이 없습니다. 따라서 높은 예측 점수는 TxGNN 모델(딥러닝)에서 나온 값으로, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-meloxicam-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Meloxicam을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00042068](https://clinicaltrials.gov/study/NCT00042068) | A Multi-Center Trial to Compare Three Doses of Meloxicam and Placebo in Patients With Rheumatoid Arthritis | Phase 3 | Completed | 1000 | 896 Pyung Chon-Dong, Dongan-Gu · San-5, Woncheon-Dong, Paldal-Gu · 85 Jeo-Dong 2Ga 외 2곳 | 2002-06 – 2003-07 |
| [NCT04490434](https://clinicaltrials.gov/study/NCT04490434) | Drug-drug Interaction Between DWP14012 and Three Different Kinds of NSAIDs | Phase 1 | Unknown | 110 | Seoul National University Hospital | 2020-06-19 – 2020-11-30 |
| [NCT05181124](https://clinicaltrials.gov/study/NCT05181124) | Compare Pharmacokinetics and Safety of JP-1366 Between Korean and Caucasian | Phase 1 | Completed | 88 | Cha University Bundang Medical Center | 2021-03-05 – 2021-03-23 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-meloxicam-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200900845 | 모빅캡슐15밀리그램(멜록시캄) | 노란색 가루가 든 상부 밝은 초록색, 하부 노란색 캡슐 | 한국베링거인겔하임(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200900845/EE) | 유효 |
| 200402675 | 메록스캄캡슐15밀리그램(멜록시캄) | 연한 노란색의 분말이 들어있는 상부 연한 녹색, 하부 노란색의 경질캡슐제 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200402675/EE) | 유효 |
| 200400387 | 메로빅캡슐(멜록시캄) | 연한 노란색 가루가 든 상·하 연한 녹색의 경질 캡슐제 | (주)셀트리온제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400387/EE) | 유효 |
| 201903234 | 멜로그린캡슐7.5밀리그램(멜록시캄) | 미황색의 분말이 충진된 상, 하부 담녹색의 경질캡슐제 | (주)시어스제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201903234/EE) | 유효 |
| 201207083 | 류멜캡슐15밀리그램(멜록시캄) | 미황색 가루가 충전된 상부 담녹색, 하부 노란색의 경질캡슐제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201207083/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

위 5건 외에도 허가가 더 있으며, 대부분 캡슐제이며 정제(구강붕해정 포함)도 있습니다(7.5mg 및 15mg; 허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261124c-meloxicam-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “위 5건 외에도 총 20건의 허가가 모두 유효하며, 전부 캡슐제 단일제입니다(7.5mg 및 15mg).” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 2026-12-01 수정: 같은 성분 허가 품목 전체의 제형으로 다시 확인해 제형 설명을 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-meloxicam-1 -->

<!-- review:begin kr-lf-20261225-meloxicam-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Meloxicam의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M086439]멜록시캄 | 20 |
| 업체 | 한미약품(주) | 1 |
| 업체 | 한림제약(주) | 1 |
| 업체 | (주)셀트리온제약 | 1 |
| 업체 | 진양제약(주) | 1 |
| 업체 | 삼일제약(주) | 1 |
| 업체 | 그 밖에 15종 | 15 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-meloxicam-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 대부분 중등도(Moderate)입니다. 주요 항목은 다음과 같습니다.
  - 코르티코스테로이드: hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide
  - 아스피린(acetylsalicylic acid)
  - 혈당강하제: metformin, glimepiride, chlorpropamide
  - 메살라진, 발살라자이드
  - 아미노글리코사이드 및 글리코펩타이드: vancomycin, kanamycin
  - 칼륨 제제 및 장정결제
  - 경미(Minor) 수준: linaclotide
- **지식 그래프 기반 금기 관련 질환** (허가 문서가 아닌 모델 지식 그래프 기준): 고혈압, 신장질환, 울혈성 심부전, 위염, 활동성 소화성 궤양, 심근경색, 뇌졸중, 뇌혈관질환, 혈액응고질환, 빈혈, 당뇨병 등 심혈관·신장·위장관 관련 질환이 포함됩니다.

허가사항의 경고 및 금기 항목은 이번 데이터에 포함되어 있지 않으므로 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
최상위 예측인 Hunter-Thompson형 말단중간이형성증은 모델 점수만 높을 뿐 임상시험과 문헌이 없고, Meloxicam과의 기전적 연결고리도 확인되지 않습니다. 상위 10개 예측 모두 근거 수준 L5(1건은 L4 수준의 간접 근거)로, 현재로서는 재창출 진행을 뒷받침하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가 문서에서 허가 적응증, 경고, 금기 정보 확보 (안전성 선별의 선행 조건)
- DrugBank 등에서 Meloxicam의 작용 기전(MOA) 데이터 확보
- 생물학적으로 타당한 6위(척추관절병증)와 8위(연소성 특발성 관절염) 후보에 대해 NSAID 계열 근거(임상시험, 체계적 문헌고찰)를 별도로 수집하여 재평가
- 골격 이형성증 계열 예측(1~5위, 10위)은 네트워크 근접성 인공물 가능성이 크므로 우선순위에서 제외 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Zybic (meloxicam) prescribing information, Redmont Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a1c2d65f-ebb1-48bf-8fa1-c216f7d570ec) |
| 2026-12-01 | 단일·복합 표기: “위 5건 외에도 총 20건의 허가가 모두 유효하며, 전부 캡슐제 단일제입…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-12-01 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-25 | 허가 건수: “한국에서 20건의 허가를 받아 시판 중입니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

