---
layout: default
title: Erdafitinib
parent: 모델 예측만 (L5)
nav_order: 316
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Erdafitinib: 예측 신규 적응증 폐고혈압 (Pulmonary Hypertension) (근거 수준 L5). 기존 적응증: 이전에 최소 한 가지 이상의 PD-1 또는 PD-L1 억제제를 포함한 전신 요법 치료 중 또는 치료 후에…"
monitor_inn: "Erdafitinib"
predicted_indications: ["pulmonary hypertension", "kyphoscoliotic heart disease", "amenorrhea (disease)", "rheumatoid arthritis", "amyotrophic lateral sclerosis", "brachydactyly-syndactyly syndrome"]
---

# Erdafitinib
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

## Erdafitinib: 기존 적응증에서 폐고혈압으로
{: .text-alpha }

## 한 문장 요약

Erdafitinib은 FGFR(섬유아세포성장인자 수용체) 1~4를 억제하는 키나제 억제제로, 한국에서 정제(발베사정)로 허가되어 시판 중입니다(허가 건수와 상태는 빠른 개요 참조). TxGNN 모델은 **폐고혈압(Pulmonary Hypertension)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험과 문헌은 없습니다**. 따라서 모델 예측만 존재하는 단계입니다.

<!-- review:begin kr-lic-20261124c-erdafitinib-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Erdafitinib은 FGFR(섬유아세포성장인자 수용체) 1~4를 억제하는 키나제 억제제로, 한국에서 단일제 정제 3종(발베사정)으로 허가되어 시판 중입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-erdafitinib-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이전에 최소 한 가지 이상의 PD-1 또는 PD-L1 억제제를 포함한 전신 요법 치료 중 또는 치료 후에 질병이 진행된 FGFR3 유전자 변이가 있는 수술적으로 절제 불가능한 국소 진행성 또는 전이성 요로상피암 성인 환자의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202204247/EE)) |
| 예측 신규 적응증 | 폐고혈압 (Pulmonary Hypertension) |
| TxGNN 예측 점수 | 0.9938 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 확보되지 않았습니다. 알려진 정보에 따르면 erdafitinib은 pan-FGFR(FGFR1-4) 티로신 키나제 억제제입니다. FGF/FGFR 신호전달은 폐혈관 리모델링과 평활근·내피세포 증식에 관여하는 것으로 보고되어 있어, 생물학적으로 일정한 연결 가능성이 있습니다.

다만 이 연결은 가설 수준입니다. 이 적응증을 직접 뒷받침하는 임상시험이나 문헌이 없고, 높은 TxGNN 점수(0.9938)는 계산 모델의 예측일 뿐입니다. 또한 FGFR 억제의 계열 독성인 고인산혈증 등이 해당 환자군에서 문제가 될 수 있습니다.

