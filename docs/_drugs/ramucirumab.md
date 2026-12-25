---
layout: default
title: Ramucirumab
parent: 모델 예측만 (L5)
nav_order: 642
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Ramucirumab: 예측 신규 적응증 자궁인대 선암 (uterine ligament adenocarcinoma) (근거 수준 L5). 기존 적응증: 1. 위암 플루오로피리미딘 또는 백금을 포함한 항암화학요법 도중이나 이후에 질병이 진행된 진행성 또는…"
monitor_inn: "Ramucirumab"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "cervical adenosquamous carcinoma, glassy cell variant", "uterine ligament endometrioid adenocarcinoma", "uterine ligament clear cell adenocarcinoma", "uterine ligament mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
---

# Ramucirumab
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

## Ramucirumab: 기존 적응증에서 자궁인대 선암으로
{: .text-alpha }

## 한 문장 요약

Ramucirumab은 VEGFR-2를 표적으로 하는 항체 의약품입니다(한국의 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 다만 이번 데이터에는 허가 적응증의 구체적 내용이 확인되지 않았습니다.
TxGNN 모델은 **자궁인대 선암(uterine ligament adenocarcinoma)**에 효과가 있을 수 있다고 예측하지만, 현재 이 방향을 지지하는 **임상시험과 문헌은 0건**으로, 모델 예측만 존재합니다.

<!-- review:begin kr-lic-20261201s-ramucirumab-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Ramucirumab은 VEGFR-2를 표적으로 하는 항체 의약품으로, 한국에서 허가를 받아 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-ramucirumab-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 위암 플루오로피리미딘 또는 백금을 포함한 항암화학요법 도중이나 이후에 질병이 진행된 진행성 또는 전이성의 위 또는 위식도 접합부 선암 환자에게 단독요법 또는 파클리탁셀과 병용요법으로 사용 2. 비소세포폐암 1) 엘로티닙과 병용하여 EGFR (Epidermal Growth… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502274/EE)) |
| 예측 신규 적응증 | 자궁인대 선암 (uterine ligament adenocarcinoma) |
| TxGNN 예측 점수 | 0.9995 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 데이터베이스에 등록되어 있지 않습니다. 다만 Ramucirumab은 VEGFR-2 길항제로 알려져 있으며, VEGF에 의해 유도되는 혈관신생을 차단합니다. 부인과 영역의 선암은 혈관신생 의존성을 보일 수 있어 기전상 적용 가능성은 있습니다.

같은 계열의 항혈관신생 치료(예: bevacizumab)는 진행성 자궁경부암에서 역할이 확립되어 있어, 부인과 암에 대한 계열 수준의 타당성은 존재합니다. 그러나 이 가설은 TxGNN 예측에만 근거하며, 희귀한 부위 특이적 질환인 자궁인대 선암에 대한 임상시험이나 문헌은 확인되지 않았습니다.

### 참고: 상위 예측 적응증

TxGNN은 아래와 같은 자궁 및 자궁경부 관련 선암을 상위로 예측했습니다. 모두 L5(모델 예측만 존재)이며, 임상시험과 문헌 근거는 없습니다.

| 순위 | 예측 적응증 | 예측 점수 |
|----|-----------|---------|
| 1 | 자궁인대 선암 | 0.9995 |
| 2 | 자궁경부 내막 암종 (endocervical carcinoma) | 0.9995 |
| 3 | 자궁경부 선양낭성 암종 | 0.9995 |
| 4 | 자궁인대 장액성 선암 | 0.9994 |
| 5 | 반지세포형 자궁경부 점액성 선암 | 0.9994 |
| 6 | 자궁경부 선편평상피암 (유리세포형) | 0.9994 |
| 7 | 자궁인대 자궁내막양 선암 | 0.9994 |
| 8 | 자궁인대 투명세포 선암 | 0.9994 |
| 9 | 자궁인대 점액성 선암 | 0.9994 |
| 10 | 장형 자궁경부 점액성 선암 | 0.9994 |

