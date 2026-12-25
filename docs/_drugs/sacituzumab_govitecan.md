---
layout: default
title: Sacituzumab Govitecan
parent: 모델 예측만 (L5)
nav_order: 678
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Sacituzumab Govitecan: 예측 신규 적응증 약인성 골다공증 (drug-induced osteoporosis) (근거 수준 L5). 기존 적응증: 이전에 두 번 이상의 전신치료를 받은 적이 있고, 그 중 적어도 한 번은 전이성 질환에서 치료를 받은…"
monitor_inn: "Sacituzumab govitecan"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "diabetic cataract"]
---

# Sacituzumab Govitecan
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Sacituzumab govitecan: 허가 적응증에서 약인성 골다공증으로
{: .text-alpha }

## 한 문장 요약

Sacituzumab govitecan(국내 제품명 트로델비주)은 Trop-2를 표적으로 하는 항체-약물 접합체(ADC)입니다(한국의 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **약인성 골다공증(drug-induced osteoporosis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건**, **문헌은 0편**입니다.
따라서 이 예측은 모델 계산에만 근거한 가설 단계입니다.

<!-- review:begin kr-lic-20261201s-sacituzumab_govitecan-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Sacituzumab govitecan(국내 제품명 트로델비주)은 Trop-2를 표적으로 하는 항체-약물 접합체(ADC)로, 한국에서 허가를 받아 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-sacituzumab_govitecan-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이전에 두 번 이상의 전신치료를 받은 적이 있고, 그 중 적어도 한 번은 전이성 질환에서 치료를 받은, 절제 불가능한 국소진행성 또는 전이성 삼중음성유방암 (mTNBC) 성인 환자의 치료 절제 불가능한 또는 전이성인 호르몬수용체 (HR) 양성 및 인간 표피성장인자수용체2 (HER2)… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202301485/EE)) |
| 예측 신규 적응증 | 약인성 골다공증 (drug-induced osteoporosis) |
| TxGNN 예측 점수 | 0.9978 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Sacituzumab Govitecan 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “사시투주맙 고비테칸-hziy는 Trop-2를 표적으로 하는 항체-약물 접합체이다. 사시투주맙은 Trop-2를 인식하는 인간화 항체이다. 저분자 화합물인 SN-38은 토포이소머라제 I 억제제로, 링커에 의해 항체에 공유 결합되어 있다.” 영어 원문: "Sacituzumab govitecan-hziy is a Trop-2-directed antibody-drug conjugate. Sacituzumab is a humanized antibody that recognizes Trop-2. The small molecule, SN-38, is a topoisomerase I inhibitor, which is covalently attached to the antibody by a linker." ([DailyMed: Trodelvy (sacituzumab govitecan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=57a597d2-03f0-472e-b148-016d7169169d), 버전 2026-06-24; 확인일 2026-11-19). 알려진 정보에 따르면, Sacituzumab govitecan은 Trop-2 표적 항체에 토포이소머라제 I 억제제인 SN-38을 연결한 ADC이며, 세포독성 약물을 종양 세포에 전달하는 방식으로 작동합니다.

이 기전과 뼈 대사 사이에서 뚜렷한 연결고리는 확인되지 않습니다. 오히려 세포독성 항암화학요법은 골 소실과 관련되는 경우가 더 흔하며, 골다공증을 치료한다는 근거는 없습니다. TxGNN 점수(0.9978)는 TxGNN 모델(딥러닝)이 산출한 값으로, 모델이 학습한 관련 질환 간 유사성을 반영할 수 있을 뿐 생물학적 근거는 아니며, 이를 뒷받침하는 임상 또는 문헌 근거도 없습니다.

참고로 예측 순위 상위 10개 중에는 당뇨망막병증(중증 비증식성 포함)과 당뇨병성 백내장이 포함되어 있습니다. 이들은 점수가 동일하거나 거의 같아, 독립적인 근거가 아니라 모델이 학습한 유사 질환 간 유사성의 영향일 가능성이 큽니다. 세포독성 ADC가 이런 만성 비종양성 안과 질환에 적합하다고 볼 근거도 없습니다.

<!-- review:begin kr-lt-20261225-sacituzumab_govitecan-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Sacituzumab Govitecan을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05633654](https://clinicaltrials.gov/study/NCT05633654) | Study of Sacituzumab Govitecan-hziy and Pembrolizumab Versus Treatment of Physician's Choice in Patients With Triple Negative Breast Cancer Who Have R… | Phase 3 | Recruiting | 1514 | Soonchunhyang University Cheonan Hospital · Kyungpook National University Chilgok Hospital · Seoul National University Bundang Hospital 외 7곳 | 2022-12-12 – 2031-08 |
| [NCT04527991](https://clinicaltrials.gov/study/NCT04527991) | Study of Sacituzumab Govitecan Versus Physician's Choice of Treatment in Participants With Urothelial Cancer That Cannot Be Removed or Has Spread | Phase 3 | Completed | 711 | Pusan National University Hospital · Chungbuk National University Hospital · Chungnam National University Hospital 외 10곳 | 2021-01-13 – 2025-07-04 |
| [NCT06801834](https://clinicaltrials.gov/study/NCT06801834) | Study of Sacituzumab Govitecan Versus Standard of Care in Participants With Previously Treated Extensive Stage Small Cell Lung Cancer | Phase 3 | Recruiting | 695 | Samsung Changwon Hospital · Chonnam National University Hwasun Hospital · Korea University Anam Hospital 외 9곳 | 2025-04-04 – 2029-10 |
| [NCT05840211](https://clinicaltrials.gov/study/NCT05840211) | Study of Sacituzumab Govitecan Versus Treatment of Physician's Choice in Patients With Hormone Receptor-positive/Human Epidermal Growth Factor Recepto… | Phase 3 | Active Not Recruiting | 654 | Samsung Medical Center · National Cancer Center · Kyungpook National University Chilgok Hospital 외 6곳 | 2023-05-08 – 2028-04 |
| [NCT06486441](https://clinicaltrials.gov/study/NCT06486441) | Study of Sacituzumab Govitecan Versus Treatment of Physician's Choice in Participants With Endometrial Cancer After Platinum-Based Chemotherapy and Im… | Phase 3 | Active Not Recruiting | 640 | Keimyung University Dongsan Medical Center · National Cancer Center - Korea · Seoul National University Hospital 외 3곳 | 2024-08-28 – 2029-06 |
| [NCT05382299](https://clinicaltrials.gov/study/NCT05382299) | Study of Sacituzumab Govitecan-hziy Versus Treatment of Physician's Choice in Patients With Previously Untreated Locally Advanced Inoperable or Metast… | Phase 3 | Active Not Recruiting | 623 | National Cancer Center · Seoul National University Bundang Hospital · Severance Hospital, Yonsei University Health System 외 5곳 | 2022-07-20 – 2028-07 |
| [NCT05609968](https://clinicaltrials.gov/study/NCT05609968) | Study of Pembrolizumab (MK-3475) Monotherapy Versus Sacituzumab Govitecan in Combination With Pembrolizumab for Participants With Metastatic Non-small… | Phase 3 | Active Not Recruiting | 614 | Chonnam National University Hwasun Hospital-Pulmonology ( Site 0061) · Pusan National University Yangsan Hospital ( Site 0060) · Chungnam national university hospital-Department of Internal Medicine ( Site 0063) 외 2곳 | 2023-02-06 – 2028-08-23 |
| [NCT05382286](https://clinicaltrials.gov/study/NCT05382286) | Study of Sacituzumab Govitecan-hziy and Pembrolizumab Versus Treatment of Physician's Choice and Pembrolizumab in Patients With Previously Untreated,… | Phase 3 | Active Not Recruiting | 443 | National Cancer Center - Korea · Seoul National University Bundang Hospital · Severance Hospital 외 5곳 | 2022-07-25 – 2027-02 |
| [NCT04639986](https://clinicaltrials.gov/study/NCT04639986) | Asian Study of Sacituzumab Govitecan (IMMU-132) in HR+/HER2- Metastatic Breast Cancer (MBC) | Phase 3 | Active Not Recruiting | 331 | Dong-A University Hospital · Seoul National University Bundang Hospital · Asan Medical Center 외 5곳 | 2020-11-23 – 2026-12 |
| [NCT03424005](https://clinicaltrials.gov/study/NCT03424005) | A Study Evaluating the Efficacy and Safety of Multiple Treatment Combinations in Patients With Metastatic or Locally Advanced Breast Cancer | Phase 1/2 | Recruiting | 1132 | National Cancer Center Clinical Trials Center / Center for Breast Cancer · Seoul National University Hospital · Severance Hospital 외 2곳 | 2018-03-30 – 2030-09-30 |
| [NCT03547973](https://clinicaltrials.gov/study/NCT03547973) | Study of Sacituzumab Govitecan in Participants With Urothelial Cancer That Cannot Be Removed or Has Spread | Phase 2 | Active Not Recruiting | 502 | Kyungpook National University Chilgok Hospital · Keimyung University Dongsan Hospital · National Cancer Center 외 11곳 | 2018-08-13 – 2030-04 |
| [NCT03337698](https://clinicaltrials.gov/study/NCT03337698) | A Study Of Multiple Immunotherapy-Based Treatment Combinations In Participants With Metastatic Non-Small Cell Lung Cancer (Morpheus- Non-Small Cell Lu… | Phase 1/2 | Terminated | 314 | Seoul National University Hospital · Severance Hospital, Yonsei University Health System · Korea University Guro Hospital 외 1곳 | 2017-12-27 – 2025-11-25 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 22건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-sacituzumab_govitecan-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202301485 | 트로델비주(사시투주맙고비테칸) | 미색에서 황색의 동결건조 분말이 충전된 무색 투명한 바이알의 주사제로서… | 길리어드사이언스코리아(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202301485/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 항체-약물 접합체 (토포이소머라제 I 억제제 SN-38 탑재) |
| 골수억제 위험 | 높음 (호중구감소증 등 골수억제 위험이 알려져 있음) |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | CBC(분류 포함) 등 혈액학적 검사, 간·신기능 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-sacituzumab_govitecan-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Sacituzumab Govitecan의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M280809]사시투주맙고비테칸 | 1 |
| 업체 | 길리어드사이언스코리아(유) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-sacituzumab_govitecan-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 보고서에 수집된 데이터에서 총 40건의 상호작용이 확인되었으며, 그중 일부를 아래에 정리합니다.
  - **주요(Major) 등급**: Deferiprone, Fostamatinib, Adalimumab, Apalutamide, Certolizumab pegol, Cladribine, Dacomitinib, Irinotecan, Leflunomide, Natalizumab, Nilotinib, Ozanimod
  - **중등도(Moderate) 등급**: Alefacept, Alemtuzumab, Anakinra, Canakinumab, Dimethyl fumarate, Lorlatinib, Ocrelizumab, Omacetaxine mepesuccinate
  - 이들 중 다수는 면역억제 또는 골수억제 약물이며, 병용 시 감염 및 혈구감소 위험이 커질 수 있습니다. 특히 같은 토포이소머라제 I 억제제 계열인 Irinotecan과의 병용은 주의가 필요합니다.

주요 경고와 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측된 신규 적응증(약인성 골다공증)에 대한 임상시험과 문헌이 전혀 없고, 근거 수준은 L5(모델 예측만 존재)입니다. 기전적 연결고리도 불분명하며 세포독성 ADC의 독성 프로파일이 비종양성 만성 질환에는 부적합해 보입니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 적응증) 전문 확보: 식약처 허가 문서를 내려받아 분석
- 상세한 작용 기전(MOA) 데이터 확보: DrugBank 조회
- 골 대사와의 기전적 연관성을 뒷받침하는 전임상 근거
- 비종양성 질환에서의 이익-위험 평가 (골수억제, 호중구감소증 등 독성 대비)
- 투여 경로 적합성 검토 (현재 정맥 투여 주사제만 확인됨)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Trodelvy (sacituzumab govitecan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=57a597d2-03f0-472e-b148-016d7169169d) |
| 2026-12-01 | „허가를 받아 시판 중“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