<!-- review:begin kr-lt-20261225-erdafitinib-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Erdafitinib을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03390504](https://clinicaltrials.gov/study/NCT03390504) | A Study of Erdafitinib Compared With Vinflunine or Docetaxel or Pembrolizumab in Participants With Advanced Urothelial Cancer and Selected Fibroblast… | Phase 3 | Active Not Recruiting | 629 | Pusan National University Hospital · Chungnam National University Hospital · National Cancer Center 외 9곳 | 2018-03-23 – 2027-12-31 |
| [NCT04083976](https://clinicaltrials.gov/study/NCT04083976) | A Study of Erdafitinib in Participants With Advanced Solid Tumors and Fibroblast Growth Factor Receptor (FGFR) Gene Alterations | Phase 2 | Completed | 316 | Severance Hospital Yonsei University Health System 1 · Severance Hospital Yonsei University Health System 2 · Severance Hospital Yonsei University Health System 외 9곳 | 2019-11-20 – 2026-02-28 |
| [NCT02365597](https://clinicaltrials.gov/study/NCT02365597) | An Efficacy and Safety Study of Erdafitinib (JNJ-42756493) in Participants With Urothelial Cancer | Phase 2 | Active Not Recruiting | 239 | Daejeon · Goyang · Incheon 외 1곳 | 2015-04-22 – 2027-12-31 |
| [NCT05316155](https://clinicaltrials.gov/study/NCT05316155) | Study of Erdafitinib Intravesical Delivery System for Localized Bladder Cancer | Phase 1/2 | Active Not Recruiting | 235 | National Cancer Center · Chonnam National University Hospital · Seoul National University Hospital 외 2곳 | 2022-04-11 – 2029-07-24 |
| [NCT03473743](https://clinicaltrials.gov/study/NCT03473743) | A Study of Erdafitinib in Participants With Metastatic or Locally Advanced Urothelial Cancer | Phase 1/2 | Active Not Recruiting | 125 | Chungnam National University Hospital · Chonnam National University Hospital · The Catholic university of Korea, St. Vincent's Hospital 외 7곳 | 2018-04-05 – 2026-12-31 |
| [NCT04172675](https://clinicaltrials.gov/study/NCT04172675) | A Study of Erdafitinib Versus Investigator Choice of Intravesical Chemotherapy in Participants Who Received Bacillus Calmette-Guérin (BCG) and Recurre… | Phase 2 | Completed | 107 | Pusan National University Hospital · Chungbuk National University Hospital · Kyungpook National University Chilgok Hospital 외 7곳 | 2020-02-28 – 2025-02-27 |
| [NCT02421185](https://clinicaltrials.gov/study/NCT02421185) | Study to Evaluate the Safety, Pharmacokinetics, and Pharmacodynamics of JNJ-42756493 (Erdafitinib) in Participants With Advanced Hepatocellular Carcin… | Phase 1/2 | Completed | 53 | Seoul | 2015-05-25 – 2019-05-16 |
| [NCT02699606](https://clinicaltrials.gov/study/NCT02699606) | A Study to Evaluate the Clinical Efficacy of JNJ-42756493 (Erdafitinib), A Pan-Fibroblast Growth Factor Receptor (FGFR) Tyrosine Kinase Inhibitor, In… | Phase 2 | Completed | 35 | Seoul | 2016-07-08 – 2024-03-15 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 8건이 확인되었고 그중 8건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-erdafitinib-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202204247 | 발베사정3밀리그램(얼다피티닙) | 노란색의 양면이 볼록한 원형 필름코팅 정제 | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202204247/EE) | 유효 |
| 202204249 | 발베사정5밀리그램(얼다피티닙) | 갈색의 양면이 볼록한 원형 필름코팅 정제 | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202204249/EE) | 유효 |
| 202204248 | 발베사정4밀리그램(얼다피티닙) | 주황색의 양면이 볼록한 원형 필름코팅 정제 | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202204248/EE) | 유효 |

<!-- licenses:end -->

세 제품 모두 (주)한국얀센의 제품입니다.

<!-- review:begin kr-lic-20261124c-erdafitinib-2 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “세 제품 모두 (주)한국얀센의 단일제이며 현재 유효한 허가입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-erdafitinib-2 -->

<!-- review:begin kr-lf-20261225-erdafitinib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Erdafitinib의 자료에는 허가 3건이 있고, 그중 3건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M283261]얼다피티닙 | 3 |
| 업체 | (주)한국얀센 | 3 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-erdafitinib-1 -->

## 안전성 고려사항

**약물 상호작용**: 상호작용 조회 결과 총 100건이 확인되었으며, 주요 항목은 다음과 같습니다.

- **Major**: Cholecalciferol, Dexamethasone, Calcium Phosphate, Calcifediol, Calcitriol, Calcium acetate, Clarithromycin, Magnesium oxide, Magnesium sulfate, Magnesium chloride
- **Moderate**: Metformin, Loperamide, Saxagliptin, Eliglustat, Empagliflozin, Linagliptin, Naldemedine, Naloxegol, Prucalopride, Rifaximin

그 밖의 경고·금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
폐고혈압 예측은 FGFR 신호전달에 근거한 가설적 연결만 있고 임상시험과 문헌이 전혀 없는 L5 단계입니다. 허가사항의 안전성 정보와 기전 데이터도 확인되지 않아 진행 판단을 내리기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증) 확보 및 안전성 검토
- 상세한 작용 기전(MOA) 데이터 확보
- FGFR 신호전달과 폐혈관 리모델링의 연관성을 보여주는 전임상 연구
- 고인산혈증 등 FGFR 억제 계열 독성이 폐고혈압 환자에게 미치는 영향 평가
- 폐고혈압에 대한 관련 임상시험 또는 문헌 근거 확보

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 단일·복합 표기: “Erdafitinib은 FGFR(섬유아세포성장인자 수용체) 1~4를 억제…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-24 | 단일·복합 표기: “세 제품 모두 (주)한국얀센의 단일제이며 현재 유효한 허가입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 8건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

