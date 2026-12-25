---
layout: default
title: Polyethylene Glycol 400
parent: 모델 예측만 (L5)
nav_order: 612
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Polyethylene Glycol 400: 예측 신규 적응증 기관지염 (Bronchitis) (근거 수준 L5). 기존 적응증: 허가 적응증 본문은 확인되지 않음 (허가증 4건 모두 점안액 제품)"
monitor_inn: "POLYETHYLENE GLYCOL 400"
predicted_indications: ["bronchitis", "congenital ichthyosiform erythroderma"]
---

# Polyethylene Glycol 400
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

## Polyethylene Glycol 400: 점안제(안구 건조 관련)에서 기관지염으로
{: .text-alpha }

## 한 문장 요약

Polyethylene Glycol 400(PEG 400)은 한국에서 점안액 제품(윤활 점안제 계열)의 성분으로 허가되어 시판 중입니다.
TxGNN 모델은 **기관지염(Bronchitis)**에 효과가 있을 수 있다고 예측하지만, 현재 이 예측을 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 허가 적응증 본문은 확인되지 않음 (허가증 4건 모두 점안액 제품) |
| 예측 신규 적응증 | 기관지염 (Bronchitis) |
| TxGNN 예측 점수 | 0.9958 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 11건 / 전체 11건) |
| 허가증 수 | 11건 (유효 11건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. PEG 400은 주로 약학적 부형제, 용매, 삼투성 물질로 사용되며, 기관지 염증이나 감염을 치료할 수 있는 약리학적 경로는 확립되어 있지 않습니다.

따라서 높은 예측 점수는 약리학적 근거라기보다, TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영했을 가능성이 있으며, 생물학적 근거는 아닙니다. 현 단계에서는 기전상 타당성을 뒷받침할 근거가 부족합니다.

참고로 차순위 예측은 **선천성 어린선양 홍피증(Congenital Ichthyosiform Erythroderma, 점수 0.9910)**입니다. PEG 400이 국소 기제 및 보습제로 쓰이므로 피부 보습·연화 같은 증상 완화 효과는 가능할 수 있습니다. 다만 이는 기제 또는 보조요법 효과이며, 각질화 결함(TGM1, ALOXE3/ALOX12B 변이 등) 자체를 교정하는 효과는 아니어서 여전히 추측 단계입니다.

<!-- review:begin kr-lt-20261225-polyethylene_glycol_400-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Polyethylene Glycol 400을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00773513](https://clinicaltrials.gov/study/NCT00773513) | A Study to Assess All-Cause Mortality and Cardiovascular Morbidity in Participants With Chronic Kidney Disease (CKD) on Dialysis and Those Not on Rena… | Phase 4 | Completed | 2825 | Seoul National Uni Hospital; Internal Medicine · Samsung Medical Center; Nephrology Department | 2008-12-12 – 2017-07-27 |
| [NCT00922116](https://clinicaltrials.gov/study/NCT00922116) | A Study of Once Monthly Subcutaneous Mircera in Patients With Chronic Renal Anemia Not on Dialysis | Phase 4 | Completed | 191 | Inje University Busan Paik Hospital; Nephrology · Kyungpook National Uni Hospital; Internal Medicine · Chungnam National Uni Hospital; Nephrology 외 7곳 | 2009-04-30 – 2010-11-30 |
| [NCT01510977](https://clinicaltrials.gov/study/NCT01510977) | Second Bowel Preparation for Colonoscopy Failure | Phase 4 | Terminated | 150 | Asan Medical Center | 2011-11 – 2013-02 |
| [NCT01287585](https://clinicaltrials.gov/study/NCT01287585) | Ph 3 ADI-PEG 20 Versus Placebo in Subjects With Advanced Hepatocellular Carcinoma Who Have Failed Prior Systemic Therapy | Phase 3 | Completed | 636 | Asan Medical Center · Korea University Anam Hospital · Samsung Medical Center 외 2곳 | 2011-07 – 2015-07 |
| [NCT03315949](https://clinicaltrials.gov/study/NCT03315949) | Comparison of Bowel Cleansing Efficacy Between Same-day Dose Versus Split Dose | Phase 3 | Completed | 352 | Incheon St. Mary's Hospital | 2017-05-01 – 2018-02-28 |
| [NCT00559273](https://clinicaltrials.gov/study/NCT00559273) | A Study of Subcutaneous Mircera Once Monthly in the Treatment of Anemia in Participants With Chronic Kidney Disease Not on Dialysis | Phase 3 | Completed | 307 | Seoul | 2007-12 – 2009-10 |
| [NCT01229800](https://clinicaltrials.gov/study/NCT01229800) | Efficacy, Safety and Tolerability of Split-dose of PEG Compared With NaP Solution for Colonoscopy Preparation: A Randomized, Controlled Trial | Phase 3 | Completed | 207 | Inje University School of Medicine, Haeundae Paik Hospital | 2010-08 – 2010-10 |
| [NCT01778192](https://clinicaltrials.gov/study/NCT01778192) | A Randomized Prospective Trial Comparing Polyethylene Glycol and Sodium Picosulphate With Magnesium Citrate | Phase 3 | Completed | 200 | Division of Gastroenterology, Department of Internal Medicine, Korea University College of Medicine | 2012-07 – 2012-12 |
| [NCT00546481](https://clinicaltrials.gov/study/NCT00546481) | A Study of Intravenous Mircera for the Correction of Anemia in Dialysis Patients. | Phase 3 | Completed | 80 | Gyeonggi-do · Seoul · Sungnam | 2007-11 – 2009-12 |
| [NCT02979223](https://clinicaltrials.gov/study/NCT02979223) | Combination Method Using Sodium Picosulfate and Magnesium Citrate and PEG With Ascorbic Acid for Bowel Preparation | Phase 2 | Completed | 142 | Bun Kim | 2016-11 – 2017-06 |
| [NCT01675739](https://clinicaltrials.gov/study/NCT01675739) | Effectiveness of Fixed PC Interval Using SMS for Afternoon Colonoscopy | N/A | Completed | 280 | Department of Internal Medicine, Haeundae Paik Hospital, Inje University, College of Medicine | 2011-10 – 2012-04 |
| [NCT03112967](https://clinicaltrials.gov/study/NCT03112967) | Safety and Efficacy of Low-volume Preparation in the Elderly: Oral Sulfate Solution | N/A | Completed | 193 | Department of Internal Medicine, Kyung Hee University College of Medicine | 2017-04-20 – 2017-08-13 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 14건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-polyethylene_glycol_400-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201402561 | 태준울트라점안액(수출용) | 투명한 플라스틱 용기에 든 점성이 있는 무색의 맑은 점안제 | (주)태준제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201402561/EE) | 유효 |
| 202100998 | 시스폴점안액(1회용), 시스폴점안액(수출용) | 무색 투명한 플라스틱 용기에 든 무색투명한 수용성 점안제 | 유니메드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202100998/EE) | 유효 |
| 202501036 | 시스폴점안액(1회용) | 무색 투명한 플라스틱 용기에 든 무색투명한 수용성 점안제 | 유니메드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202501036/EE) | 유효 |
| 200902882 | 씨브이에스루브리칸트-에이점안액(1회용)(수출용),씨브이에스루브리칸트-에이점안액(수출용) | 무색투명한 용기에 든 무색 내지 엷은 황색의 액이 든 점안제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200902882/EE) | 유효 |

위 표는 허가 11건 중 4건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-polyethylene_glycol_400-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Polyethylene Glycol 400의 자료에는 허가 11건이 있고, 그중 11건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M211346]폴리에틸렌글리콜400\|[M040733]프로필렌글리콜 | 2 |
| 주성분 (MFDS 원문) | [M244671]프로필렌글리콜\|[M211346]폴리에틸렌글리콜400 | 2 |
| 주성분 (MFDS 원문) | [M211346]폴리에틸렌글리콜400\|[M040043]글리세린\|[M102967]히프로멜로오스 | 2 |
| 주성분 (MFDS 원문) | [M223237]테트라히드로졸린염산염\|[M211346]폴리에틸렌글리콜400\|[M040083]덱스트란70\|[M227233]포비돈 K25 | 1 |
| 주성분 (MFDS 원문) | [M223237]테트라히드로졸린염산염\|[M211346]폴리에틸렌글리콜400\|[M051756]포비돈\|[M040083]덱스트란70 | 1 |
| 주성분 (MFDS 원문) | [M223237]테트라히드로졸린염산염\|[M211346]폴리에틸렌글리콜400\|[M040083]덱스트란70\|[M204043]포비돈K25 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 2종 | 2 |
| 업체 | 유니메드제약(주) | 4 |
| 업체 | 한림제약(주) | 4 |
| 업체 | 대우제약(주) | 2 |
| 업체 | (주)태준제약 | 1 |
| 제형 구성 | 복합제 | 11 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 11건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-polyethylene_glycol_400-1 -->

## 안전성 고려사항

- **지식그래프상 금기 연관 질환**: 허가사항 문구가 아니라 TxGNN 지식그래프(PrimeKG)의 약물-질환 금기 연결에서 확인된 항목입니다. 주요 항목은 다음과 같습니다.
  - 심혈관계: 고혈압, 울혈성 심부전, 심혈관질환, 심장질환
  - 신장·대사: 신장질환, 무뇨증, 고혈당, 당뇨병, 당뇨병성 케톤산증, 칼륨 결핍, 고칼슘혈증, 신석회화증, 인 대사 질환
  - 위장관: 장폐색, 장 막힘, 마비성 장폐색, 유문 협착, 독성 거대결장, 충수염
  - 안과: 폐쇄각 녹내장, 눈 감염성 질환, 결막염
  - 기타: 간질, 갑상선기능항진증, 그레이브스병, 갑상선중독증
- 이 목록은 PEG 계열 전신 제제 등 다른 제형의 정보가 반영되었을 수 있으므로, 점안제 기준의 실제 금기와는 다를 수 있습니다.

그 외 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
기관지염 예측은 TxGNN 점수 외에 임상시험, 문헌, 작용 기전 근거가 전혀 없어 근거 수준이 L5에 그칩니다. PEG 400은 주로 부형제·용매로 쓰이며, 기관지염에 대한 약리학적 경로도 확인되지 않았습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 적응증·경고·금기 확보 (MFDS 사이트에서 PDF 확인)
- PEG 400의 작용 기전 데이터 확보 (DrugBank 등)
- 기관지염 관련 전임상 또는 임상 근거 탐색
- 호흡기 투여 경로 적합성 검토 (현재 허가 제형은 점안제뿐)
- 약물 상호작용 정보 확인 (현재 조회 결과 없음)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 11건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

