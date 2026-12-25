---
layout: default
title: Ipilimumab
parent: 모델 예측만 (L5)
nav_order: 434
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Ipilimumab: 예측 신규 적응증 코로이데레미아 (Choroideremia) (근거 수준 L5). 기존 적응증: 1. 수술이 불가능하거나 전이성인 흑색종 치료의 단독요법 또는 니볼루맙과의 병용요법 2. 이전 치료경험이…"
monitor_inn: "IPILIMUMAB"
predicted_indications: ["choroideremia"]
---

# Ipilimumab
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## Ipilimumab: 항종양 면역치료에서 코로이데레미아로
{: .text-alpha }

## 한 문장 요약

Ipilimumab은 CTLA-4를 차단하는 항체 의약품으로, 한국에서는 항종양 면역치료제로 허가되어 시판 중입니다.
TxGNN 모델은 **코로이데레미아(Choroideremia)**에 효과가 있을 수 있다고 예측했지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다.
따라서 이 예측은 모델 점수만 높을 뿐 실제 근거가 없는 상태입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 수술이 불가능하거나 전이성인 흑색종 치료의 단독요법 또는 니볼루맙과의 병용요법 2. 이전 치료경험이 없는 중간 혹은 고위험 진행성 신세포암 치료로 니볼루맙과의 병용요법 3. 플루오로피리미딘, 옥살리플라틴 및 이리노테칸 치료 후 재발한, 고빈도-현미부수체 불안정성… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201405769/EE)) |
| 예측 신규 적응증 | 코로이데레미아 (Choroideremia) |
| TxGNN 예측 점수 | 0.9906 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

Ipilimumab은 CTLA-4를 차단하여 T세포 활성화에 대한 억제를 풀고, 항종양 T세포 반응을 확대하는 약물입니다. 이 기전은 흑색종 등 종양에서 검증되어 있습니다.

반면 코로이데레미아는 CHM(REP1) 유전자의 기능 소실로 생기는 X-연관 유전성 망막 변성 질환입니다. 면역 매개 질환도 아니고 종양성 질환도 아닙니다. 따라서 CTLA-4 차단이나 T세포 활성화가 이 질환의 발병 기전과 이어진다고 볼 만한 근거는 현재 없습니다. 0.9906이라는 높은 점수는 TxGNN 모델(딥러닝)의 예측일 뿐이며, 임상시험이나 문헌의 뒷받침이 없습니다.

