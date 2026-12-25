---
layout: default
title: Ginseng
parent: 모델 예측만 (L5)
nav_order: 375
evidence_level: L5
indication_count: 10
monitor_inn: "Ginseng"
predicted_indications: ["drug-induced osteoporosis", "acne (disease)", "severe nonproliferative diabetic retinopathy", "hemorrhagic disease of newborn", "nuclear senile cataract", "cortical cataract", "diabetic retinopathy", "amenorrhea (disease)", "tetanic cataract", "diabetes mellitus type 2 associated cataract"]
last_modified_at: 2026-11-25
description: "Ginseng: 예측 신규 적응증 약물유발 골다공증 (근거 수준 L5). 기존 적응증: 병후 체력저하, 피로권태, 식욕감퇴(식욕부진), 도한(盜汗, 야간에 자 는 동안 땀이 나지만 느끼지 못하고…"
---

# Ginseng
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **10** 건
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

## Ginseng: 허가 적응증 정보 미확인 상태에서 약물유발 골다공증으로
{: .text-alpha }

## 한 문장 요약

인삼(Ginseng)은 한국에서 십전대보탕, 인삼패독산 등 한약 복합 처방의 구성 성분으로 허가를 받은 생약입니다. TxGNN 모델은 **약물유발 골다공증(drug-induced osteoporosis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험과 문헌은 **0건**입니다. 따라서 근거 수준은 모델 예측에 그치는 L5입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 병후 체력저하, 피로권태, 식욕감퇴(식욕부진), 도한(盜汗, 야간에 자 는 동안 땀이 나지만 느끼지 못하고 깨어나면 땀이 그치는 증상), 손발이 차가움, 빈혈 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197900047/EE)) |
| 예측 신규 적응증 | 약물유발 골다공증 |
| TxGNN 예측 점수 | 0.9995 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 18건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 인삼의 주성분인 진세노사이드가 일반적인 골 생물학에서 조골세포와 파골세포 활동에 영향을 줄 수 있다는 가설은 있으나, 이번에 수집된 데이터에서는 이를 뒷받침하는 근거가 확인되지 않았습니다.

