---
layout: default
title: Felodipine
parent: 모델 예측만 (L5)
nav_order: 341
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Felodipine: 예측 신규 적응증 원인 불명확한 다인성 폐고혈압 (pulmonary hypertension with unclear multifactorial… (근거 수준 L5). 기존 적응증: 고혈압 (한국 허가 적응증 원문은 데이터에 텍스트로 포함되지 않아 허가사항 문서 확인 필요)"
monitor_inn: "FELODIPINE"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "Braddock syndrome", "chronic pulmonary heart disease"]
---

# Felodipine
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## 펠로디핀: 고혈압에서 원인 불명확한 다인성 폐고혈압으로
{: .text-alpha }

## 한 문장 요약

펠로디핀은 디하이드로피리딘계 칼슘채널차단제로, 고혈압 치료에 사용되어 온 약물입니다.
TxGNN 모델은 **원인이 불명확한 다인성 폐고혈압(pulmonary hypertension with unclear multifactorial mechanism)**에 효과가 있을 수 있다고 예측합니다.
다만 이 질환에 대해 확인된 **임상시험은 0건, 문헌도 0편**이므로 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 고혈압 (한국 허가 적응증 원문은 데이터에 텍스트로 포함되지 않아 허가사항 문서 확인 필요) |
| 예측 신규 적응증 | 원인 불명확한 다인성 폐고혈압 (pulmonary hypertension with unclear multifactorial mechanism) |
| TxGNN 예측 점수 | 0.9991 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 18건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 확보되지 않았습니다. 다만 펠로디핀은 혈관 평활근에 강한 혈관확장 작용을 가진 L-type 칼슘채널차단제로 알려져 있습니다. 이 작용이 폐혈관 긴장도를 낮출 가능성은 기전상 생각해 볼 수 있습니다.

그러나 이 예측을 그대로 받아들이기는 어렵습니다.
- 이 적응증은 기전이 정의되지 않은 이질적인 범주입니다.
- 칼슘채널차단제는 혈관반응성이 있는 소수의 폐동맥고혈압 환자에서만 권고됩니다. 폐고혈압 전반에 일반적 효과를 기대할 수는 없습니다.
- 매우 높은 예측 점수(0.999)는 모델 계산값일 뿐, 실제 연구로 확인된 것이 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-felodipine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Felodipine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00348686](https://clinicaltrials.gov/study/NCT00348686) | Candesartan Effectiveness Study in Pro-B Type Natriuretic Peptides (BNP) | Phase 4 | Completed | 315 | Research Site | 2006-06 – 2008-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-felodipine-1 -->

## 한국 시판 정보

주요 허가는 아래 표와 같으며, 허가 적응증 원문은 각 식약처 허가사항 문서에서 확인해야 합니다.

<!-- review:begin kr-lic-20261105-felodipine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “한국에는 단일제 20건이 모두 유효 상태로 허가되어 있습니다(취소 0건, 복합제 0건). 이 중 일부는 수출용 허가입니다. 아래는 주요 5건이며, 허가 적응증 원문은 각 식약처 허가사항 문서에서 확인해야 합니다.” 삭제: 허가가 취소되었거나 허가·시판되지 않는다고 했으나, 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-felodipine-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201308906 | 펠로딥정(펠로디핀) | 분홍색의 원형 필름코팅정제 | (주)일화 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201308906/EE) | 유효 |
| 199802091 | 디로핀지속정(펠로디핀)(수출명:Antitrestab.) | 연분홍색의 원형 필름코팅정 | 경동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199802091/EE) | 유효 |
| 200202093 | 스타핀지속정(펠로디핀) | 연분홍색의 원형 제피정 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200202093/EE) | 유효 |
| 200402830 | 펠론정(펠로디핀) | 연분홍색의 원형 제피정 | 위더스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200402830/EE) | 유효 |
| 200500959 | 에이프로젠펠로디핀정(펠로디핀) | 분홍색의 원형 필림코팅정 | (주)에이프로젠바이오로직스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200500959/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-felodipine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Felodipine의 자료에는 허가 20건이 있고, 그중 18건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M084735]펠로디핀 | 17 |
| 주성분 (MFDS 원문) | [M084735]펠로디핀\|[M083172]라미프릴 | 1 |
| 업체 | 경동제약(주) | 2 |
| 업체 | (주)한독 | 1 |
| 업체 | (주)일화 | 1 |
| 업체 | 하나제약(주) | 1 |
| 업체 | 위더스제약(주) | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 단일제 | 17 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 18건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-felodipine-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 이번 데이터에 포함되지 않았으므로 허가사항을 참조하세요.

- **약물 상호작용**: 총 100건이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - 중대(Major): Dolasetron
  - 중등도(Moderate): Cimetidine, Clarithromycin, Aprepitant, Bupropion, Morphine, Acetylsalicylic acid, 코르티코스테로이드류(Hydrocortisone, Dexamethasone, Betamethasone, Budesonide, Triamcinolone), SGLT2 억제제(Canagliflozin, Dapagliflozin, Empagliflozin) 등
- **지식그래프 기반 금기 관련 질환** (허가사항 문구가 아닌 모델 지식그래프의 약물-질환 연결 정보): 대동맥판 협착, 저혈압성 장애, 비후성 심근병증, 심근경색, 관상동맥질환, 죽상경화증, 신장질환, 간질환, 혈관부종, 호중구감소증 등
- **이 적응증과 관련한 우려**: 저산소성 폐질환에서는 혈관확장제가 환기-관류 불균형과 가스교환을 악화시킬 수 있습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 적응증은 모델 예측만 있고(L5) 임상시험과 문헌이 모두 없습니다. 대상 질환 범주도 기전이 불명확하며, 칼슘채널차단제는 혈관반응성 폐동맥고혈압의 소수 환자에게만 쓰입니다.

**진행하려면 필요한 것:**
- 한국 허가사항의 경고·금기 정보 확보 (현재 안전성 스크리닝을 진행할 수 없는 상태)
- 상세 작용 기전(MOA) 데이터 보강
- 폐고혈압의 구체적 하위 유형 정의 및 혈관반응성 환자군 중심의 근거 확인
- 폐동맥 혈류역학을 평가한 임상시험 또는 임상 문헌

**참고: 같은 약물의 다른 예측 적응증**
- **폐질환·저산소증에 의한 폐고혈압**: 근거 수준 L4로, 전임상·기전 연구만 있어 Hold입니다.
- **만성 폐성심**: 근거 수준 L3로, 소규모 혈역학 연구만 있어 추가 연구가 필요합니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “한국에는 단일제 20건이 모두 유효 상태로 허가되어 있습니다(취소 0건, 복합제 0건). 이 중 일부는 수출용 허가입니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 18건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

