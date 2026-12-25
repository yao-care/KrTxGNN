---
layout: default
title: Carvedilol
parent: 모델 예측만 (L5)
nav_order: 186
evidence_level: L5
indication_count: 4
monitor_inn: "CARVEDILOL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
last_modified_at: 2026-11-25
description: "Carvedilol: 예측 신규 적응증 악성 고혈압성 신질환 (malignant hypertensive renal disease) (근거 수준 L5). 기존 적응증: 1. 본태고혈압 2. 만성 안정협심증 3. 울혈심부전 이뇨제, 디기탈리스 제제, ACE억제제, 기타…"
---

# Carvedilol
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

## Carvedilol: 알파/베타 차단제 → 악성 고혈압성 신질환 (malignant hypertensive renal disease)
{: .text-alpha }

## 한 문장 요약

Carvedilol은 알파-1/베타 차단 작용을 가진 약물입니다. TxGNN 모델은 **악성 고혈압성 신질환(malignant hypertensive renal disease)**에 효과가 있을 수 있다고 예측하며, 예측 점수는 0.9955입니다. 이 예측을 직접 뒷받침하는 임상시험과 문헌은 **0건**이어서 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 본태고혈압 2. 만성 안정협심증 3. 울혈심부전 이뇨제, 디기탈리스 제제, ACE억제제, 기타 혈관확장제 투여시 보조치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201905581/EE)) |
| 예측 신규 적응증 | 악성 고혈압성 신질환 (malignant hypertensive renal disease) |
| TxGNN 예측 점수 | 0.9955 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Carvedilol 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “COREG는 라세미 혼합물로, 비선택적 β-아드레날린 수용체 차단 활성은 S(-) 거울상이성질체에 존재하고, α1-아드레날린 차단 활성은 R(+) 및 S(-) 거울상이성질체 모두에 동등한 역가로 존재한다. COREG는 내인성 교감신경 유사 활성이 없다.” 영어 원문: "COREG is a racemic mixture in which nonselective β-adrenoreceptor blocking activity is present in the S(-) enantiomer and α1-adrenergic blocking activity is present in both R(+) and S(-) enantiomers at equal potency. COREG has no intrinsic sympathomimetic activity." ([DailyMed: Coreg (carvedilol) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=07c619c6-4a0c-445e-94fa-664a54f68a39), 버전 2026-07-31; 확인일 2026-11-19). 알려진 약리 특성상 carvedilol은 알파-1 및 베타 수용체를 함께 차단하므로, 이론적으로는 혈압을 낮추어 고혈압에 의한 신장 손상을 줄일 가능성이 있습니다.

