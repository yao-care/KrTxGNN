---
layout: default
title: Crizotinib
parent: 모델 예측만 (L5)
nav_order: 236
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Crizotinib: 예측 신규 적응증 치은 섬유종증 (fibromatosis, gingival) (근거 수준 L5). 기존 적응증: 1. 역형성 림프종 인산화효소 (ALK) 양성 국소 진행성 또는 전이성 비소세포폐암의 치료 2…"
monitor_inn: "CRIZOTINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "lung germ cell tumor", "pulmonary sulcus neoplasm", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Crizotinib
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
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

## Crizotinib: 비소세포폐암에서 치은 섬유종증으로
{: .text-alpha }

## 한 문장 요약

Crizotinib은 ALK/ROS1/MET 표적 티로신 키나제 억제제로, 한국에서 잴코리캡슐이라는 이름으로 시판되고 있습니다.
TxGNN 모델은 **치은 섬유종증(fibromatosis, gingival)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다.
이 예측은 모델 점수에만 근거하므로 현재로서는 보류가 적절합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 역형성 림프종 인산화효소 (ALK) 양성 국소 진행성 또는 전이성 비소세포폐암의 치료 2. ROS1-양성 국소 진행성 또는 전이성 비소세포폐암의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201112195/EE)) |
| 예측 신규 적응증 | 치은 섬유종증 (fibromatosis, gingival) |
| TxGNN 예측 점수 | 0.9981 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Crizotinib 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “크리조티닙은 ALK, 간세포성장인자수용체(HGFR, c-Met), ROS1(c-ros) 및 Recepteur d'Origine Nantais(RON)를 포함한 수용체 티로신 키나아제의 억제제이다. 전좌는 ALK 유전자에 영향을 미쳐 종양원성 융합 단백질의 발현을 초래할 수 있다.” 영어 원문: "Crizotinib is an inhibitor of receptor tyrosine kinases including ALK, Hepatocyte Growth Factor Receptor (HGFR, c-Met), ROS1 (c-ros), and Recepteur d'Origine Nantais (RON). Translocations can affect the ALK gene resulting in the expression of oncogenic fusion proteins." ([DailyMed: Xalkori (crizotinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a51b0de-47d6-455e-a94c-d2c737b04ff7), 버전 2026-10-29; 확인일 2026-11-19). 알려진 정보에 따르면 Crizotinib은 ALK, ROS1, MET 수용체 티로신 키나제를 억제하는 약물이며, ALK 또는 ROS1 변이가 있는 비소세포폐암에서 효능이 확인되어 있습니다.

그러나 치은 섬유종증과 ALK/ROS1/MET 억제 사이에 타당한 기전적 연결고리는 현재 데이터로 확인되지 않습니다. 예측 점수는 높지만(0.9981) 뒷받침하는 임상시험이나 문헌이 없어, 기전상 적용 가능하다고 판단하기 어렵습니다.