오히려 면역 활성화가 망막에 해로울 가능성도 있습니다. 면역관문억제제는 면역 관련 포도막염 등 안구 이상반응이 알려져 있어, 이미 변성이 진행 중인 망막에는 위험 요인이 될 수 있습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-ipilimumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ipilimumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02477826](https://clinicaltrials.gov/study/NCT02477826) | An Investigational Immuno-therapy Trial of Nivolumab, or Nivolumab Plus Ipilimumab, or Nivolumab Plus Platinum-doublet Chemotherapy, Compared to Plati… | Phase 3 | Completed | 2747 | Local Institution - 0136 · Local Institution - 0249 · Local Institution - 0133 외 2곳 | 2015-08-05 – 2024-10-25 |
| [NCT02872116](https://clinicaltrials.gov/study/NCT02872116) | Efficacy Study of Nivolumab Plus Ipilimumab or Nivolumab Plus Chemotherapy Against Chemotherapy in Stomach Cancer or Stomach/Esophagus Junction Cancer | Phase 3 | Completed | 2031 | Local Institution - 0132 · Local Institution - 0131 | 2016-10-12 – 2024-06-06 |
| [NCT01450761](https://clinicaltrials.gov/study/NCT01450761) | Trial in Extensive-Disease Small Cell Lung Cancer (ED-SCLC) Subjects Comparing Ipilimumab Plus Etoposide and Platinum Therapy to Etoposide and Platinu… | Phase 3 | Completed | 1351 | Local Institution | 2011-12-13 – 2017-05-17 |
| [NCT03036098](https://clinicaltrials.gov/study/NCT03036098) | Study of Nivolumab in Combination With Ipilimumab or Standard of Care Chemotherapy Compared to the Standard of Care Chemotherapy Alone in Treatment of… | Phase 3 | Completed | 1314 | Local Institution - 0125 · Local Institution - 0126 · Local Institution - 0124 외 3곳 | 2017-03-24 – 2026-10-20 |
| [NCT01285609](https://clinicaltrials.gov/study/NCT01285609) | Phase 3 Trial in Squamous Non Small Cell Lung Cancer Subjects Comparing Ipilimumab Versus Placebo in Addition to Paclitaxel and Carboplatin | Phase 3 | Completed | 1289 | Local Institution | 2011-01-16 – 2017-08-22 |
| [NCT02231749](https://clinicaltrials.gov/study/NCT02231749) | Nivolumab Combined With Ipilimumab Versus Sunitinib in Previously Untreated Advanced or Metastatic Renal Cell Carcinoma (CheckMate 214) | Phase 3 | Completed | 1096 | Local Institution - 0178 · Local Institution - 0177 · Local Institution - 0176 | 2014-10-16 – 2025-03-21 |
| [NCT03143153](https://clinicaltrials.gov/study/NCT03143153) | A Study to Evaluate Efficacy in Subjects With Esophageal Cancer Treated With Nivolumab and Ipilimumab or Nivolumab Combined With Fluorouracil Plus Cis… | Phase 3 | Completed | 970 | Local Institution - 0129 · Local Institution - 0165 · Local Institution - 0166 외 11곳 | 2017-06-29 – 2025-01-13 |
| [NCT02741570](https://clinicaltrials.gov/study/NCT02741570) | Study of Nivolumab in Combination With Ipilimumab Compared to the Standard of Care (Extreme Regimen) as First Line Treatment in Patients With Recurren… | Phase 3 | Completed | 947 | Local Institution - 0096 · Local Institution - 0110 · Local Institution - 0095 | 2016-10-05 – 2022-09-22 |
| [NCT04026412](https://clinicaltrials.gov/study/NCT04026412) | A Study of Nivolumab and Ipilimumab in Untreated Participants With Stage 3 Non-small Cell Lung Cancer (NSCLC) That is Unable or Not Planned to be Remo… | Phase 3 | Completed | 925 | Local Institution - 0167 · Local Institution - 0152 · Local Institution - 0168 | 2019-10-08 – 2024-11-26 |
| [NCT02538666](https://clinicaltrials.gov/study/NCT02538666) | An Investigational Immuno-therapy Study of Nivolumab, or Nivolumab in Combination With Ipilimumab, or Placebo in Patients With Extensive-Stage Disease… | Phase 3 | Completed | 907 | Local Institution - 0047 · Local Institution - 0024 · Local Institution - 0021 외 2곳 | 2015-10-13 – 2021-11-11 |
| [NCT02388906](https://clinicaltrials.gov/study/NCT02388906) | Efficacy Study of Nivolumab Compared to Ipilimumab in Prevention of Recurrence of Melanoma After Complete Resection of Stage IIIb/c or Stage IV Melano… | Phase 3 | Completed | 906 | Local Institution - 0144 · Local Institution - 0129 · Local Institution - 0127 외 1곳 | 2015-03-16 – 2024-10-16 |
| [NCT06097728](https://clinicaltrials.gov/study/NCT06097728) | MEDI5752 in Combination With Carboplatin Plus Pemetrexed in Unresectable Pleural Mesothelioma | Phase 3 | Active Not Recruiting | 863 | Research Site | 2023-11-09 – 2028-11-16 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 30건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ipilimumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201405769 | 여보이주200밀리그램/40밀리리터(이필리무맙,유전자재조합) | 투명하거나 약간 유백광이 있는 무색 내지 미황색의 액체가 무색 투명한 바… | (유)한국비엠에스제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201405769/EE) | 유효 |
| 201405770 | 여보이주50밀리그램/10밀리리터(이필리무맙, 유전자재조합) | 투명하거나 약간 유백광이 있는 무색 내지 미황색의 액체가 무색 투명한 바… | (유)한국비엠에스제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201405770/EE) | 유효 |

<!-- licenses:end -->

두 제품 모두 (유)한국비엠에스제약이 허가받았습니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261124c-ipilimumab-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “두 제품 모두 (유)한국비엠에스제약이 허가받았으며, 유효한 단일제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-ipilimumab-1 -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 면역치료 (항 CTLA-4 단클론항체, 기존 세포독성 화학요법제 아님) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 면역 관련 이상반응(대장염, 간염, 내분비 장애) 모니터링이 필요하며, 안구 증상(포도막염 등)에도 유의해야 합니다. 그 밖의 항목은 허가사항을 참조하세요. |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-ipilimumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ipilimumab의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M261010]이필리무맙 | 2 |
| 업체 | (유)한국비엠에스제약 | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ipilimumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번에 확인된 상호작용은 총 100건이며, 아래는 그중 20건입니다.
  - **Major(주요)**: 항응고제 계열인 Apixaban, Betrixaban, Bivalirudin, Dalteparin, Desirudin, Edoxaban, Argatroban, Danaparoid
  - **Moderate(중등도)**:
    - 코르티코스테로이드: Hydrocortisone, Triamcinolone, Dexamethasone, Betamethasone, Budesonide, Prednisolone, Prednisone
    - 스타틴: Rosuvastatin, Simvastatin
    - 기타: Metronidazole, Tinidazole, Naltrexone
- **안구 이상반응**: 면역관문억제제는 면역 관련 포도막염 등 안구 이상반응이 알려져 있어, 망막 질환 환자에서는 특히 주의가 필요합니다.

경고 및 금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
코로이데레미아는 면역 매개 질환도 종양성 질환도 아니어서 ipilimumab의 작용 기전과 이어지는 고리가 없고, 임상시험과 문헌 근거도 전혀 없습니다. 면역 활성화가 망막에 위험할 수 있다는 우려까지 있어 현 단계에서는 진행을 보류하는 것이 타당합니다.

**진행하려면 필요한 것:**
- CTLA-4 차단과 CHM/REP1 경로 사이의 기전적 연관성을 보여주는 전임상 또는 기전 연구
- 망막 변성 질환에서 면역관문억제제의 안구 안전성에 대한 평가
- 허가 문서의 경고, 금기, 안구 이상반응 항목 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 단일·복합 표기: “두 제품 모두 (유)한국비엠에스제약이 허가받았으며, 유효한 단일제입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