다만 이는 이론적 추정일 뿐입니다. 이 예측을 지지하는 임상시험이나 문헌이 제공되지 않았습니다. 악성 고혈압은 임상적 응급 상황이며, 보통 용량 조절이 쉬운 정맥 주사제로 관리합니다. 따라서 경구 베타 차단제가 이 상황에 적합한지는 불확실합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-carvedilol-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Carvedilol을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03209180](https://clinicaltrials.gov/study/NCT03209180) | Immediate Release Versus Slow Release Carvedilol in Heart Failure | Phase 4 | Unknown | 320 | Sejong Hospital · Gangdong Sacred Heart Hospital · Korea Univ. Guro Hospital 외 10곳 | 2016-10-27 – 2018-12-31 |
| [NCT03948685](https://clinicaltrials.gov/study/NCT03948685) | Carvedilol SR Study for Biomarkers From Blood and Urine and Safety of in Patients With Heart Failure With Preserved Ejection Fraction | Phase 4 | Unknown | 300 | Division of Cardiology, Severance Cardiovascular Hospital, Yonsei University College of Medicine | 2019-05 – 2021-01 |
| [NCT03587558](https://clinicaltrials.gov/study/NCT03587558) | Effects of Carvedilol on Suppressing the Premature Ventricular Complex/Ventricular Tachycardia From Outflow Tract | Phase 4 | Unknown | 104 | Keimyung University Dongsan Medical Center · Division of Cardiology, Department of Internal Medicine, Kyungpook National University Hospital · Division of Cardiology, Department of Internal Medicine, Yeungnam University Hospital 외 8곳 | 2017-09-05 – 2020-12-31 |
| [NCT02547597](https://clinicaltrials.gov/study/NCT02547597) | Comparison of Carvedilol and Atenolol on Anti-anginal and Metabolic Effects in Patients With Stable Angina Pectoris | Phase 4 | Completed | 99 | Gachon University Gil Medical Center | 2011-04 – 2013-08 |
| [NCT05553314](https://clinicaltrials.gov/study/NCT05553314) | Carvedilol in HF With Preserved EF | Phase 4 | Completed | 63 | Samsung Medical Center · Wonju Severance Christian Hospital | 2021-11-17 – 2026-01-08 |
| [NCT03169426](https://clinicaltrials.gov/study/NCT03169426) | Effect of Beta-blocker on Cardioprotective Effect of Remote Ischemic Conditioning | Phase 4 | Completed | 11 | Seoul National University Hospital | 2017-05-17 – 2017-11-10 |
| [NCT03418961](https://clinicaltrials.gov/study/NCT03418961) | S1501 Dual Observational and Randomized Cohort Study of Patients With Metastatic HER-2+ Breast Cancer at Risk of Cardiac Toxicity | Phase 3 | Recruiting | 491 | National Cancer Center-Korea | 2017-11-01 – 2032-12-28 |
| [NCT01413048](https://clinicaltrials.gov/study/NCT01413048) | Clinical Trial to Evaluate the Antihypertensive Effect of AGSCT101 in Patient With Hypertension | Phase 3 | Unknown | 260 | The Catholic University of Korea-St. Mary's Hospital | 2011-01 – 2012-09 |
| [NCT01756430](https://clinicaltrials.gov/study/NCT01756430) | Efficacy and Safety of Carvedilol SR Versus Carvedilol IR in Patients With Essential Hypertension | Phase 3 | Completed | 238 | The Hanyang Universitiy Guri Hospital | 2012-12 – 2013-09 |
| [NCT04345796](https://clinicaltrials.gov/study/NCT04345796) | Pharmacological Reduction of Right Ventricular Enlargement | Phase 3 | Completed | 56 | Asan Medical Center · Samsung Medical Center · Seoul National University Hospital | 2021-02-15 – 2024-06-03 |
| [NCT07577518](https://clinicaltrials.gov/study/NCT07577518) | Comparison of the Incidence of Major Cardiovascular Events Between the Combination of Percutaneous Intervention and Optimal Drug Therapy and the Optim… | N/A | Not Yet Recruiting | 2301 | Kangwon National University Hospital · GangNeung Asan Hospital · Hallym University Medical Center 외 16곳 | 2026-06-15 – 2034-03-10 |
| [NCT02619526](https://clinicaltrials.gov/study/NCT02619526) | Comparative Effects of Nebivolol and Carvedilol on Diastolic Function in the Elderly Heart Failure Patients | N/A | Unknown | 62 | Department of Internal Medicine,Dong-A University College of Medicine | 2016-12 – 2018-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 13건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-carvedilol-1 -->

## 한국 시판 정보

유효 허가가 여러 건 확인되었으며(허가 건수와 상태는 빠른 개요 참조), 아래는 그중 일부입니다. 허가 적응증은 각 허가사항 문서에서 확인할 수 있습니다.

<!-- review:begin kr-lic-20261125c-carvedilol-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “유효 허가가 20건 확인되었으며, 아래는 그중 일부입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-carvedilol-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201905581 | 카베씨티정25mg(카르베딜롤) | 흰색의 원형 정제 | (주)씨티씨바이오 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201905581/EE) | 유효 |
| 200701226 | 카베날정12.5밀리그램(카르베딜롤) | 적갈색의 원형 정제 | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200701226/EE) | 유효 |
| 201805248 | 카르베타정25밀리그램(카르베딜롤) | 흰색의 원형 정제 | 에이치엘비제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201805248/EE) | 유효 |
| 200100858 | 알보젠카베디롤정25밀리그램(카르베딜롤) | 흰색의 원형정제 | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100858/EE) | 유효 |
| 201404426 | 카르베롤서방캡슐32밀리그램(카르베딜롤) | 흰색 내지 연한 노란색의 속방성 및 서방성 과립이 들어있는 상부 빨간 갈… | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201404426/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-carvedilol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Carvedilol의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M085731]카르베딜롤 | 20 |
| 업체 | 알보젠코리아(주) | 2 |
| 업체 | (주)종근당 | 2 |
| 업체 | (주)씨티씨바이오 | 1 |
| 업체 | 신풍제약(주) | 1 |
| 업체 | 에이치엘비제약(주) | 1 |
| 업체 | 그 밖에 13종 | 13 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-carvedilol-1 -->

## 안전성 고려사항

- **약물 상호작용**: 수집된 상호작용 100건 중 일부를 아래에 정리했습니다.
  - 주요(Major): Epinephrine
  - 중등도(Moderate): Hydrocortisone, Hyoscyamine, Bupropion, Triamcinolone, Morphine, Atropine, Dexamethasone, Lorcaserin, Betamethasone, Budesonide, Canagliflozin, Acetohexamide, 칼슘 제제(Calcium Phosphate, Calcium acetate, Calcium carbonate, Calcium citrate)
  - 경미(Minor): Acetylsalicylic acid, Aluminum hydroxide, Attapulgite

경고 및 금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 예측 점수는 높지만 임상시험과 문헌이 없어 근거 수준이 L5(모델 예측만 있음)입니다.
- 악성 고혈압은 정맥 주사제로 관리하는 응급 상황이어서 경구 베타 차단제의 적합성도 불확실합니다.

**진행하려면 필요한 것:**
- 이 질환에서의 carvedilol 효과를 직접 평가한 임상 또는 전임상 연구
- 상세한 작용 기전(MOA) 데이터
- 허가사항(경고·금기) 원문 확인 및 안전성 검토
- 악성 고혈압 상황에서의 투여 경로·용량 적합성에 대한 전문가 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Coreg (carvedilol) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=07c619c6-4a0c-445e-94fa-664a54f68a39) |
| 2026-11-25 | 허가 건수: “유효 허가가 20건 확인되었으며, 아래는 그중 일부입니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

