---
layout: default
title: Canakinumab
parent: 모델 예측만 (L5)
nav_order: 175
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Canakinumab: 예측 신규 적응증 간 경색 (Hepatic Infarction) (근거 수준 L5). 기존 적응증: 1. 소아 (만 2세 이상) 및 성인에서의 크리오피린 관련 주기적 증후군…"
monitor_inn: "CANAKINUMAB"
predicted_indications: ["hepatic infarction", "hepatic veno-occlusive disease", "peliosis hepatis", "syndrome with combined immunodeficiency", "periodic fever-infantile enterocolitis-autoinflammatory syndrome", "extracutaneous mastocytoma", "Blau syndrome", "monosomy X", "liver angiosarcoma"]
---

# Canakinumab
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

## Canakinumab: 크리오피린 관련 주기열 증후군(CAPS)에서 간 경색(Hepatic Infarction)으로
{: .text-alpha }

## 한 문장 요약

Canakinumab은 인터루킨-1β(IL-1β)를 표적으로 하는 단클론항체이며, 한국 허가 자료의 제품명은 일라리스주사액입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 이 보고서를 위해 수집한 문헌에서는 CAPS 같은 자가염증 질환이 허가 적응증으로 언급됩니다.
TxGNN 모델은 **간 경색(hepatic infarction)**에 효과가 있을 수 있다고 가장 높은 순위로 예측했지만, 현재 이를 직접 지지하는 **임상시험은 0건**, **문헌도 0건**입니다. 따라서 모델 예측만 있는 단계입니다.

