---
layout: default
title: Ivosidenib
parent: 모델 예측만 (L5)
nav_order: 446
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "IVOSIDENIB"
predicted_indications: ["bulbar polio"]
description: "Ivosidenib: 예측 신규 적응증 Bulbar polio (근거 수준 L5). 기존 적응증: 1. IDH1 변이 양성인 급성 골수성 백혈병을 새롭게 진단받은, 만 75세 이상 또는 집중유도 화학요법에…"
---

# Ivosidenib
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

## Ivosidenib: Bulbar polio
{: .text-alpha }

## 한 문장 요약

Ivosidenib은 변이형 IDH1(isocitrate dehydrogenase 1) 억제제로, 한국 허가 자료의 제품은 단일제입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 첫 번째 예측으로 **구마비 소아마비(bulbar polio)**를 제시했지만, 이는 기전상 근거가 없는 모델 산출물로 보입니다. 이 보고서에서는 기전상 가장 타당한 **방사선 관련 급성 골수성 백혈병 및 골수이형성증후군**을 중심으로 평가합니다.
세 가지 예측 모두 현재 **임상시험 0건**, **문헌 0편**으로, 모델 예측 수준(L5)에 머물러 있습니다.

<!-- review:begin kr-lic-20261201s-ivosidenib-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Ivosidenib은 변이형 IDH1(isocitrate dehydrogenase 1) 억제제로, 한국에서 단일제로 허가되어 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-ivosidenib-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. IDH1 변이 양성인 급성 골수성 백혈병을 새롭게 진단받은, 만 75세 이상 또는 집중유도 화학요법에 적합하지 않는 동반질환이 있는 성인 환자에서의 아자시티딘과 병용요법 2. IDH1 변이 양성인 이전 치료 경험이 있는 국소 진행성 또는 전이성 담관암 성인 환자에서의 단독요법 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401253/EE)) |
| 예측 신규 적응증 | Bulbar polio |
| TxGNN 예측 점수 | 0.9931 |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | 구마비 소아마비: Hold / 방사선·알킬화제 관련 AML/MDS: Hold (추가 연구 질문으로 유지) |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 ivosidenib은 변이형 IDH1을 억제하여 종양대사산물인 2-하이드록시글루타레이트(2-HG)를 낮추고, IDH1 변이 악성종양에서 분화 차단을 해제하는 약물입니다.

