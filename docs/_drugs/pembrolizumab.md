---
layout: default
title: Pembrolizumab
parent: 모델 예측만 (L5)
nav_order: 585
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-25
description: "Pembrolizumab: 예측 신규 적응증 치은 섬유종증 (Gingival Fibromatosis) (근거 수준 L5). 기존 적응증: 흑색종 1. 수술이 불가능하거나 전이성인 흑색종 환자의 치료 2. 완전 절제술을 받은 IIB기, IIC기…"
monitor_inn: "PEMBROLIZUMAB"
predicted_indications: ["fibromatosis, gingival", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "fibroma of lung", "lung benign neoplasm", "ovarioleukodystrophy", "lung germ cell tumor", "pulmonary sulcus neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Pembrolizumab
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

## 펨브롤리주맙(Pembrolizumab): 여러 암종에서 치은 섬유종증으로
{: .text-alpha }

## 한 문장 요약

펨브롤리주맙은 PD-1 면역관문억제 항체로, 흑색종과 폐암 등 여러 암종의 치료에 사용되어 왔습니다.
TxGNN 모델은 **치은 섬유종증(Gingival Fibromatosis)**에 효과가 있을 수 있다고 예측했습니다.
그러나 이 예측을 뒷받침하는 **임상시험은 0건, 문헌도 0편**이며, 기전상 연결고리도 확인되지 않아 모델 예측 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 흑색종 1. 수술이 불가능하거나 전이성인 흑색종 환자의 치료 2. 완전 절제술을 받은 IIB기, IIC기 또는 III기 흑색종 환자의 수술 후 보조요법(adjuvant) 치료 비소세포폐암 1. EGFR 또는 ALK 변이가 없는 전이성 비편평 비소세포폐암 환자에서의 1차 치료로서… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201501487/EE)) |
| 예측 신규 적응증 | 치은 섬유종증 (Gingival Fibromatosis) |
| TxGNN 예측 점수 | 0.9940 |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

펨브롤리주맙은 T세포 표면의 PD-1(PDCD1, CD279) 수용체에 결합하는 단클론항체입니다. PD-1 신호를 차단해 종양에 대한 면역 반응을 되살리는 방식으로 작용합니다. 다만 허가사항에서 작용 기전 항목은 별도로 확보되지 않았고, 위 내용은 약리학 데이터의 표적 정보를 근거로 한 설명입니다.

