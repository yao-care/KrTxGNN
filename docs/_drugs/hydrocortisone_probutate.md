---
layout: default
title: Hydrocortisone Probutate
parent: 모델 예측만 (L5)
nav_order: 404
evidence_level: L5
indication_count: 1
drugbank_id: DB14543
last_modified_at: 2026-11-24
description: "Hydrocortisone Probutate: 예측 신규 적응증 홍채 질환 (Iris Disease) (근거 수준 L5). 기존 적응증: 습진ㆍ피부염군(진행성 지장각피증, 여성안면흑피증, 만성단순태선, 방사선피부염, 광피부염을 포함)…"
monitor_inn: "HYDROCORTISONE PROBUTATE"
predicted_indications: ["iris disease"]
---

# Hydrocortisone Probutate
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

## Hydrocortisone Probutate: 피부 염증 질환에서 홍채 질환으로
{: .text-alpha }

## 한 문장 요약

Hydrocortisone Probutate는 국소용 코르티코스테roid로, 한국 허가 자료의 제품은 크림제입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **홍채 질환(Iris Disease)**에 효과가 있을 수 있다고 예측하지만,
현재 이를 지지하는 **임상시험은 0건**, **문헌도 0편**으로 모델 예측만 존재하는 단계입니다.

<!-- review:begin kr-lic-20261201s-hydrocortisone_probutate-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Hydrocortisone Probutate는 국소용 코르티코스테roid로, 한국에서 크림제로 시판되고 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-hydrocortisone_probutate-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 습진ㆍ피부염군(진행성 지장각피증, 여성안면흑피증, 만성단순태선, 방사선피부염, 광피부염을 포함), 건선,손ㆍ발바닥농포증, 양진군(구진두드러기를 포함), 벌레물린데, 편평홍색태선, 만성원판상홍반성루푸스 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500104/EE)) |
| 예측 신규 적응증 | 홍채 질환 (Iris Disease) |
| TxGNN 예측 점수 | 0.9913 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Hydrocortisone Probutate의 작용 기전(비공식 번역): “글루코코르티코이드 수용체 작용제”. 영어 원문: "Glucocorticoid receptor agonist" ([ChEMBL CHEMBL1200953 (hydrocortisone probutate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200953), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면, Hydrocortisone Probutate는 hydrocortisone 17-부티레이트 21-프로피오네이트 계열의 국소 코르티코스테로이드 에스테르로, 글루코코르티코이드 수용체를 활성화하여 항염증 및 면역억제 효과를 나타낼 것으로 추정됩니다.

코르티코스테로이드 계열은 홍채염, 홍채섬모체염(전방 포도막염)과 같은 염증성 홍채 질환에 일반적으로 사용되는 약물군입니다. 이것이 TxGNN의 높은 예측 점수(0.9913)를 설명할 수 있는 한 가지 이유로 보입니다.

다만 이 연결은 아직 가설 수준입니다. 이 약은 피부용으로 제형화되어 있으며, 안구용 제형, 안구 조직 투과성, 안전성(안압 상승, 백내장, 감염 위험 등)에 대한 근거가 없습니다. 투여 경로 적합성 역시 평가되지 않았습니다.

<!-- review:begin kr-lt-20261225-hydrocortisone_probutate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Hydrocortisone Probutate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06136650](https://clinicaltrials.gov/study/NCT06136650) | A Study of Opevesostat (MK-5684) Versus Alternative Next-generation Hormonal Agent (NHA) in Metastatic Castration-resistant Prostate Cancer (mCRPC) Po… | Phase 3 | Recruiting | 1314 | National Cancer Center-Center for Urologic Cancer ( Site 1254) · Seoul National University Bundang Hospital-Urology ( Site 1253) · Kyungpook National University Chilgok Hospital-Urology ( Site 1252) 외 3곳 | 2023-12-18 – 2030-12-02 |
| [NCT06136624](https://clinicaltrials.gov/study/NCT06136624) | Study of Opevesostat (MK-5684) Versus Alternative NHA in mCRPC (MK-5684-003) | Phase 3 | Recruiting | 1310 | Asan Medical Center-Oncology ( Site 1402) · Seoul National University Hospital-Oncology ( Site 1401) · Severance Hospital, Yonsei University Health System-Medical oncology ( Site 1404) 외 1곳 | 2023-12-31 – 2030-03-29 |
| [NCT00375713](https://clinicaltrials.gov/study/NCT00375713) | Randomized Phase III Study to Evaluate the Efficacy and Safety of Xyzal® (Levocetirizine) vs Zyrtec® (Cetirizine) in Subjects With Dermatitis and Ecze… | Phase 3 | Completed | 466 | Gyeunggi-do · Kyeonggi-Do · Seoul | 2005-10 – 2006-05 |
| [NCT00618501](https://clinicaltrials.gov/study/NCT00618501) | Imatinib Mesylate and Combination Chemotherapy With or Without a Donor Stem Cell Transplant in Treating Patients With Newly Diagnosed Acute Lymphoblas… | Phase 2 | Completed | 50 | Asan Medical Center - University of Ulsan College of Medicine | 2005-10 – 2009-01 |
| [NCT07387926](https://clinicaltrials.gov/study/NCT07387926) | Safety and Efficacy of Asciminib in Pediatrics and Young Adults With Relapse/Refractory (r/r) Philadelphia Positive (Ph+) or ABL-class Ph-like Acute L… | Phase 1/2 | Recruiting | 50 | Novartis Investigative Site | 2026-07-05 – 2036-05-30 |
| [NCT02303821](https://clinicaltrials.gov/study/NCT02303821) | Study of Carfilzomib in Combination With Induction Chemotherapy in Children With Relapsed or Refractory Acute Lymphoblastic Leukemia | Phase 1 | Completed | 141 | Seoul National University Hospital · Asan Medical Center · Samsung Medical Center 외 1곳 | 2015-02-16 – 2024-06-28 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 6건이 확인되었고 그중 6건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-hydrocortisone_probutate-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198500104 | 반델크림(히드로코르티손프로부테이트 ) | 약간 특이한 냄새가 있는 백색의 균질한 크림 | (주)유유제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500104/EE) | 유효 |

<!-- licenses:end -->

- 제조사: (주)유유제약
- 허가 상태: 빠른 개요와 위 표 참조

<!-- review:begin kr-lic-20261124c-hydrocortisone_probutate-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “허가 유형: 단일제, 유효 상태” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-hydrocortisone_probutate-1 -->

<!-- review:begin kr-lf-20261225-hydrocortisone_probutate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Hydrocortisone Probutate의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M261154]히드로코르티손프로부테이트 | 1 |
| 업체 | (주)유유제약 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-hydrocortisone_probutate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
홍채 질환에 대한 임상시험과 문헌 근거가 전혀 없고 모델 예측(L5)에만 의존하고 있습니다. 또한 이 약은 피부용 크림제여서 안구 적용 가능성과 안전성이 확인되지 않았습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고, 금기, 기존 적응증 본문 확보
- 작용 기전(MOA) 데이터 보완
- 안구 투과성 및 안구 안전성(안압 상승, 백내장, 감염 위험) 전임상·문헌 근거
- 안과용 제형 또는 투여 경로의 실현 가능성 평가
- 염증성 홍채 질환(홍채염, 전방 포도막염)에서 국소 코르티코스테로이드의 기존 근거 검토 및 임상 관련성 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL1200953 (hydrocortisone probutate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200953) |
| 2026-11-24 | 단일·복합 표기: “- 허가 유형: 단일제, 유효 상태” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | „크림제로 시판“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 6건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

