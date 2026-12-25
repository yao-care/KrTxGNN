---
layout: default
title: Polatuzumab Vedotin
parent: 모델 예측만 (L5)
nav_order: 609
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Polatuzumab Vedotin: 예측 신규 적응증 HER2 양성 유방암 (HER2 positive breast carcinoma) (근거 수준 L5). 기존 적응증: • 이전에 치료받은 적이 없는 미만성 거대 B세포 림프종(DLBCL) 성인 환자에서 리툭시맙…"
monitor_inn: "POLATUZUMAB VEDOTIN"
predicted_indications: ["HER2 positive breast carcinoma"]
---

# Polatuzumab Vedotin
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

## Polatuzumab Vedotin: 기존 적응증에서 HER2 양성 유방암으로
{: .text-alpha }

## 한 문장 요약

Polatuzumab vedotin은 CD79b를 표적으로 하는 항체-약물 접합체(ADC)입니다(한국의 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 다만 이번 데이터에서는 허가 적응증의 구체적인 텍스트를 확인할 수 없었습니다.
TxGNN 모델은 **HER2 양성 유방암(HER2 positive breast carcinoma)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 지지하는 **임상시험은 0건**, **문헌도 0편**입니다.

<!-- review:begin kr-lic-20261201s-polatuzumab_vedotin-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Polatuzumab vedotin은 CD79b를 표적으로 하는 항체-약물 접합체(ADC)로, 한국에서 허가를 받아 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-polatuzumab_vedotin-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | • 이전에 치료받은 적이 없는 미만성 거대 B세포 림프종(DLBCL) 성인 환자에서 리툭시맙, 시클로포스파미드, 독소루비신 및 프레드니손/프레드니솔론(R-CHP)과 병용투여 • 조혈모세포이식이 적합하지 않고 한 가지 이상의 이전 치료에 실패한 재발성 또는 불응성 미만성 거대 B세포… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202007363/EE)) |
| 예측 신규 적응증 | HER2 양성 유방암 (HER2 positive breast carcinoma) |
| TxGNN 예측 점수 | 0.9934 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수록되어 있지 않습니다. 알려진 정보에 따르면 polatuzumab vedotin은 B세포 수용체 구성 요소인 CD79b를 표적으로 하고, 미세소관을 파괴하는 MMAE를 탑재한 ADC입니다. 이 정보는 일반적으로 알려진 약리 지식에 근거하며, 이번 데이터에서 확인된 값은 아닙니다.

HER2 양성 유방암에서 CD79b는 알려진 표적이 아닙니다. MMAE는 분열 중인 세포에 세포독성을 보이며 다른 ADC에도 쓰이지만, 이것만으로는 HER2 양성 유방암에 대한 종양 특이적 근거가 되지 않습니다. 0.9934이라는 높은 점수는 계산상 예측일 뿐이며, MMAE라는 페이로드 계열이나 다른 유방암 ADC와의 네트워크 수준 연관성에서 비롯되었을 가능성이 큽니다. 검증된 기전에 근거한 것은 아닙니다.

또한 HER2 양성 유방암에는 trastuzumab, pertuzumab, T-DM1, trastuzumab deruxtecan 등 효과가 확립된 HER2 표적 치료제가 이미 있어, 이 약이 채울 뚜렷한 미충족 수요도 확인되지 않습니다.

