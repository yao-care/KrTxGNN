---
layout: default
title: Valsartan
parent: 모델 예측만 (L5)
nav_order: 777
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-25
monitor_inn: "VALSARTAN"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease", "Prinzmetal angina"]
description: "Valsartan: 예측 신규 적응증 악성 고혈압성 신장질환 (malignant hypertensive renal disease) (근거 수준 L5). 기존 적응증: 암로디핀 또는 발사르탄 단독요법으로 혈압이 적절하게 조절되지 않는 본태성 고혈압"
---

# Valsartan
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **6** 건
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

## Valsartan: 악성 고혈압성 신장질환 (malignant hypertensive renal disease)
{: .text-alpha }

## 한 문장 요약

Valsartan은 레닌-안지오텐신계(RAS)에 작용하는 안지오텐신 II 수용체 차단제 계열의 약물입니다.
TxGNN 모델은 **악성 고혈압성 신장질환(malignant hypertensive renal disease)**에 효과가 있을 수 있다고 예측하며, 예측 점수는 0.9997입니다.
다만 이 질환에서 valsartan을 직접 연구한 임상시험이나 문헌은 없어 근거 수준은 **L5(모델 예측만 있음)**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 암로디핀 또는 발사르탄 단독요법으로 혈압이 적절하게 조절되지 않는 본태성 고혈압 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201404025/EE)) |
| 예측 신규 적응증 | 악성 고혈압성 신장질환 (malignant hypertensive renal disease) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전(MOA) 데이터는 확보되지 않았습니다. 알려진 약물 계열 정보로 보면, valsartan은 안지오텐신 II의 AT1 수용체를 차단하는 약물입니다. 안지오텐신 II는 혈관 수축과 신장 조직 손상에 관여하므로, RAS 차단은 고혈압성 신장 손상과 기전상 연결될 수 있습니다.

