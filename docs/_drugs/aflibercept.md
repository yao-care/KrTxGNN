---
layout: default
title: Aflibercept
parent: 모델 예측만 (L5)
nav_order: 28
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-25
monitor_inn: "Aflibercept"
predicted_indications: ["esotropia"]
description: "Aflibercept: 예측 신규 적응증 내사시 (esotropia) (근거 수준 L5). 기존 적응증: 1. 신생혈관성 (습성) 연령 관련 황반변성의 치료 2. 망막정맥폐쇄성 황반부종에 의한 시력 손상의…"
---

# Aflibercept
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

## Aflibercept: 내사시 (esotropia)
{: .text-alpha }

## 한 문장 요약

Aflibercept는 VEGF-A, VEGF-B, PlGF를 차단하는 VEGF 트랩 계열 약물로, 한국에서는 주사제로 허가되어 시판 중입니다.
TxGNN 모델은 **내사시(Esotropia)**에 효과가 있을 수 있다고 예측하지만, 현재 이 예측을 직접 뒷받침하는 **임상시험은 0건**, **문헌도 0건**입니다.
즉, 이 예측은 모델 점수에만 의존하는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 신생혈관성 (습성) 연령 관련 황반변성의 치료 2. 망막정맥폐쇄성 황반부종에 의한 시력 손상의 치료(망막중심정맥폐쇄 또는 망막분지정맥폐쇄) 3. 당뇨병성 황반부종에 의한 시력 손상의 치료 4. 병적근시로 인한 맥락막 신생혈관 형성에 따른 시력 손상의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500560/EE)) |
| 예측 신규 적응증 | 내사시 (esotropia) |
| TxGNN 예측 점수 | 0.9938 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 12건 / 전체 12건) |
| 허가증 수 | 12건 (유효 12건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 Aflibercept는 VEGF-A, VEGF-B, PlGF에 결합하는 VEGF 트랩이며, 한국에서는 안구 내 주사제 등 여러 제형의 주사제로 허가되어 있습니다.

내사시는 안구 운동(사시) 질환으로, VEGF에 의해 유발되는 병리가 확립되어 있지 않습니다. 따라서 높은 TxGNN 점수(0.9938)는 생물학적 근거라기보다, Aflibercept로 치료하는 다른 안과 질환과의 네트워크상 근접성을 반영한 것으로 보입니다.

그 외 상위 10개 예측(식도 정맥류, 정맥류, 일부 종양 등)도 대부분 직접적인 임상 근거가 없습니다. 식도 정맥류는 이론상 VEGF 관련 혈관신생 근거가 있으나, 전신 VEGF 억제는 출혈 위험이 있어 출혈성 상태에서는 안전성 우려가 큽니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-aflibercept-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Aflibercept을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02120950](https://clinicaltrials.gov/study/NCT02120950) | Aflibercept in Polypoidal Choroidal Vasculopathy | Phase 4 | Completed | 333 | Seongnam-si · Seoul | 2014-05-29 – 2017-07-07 |
| [NCT04810585](https://clinicaltrials.gov/study/NCT04810585) | Plasma Biomarker for Aflibercept in Advanced Colorectal Cancer | Phase 4 | Unknown | 153 | Yonsei University | 2020-04-20 – 2025-10 |
| [NCT03405376](https://clinicaltrials.gov/study/NCT03405376) | Prospective Trial of Treat and Extend Aflibercept for Macular Edema Secondary to Branch Retinal Vein Occlusion | Phase 4 | Unknown | 49 | Min Sagong · Dong-A University Hospital · Maryknoll Medical Center 외 2곳 | 2018-01-25 – 2020-09-30 |
| [NCT01950741](https://clinicaltrials.gov/study/NCT01950741) | Effect of Intravitreal VEGF-Trap Eye on Polypoidal Choroidal Vasculopathy | Phase 4 | Completed | 48 | Busan Paik Hospital · Haeundae Paik Hospital · Gospel Hospital 외 5곳 | 2013-09 – 2015-08 |
| [NCT02788877](https://clinicaltrials.gov/study/NCT02788877) | Treat-and-extend Regimen of Aflibercept in Diabetic Macular Edema (VIBIM Study) | Phase 4 | Unknown | 48 | Gyeongsang National University Hospital · Gospel Hospital · Pusan National University Hospital 외 5곳 | 2016-04-10 – 2019-12 |
| [NCT02072408](https://clinicaltrials.gov/study/NCT02072408) | Efficacy and Safety of Intravitreal Vascular Endothelial Growth Factor Trap-eye in Patients With Polyploidal Choroidal Vasculopathy | Phase 4 | Completed | 46 | Seoul National University Bundang Hospital · Konyang University Kim's Eye Hospital · Samsung Medical Center | 2014-02 – 2017-11-02 |
| [NCT06683950](https://clinicaltrials.gov/study/NCT06683950) | Switching to Aflibercept 8mg in Patients Showing Limited Response to Previous Treatment | Phase 4 | Completed | 35 | Kim's Eye Hospital | 2024-10-21 – 2026-07-14 |
| [NCT04655482](https://clinicaltrials.gov/study/NCT04655482) | Treat-and-extend Using Aflibercept for Type 3 Neovascularization | Phase 4 | Unknown | 30 | Jae Hui Kim | 2021-02-01 – 2024-08-20 |
| [NCT05662410](https://clinicaltrials.gov/study/NCT05662410) | Choroidal Morphology Changes After Aflibercept Therapy in Pachychoroid Neovasculopathy | Phase 4 | Completed | 30 | Jae Hui Kim | 2022-12-26 – 2024-05-26 |
| [NCT03169660](https://clinicaltrials.gov/study/NCT03169660) | Intravitreal Aflibercept for Submacular Hemorrhage | Phase 4 | Completed | 29 | Kim's Eye Hospital | 2015-12 – 2019-01-20 |
| [NCT03780361](https://clinicaltrials.gov/study/NCT03780361) | Changes in Inflammatory Biomarkers Including Soluble CD14 and Hyperreflective Foci in DME Patients Treated With Aflibercept (FORESIGHT) | Phase 4 | Completed | 23 | Konkuk medical center | 2019-05-17 – 2024-02-01 |
| [NCT06330220](https://clinicaltrials.gov/study/NCT06330220) | Visual Function Change in Wet Age-related Macular Degeneration Patients With Better Baseline Visual Acuity | Phase 4 | Completed | 12 | Seoul National University Hospital | 2021-02-10 – 2022-02-28 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 40건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-aflibercept-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202500560 | 아필리부프리필드시린지(애플리버셉트) | 무색 내지 연한 황색의 투명한 프리필드시린지에 든 주사제 | 삼성바이오에피스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500560/EE) | 유효 |
| 201306324 | 아일리아주사(애플리버셉트) | 무색~연한 황색의 투명한 액이 무색투명한 유리 바이알에 든 주사제 | 바이엘코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306324/EE) | 유효 |
| 202400753 | 아일리아주8밀리그램(애플리버셉트) | 무색-연한 노란색의 투명-약간 유백색 액이 무색투명한 유리 바이알에 든… | 바이엘코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202400753/EE) | 유효 |
| 202400392 | 아필리부주40밀리그램/밀리리터(애플리버셉트) | 무색 내지 연한 황색의 투명한 바이알에 든 주사제 | 삼성바이오에피스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202400392/EE) | 유효 |
| 202502500 | 비젠프리주사(애플리버셉트) | 무색 또는 약담황색의 투명 또는 약탁도의 액이 무색투명한 바이알에 든 주… | 삼천당제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502500/EE) | 유효 |

위 표는 허가 12건 중 5건입니다.

<!-- licenses:end -->

이 외에도 유효 허가가 더 있습니다(허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261124c-aflibercept-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “이 외에도 총 11건의 유효 허가가 있으며, 모두 단일 성분 제제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-aflibercept-1 -->

<!-- review:begin kr-lf-20261225-aflibercept-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Aflibercept의 자료에는 허가 12건이 있고, 그중 12건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M256584]애플리버셉트 | 11 |
| 주성분 (MFDS 원문) | 애플리버셉트 | 1 |
| 업체 | 바이엘코리아(주) | 4 |
| 업체 | 삼성바이오에피스(주) | 2 |
| 업체 | 삼천당제약(주) | 2 |
| 업체 | (주)셀트리온 | 2 |
| 업체 | (주)사노피-아벤티스코리아 | 1 |
| 업체 | 그 밖에 1종 | 1 |
| 제형 구성 | 단일제 | 12 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 12건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-aflibercept-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 78건이 확인되었습니다. 주요(Major) 등급 예로는 Deferiprone, Samarium (153Sm) lexidronam, Adalimumab, Baricitinib, Certolizumab pegol, Cladribine, Clozapine이 있습니다. 중등도(Moderate) 등급 예로는 Roflumilast, Chloramphenicol, Zidovudine, Azathioprine, Anakinra 등이 있습니다.

경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
내사시에 대한 임상시험과 문헌이 없고 VEGF 억제와의 기전적 연결도 불분명하여, 근거 수준은 L5(모델 예측만 존재)입니다. 현 단계에서 개발을 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보: 안전성 검토를 진행하기 위한 필수 선행 자료
- 상세 작용 기전(MOA) 데이터 확보
- 내사시와 VEGF 경로의 연관성을 보여주는 전임상 또는 기전 연구

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 단일·복합 표기: “이 외에도 총 11건의 유효 허가가 있으며, 모두 단일 성분 제제입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 12건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