기존 적응증과 신규 적응증 사이의 연관성도 평가되지 않은 상태입니다. 예측 점수는 TxGNN 모델(딥러닝)에서 나온 값이며, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다. 약인성 골다공증에 대한 효과는 가설 단계입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-ginseng-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ginseng을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00911768](https://clinicaltrials.gov/study/NCT00911768) | Effect of Korean Red Ginseng (KRG) on Dry Mouth | Phase 4 | Completed | 100 | Kyung Hee East-West Neo Medical Center | 2007-09 – 2008-12 |
| [NCT01664156](https://clinicaltrials.gov/study/NCT01664156) | Effect of Korean Red Ginseng on Women With Cold Hypersensitivity of Hands and Feet | Phase 4 | Completed | 80 | Kyung Hee University Hospital at Gangdong | 2012-10 – 2014-03 |
| [NCT02202382](https://clinicaltrials.gov/study/NCT02202382) | Effects of Korean Red Ginseng on Male Infertility | Phase 4 | Completed | 80 | Department of Urology, Pusan National University Hospital | 2011-04 |
| [NCT02204826](https://clinicaltrials.gov/study/NCT02204826) | Effects of Korean Red Ginseng on Semen Parameters in Male Infertility Patients: a Randomized, Placebo-controlled, Double-blind Clinical Study | Phase 4 | Completed | 80 | Department of Urology, Pusan National University Hospital | 2011-04 – 2013-12 |
| [NCT01478009](https://clinicaltrials.gov/study/NCT01478009) | Efficacy of an Extract of Concentrated Korean Red Ginseng for Preventing Upper Respiratory Tract Infections | Phase 2/3 | Completed | 100 | Clinical Trial Center for Functional Foods; Chonbuk National University Hospital | 2010-11 – 2011-12 |
| [NCT01826409](https://clinicaltrials.gov/study/NCT01826409) | Hypoglycemic Effects of Fermented Red Ginseng in Subject With Impaired Fasting Glucose or Type 2 Diabetes | Phase 2/3 | Completed | 42 | Clincial Trial Center for Functional Foods | 2008-03 |
| [NCT02211352](https://clinicaltrials.gov/study/NCT02211352) | Effect of Korean Red Ginseng on Central Blood Pressure in Patient With Essential Hypertension | Phase 2 | Completed | 58 | Daegu Catholic University Medical Center | 2012-05 – 2014-07 |
| [NCT02428998](https://clinicaltrials.gov/study/NCT02428998) | Safety for 24 Weeks Intake of Korean Red Ginseng in Adults | N/A | Completed | 1000 | Catholic Universtiy of Korea. Seoul St Mary's Hospital | 2014-09 – 2017-04 |
| [NCT02039635](https://clinicaltrials.gov/study/NCT02039635) | Korean Red Ginseng in Treating Patients With Fatigue Caused by Chemotherapy for Colorectal Cancer | N/A | Completed | 438 | Korea Ginseng Corporation | 2013-12 – 2017-03 |
| [NCT03983408](https://clinicaltrials.gov/study/NCT03983408) | Impact of Korean Red Ginseng on Fatigue in Patients With Rheumatic Disease | N/A | Unknown | 120 | Hanyang University | 2019-06-17 – 2020-09-30 |
| [NCT04184388](https://clinicaltrials.gov/study/NCT04184388) | Efficacy and Safety of Hydrolysed Red Ginseng Extract on Improvement of Cognitive Function | N/A | Completed | 100 | Department of Psychiatry, Chonbuk National University Hospital | 2019-11-01 – 2020-11-30 |
| [NCT03945123](https://clinicaltrials.gov/study/NCT03945123) | Effects of Red Ginseng on Liver Function | N/A | Completed | 94 | ChuncheonSHH | 2018-01-01 – 2018-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 30건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ginseng-1 -->

## 한국 시판 정보

허가가 여러 건 확인되었으며(허가 건수와 상태는 빠른 개요 참조), 전체 목록의 일부일 수 있습니다. 모두 한약 복합 처방 제품으로 보이므로, 이 허가 정보를 인삼 단일 성분의 허가 현황으로 해석해서는 안 됩니다. 허가 적응증 칸에는 본문 대신 문서 링크만 수록되어 있어 적응증 내용은 확인할 수 없습니다. 아래는 주요 5건입니다.

<!-- review:begin kr-lic-20261125c-ginseng-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “허가 20건이 확인되었으며, 전체 목록의 일부일 수 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-ginseng-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197900047 | 데시텐과립(십전대보탕) | 흑갈색의 과립제. | (유)한풍제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197900047/EE) | 유효 |
| 200004501 | 패감산과립(인삼패독산) | 회갈색의 과립 | 한솔신약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200004501/EE) | 유효 |
| 200005653 | 경방이중탕엑스과립 | 황갈색의 과립제 | 경방신약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200005653/EE) | 유효 |
| 200404344 | 가쁘레엑스과립(인삼패독산) | 담갈색의 과립제 | 경방신약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200404344/EE) | 유효 |
| 202401570 | 진삼소음액 | 흑갈색의 액제 | 메딕스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401570/EE) | 취하 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-ginseng-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ginseng의 자료에는 허가 20건이 있고, 그중 18건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M051291]인삼\|[M040214]백출\|[M040006]감초\|[M040007]건강 | 2 |
| 주성분 (MFDS 원문) | [M051291]인삼\|[M040048]길경\|[M051318]전호\|[M051351]지각\|[M040006]감초\|[M040336]시호\|[M040225]복령\|[M050227]독활\|[M040550]천궁\|[M050022]강활 | 2 |
| 주성분 (MFDS 원문) | [M051291]인삼\|[M051364]숙지황\|[M040214]백출\|[M040790]황기\|[M040070]당귀\|[M040006]감초\|[M040225]복령\|[M050037]계지\|[M040523]작약\|[M040550]천궁 | 2 |
| 주성분 (MFDS 원문) | [M051291]인삼\|[M051364]숙지황\|[M040214]백출\|[M040790]황기\|[M040070]당귀\|[M040006]감초\|[M247889]십전대보탕건조엑스\|[M040225]복령\|[M050037]계지\|[M040523]작약\|[M040550]천궁 | 1 |
| 주성분 (MFDS 원문) | [M051291]인삼\|[M040048]길경\|[M051318]전호\|[M051351]지각\|[M040006]감초\|[M211272]이상 수침연조엑스\|[M040336]시호\|[M040225]복령\|[M050227]독활\|[M050022]강활\|[M040550]천궁 | 1 |
| 주성분 (MFDS 원문) | [M040048]길경\|[M051318]전호\|[M051351]지각\|[M040006]감초\|[M040336]시호\|[M040225]복령\|[M050227]독활\|[M219019]이상 건조엑스로서\|[M040213]인삼\|[M040550]천궁\|[M050022]강활 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 9종 | 9 |
| 업체 | 경방신약(주) | 3 |
| 업체 | 한국신텍스제약(주) | 3 |
| 업체 | (유)한풍제약 | 2 |
| 업체 | (주)한국신약 | 2 |
| 업체 | 경진제약(주) | 2 |
| 업체 | 그 밖에 6종 | 6 |
| 제형 구성 | 복합제 | 18 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 18건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ginseng-1 -->

## 안전성 고려사항

- **약물 상호작용**: 데이터에 83건의 상호작용이 기록되어 있으며, 표시된 항목은 모두 중등도(Moderate)입니다. 주로 혈당 강하제와의 상호작용입니다.
  - 경구 혈당강하제: acarbose, metformin, pioglitazone, glimepiride, chlorpropamide
  - DPP-4 억제제: alogliptin, linagliptin
  - SGLT2 억제제: canagliflozin, dapagliflozin, empagliflozin
  - GLP-1 계열: albiglutide, dulaglutide, semaglutide, lixisenatide
  - 인슐린: aspart, degludec, detemir, glargine, glulisine
  - 기타: acetylsalicylic acid(아스피린)
- 병용 시 혈당 변화를 주의해서 관찰해야 하는 것으로 해석됩니다.

경고 및 금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
약물유발 골다공증에 대한 예측은 모델 점수만 있을 뿐 임상시험과 문헌이 전혀 없어 근거 수준이 L5입니다. 작용 기전과 허가 적응증 본문, 안전성 정보(경고·금기)도 확보되지 않아 현 단계에서는 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가 문서(MFDS 첨부문서)에서 적응증, 경고, 금기 정보 확보
- 인삼 및 진세노사이드의 작용 기전 데이터 확보
- 골다공증 관련 전임상·임상 문헌 탐색
- 혈당강하제 등 병용 약물과의 상호작용 검토

## 참고: 다른 예측 적응증

이번 보고서는 1순위 예측을 중심으로 작성했습니다. 이번 데이터에서 다른 예측 질환 중 문헌이 가장 많은 것은 당뇨병성 망막병증(문헌 20편)이며, 대부분 동물·세포·컴퓨터 기반 연구입니다. 이 질환을 직접 다룬 2026년 전향적 무작위 이중맹검 임상시험(PMID 42395017)이 보고되었지만, 설계와 규모는 전문 확인이 필요합니다. 별도 평가를 고려할 수 있습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-25 | 허가 건수: “허가 20건이 확인되었으며, 전체 목록의 일부일 수 있습니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 18건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