<!-- review:begin kr-lt-20261225-ramucirumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ramucirumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01168973](https://clinicaltrials.gov/study/NCT01168973) | A Study of Chemotherapy and Ramucirumab Versus Chemotherapy Alone in Second Line Non-Small Cell Lung Cancer (NSCLC) Participants Who Received Prior Fi… | Phase 3 | Completed | 1253 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-12 – 2016-08 |
| [NCT00703326](https://clinicaltrials.gov/study/NCT00703326) | Phase III Study of Docetaxel + Ramucirumab or Placebo in Breast Cancer | Phase 3 | Completed | 1144 | ImClone Investigational Site | 2008-08-06 – 2020-11-19 |
| [NCT01183780](https://clinicaltrials.gov/study/NCT01183780) | A Study in Second Line Metastatic Colorectal Cancer | Phase 3 | Completed | 1072 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-12-02 – 2016-06-20 |
| [NCT01170663](https://clinicaltrials.gov/study/NCT01170663) | A Study of Paclitaxel With or Without Ramucirumab (IMC-1211B) in Metastatic Gastric Adenocarcinoma | Phase 3 | Completed | 665 | ImClone Investigational Site | 2010-12 – 2017-02 |
| [NCT06346392](https://clinicaltrials.gov/study/NCT06346392) | AZD0901 Compared With Investigator's Choice of Therapy in Participants With Second- or Later-line Advanced or Metastatic Gastric or Gastroesophageal J… | Phase 3 | Active Not Recruiting | 594 | Research Site | 2024-03-04 – 2026-10-14 |
| [NCT01140347](https://clinicaltrials.gov/study/NCT01140347) | A Study of Ramucirumab (IMC-1121B) Drug Product (DP) and Best Supportive Care (BSC) Versus Placebo and BSC as 2nd-Line Treatment in Participants With… | Phase 3 | Completed | 565 | ImClone Investigational Site | 2010-10 – 2015-03 |
| [NCT02411448](https://clinicaltrials.gov/study/NCT02411448) | A Study of Ramucirumab (LY3009806) in Combination With Erlotinib in Previously Untreated Participants With EGFR Mutation-Positive Metastatic NSCLC (RE… | Phase 3 | Active Not Recruiting | 545 | Chungbuk National University Hospital · Seoul National University Bundang Hospital · The Catholic University Of Korea St. Vincent's Hospital 외 7곳 | 2015-05-06 – 2026-12 |
| [NCT02426125](https://clinicaltrials.gov/study/NCT02426125) | A Study of Ramucirumab (LY3009806) Plus Docetaxel in Participants With Urothelial Cancer | Phase 3 | Completed | 530 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. · For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician | 2015-07-13 – 2022-07-26 |
| [NCT04704934](https://clinicaltrials.gov/study/NCT04704934) | Trastuzumab Deruxtecan for Subjects With HER2-Positive Gastric Cancer or Gastro-Esophageal Junction Adenocarcinoma After Progression on or After a Tra… | Phase 3 | Active Not Recruiting | 490 | Kyungpook Nat Uni Chilgok Hos · Chonnam National University Hwasun Hospital · Seoul Nati Univ Bundang Hosp 외 7곳 | 2021-05-21 – 2026-08-31 |
| [NCT02435433](https://clinicaltrials.gov/study/NCT02435433) | A Study of Ramucirumab (LY3009806) Versus Placebo in Participants With Hepatocellular Carcinoma and Elevated Baseline Alpha-Fetoprotein | Phase 3 | Completed | 399 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. · For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician | 2015-07-20 – 2021-11-19 |
| [NCT00917384](https://clinicaltrials.gov/study/NCT00917384) | Study of IMC-1121B (Ramucirumab) With Best Supportive Care in Participants With Gastric Cancer and Adenocarcinoma | Phase 3 | Completed | 355 | ImClone Investigational Site | 2009-08 – 2015-12 |
| [NCT05002127](https://clinicaltrials.gov/study/NCT05002127) | A Study of Evorpacept (ALX148) in Patients With Advanced HER2+ Gastric Cancer (ASPEN-06) | Phase 2/3 | Completed | 127 | Inje University Haeundae Paik Hospital · Dong-A University Hospital · Pusan National University Hospital 외 16곳 | 2022-01-15 – 2026-06-30 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 38건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ramucirumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201502274 | 사이람자주10밀리그램/밀리리터(라무시루맙,유전자재조합) | 눈에 보이는 입자를 포함하지 않는 투명 내지 연한 유백광을 띄는 무색 내… | 한국릴리(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502274/EE) | 유효 |

<!-- licenses:end -->

제조사는 한국릴리(유)입니다.

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (VEGFR-2 항체) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-ramucirumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ramucirumab의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M261916]라무시루맙 | 1 |
| 업체 | 한국릴리(유) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ramucirumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 데이터에서 총 100건의 상호작용이 확인되었으며, 이 중 처음 20건에서 확인된 주요 항목은 다음과 같습니다.
  - **Major (주요)**: 아세틸살리실산(아스피린), 데페라시록스, 이브리투모맙 티욱세탄, 토시투모맙(I-131 포함), 압식시맙, 알테플라제, 항트롬빈 III, 아픽사반, 베트릭사반, 비발리루딘, 캉그렐러, 카플라시주맙, 실로스타졸, 클로피도그렐, 달테파린, 데피브로타이드
  - **Moderate (중등도)**: 덱스펜플루라민, 펜플루라민, 시부트라민
  - 전반적으로 항응고제와 항혈소판제 등 출혈 위험을 높일 수 있는 약물과의 병용에 주의가 필요합니다.

그 외 경고와 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
모든 예측 적응증이 TxGNN 모델 예측(L5)에만 근거하며, 임상시험과 문헌이 전혀 없습니다. 또한 허가 적응증, 작용 기전, 경고와 금기 등 핵심 데이터가 확보되지 않아 안전성 평가를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항 문서를 내려받아 허가 적응증, 경고, 금기 정보 확보
- DrugBank에서 작용 기전(MOA) 데이터 확보
- 자궁경부 및 자궁 부인과 선암에서 Ramucirumab 또는 VEGFR-2 억제제의 임상시험과 문헌 탐색
- 희귀 조직형(자궁인대 선암 등)에 대한 전임상 또는 기전 연구 검토
- 출혈 위험과 관련된 약물 상호작용 관리 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „허가를 받아 시판 중“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

