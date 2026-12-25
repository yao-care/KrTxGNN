---
layout: default
title: Pegteograstim
parent: 모델 예측만 (L5)
nav_order: 583
evidence_level: L5
indication_count: 10
drugbank_id: DB15290
last_modified_at: 2026-11-24
description: "Pegteograstim: 예측 신규 적응증 심실중격 동맥류 (Interventricular septum aneurysm) (근거 수준 L5). 기존 적응증: 고형암 및 악성 림프종에 대한 세포독성 화학요법을 투여 받는 환자의 중증 호중구감소증 기간 감소"
monitor_inn: "PEGTEOGRASTIM"
predicted_indications: ["interventricular septum aneurysm", "heart disease", "Laubry-Pezzi syndrome", "Jeune syndrome situs inversus", "Pierre Robin syndrome associated with a chromosomal anomaly", "partial deletion of the long arm of chromosome 22", "genetic syndromic Pierre Robin syndrome", "disorder of fucoglycosan synthesis", "pulmonary valve disease", "partial deletion of the long arm of chromosome 7"]
---

# Pegteograstim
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

## Pegteograstim: 호중구감소증 예방에서 심실중격 동맥류로
{: .text-alpha }

## 한 문장 요약

Pegteograstim은 장기 지속형 G-CSF(과립구 집락자극인자) 제제로, 한국 허가 자료의 제품은 주사제입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **심실중격 동맥류(interventricular septum aneurysm)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건**, **직접 관련 문헌도 0편**입니다.
따라서 현재 이 예측은 모델 예측 수준에 머물러 있습니다.

<!-- review:begin kr-lic-20261201s-pegteograstim-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Pegteograstim은 장기 지속형 G-CSF(과립구 집락자극인자) 제제로, 한국에서 주사제로 시판되고 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-pegteograstim-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 고형암 및 악성 림프종에 대한 세포독성 화학요법을 투여 받는 환자의 중증 호중구감소증 기간 감소 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403786/EE)) |
| 예측 신규 적응증 | 심실중격 동맥류 (Interventricular septum aneurysm) |
| TxGNN 예측 점수 | 0.9938 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 알려진 정보에 따르면 Pegteograstim은 페그화된 필그라스팀 계열의 장기 지속형 G-CSF로, 호중구 생성을 촉진합니다.

심실중격 동맥류는 심장의 구조적 이상으로, G-CSF가 이를 변화시킬 수 있는 경로는 확인되지 않았습니다. 높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 결과일 수 있으며, 생물학적 근거는 아닙니다.

참고로 같은 약물의 다른 예측 질환 중 상위 10개 모두 근거 수준이 L5이며, 대부분 선천성 구조 이상 또는 염색체 이상 질환입니다. 이들 역시 기전적 연결고리가 확인되지 않았습니다.

<!-- review:begin kr-lt-20261225-pegteograstim-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Pegteograstim을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02787876](https://clinicaltrials.gov/study/NCT02787876) | Pegteograstim in Children With Solid Tumors | Phase 2 | Unknown | 34 | Samsung Medical Center | 2016-10-04 – 2018-11 |
| [NCT02840539](https://clinicaltrials.gov/study/NCT02840539) | Trial of Bortezomib, Cytarabine, and Dexamethasone in Mantle Cell Lymphoma | Phase 2 | Completed | 19 | Seoul National University Hospital | 2016-10-11 – 2022-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-pegteograstim-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201403786 | 뉴라펙프리필드시린지주(페그테오그라스팀) | 무색 투명한 용액이 충전된 무색 투명한 유리프리필드시린지 주사제 | (주)녹십자 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403786/EE) | 유효 |

<!-- licenses:end -->

제조사는 (주)녹십자입니다.

<!-- review:begin kr-lf-20261225-pegteograstim-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pegteograstim의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M260079]페그테오그라스팀 | 1 |
| 업체 | (주)녹십자 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pegteograstim-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
심실중격 동맥류에 대한 임상시험과 문헌이 전혀 없고, 기전적 연결고리도 확인되지 않았습니다. 점수가 높더라도 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 것일 수 있으며, 생물학적 근거는 아닙니다.

**진행하려면 필요한 것:**
- 허가 적응증 및 경고·금기 정보 확보 (허가사항 PDF 내려받아 분석)
- 작용 기전(MOA) 데이터 보완 (DrugBank 조회)
- 심장 질환 영역에서 G-CSF의 효과를 평가한 임상 또는 전임상 근거
- 다른 예측 질환 중 근거가 있는 후보가 있는지 재검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „주사제로 시판“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