치은 섬유종증은 잇몸 조직이 섬유성으로 과증식하는 양성 질환입니다. 이 질환에 대한 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-pembrolizumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Pembrolizumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05203172](https://clinicaltrials.gov/study/NCT05203172) | The FLOTILLA Study: Providing Continued Access to The Study Medicines Encorafenib and Binimetinib for Participants in Prior Clinical Trials | Phase 4 | Recruiting | 210 | Seoul National University Hospital · Severance Hospital, Yonsei University Health System · Samsung Medical Center | 2022-07-05 – 2032-06-30 |
| [NCT03486873](https://clinicaltrials.gov/study/NCT03486873) | Long-term Safety and Efficacy Extension Study for Participants With Advanced Tumors Who Are Currently on Treatment or in Follow-up in a Pembrolizumab… | Phase 3 | Recruiting | 3500 | Gachon University Gil Medical Center ( Site 0967) · Chonnam National University Hwasun Hospital-Hemato-Oncology ( Site 0959) · National Cancer Center ( Site 0955) 외 20곳 | 2018-08-21 – 2043-08-04 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | National Cancer Center ( Site 1800) · Seoul National University Bundang Hospital ( Site 1801) · Kyungpook National University Chilgok Hospital ( Site 1805) 외 5곳 | 2025-06-30 – 2034-12-29 |
| [NCT04736706](https://clinicaltrials.gov/study/NCT04736706) | A Study of Pembrolizumab (MK-3475) in Combination With Belzutifan (MK-6482) and Lenvatinib (MK-7902), or Pembrolizumab/Quavonlimab (MK-1308A) in Combi… | Phase 3 | Active Not Recruiting | 1688 | National Cancer Center ( Site 4202) · Chungnam National University Hospital ( Site 4205) · Korea University Anam Hospital ( Site 4206) 외 4곳 | 2021-04-14 – 2027-04-22 |
| [NCT05665595](https://clinicaltrials.gov/study/NCT05665595) | A Study of Adjuvant Pembrolizumab/Vibostolimab (MK-7684A) Versus Pembrolizumab for Resected High-Risk Melanoma in Participants With High-Risk Stage II… | Phase 3 | Terminated | 1594 | Seoul National University Hospital-Oncology ( Site 1600) · Severance Hospital, Yonsei University Health System-Medical oncology ( Site 1601) · Samsung Medical Center-Division of Hematology/Oncology ( Site 1602) | 2023-01-19 – 2025-09-24 |
| [NCT03675737](https://clinicaltrials.gov/study/NCT03675737) | Pembrolizumab (MK-3475) Plus Chemotherapy Versus Placebo Plus Chemotherapy in Participants Gastric or Gastroesophageal Junction (GEJ) Adenocarcinoma (… | Phase 3 | Completed | 1579 | Seoul National University Hospital ( Site 2803) · Severance Hospital Yonsei University Health System ( Site 2800) · Asan Medical Center ( Site 2802) 외 1곳 | 2018-11-08 – 2025-03-03 |
| [NCT03711032](https://clinicaltrials.gov/study/NCT03711032) | Efficacy and Safety of Pembrolizumab (MK-3475) in Combination With Bacillus Calmette-Guerin (BCG) in High-Risk Non-Muscle Invasive Bladder Cancer (HR… | Phase 3 | Active Not Recruiting | 1397 | Asan Medical Center ( Site 0804) · Korea University Anam Hospital ( Site 0801) · Seoul National University Hospital ( Site 0802) 외 1곳 | 2018-12-24 – 2034-11-20 |
| [NCT03740165](https://clinicaltrials.gov/study/NCT03740165) | Study of Chemotherapy With Pembrolizumab (MK-3475) Followed by Maintenance With Olaparib (MK-7339) for the First-Line Treatment of Women With BRCA Non… | Phase 3 | Completed | 1367 | Seoul National University Bundang Hospital ( Site 2404) · Seoul National University Hospital ( Site 2403) · Severance Hospital Yonsei University Health System ( Site 2400) 외 2곳 | 2018-12-18 – 2026-06-16 |
| [NCT06312176](https://clinicaltrials.gov/study/NCT06312176) | A Study of Sacituzumab Tirumotecan (MK-2870) as a Single Agent and in Combination With Pembrolizumab (MK-3475) Versus Treatment of Physician's Choice… | Phase 3 | Active Not Recruiting | 1320 | Seoul National University Hospital-Internal Medicine ( Site 2353) · Severance Hospital, Yonsei University Health System-Medical oncology ( Site 2350) · Asan Medical Center-Department of Oncology ( Site 2352) 외 1곳 | 2024-04-14 – 2032-06-11 |
| [NCT04738487](https://clinicaltrials.gov/study/NCT04738487) | Coformulation of Pembrolizumab/Vibostolimab (MK-7684A) Versus Pembrolizumab (MK-3475) Monotherapy for Programmed Cell Death 1 Ligand 1 (PD-L1) Positiv… | Phase 3 | Terminated | 1264 | National Cancer Center-Lung Cancer Center ( Site 1407) · Seoul National University Bundang Hospital ( Site 1403) · The Catholic University Of Korea St. Vincent's Hospital-Medical Oncology ( Site 1405) 외 7곳 | 2021-04-07 – 2026-01-27 |
| [NCT04191096](https://clinicaltrials.gov/study/NCT04191096) | Efficacy and Safety of Pembrolizumab (MK-3475) Plus Enzalutamide Plus Androgen Deprivation Therapy (ADT) Versus Placebo Plus Enzalutamide Plus ADT in… | Phase 3 | Terminated | 1251 | Chonnam National University Hwasun Hospital ( Site 0406) · National Cancer Center ( Site 0400) · Seoul National University Bundang Hospital ( Site 0401) 외 4곳 | 2020-02-12 – 2026-04-08 |
| [NCT03834493](https://clinicaltrials.gov/study/NCT03834493) | Study of Pembrolizumab (MK-3475) Plus Enzalutamide Versus Placebo Plus Enzalutamide in Participants With Metastatic Castration-resistant Prostate Canc… | Phase 3 | Terminated | 1244 | National Cancer Center ( Site 0174) · Seoul National University Bundang Hospital ( Site 0175) · Asan Medical Center ( Site 0176) 외 2곳 | 2019-07-28 – 2026-06-08 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 200건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-pembrolizumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201501487 | 키트루다주(펨브롤리주맙,유전자재조합) | 투명하거나 약간 유백광의, 무색 또는 옅은 노란색의 액체가 무색투명한 바… | 한국엠에스디(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201501487/EE) | 유효 |

위 표는 허가 2건 중 1건입니다.

<!-- licenses:end -->

제조사는 한국엠에스디(주)이며, 단일제입니다(허가 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261201s-pembrolizumab-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “제조사는 한국엠에스디(주)이며, 단일제로 유효 상태입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-pembrolizumab-1 -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 면역치료 (PD-1 억제 항체) |

골수억제, 구토 유발성, 모니터링 항목, 취급 방호에 관한 세부 자료는 확보되지 않았습니다. 허가사항의 경고 및 주의사항을 참조하세요.

<!-- review:begin kr-lf-20261225-pembrolizumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pembrolizumab의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M261748]펨브롤리주맙 | 1 |
| 주성분 (MFDS 원문) | 펨브롤리주맙 | 1 |
| 업체 | 한국엠에스디(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pembrolizumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 12건이 확인되었습니다.
  - **Major (3건)**: 레날리도마이드, 포말리도마이드, 탈리도마이드
  - **Moderate (9건)**: 코르티코스테로이드 계열. 하이드로코르티손, 트리암시놀론, 덱사메타손, 베타메타손, 부데소니드, 프레드니솔론, 프레드니손, 메틸프레드니솔론, 데플라자코트

## 결론 및 다음 단계

**결정: Hold**

**사유:**
치은 섬유종증에 대한 임상시험과 문헌이 없고 기전상 연결고리도 확인되지 않아, 높은 예측 점수만으로는 근거가 부족합니다. 양성 섬유성 질환에 면역 활성화 약물을 쓰는 데에는 안전성 측면의 부담도 있습니다.

**진행하려면 필요한 것:**
- 치은 섬유종증 병태생리에서 PD-1/PD-L1 경로의 역할을 보여주는 전임상 또는 기전 연구
- 허가증 원문에서 확인한 경고, 금기, 주의사항 등 안전성 정보
- 이 약물의 재창출 후보로서는 같은 예측 목록 중 폐문부 폐암처럼 기존 폐암 적응증과 생물학적으로 연관된 질환을 우선 검토하는 편이 합리적입니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „단일제로 유효 상태“ → 단일제 + 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