참고로 다른 예측 질환 중에는 근거가 더 있는 것도 있습니다. 다만 다음과 같은 한계가 있습니다.
- **폐 양성 신생물(lung benign neoplasm)**: ALK 양성 NSCLC의 3상 RCT 문헌이 많지만, 이는 이미 허가된 적응증의 근거입니다. 질환 분류 체계의 매핑 결과일 뿐 새로운 적응증의 신호는 아닙니다.
- **폐 생식세포종양(lung germ cell tumor)**: 종양 종류를 가리지 않는 바스켓 임상시험 2건이 연결되지만, 이 조직형에 대한 직접 근거는 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-crizotinib-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Crizotinib을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02075840](https://clinicaltrials.gov/study/NCT02075840) | A Study Comparing Alectinib With Crizotinib in Treatment-Naive Anaplastic Lymphoma Kinase-Positive Advanced Non-Small Cell Lung Cancer Participants | Phase 3 | Completed | 303 | National Cancer Center · Seoul National University Bundang Hospital · Seoul National University Hospital 외 3곳 | 2014-08-19 – 2025-04-28 |
| [NCT03052608](https://clinicaltrials.gov/study/NCT03052608) | A Study Of Lorlatinib Versus Crizotinib In First Line Treatment Of Patients With ALK-Positive NSCLC | Phase 3 | Active Not Recruiting | 296 | The Catholic University of Korea, St. Vincents Hospital · Seoul National University Hospital · Division of Medical Oncology, Severance Hospital, Yonsei University Health System 외 2곳 | 2017-04-27 – 2028-12-31 |
| [NCT02767804](https://clinicaltrials.gov/study/NCT02767804) | eXalt3: Study Comparing X-396 (Ensartinib) to Crizotinib in ALK Positive Non-Small Cell Lung Cancer (NSCLC) Patients | Phase 3 | Active Not Recruiting | 290 | Seoul National University Hospital · Asan Medical Center | 2016-06 – 2025-12-31 |
| [NCT02737501](https://clinicaltrials.gov/study/NCT02737501) | ALTA-1L Study: A Study of Brigatinib Versus Crizotinib in Anaplastic Lymphoma Kinase Positive (ALK+) Advanced Non-small Cell Lung Cancer (NSCLC) Parti… | Phase 3 | Completed | 275 | National Cancer Center · Seoul National University Bundang Hospital · Chungbuk National University Hospital 외 5곳 | 2016-05-26 – 2021-01-29 |
| [NCT06140836](https://clinicaltrials.gov/study/NCT06140836) | A Study of Repotrectinib Versus Crizotinib in Participants With Locally Advanced or Metastatic Tyrosine Kinase Inhibitor (TKI)-naïve ROS1-positive Non… | Phase 3 | Active Not Recruiting | 190 | Local Institution - 0062 · Seoul National University Bundang Hospital · Severance Hospital, Yonsei University Health System 외 2곳 | 2023-12-21 – 2028-01-03 |
| [NCT02838420](https://clinicaltrials.gov/study/NCT02838420) | A Study to Evaluate and Compare the Efficacy and Safety of Alectinib Versus Crizotinib and to Evaluate the Pharmacokinetics of Alectinib in Asian Part… | Phase 3 | Completed | 187 | Kangbuk Samsung Hospital · Asan Medical Center · Samsung Medical Center | 2016-08-03 – 2026-05-11 |
| [NCT03194893](https://clinicaltrials.gov/study/NCT03194893) | A Rollover Study of Alectinib in Patients With Anaplastic Lymphoma Kinase (ALK)-Positive or Rearranged During Transfection (RET)-Positive Cancer | Phase 3 | Completed | 50 | Seoul National University Hospital · Samsung Medical Center | 2017-07-05 – 2025-09-18 |
| [NCT01970865](https://clinicaltrials.gov/study/NCT01970865) | A Study Of PF-06463922 An ALK/ROS1 Inhibitor In Patients With Advanced Non Small Cell Lung Cancer With Specific Molecular Alterations | Phase 1/2 | Completed | 364 | Seoul National University Hospital / Department of Internal Medicine | 2014-01-08 – 2023-05-24 |
| [NCT01712217](https://clinicaltrials.gov/study/NCT01712217) | A Study of AT13387 in Patients With Non-Small Cell Lung Cancer (NSCLC) Alone and in Combination With Crizotinib | Phase 1/2 | Completed | 220 | Chungbuk National University Hospital · The Catholic University of Korea, St. Vincent's Hospital · Chonnam National University Hwasun Hospital 외 5곳 | 2012-10 – 2017-05-16 |
| [NCT01945021](https://clinicaltrials.gov/study/NCT01945021) | Phase II Safety and Efficacy Study of Crizotinib in East Asian Patients With ROS1 Positive, ALK Negative Advanced NSCLC | Phase 2 | Completed | 129 | Asan Medical Center · Samsung Medical Center · Seoul National University Hospital 외 1곳 | 2013-09-30 – 2020-01-22 |
| [NCT02638428](https://clinicaltrials.gov/study/NCT02638428) | Genomics-Based Target Therapy for Children With Relapsed or Refractory Malignancy | Phase 2 | Unknown | 90 | Samsung Medical Center | 2015-12 – 2023-12 |
| [NCT02584634](https://clinicaltrials.gov/study/NCT02584634) | Study to Evaluate Safety, Efficacy, Pharmacokinetics And Pharmacodynamics Of Avelumab In Combination With Either Crizotinib Or PF-06463922 In Patients… | Phase 1/2 | Terminated | 43 | National Cancer Center · Asan Medical Center · Samsung Medical Center | 2015-12-18 – 2022-07-13 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 15건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-crizotinib-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201112195 | 잴코리캡슐250밀리그램(크리조티닙) | 흰색 또는 연한 노란색의 분말이 든 상하부 분홍색의 경질캡슐 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201112195/EE) | 유효 |
| 201112194 | 잴코리캡슐200밀리그램(크리조티닙) | 흰색 또는 연한 노란색의 분말이 든 상부분홍색, 하부흰색의 경질캡슐 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201112194/EE) | 유효 |

<!-- licenses:end -->

두 제품 모두 한국화이자제약(주)이 제조·판매합니다.

<!-- review:begin kr-lic-20261124c-crizotinib-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “두 제품 모두 한국화이자제약(주)이 제조·판매하는 단일제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-crizotinib-1 -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (ALK/ROS1/MET 티로신 키나제 억제제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 간기능, 심전도(QT 간격, 서맥) 등. 허가사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-crizotinib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Crizotinib의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M253698]크리조티닙 | 2 |
| 업체 | 한국화이자제약(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-crizotinib-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 조회에서 총 100건의 상호작용이 확인되었으며, 주요 항목은 다음과 같습니다.
  - **Major**: Clarithromycin, Cisapride, Dolasetron, Eliglustat, Granisetron
  - **Moderate**: Famotidine, Metformin, Loperamide, Bupropion, Aprepitant, Dexamethasone, Bisacodyl, Budesonide 등
- **문헌에서 확인된 안전성 신호**: 치명적 급성 간부전 사례, 서맥·QT 연장·심실세동·심낭염 등의 심장독성 사례가 보고되어 있습니다. 이 때문에 간기능과 심전도 모니터링이 필요합니다.

경고 및 금기 등 허가사항 기반 정보는 이번 데이터에 포함되어 있지 않으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
치은 섬유종증에 대해서는 TxGNN 예측 점수만 있고 임상시험이나 문헌이 없으며, 기전적 연결고리도 확인되지 않습니다. 또한 한국 허가 문서의 경고·금기 정보가 확보되지 않아 안전성 검토도 진행할 수 없는 상태입니다.

**진행하려면 필요한 것:**
- 한국 허가사항(MFDS 첨부문서)의 경고·금기 정보 확보 (안전성 검토의 필수 선행 조건)
- 작용 기전(MOA) 데이터 보완 (DrugBank 조회)
- 치은 섬유종증과 ALK/ROS1/MET 경로의 연관성을 보여주는 전임상 또는 기전 연구 근거
- 간독성·심장독성 위험을 고려한 위험-편익 평가 (섬유종증은 양성 질환이므로 특히 중요)
- 예측 순위 2위 이하의 후보는 대부분 근거 수준이 L5이거나 기존 적응증과 중복되므로, 우선순위 재검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Xalkori (crizotinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a51b0de-47d6-455e-a94c-d2c737b04ff7) |
| 2026-11-24 | 단일·복합 표기: “두 제품 모두 한국화이자제약(주)이 제조·판매하는 단일제입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