<!-- review:begin kr-lt-20261225-polatuzumab_vedotin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Polatuzumab Vedotin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06047080](https://clinicaltrials.gov/study/NCT06047080) | An Open-Label Study Comparing Glofitamab and Polatuzumab Vedotin + Rituximab, Cyclophosphamide, Doxorubicin, and Prednisone Versus Pola-R-CHP in Previ… | Phase 3 | Active Not Recruiting | 1130 | Inje university Haeundae Paik Hospital · Pusan National University Hospital · Keimyung University Dongsan Medical Center 외 10곳 | 2023-09-18 – 2030-10-30 |
| [NCT03274492](https://clinicaltrials.gov/study/NCT03274492) | A Study Comparing the Efficacy and Safety of Polatuzumab Vedotin With Rituximab-Cyclophosphamide, Doxorubicin, and Prednisone (R-CHP) Versus Rituximab… | Phase 3 | Completed | 1000 | Pusan National University Hospital · National Cancer Center · Seoul National University Hospital 외 4곳 | 2017-11-16 – 2026-04-30 |
| [NCT04182204](https://clinicaltrials.gov/study/NCT04182204) | A Study to Evaluate the Safety and Efficacy of Polatuzumab Vedotin in Combination With Rituximab, Gemcitabine and Oxaliplatin Compared to Rituximab, G… | Phase 3 | Completed | 270 | Pusan National University Hospital · Chungnam National University Hospital · Gyeongsang National University Hospital 외 2곳 | 2020-02-07 – 2024-11-29 |
| [NCT05171647](https://clinicaltrials.gov/study/NCT05171647) | A Study Evaluating Efficacy and Safety of Mosunetuzumab in Combination With Polatuzumab Vedotin Compared to Rituximab in Combination With Gemcitabine… | Phase 3 | Active Not Recruiting | 208 | Pusan National University Hospital · Chungnam National University Hospital · Seoul National University Hospital 외 3곳 | 2022-04-25 – 2027-02-28 |
| [NCT02257567](https://clinicaltrials.gov/study/NCT02257567) | A Study of Polatuzumab Vedotin (DCDS4501A) in Combination With Rituximab or Obinutuzumab Plus Bendamustine in Participants With Relapsed or Refractory… | Phase 1/2 | Completed | 331 | Seoul National University Hospital · Samsung Medical Center | 2014-10-15 – 2021-10-21 |
| [NCT05283720](https://clinicaltrials.gov/study/NCT05283720) | A Study to Evaluate Adverse Events and Change in Disease Activity of Subcutaneous (SC) Epcoritamab in Combination With Oral and Intravenous Anti-Neopl… | Phase 2 | Active Not Recruiting | 264 | Seoul National University Bundang Hospital /ID# 242404 · Seoul National University Hospital /ID# 242402 · Asan Medical Center /ID# 242400 외 2곳 | 2022-06-14 – 2032-11 |
| [NCT03677154](https://clinicaltrials.gov/study/NCT03677154) | Trial of Mosunetuzumab (BTCT4465A) as Consolidation Therapy in Participants With Diffuse Large B-Cell Lymphoma Following First-Line Immunochemotherapy… | Phase 1/2 | Completed | 188 | Pusan National University Hospital · Keimyung University Dongsan Hospital · Samsung Medical Center 외 3곳 | 2019-05-23 – 2025-08-07 |
| [NCT03677141](https://clinicaltrials.gov/study/NCT03677141) | A Phase Ib/II Study Investigating the Safety, Tolerability, Pharmacokinetics, and Efficacy of Mosunetuzumab (BTCT4465A) in Combination With CHOP or CH… | Phase 1/2 | Completed | 117 | Pusan National University Yangsan Hospital · Seoul National University Hospital · Asan Medical Center 외 1곳 | 2019-03-08 – 2023-10-12 |
| [NCT04882163](https://clinicaltrials.gov/study/NCT04882163) | Study to Evaluate Tolerability of Iberdomide (CC-220) in Combination With Polatuzumab Vedotin Plus Rituximab or Tafasitamab or Rituximab Plus Chemothe… | Phase 1/2 | Withdrawn | 0 | Samsung Medical Center · Asan Medical Center · Seoul National University Hospital | 2021-10-10 – 2029-04-07 |
| [NCT04884035](https://clinicaltrials.gov/study/NCT04884035) | Study of Safety and Efficacy of Iberdomide (CC-220) and CC-99282 Combined With R-CHOP to Treat Lymphoma | Phase 1 | Active Not Recruiting | 224 | Local Institution - 300 · Local Institution - 302 · Local Institution - 301 | 2021-09-15 – 2028-12-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 10건이 확인되었고 그중 10건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-polatuzumab_vedotin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202007363 | 폴라이비주(폴라투주맙베도틴) | 백색 내지 회백색의 동결건조물이 충전된 무색 바이알의 주사제로서 조제된… | (주)한국로슈 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202007363/EE) | 유효 |

<!-- licenses:end -->

제조사는 (주)한국로슈입니다.

<!-- review:begin kr-lf-20261225-polatuzumab_vedotin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Polatuzumab Vedotin의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M267377]폴라투주맙 베도틴 | 1 |
| 업체 | (주)한국로슈 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-polatuzumab_vedotin-1 -->

## 안전성 고려사항

**약물 상호작용** (총 100건 조회, 일부 표시)
- **Major 등급**: Clarithromycin, Cobicistat, Deferiprone, Samarium (153Sm) lexidronam
- **Moderate 등급**: Aprepitant, Cimetidine, Naltrexone, Metronidazole, Miconazole, Rosuvastatin, Simvastatin, Tinidazole, Clotrimazole, Ticagrelor, Chloroquine, Disulfiram 등

주요 경고와 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측을 뒷받침하는 임상시험과 문헌이 없고 근거 수준이 L5(모델 예측만 존재)입니다. CD79b는 HER2 양성 유방암의 알려진 표적이 아니며, 이미 효과적인 HER2 표적 치료제가 다수 있어 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 적응증)의 확인 및 분석
- 작용 기전(MOA) 데이터 보완
- HER2 양성 유방암에서 CD79b 발현 여부 등 기전적 연관성을 입증하는 전임상 근거
- 관련 임상시험 또는 문헌 근거 확보
- 기존 HER2 표적 치료제 대비 이 약이 가질 이점에 대한 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „허가를 받아 시판 중“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 10건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