**구마비 소아마비**는 폴리오바이러스가 운동신경세포를 감염시키는 질환입니다. IDH1과 관련된 병리나 ivosidenib의 항바이러스 활성은 보고된 바 없어, 기전상 연결고리가 확인되지 않습니다. 0.9931이라는 높은 점수는 TxGNN 모델(딥러닝)이 산출한 값으로, 모델이 관련 질환 간에 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다. 임상시험이나 문헌의 뒷받침이 없으므로 모델 아티팩트일 가능성이 높고, 근거로 취급해서는 안 됩니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-ivosidenib-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ivosidenib을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05876754](https://clinicaltrials.gov/study/NCT05876754) | An Early Access Study of Ivosidenib in Patients With a Pretreated Locally Advanced or Metastatic Cholangiocarcinoma | Phase 3 | Active Not Recruiting | 299 | CHA Bundang Medical Center · Asan Medical Center · Samsung Medical Center 외 2곳 | 2023-05-03 – 2027-12-01 |
| [NCT02989857](https://clinicaltrials.gov/study/NCT02989857) | Study of AG-120 in Previously Treated Advanced Cholangiocarcinoma With IDH1 Mutations (ClarIDHy) | Phase 3 | Completed | 187 | Seoul National University Hospital · Yonsei University Severance Hospital · Asan Medical Center 외 3곳 | 2017-02-20 – 2021-05-17 |
| [NCT06127407](https://clinicaltrials.gov/study/NCT06127407) | Ivosidenib in Participants With Locally Advanced or Metastatic Conventional Chondrosarcoma Untreated or Previously Treated With 1 or 2 Systemic Treatm… | Phase 3 | Recruiting | 156 | Seoul National University Hospital · Severance Hospital · Asan Medical Center 외 1곳 | 2024-07-09 – 2030-11-26 |
| [NCT03173248](https://clinicaltrials.gov/study/NCT03173248) | Study of AG-120 (Ivosidenib) vs. Placebo in Combination With Azacitidine in Participants With Previously Untreated Acute Myeloid Leukemia With an IDH1… | Phase 3 | Active Not Recruiting | 146 | National Cancer Center · Ajou University Hospital · Pusan National University Hospital 외 2곳 | 2017-06-26 – 2027-06-30 |
| [NCT03498521](https://clinicaltrials.gov/study/NCT03498521) | A Phase II Randomized Study Comparing the Efficacy and Safety of Targeted Therapy or Cancer Immunotherapy Versus Platinum-Based Chemotherapy in Patien… | Phase 2 | Completed | 529 | Seoul National University Hospital · Asan Medical Center · Samsung Medical Center 외 1곳 | 2018-07-10 – 2024-11-07 |
| [NCT06501625](https://clinicaltrials.gov/study/NCT06501625) | Ivosidenib Plus Durvalumab and Gemcitabine/Cisplatin as First-Line Therapy in Participants With Locally Advanced or Metastatic Cholangiocarcinoma With… | Phase 1/2 | Active Not Recruiting | 55 | Cha Bundang Medical Center · Seoul National University Bundang Hospital · Asan Medical Center 외 4곳 | 2024-12-16 – 2027-09-13 |
| [NCT07006688](https://clinicaltrials.gov/study/NCT07006688) | A Study of an IDH1m Inhibitor in Participants With IDH1-Mutated Malignancies and Hepatic or Renal Impairment | Phase 1 | Recruiting | 30 | Seoul National University Bundang Hospital · Seoul National University Hospital · Severence Hospital, Yonsei University Health Systems 외 1곳 | 2026-01-14 – 2028-08-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 7건이 확인되었고 그중 7건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ivosidenib-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202401253 | 팁소보정(이보시데닙) | 한면에는 “IVO”, 다른 면에는 “250”이 음각되어 있는 파란색 타원… | 한국세르비에(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401253/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (변이형 IDH1 억제제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 (일반적으로 CBC, 간기능, 전해질 확인) |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-ivosidenib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ivosidenib의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M284687]이보시데닙 | 1 |
| 업체 | 한국세르비에(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ivosidenib-1 -->

## 안전성 고려사항

- **약물 상호작용**: 데이터에서 총 100건의 상호작용이 확인되었으며, 아래는 일부입니다.
  - **Major**: Aprepitant, Clarithromycin, Dolasetron, Palonosetron, Cisapride, Granisetron, Levofloxacin
  - **Moderate**: Famotidine, Loperamide, Bisacodyl, Picosulfuric acid, Polyethylene glycol, Saxagliptin, Eliglustat, Linagliptin, Sodium sulfate, Castor oil, Glycerin, Lactitol, Lactulose
  - 구토 억제제(5-HT3 길항제 등)와 일부 항생제에서 Major 등급이 나타나므로, 병용 시 확인이 필요합니다.

주요 경고와 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
세 가지 예측 모두 임상시험과 문헌이 없는 L5 수준입니다. 구마비 소아마비는 기전상 연결고리가 없어 모델 아티팩트로 판단되며, 방사선·알킬화제 관련 AML/MDS는 개연성이 있으나 특정 하위유형에 대한 직접 근거가 없어 연구 질문 단계에 머뭅니다.

**진행하려면 필요한 것:**
- 한국 허가사항(허가증 PDF)의 적응증, 경고, 금기 확인 (현재 안전성 심사 진행의 차단 요인)
- DrugBank 등에서 상세 작용 기전(MOA) 데이터 보충
- 치료 관련 골수성 신생물의 IDH1 변이 하위군 데이터 검토
- IDH1 변이 확인 환자에 한정한 근거 확보 (원인이 아닌 변이 상태 기준)
- 구마비 소아마비 예측은 추가 검토 없이 제외 권장

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „허가되어 시판 중“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 7건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