<!-- review:begin kr-lic-20261201s-canakinumab-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Canakinumab은 인터루킨-1β(IL-1β)를 표적으로 하는 단클론항체이며, 한국에서는 일라리스주사액으로 허가되어 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-canakinumab-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 소아 (만 2세 이상) 및 성인에서의 크리오피린 관련 주기적 증후군 (Cryopyrin-Associated PeriodicSyndroms, CAPS)의 치료 •가족성 한냉 자가염증성 증후군 (Familial Cold Autoinflammatory Syndrom, FCAS)/… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201803269/EE)) |
| 예측 신규 적응증 | 간 경색 (Hepatic Infarction) |
| TxGNN 예측 점수 | 0.9986 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Canakinumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “카나키누맙은 IgG1/κ 동종형의 인간 항-인간 IL-1β 단일클론항체이다. 카나키누맙은 인간 IL-1β에 결합하여 IL-1 수용체와의 상호작용을 차단함으로써 그 활성을 중화하지만, IL-1α 또는 IL-1 수용체 길항제(IL-1ra)에는 결합하지 않는다.” 영어 원문: "Canakinumab is a human monoclonal anti-human IL-1β antibody of the IgG1/κ isotype. Canakinumab binds to human IL-1β and neutralizes its activity by blocking its interaction with IL-1 receptors, but it does not bind IL-1α or IL-1 receptor antagonist (IL-1ra)." ([DailyMed: Ilaris (canakinumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7d271f3b-e4f9-4d80-8dcf-28d49123f80e), 버전 2026-06-08; 확인일 2026-11-19). 다만 Canakinumab은 IL-1β를 중화하는 항체로 알려져 있어, 이론상 허혈과 관련된 염증 반응을 조절할 가능성은 있습니다.

그러나 간 경색에 대해 IL-1β 차단이 효과가 있다는 직접적인 근거나 데이터는 없습니다. 기존 적응증인 자가염증 질환과 간 경색은 병태생리가 크게 달라, 기전상 연관성도 약합니다. 이 예측 점수는 TxGNN 모델(딥러닝)의 출력이며, 관련 질환 간에 모델이 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다.

<!-- review:begin kr-lf-20261225-canakinumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Canakinumab의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M263335]카나키누맙 | 1 |
| 업체 | 한국노바티스(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-canakinumab-1 -->

## 안전성 고려사항

**약물 상호작용**: 수집된 데이터에서 총 100건의 상호작용이 확인되었습니다. 주요 항목은 다음과 같습니다.

- **중등도**
  - 코르티코스테로이드: hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide, prednisolone, prednisone
  - 스타틴: simvastatin
  - 항응고제: warfarin, apixaban, rivaroxaban, dicoumarol
  - 방사성의약품·항체: ibritumomab tiuxetan, iobenguane(I-131), tositumomab 계열
- **경미**: 아연 제제(zinc acetate, gluconate, sulfate)

경고 및 금기 사항은 허가사항을 참조하세요.

<!-- review:begin kr-lt-20261225-canakinumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Canakinumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01327846](https://clinicaltrials.gov/study/NCT01327846) | Cardiovascular Risk Reduction Study (Reduction in Recurrent Major CV Disease Events) | Phase 3 | Completed | 10066 | Novartis Investigative Site | 2011-04-11 – 2019-04-14 |
| [NCT03447769](https://clinicaltrials.gov/study/NCT03447769) | Brief Title: Study of Efficacy and Safety of Canakinumab as Adjuvant Therapy in Adult Subjects With Stages AJCC/UICC v. 8 II-IIIA and IIIB (T>5cm N2)… | Phase 3 | Terminated | 1382 | Novartis Investigative Site | 2018-03-16 – 2023-02-07 |
| [NCT03631199](https://clinicaltrials.gov/study/NCT03631199) | Study of Efficacy and Safety of Pembrolizumab Plus Platinum-based Doublet Chemotherapy With or Without Canakinumab in Previously Untreated Locally Adv… | Phase 3 | Terminated | 673 | Novartis Investigative Site | 2018-12-21 – 2026-01-26 |
| [NCT00900146](https://clinicaltrials.gov/study/NCT00900146) | Dose Finding, Safety and Efficacy of Monthly Subcutaneous Canakinumab Administration in Metformin Monotherapy Treated Type 2 Diabetic Patients | Phase 2/3 | Terminated | 556 | Novartis Investigative Site | 2009-04 – 2010-11 |
| [NCT03626545](https://clinicaltrials.gov/study/NCT03626545) | Phase III Study Evaluating Efficacy and Safety of Canakinumab in Combination With Docetaxel in Adult Subjects With Non-small Cell Lung Cancers as a Se… | Phase 3 | Terminated | 245 | Novartis Investigative Site | 2019-01-23 – 2021-12-20 |
| [NCT03064854](https://clinicaltrials.gov/study/NCT03064854) | PDR001 in Combination With Platinum-doublet Chemotherapy and Other Immunology Agents in PD-L1 Unselected, Metastatic NSCLC Patients | Phase 1 | Terminated | 111 | Novartis Investigative Site | 2017-05-24 – 2021-07-28 |
| [NCT04810611](https://clinicaltrials.gov/study/NCT04810611) | Phase Ib Study of Select Drug Combinations in Patients With Lower Risk MDS | Phase 1 | Terminated | 33 | Novartis Investigative Site | 2021-06-18 – 2024-04-19 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 7건이 확인되었고 그중 7건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-canakinumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201803269 | 일라리스주사액(카나키누맙,유전자재조합) | 무색 내지 약간 갈색을 띠는 노란색에 투명 내지 유백색의 액이 무색투명한… | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201803269/EE) | 유효 |

<!-- licenses:end -->

## 참고: 근거가 있는 다른 예측 적응증

1순위 예측은 근거가 없지만, 같은 모델이 예측한 다른 적응증 중에는 근거가 확인된 것이 있습니다.

| 예측 적응증 | 순위 | 근거 수준 | 요약 | 권장 |
|-----------|-----|---------|------|-----|
| 가족성 지중해열 (FMF) | 6 | L1 | 완료된 Phase 3 시험 3건(NCT00991146, NCT01576367, NCT00685373)과 체계적 문헌고찰·메타분석이 있습니다. 시험은 주로 CAPS 대상이어서 FMF에 대한 직접성은 부분적입니다. FMF는 pyrin 염증복합체 이상으로 IL-1β가 과다 생성되는 질환입니다. | Proceed with Guardrails |
| Blau 증후군 | 8 | L3 | 증례 및 소규모 증례군(PMID 23124805 등)과 체계적 문헌고찰이 있으나, 대조 임상시험은 없습니다. | Research Question |

FMF는 colchicine 불응성 또는 불내성 환자로 제한하고 감염을 모니터링하며, 질환 코드(상염색체 우성형) 매핑을 확인하는 조건이 붙습니다. 나머지 예측 중 일부(예: 결합 면역결핍 증후군, monosomy X)는 검색된 문헌이 무관하거나 매핑 오류로 보여, 근거로 인정하기 어렵습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
간 경색은 TxGNN 점수가 높지만 임상시험과 문헌이 모두 없고, 기전적 연결도 가설 수준입니다. 현재로서는 재창출 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허혈성 간 손상에서 IL-1β 차단의 효과를 검증하는 전임상 또는 기전 연구
- 간 경색 관련 증례 보고나 관찰 연구 등 임상 근거
- 상세한 작용 기전 데이터와 허가사항(경고·금기) 확인
- 근거가 있는 FMF 등 다른 예측 적응증을 우선 검토할지 판단

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ilaris (canakinumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7d271f3b-e4f9-4d80-8dcf-28d49123f80e) |
| 2026-12-01 | „허가되어 있음“ → 허가 자료의 제품명 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 7건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

