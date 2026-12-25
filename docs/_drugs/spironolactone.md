---
layout: default
title: Spironolactone
parent: 모델 예측만 (L5)
nav_order: 702
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Spironolactone: 예측 신규 적응증 두피 단순 모발저하증 (Hypotrichosis Simplex of the Scalp) (근거 수준 L5). 기존 적응증: 고혈압(본태성, 신성 등), 원발성알도스테론증, 저칼륨혈증, 심성부종(울혈성 심부전), 신성부종…"
monitor_inn: "SPIRONOLACTONE"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia"]
---

# Spironolactone
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Spironolactone: 한국 허가 적응증에서 두피 단순 모발저하증(Hypotrichosis Simplex of the Scalp)으로
{: .text-alpha }

## 한 문장 요약

Spironolactone은 한국에서 단일제 및 복합제 형태로 허가·시판 중인 약물입니다. 허가 적응증의 구체적인 문구는 이번에 정리된 데이터에서 확인되지 않았습니다.
TxGNN 모델은 **두피 단순 모발저하증(hypotrichosis simplex of the scalp)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 예측 단계의 가설에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 고혈압(본태성, 신성 등), 원발성알도스테론증, 저칼륨혈증, 심성부종(울혈성 심부전), 신성부종, 간성부종,특발성부종 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701668/EE)) |
| 예측 신규 적응증 | 두피 단순 모발저하증 (Hypotrichosis Simplex of the Scalp) |
| TxGNN 예측 점수 | 0.9926 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 8건 / 전체 11건) |
| 허가증 수 | 11건 (유효 8건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Spironolactone 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Spironolactone과 그 활성 대사체는 알도스테론의 특이적 약리학적 길항제로, 주로 원위 곡세관의 알도스테론 의존성 나트륨-칼륨 교환 부위에서 수용체에 경쟁적으로 결합함으로써 작용한다. Spironolactone은 나트륨과 수분의 배설량을 증가시키는 반면 칼륨은 체내에 보유되게 한다.” 영어 원문: "Spironolactone and its active metabolites are specific pharmacologic antagonists of aldosterone, acting primarily through competitive binding of receptors at the aldosterone-dependent sodium-potassium exchange site in the distal convoluted renal tubule. Spironolactone causes increased amounts of sodium and water to be excreted, while potassium is retained." ([DailyMed: Aldactone (spironolactone) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0fed2822-3a03-4b64-9857-c682fcd462bc), 버전 2025-11-28; 확인일 2026-11-19). 다만 Spironolactone은 일반적으로 미네랄코르티코이드 수용체 길항제로 알려져 있으며, 항안드로겐 작용(안드로겐 수용체 차단 및 안드로겐 합성 감소)도 가지고 있습니다. 이 항안드로겐 작용 때문에 안드로겐성 탈모와 여성형 탈모에서 허가 외(off-label)로 사용되기도 합니다.

그러나 두피 단순 모발저하증은 CDSN, APCDD1, RPL21 등의 유전자 변이와 연관된 희귀 유전성 탈모질환으로, 안드로겐이 주된 원인이 아닙니다. 따라서 기전상 연결고리는 간접적이고 추측에 가깝습니다. 높은 TxGNN 점수는 탈모 관련 표현형과의 네트워크 근접성을 반영한 계산상의 예측일 가능성이 크며, 실제 연구로 확인된 것은 아닙니다.

참고로 2순위 예측인 **선천성 모발저하증 구진(congenital hypotrichosis milia, 점수 0.9904)**도 모낭 발생 결함에 해당하는 유전질환이어서 직접적인 기전 근거가 없고, 임상시험과 문헌도 모두 0건입니다.

<!-- review:begin kr-lt-20261225-spironolactone-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Spironolactone을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04331691](https://clinicaltrials.gov/study/NCT04331691) | Comparison of Spironolactone and Amiloride on Home Blood Pressure in Resistant Hypertension | Phase 4 | Completed | 118 | Severance Cardiovascular Hospital, Yonsei University Health System | 2020-11-16 – 2024-05-23 |
| [NCT04367051](https://clinicaltrials.gov/study/NCT04367051) | Pilot Study on Withdrawal of Spironolactone Among Heart Failure With Improved Ejection Fraction | N/A | Completed | 62 | Asan Medical Center | 2020-08-13 – 2022-06-30 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-spironolactone-1 -->

## 한국 시판 정보

허가 적응증은 PDF 링크로만 제공되어 본문을 확인하지 못했으므로 아래 표에서는 생략했습니다. 주요 5건은 다음과 같습니다.

<!-- review:begin kr-lic-20261105-spironolactone-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “허가증은 모두 유효한 8건입니다. 허가 적응증은 PDF 링크로만 제공되어 본문을 확인하지 못했으므로 아래 표에서는 생략했습니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-spironolactone-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199701668 | 스피락톤정50mg(스피로노락톤) | 흰색의 원형 정제 | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701668/EE) | 유효 |
| 200409929 | 알닥톤필름코팅정25밀리그람(스피로노락톤) | 미황색 원형의 필름코팅정제 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200409929/EE) | 유효 |
| 198500633 | 스피로자이드정(스피로노락톤, 히드로클로로티아지드) | 주황색의 장방형 필름코팅정 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500633/EE) | 유효 |
| 197500541 | 구주스피로닥톤정(스피로노락톤) | 미황색 원형의 필름코팅정제 | 구주제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197500541/EE) | 유효 |
| 199402364 | 코러스스피로노락톤정(수출용) | 한면에 십자 절취선이 있는 엷은 황갈색의 원형 정제 | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199402364/EE) | 유효 |

