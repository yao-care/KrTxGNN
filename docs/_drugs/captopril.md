---
layout: default
title: Captopril
parent: 모델 예측만 (L5)
nav_order: 179
evidence_level: L5
indication_count: 3
monitor_inn: "CAPTOPRIL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism"]
last_modified_at: 2026-11-24
description: "Captopril: 예측 신규 적응증 악성 고혈압성 신질환 (malignant hypertensive renal disease) (근거 수준 L5). 기존 적응증: 1. 고혈압, 2. 울혈성심부전 : 이뇨제 및 디기탈리스 투여시의 보조치료제 3. 당뇨병성 신증 :…"
---

# Captopril
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Captopril: ACE 억제제 → 악성 고혈압성 신질환 (malignant hypertensive renal disease)
{: .text-alpha }

## 한 문장 요약

Captopril은 안지오텐신 전환효소(ACE)를 억제하는 약물입니다. TxGNN 모델은 이 약이 **악성 고혈압성 신질환(malignant hypertensive renal disease)**에 효과가 있을 수 있다고 예측합니다. 다만 이 질환을 직접 다룬 **임상시험은 0건**이고, 확인된 문헌 1편은 진단 목적의 증례 보고라서 치료 근거로 보기 어렵습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 고혈압, 2. 울혈성심부전 : 이뇨제 및 디기탈리스 투여시의 보조치료제 3. 당뇨병성 신증 : 인슐린의존성(Type I)당뇨병 및 당뇨병 망막증인 환자의 당뇨병성 신증(단백뇨> 500밀리그램/일)에 사용한다. 4. 심근경색 후 좌심실 기능부전 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198600630/EE)) |
| 예측 신규 적응증 | 악성 고혈압성 신질환 (malignant hypertensive renal disease) |
| TxGNN 예측 점수 | 0.9928 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 12건 / 전체 15건) |
| 허가증 수 | 15건 (유효 12건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Captopril 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “캅토프릴 정의 작용기전은 아직 완전히 규명되지 않았다. 고혈압 및 심부전에서의 유익한 효과는 주로 레닌-안지오텐신-알도스테론계의 억제에 기인하는 것으로 보인다.” 영어 원문: "The mechanism of action of captopril tablets have not yet been fully elucidated. Its beneficial effects in hypertension and heart failure appear to result primarily from suppression of the renin-angiotensin-aldosterone system." ([DailyMed: captopril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ccbffd30-4b21-4522-bdb8-abba8d592017), 버전 2026-11-11; 확인일 2026-11-19). Captopril은 ACE 억제제로 알려져 있으며, ACE를 억제하면 안지오텐신 II 생성이 줄어 혈관 수축과 혈압 상승이 완화됩니다.

악성 고혈압과 그에 따른 신장 손상은 레닌-안지오텐신계(RAS)의 과활성과 관련이 깊습니다. 그래서 RAS를 차단하는 ACE 억제제가 기전상 적용될 가능성이 있습니다.

다만 이는 기전에 근거한 가설 수준입니다. 이 질환에서 captopril의 치료 효과를 보여주는 임상 데이터는 현재 확인되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [28902735](https://pubmed.ncbi.nlm.nih.gov/28902735/) | 2017 | 증례 보고 | Clinical Nuclear Medicine | captopril 신장 스캔(renography) 양성이었으나 신동맥 협착은 없었고 거대한 혐색소 신세포암이 확인됨. 신장 절제 후 레닌 의존성 고혈압이 호전됨. 진단 목적의 보고이며 치료 효과를 입증하지 않음 |

<!-- review:begin kr-lt-20261225-captopril-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Captopril을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06292091](https://clinicaltrials.gov/study/NCT06292091) | A Study to Investigate the Effect of Urine Acid-base Disequilibrium on the Pharmacokinetics of Captopril | Phase 1 | Completed | 12 | Seoul National University Hospital | 2024-02-28 – 2024-04-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-captopril-1 -->

## 한국 시판 정보

유효 허가 건수와 상태는 빠른 개요와 아래 표에 있습니다. 아래는 주요 5건이고, 대부분 수출용 제품으로 표시되어 있습니다. 허가 적응증은 문서 링크만 기록되어 있어 이 표에 싣지 않았습니다.

<!-- review:begin kr-lic-20261124c-captopril-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “유효 허가는 12건이며 모두 단일 성분 제제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-captopril-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198600630 | 카프릴정12.5밀리그람(캅토프릴)수출명;Captolongtablet12.5mg(captopril) | 이 약은 흰색 원형정제이다. | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198600630/EE) | 유효 |
| 199500320 | 일동캅토프릴정12.5밀리그람(수출용) | 백색의 원형정제 | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199500320/EE) | 유효 |
| 200804337 | 파마캅토프릴정25밀리그람(수출용) | 백색의 사각형 정제 | (주)한국파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200804337/EE) | 유효 |
| 199703532 | 케토닐정(캅토프릴)(수출용) | 백색의 원형정제[수출용:백색의 정사각형 정제] | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199703532/EE) | 유효 |
| 201504524 | 카모투스정(캅토프릴)(수출용) | 흰색-미백색 모서리가 둥근 사각형정제 | 경진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201504524/EE) | 유효 |

위 표는 허가 15건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-captopril-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Captopril의 자료에는 허가 15건이 있고, 그중 12건이 유효하며 3건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M081550]캅토프릴 | 12 |
| 업체 | (주)보령 | 3 |
| 업체 | 일동제약(주) | 2 |
| 업체 | 대한뉴팜(주) | 2 |
| 업체 | (주)한국파마 | 1 |
| 업체 | 경진제약(주) | 1 |
| 업체 | 그 밖에 3종 | 3 |
| 제형 구성 | 단일제 | 12 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 12건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-captopril-1 -->

## 안전성 고려사항

허가사항의 경고·금기 정보는 이 보고서용 데이터에서 확인하지 못했습니다. 상세 내용은 허가사항을 참조하세요.

**약물 상호작용**: 총 100건이 조사되었습니다. 주요 항목은 다음과 같습니다.
- 중등도: hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide(코르티코스테로이드 계열)
- 중등도: metformin, alogliptin, canagliflozin, dapagliflozin, empagliflozin, ertugliflozin, exenatide, acetohexamide, chlorpropamide(당뇨병 치료제)
- 중등도: bupropion, morphine, acetylsalicylic acid, dronabinol
- 경미: aluminum hydroxide, calcium carbonate

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 예측 점수는 높지만(0.9928), 이 질환을 직접 연구한 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 유일한 문헌은 진단 목적의 증례 보고입니다.

**진행하려면 필요한 것:**
- 악성 고혈압성 신질환에서 captopril의 치료 효과를 평가한 임상 또는 전임상 연구
- 허가사항의 경고·금기 정보 확보 (현재 확인되지 않음)
- 작용 기전(MOA) 상세 데이터 보완
- 신기능 저하 환자에서의 안전성 및 모니터링 계획

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: captopril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ccbffd30-4b21-4522-bdb8-abba8d592017) |
| 2026-11-24 | 단일·복합 표기: “유효 허가는 12건이며 모두 단일 성분 제제입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 12건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

