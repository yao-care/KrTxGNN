---
layout: default
title: Mepolizumab
parent: 모델 예측만 (L5)
nav_order: 502
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Mepolizumab: 예측 신규 적응증 면역 파괴에 의한 혈소판감소증 (thrombocytopenia due to immune destruction) (근거 수준 L5). 기존 적응증: 성인에서 기존 치료에 적절하게 조절되지 않는 다음의 중증 호산구성 천식 치료의 추가 유지 요법 - 치료…"
monitor_inn: "MEPOLIZUMAB"
predicted_indications: ["thrombocytopenia due to immune destruction", "primary release disorder of platelets", "pseudo-von Willebrand disease", "autoimmune thrombocytopenic", "Glanzmann thrombasthenia"]
---

# Mepolizumab
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Mepolizumab: 허가 적응증에서 면역 파괴에 의한 혈소판감소증으로
{: .text-alpha }

## 한 문장 요약

Mepolizumab은 항 IL-5 단클론항체로, 한국에서 누칼라(Nucala) 제품으로 허가되어 시판 중입니다.
TxGNN 모델은 **면역 파괴에 의한 혈소판감소증(thrombocytopenia due to immune destruction)**에 효과가 있을 수 있다고 예측하지만, 현재 임상시험은 **0건**이며 직접 관련된 문헌은 **1편(증례 보고)**에 그칩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 성인에서 기존 치료에 적절하게 조절되지 않는 다음의 중증 호산구성 천식 치료의 추가 유지 요법 - 치료 시작 시 혈중 호산구 150 cells/㎕ 이상 또는 - 치료 시작 전 12개월 이내에 혈중 호산구 300 cells/㎕ 이상 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201601746/EE)) |
| 예측 신규 적응증 | 면역 파괴에 의한 혈소판감소증 (thrombocytopenia due to immune destruction) |
| TxGNN 예측 점수 | 0.9966 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Mepolizumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “메폴리주맙은 IL-5 길항제(IgG1 kappa)이다. IL-5는 호산구의 성장 및 분화, 동원, 활성화 및 생존을 담당하는 주요 사이토카인이다. 메폴리주맙은 100 pM의 해리 상수로 IL-5에 결합하여, 호산구 세포 표면에 발현되는 IL-5 수용체 복합체의 알파 사슬에 IL-5가 결합하는 것을 차단함으로써 IL-5의 생물학적 활성을 억제한다.” 영어 원문: "Mepolizumab is an IL-5 antagonist (IgG1 kappa). IL-5 is the major cytokine responsible for the growth and differentiation, recruitment, activation, and survival of eosinophils. Mepolizumab binds to IL-5 with a dissociation constant of 100 pM, inhibiting the bioactivity of IL-5 by blocking its binding to the alpha chain of the IL-5 receptor complex expressed on the eosinophil cell surface." ([DailyMed: Nucala (mepolizumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fefb887c-e4ac-431e-8893-e9d1a5a63fea), 버전 2025-08-06; 확인일 2026-11-19). 다만 mepolizumab은 IL-5를 차단하여 호酸球(호산구)를 감소시키는 항체로 알려져 있으며, 이 분석에서는 호산구 매개 면역 이상이 있는 경우에 한해 연관성을 고려할 수 있습니다.

신규 적응증과의 연관성은 제한적입니다. 면역성 혈소판감소증이 호산구증가증과 동반되는 경우에만 기전상 가능성이 있습니다. 반면 호산구가 없는 원발성 면역성 혈소판감소증에서 IL-5 차단이 효과가 있다는 근거는 없습니다.

참고로 유일한 문헌(PMID 28648630)은 스테로이드 불응성 호산구증가성 면역 이상이 mepolizumab과 병용 요법으로 호전된 증례 보고입니다. 병용 치료가 있었으므로 mepolizumab 단독 효과로 해석할 수 없습니다. 0.9966이라는 높은 점수는 컴퓨터 예측일 뿐, 임상시험 데이터로 뒷받침되지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [28648630](https://pubmed.ncbi.nlm.nih.gov/28648630/) | 2018 | 증례 보고 | Blood Cells Mol Dis | 스테로이드 불응성 호산구증가성 면역 이상이 mepolizumab 투여 후 해소되고 혼합형 혈栓성 미세혈관병증도 호전됨 (병용 치료로 단독 효과 판단 불가) |

<!-- review:begin kr-lt-20261225-mepolizumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Mepolizumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04133909](https://clinicaltrials.gov/study/NCT04133909) | Mepolizumab as Add-on Treatment IN Participants With COPD Characterized by Frequent Exacerbations and Eosinophil Level | Phase 3 | Completed | 806 | GSK Investigational Site | 2019-10-30 – 2024-08-08 |
| [NCT02105961](https://clinicaltrials.gov/study/NCT02105961) | Efficacy and Safety of Mepolizumab as an Add-on Treatment in Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 674 | GSK Investigational Site | 2014-04-24 – 2017-01-16 |
| [NCT01842607](https://clinicaltrials.gov/study/NCT01842607) | A Study to Determine Long-term Safety of Mepolizumab in Asthmatic Subjects | Phase 3 | Completed | 651 | GSK Investigational Site | 2013-05-27 – 2015-03-13 |
| [NCT01691521](https://clinicaltrials.gov/study/NCT01691521) | Efficacy and Safety Study of Mepolizumab Adjunctive Therapy in Subjects With Severe Uncontrolled Refractory Asthma | Phase 3 | Completed | 580 | GSK Investigational Site | 2012-10-08 – 2014-01-18 |
| [NCT01691859](https://clinicaltrials.gov/study/NCT01691859) | MEA112997 Open-label Long Term Extension Safety Study of Mepolizumab in Asthmatic Subjects | Phase 3 | Completed | 347 | GSK Investigational Site | 2012-09-28 – 2017-05-31 |
| [NCT02135692](https://clinicaltrials.gov/study/NCT02135692) | A Phase 3a, Repeat Dose, Open-label, Long-term Safety Study of Mepolizumab in Asthmatic Subjects | Phase 3 | Completed | 339 | GSK Investigational Site | 2014-05-29 – 2017-10-05 |
| [NCT02555371](https://clinicaltrials.gov/study/NCT02555371) | Cessation Versus Continuation of Long-term Mepolizumab in Severe Eosinophilic Asthma Patients | Phase 3 | Completed | 306 | GSK Investigational Site | 2016-01-07 – 2019-07-24 |
| [NCT05263934](https://clinicaltrials.gov/study/NCT05263934) | Efficacy and Safety of Depemokimab Compared With Mepolizumab in Adults With Relapsing or Refractory Eosinophilic Granulomatosis With Polyangiitis (EGP… | Phase 3 | Completed | 163 | GSK Investigational Site | 2022-07-14 – 2026-10-27 |
| [NCT01000506](https://clinicaltrials.gov/study/NCT01000506) | Dose Ranging Efficacy And Safety With Mepolizumab in Severe Asthma | Phase 2 | Completed | 621 | GSK Investigational Site | 2009-11-01 – 2012-03-23 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 9건이 확인되었고 그중 9건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-mepolizumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201601746 | 누칼라주(메폴리주맙, 유전자재조합) | 흰색의 균일한 동결건조 분말이 무색 투명한 유리 바이알에 든 쓸 때 녹여… | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201601746/EE) | 유효 |
| 202500679 | 누칼라오토인젝터주(메폴리주맙) | 투명 내지 유백광을 띄며 무색 내지 연한 노란색 내지 연한 갈색의 용액이… | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500679/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-mepolizumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Mepolizumab의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M263770]메폴리주맙 | 2 |
| 업체 | (주)글락소스미스클라인 | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-mepolizumab-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
면역성 혈소판감소증에 대한 임상시험이 없고, 유일한 문헌은 병용 치료가 포함된 증례 보고입니다. 높은 TxGNN 점수 외에 이를 뒷받침할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가 적응증 및 경고·금기 정보 확보 (허가증 PDF 확인)
- 작용 기전 데이터 보완
- 호산구증가증이 동반된 면역성 혈소판감소증 하위군에 대한 추가 문헌 조사 및 전임상/임상 근거
- 호산구 비의존성 혈소판감소증에 대한 기전적 타당성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Nucala (mepolizumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fefb887c-e4ac-431e-8893-e9d1a5a63fea) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 9건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