위 표는 허가 11건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-spironolactone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Spironolactone의 자료에는 허가 11건이 있고, 그중 8건이 유효하며 3건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M099796]스피로노락톤 | 7 |
| 주성분 (MFDS 원문) | [M099796]스피로노락톤\|[M223356]히드로클로로티아지드 | 1 |
| 업체 | 대원제약(주) | 2 |
| 업체 | 한국코러스(주) | 2 |
| 업체 | 한국화이자제약(주) | 1 |
| 업체 | 명문제약(주) | 1 |
| 업체 | 명인제약(주) | 1 |
| 업체 | 그 밖에 1종 | 1 |
| 제형 구성 | 단일제 | 7 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 8건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-spironolactone-1 -->

## 안전성 고려사항

**지식그래프 기반 금기 관련 질환** (허가사항 문구가 아니라 TxGNN 지식그래프의 약물-질환 금기 연결 기준):
신장질환, 무뇨증, 칼륨 결핍증, 고칼슘혈증, 신석회화증, 인 대사 질환, 부갑상선기능항진증, 섬유성 골염, 당뇨병, 당뇨병성 케톤산증, 통풍, 고요산혈증, 췌장염, 전신홍반루푸스(소아 포함), 간성 혼수, 간성 뇌병증, 신생아 황달, 요관 농양.

**약물 상호작용** (조회 완료, 총 100건 중 일부 확인):
- **주요(Major)**: Loperamide
- **중등도(Moderate)**: Hydrocortisone, Metformin, Bupropion, Triamcinolone, Morphine, Dexamethasone, Betamethasone, Bisacodyl, Budesonide, Canagliflozin, Dapagliflozin, Empagliflozin, Ertugliflozin, Exenatide 등
- **경미(Minor)**: Doxycycline, Acetylsalicylic acid, Fidaxomicin

허가사항의 경고 및 금기 문구는 이번 데이터에 포함되지 않았으므로 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 임상시험과 문헌이 모두 없는 모델 예측(L5) 단계입니다. 대상 질환은 안드로겐과 무관한 희귀 유전성 질환이어서 기전상 근거도 약합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증 본문) 확보: 현재 안전성 선별 단계로 넘어가지 못하게 하는 차단 요인
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 두피 단순 모발저하증과 관련된 전임상·임상 근거 탐색 (유전자 변이 아형별 기전 검토 포함)
- 안드로겐성 탈모 등 기전적으로 더 타당한 인접 적응증과의 비교 검토
- 신규 적응증에 필요한 투여 경로 적합성 평가 (현재 허가 제형은 모두 경구 정제)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “허가증은 모두 유효한 8건입니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Aldactone (spironolactone) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0fed2822-3a03-4b64-9857-c682fcd462bc) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 8건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