그러나 이번에 수집된 자료에서 valsartan이 이 질환에 효과가 있다는 직접 증거는 확인되지 않았습니다. 관련 문헌 1편도 다른 약물(avosentan)을 다룬 전임상 연구입니다. 따라서 이 예측은 높은 모델 점수와 계열 수준의 기전적 개연성에만 근거합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [24368192](https://pubmed.ncbi.nlm.nih.gov/24368192/) | 2014 | 전임상 (다른 약물: avosentan) | Pharmacological Research | 사람 레닌·안지오텐시노겐 유전자를 과발현하는 형질전환 쥐에서, 엔도텔린 길항제 avosentan이 체액 저류를 일으키지 않는 용량에서 고혈압성 신병증을 보호함. valsartan을 직접 평가한 연구는 아님 |

<!-- review:begin kr-lt-20261225-valsartan-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Valsartan을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00500604](https://clinicaltrials.gov/study/NCT00500604) | Efficacy of Irbesartan/Hydrochlorothiazide Versus Valsartan/Hydrochlorothiazide in Mild to Moderate Hypertension | Phase 4 | Completed | 1617 | Sanofi-Aventis Administrative Office | 2007-07 – 2010-01 |
| [NCT00153023](https://clinicaltrials.gov/study/NCT00153023) | 1 Year Trial Telmisartan 80 mg Versus Valsartan 160 mg in Hypertensive Type 2 Diabetic Patients With Overt Nephropathy | Phase 4 | Completed | 885 | Keimyung University Dongsan Medical Center · Yonsei University Medical Center | 2003-04 – 2005-12 |
| [NCT00239538](https://clinicaltrials.gov/study/NCT00239538) | SMOOTH - Blood Pressure Control in Diabetic/Obese Patients | Phase 4 | Completed | 840 | Inje University Pusan Hospital · Yeungnam University Medical Center · Korea University Medical Center | 2003-01 – 2004-12 |
| [NCT01340326](https://clinicaltrials.gov/study/NCT01340326) | The Impact of Dose of Angiotensin-receptor Blocker Valsartan and Genetic Polymorphism on the Post-MI Ventricular Remodeling | Phase 4 | Completed | 800 | Department of Internal Medicine,Dong-A University College of Medicine | 2007-11 – 2014-12 |
| [NCT00874601](https://clinicaltrials.gov/study/NCT00874601) | Valsartan Efficacy on Modest Blood Pressure Reduction in Acute Ischemic Stroke | Phase 4 | Unknown | 578 | Hallym University Sacred Heart Hospital | 2008-10 – 2012-07 |
| [NCT00858299](https://clinicaltrials.gov/study/NCT00858299) | The Change of Urinary Angiotensinogen Excretion After Valsartan Treatment in Patients With Persistent Proteinuria | Phase 4 | Unknown | 500 | Division of Nephrology, Samsung Medical Center | 2009-03 – 2011-12 |
| [NCT02495324](https://clinicaltrials.gov/study/NCT02495324) | Fimasartan Achieving SBP Target (FAST) Study | Phase 4 | Completed | 369 | The Catholic University of Korea, Seoul St.Mary's Hospital · The Catholic University of Korea, Incheon St.Mary's Hospital · The Catholic University of Korea, St. Paul's Hospital 외 5곳 | 2015-06 – 2017-05 |
| [NCT01071122](https://clinicaltrials.gov/study/NCT01071122) | FOCUS (Nifedipine GITS's Effect on Central Pressure Assessed by Applanation Tonometry) | Phase 4 | Completed | 365 | Goyang · Goyang-si · Chungchungbuk-do 외 6곳 | 2010-01 – 2012-02 |
| [NCT00993109](https://clinicaltrials.gov/study/NCT00993109) | Low-dose Nifedipine-Valsartan Combination Compared to Up-titrated Valsartan Monotherapy in Essential Hypertension | Phase 4 | Completed | 360 | Donggu · Bucheon-si · Yangsan 외 3곳 | 2010-02 – 2011-05 |
| [NCT00589732](https://clinicaltrials.gov/study/NCT00589732) | Valsartan for Suppression of Plaque Volume and Restenosis After Drug-Eluting Stent | Phase 4 | Completed | 220 | Asan Medical Center · Samsung Medical Center · St. Mary's Catholic Medical Center 외 2곳 | 2006-09 – 2009-12 |
| [NCT02687932](https://clinicaltrials.gov/study/NCT02687932) | Pharmacological Reduction of Functional, Ischemic Mitral REgurgitation | Phase 4 | Completed | 118 | Inha University Hospital · Asan Medical Center · Samsung Medical Center 외 1곳 | 2016-03 – 2018-01-02 |
| [NCT02973035](https://clinicaltrials.gov/study/NCT02973035) | Amlodipine Versus Valsartan for Improvement of Diastolic Dysfunction Associated With Hypertension | Phase 4 | Completed | 104 | Busan Baik Hospital · Busan University Hospital · Chungnam University Hospital 외 1곳 | 2016-12 – 2020-01-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 40건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-valsartan-1 -->

## 한국 시판 정보

한국에는 유효한 허가증이 여러 건 있으며(허가 건수와 상태는 빠른 개요 참조), 현재 시판 중입니다. 아래는 주요 허가입니다. 허가 적응증은 각 허가 문서에서 확인하시기 바랍니다.

<!-- review:begin kr-lic-20261124c-valsartan-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “아래는 단일 성분 제품 중 주요 허가입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목에는 단일 성분 제제와 복합 성분 제제가 함께 있습니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-valsartan-1 -->

<!-- review:begin kr-lic-20261125c-valsartan-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “한국에는 유효한 허가증이 20건 있으며,” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-valsartan-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200108764 | 디오반필름코팅정160밀리그램(발사르탄) | 회색빛을 띠는 오렌지색의 타원형 필름코팅정 | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200108764/EE) | 유효 |
| 201001707 | 유니발탄정80밀리그램(발사르탄) | 엷은 적색의 원형 필름코팅정제 | 환인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201001707/EE) | 유효 |
| 200805550 | 발사벨정80밀리그램(발사르탄) | 엷은 적색의 원형 필름코팅정제 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200805550/EE) | 유효 |
| 201404025 | 엑스듀오정10/160밀리그램 | 밝은 황색의 장방형 필름코팅정 | 국제약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201404025/EE) | 유효 |
| 202502594 | 리바로하이정2/160/5밀리그램(피타바스타틴칼슘수화물,발사르탄,암로디핀베실산염) | 연한 노랑색의 타원형 필름코팅정제 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502594/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-valsartan-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Valsartan의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M090403]발사르탄\|[M222875]암로디핀베실산염 | 13 |
| 주성분 (MFDS 원문) | [M090403]발사르탄 | 4 |
| 주성분 (MFDS 원문) | [M090403]발사르탄\|[M270546]로수바스타틴칼슘(미분화) | 1 |
| 주성분 (MFDS 원문) | [M090403]발사르탄\|[M269365]피타바스타틴칼슘수화물\|[M222875]암로디핀베실산염 | 1 |
| 주성분 (MFDS 원문) | [M090403]발사르탄\|[M223356]히드로클로로티아지드 | 1 |
| 업체 | 환인제약(주) | 2 |
| 업체 | (주)다산제약 | 2 |
| 업체 | 제이더블유중외제약(주) | 2 |
| 업체 | 국제약품(주) | 1 |
| 업체 | 아이큐어(주) | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 복합제 | 16 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-valsartan-1 -->

## 안전성 고려사항

- **약물 상호작용**: 수집된 상호작용 정보는 총 100건이며, 그중 일부를 아래에 정리했습니다.
  - **주의가 필요한 상호작용(Major)**: 염화칼륨(Potassium chloride), 탄산수소칼륨(Potassium bicarbonate). 고칼륨혈증 위험에 유의해야 합니다.
  - **중등도(Moderate)**: 인슐린 제제 전반(human, aspart, degludec, detemir, glargine, glulisine, lispro 등), 엑세나타이드, 히드로코르티손, 엘룩사돌린, 폴리에틸렌글리콜(전해질 포함).
- 허가사항의 경고 및 금기 정보는 이번 자료에서 확인되지 않았으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 악성 고혈압성 신장질환에서 valsartan을 직접 연구한 임상시험이나 문헌이 없고, 모델 예측 점수(0.9997)만 있어 근거 수준은 L5입니다.
- 유일하게 검색된 논문도 다른 약물(avosentan)의 전임상 연구입니다.

**진행하려면 필요한 것:**
- 이 질환에서 valsartan 또는 다른 안지오텐신 수용체 차단제를 직접 평가한 임상·전임상 근거
- 상세한 작용 기전(MOA) 데이터 확보
- 허가사항의 경고·금기 정보 확인 (특히 신기능 저하 환자의 안전성과 칼륨 관련 상호작용)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 단일·복합 표기: “아래는 단일 성분 제품 중 주요 허가입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-25 | 허가 건수: “한국에는 유효한 허가증이 20건 있으며,” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

