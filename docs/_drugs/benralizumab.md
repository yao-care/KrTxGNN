---
layout: default
title: Benralizumab
parent: 모델 예측만 (L5)
nav_order: 134
evidence_level: L5
indication_count: 5
monitor_inn: "BENRALIZUMAB"
predicted_indications: ["thrombocytopenia due to immune destruction", "dermatitis", "acne keloid", "neonatal dermatomyositis", "amyopathic dermatomyositis"]
last_modified_at: 2026-11-24
description: "Benralizumab: 예측 신규 적응증 면역 파괴에 의한 혈소판감소증 (thrombocytopenia due to immune destruction) (근거 수준 L5). 기존 적응증: 1. 천식 성인에서 기존 치료에 적절하게 조절되지 않는 중증 호산구성 천식 치료의 추가 유지 요법 2…"
---

# Benralizumab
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

## Benralizumab: 항IL-5 수용체 알파 단일클론항체 → 면역 파괴에 의한 혈소판감소증 (thrombocytopenia due to immune destruction)
{: .text-alpha }

## 한 문장 요약

Benralizumab은 IL-5 수용체 알파(IL5RA)를 표적으로 하여 호산구와 호염기구를 감소시키는 단일클론항체입니다.
TxGNN 모델은 **면역 파괴에 의한 혈소판감소증(thrombocytopenia due to immune destruction)**에 효과가 있을 수 있다고 예측하지만, 현재 이 질환을 직접 다룬 **임상시험은 0건**, **문헌도 0편**으로 모델 예측 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 천식 성인에서 기존 치료에 적절하게 조절되지 않는 중증 호산구성 천식 치료의 추가 유지 요법 2. 다발혈관염을 동반한 호산구육아종증 성인에서 다발혈관염을 동반한 호산구육아종증 (EGPA)의 추가 유지 요법 3. 과다 호산구 증후군 성인에서 과다 호산구 증후군(HES)의 추가 유지… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201903766/EE)) |
| 예측 신규 적응증 | 면역 파괴에 의한 혈소판감소증 (thrombocytopenia due to immune destruction) |
| TxGNN 예측 점수 | 0.9934 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Benralizumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “벤라리주맙은 인간 인터루킨-5 수용체의 알파 소단위(IL-5Rα)에 11 pM의 해리 상수로 직접 결합하는 인간화 비푸코실화 단일클론항체(IgG1, kappa)이다. IL-5 수용체는 호산구 및 호염기구의 표면에 발현된다.” 영어 원문: "Benralizumab is a humanized afucosylated, monoclonal antibody (IgG1, kappa) that directly binds to the alpha subunit of the human interleukin-5 receptor (IL-5Rα) with a dissociation constant of 11 pM. The IL-5 receptor is expressed on the surface of eosinophils and basophils." ([DailyMed: Fasenra (benralizumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=da6aca1a-19ed-44a4-abb7-696c7d58b784), 버전 2026-05-13; 확인일 2026-11-19). 이번 보고서를 위해 수집한 자료에 따르면, benralizumab은 IL-5 수용체 알파 subunit(IL5RA)에 결합하는 항체로, 항체 의존성 세포독성(ADCC)을 통해 호산구와 호염기구를 제거하는 것으로 알려져 있습니다.

그러나 호산구 감소와 혈소판 면역 파괴 사이의 직접적인 연결고리는 제공된 자료에서 확인되지 않습니다. 따라서 이 예측은 기전적으로 뒷받침되었다기보다 모델 점수에 근거한 가설 단계로 보아야 합니다.

<!-- review:begin kr-lt-20261225-benralizumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Benralizumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01928771](https://clinicaltrials.gov/study/NCT01928771) | Efficacy and Safety Study of Benralizumab Added to High-dose Inhaled Corticosteroid Plus LABA in Patients With Uncontrolled Asthma | Phase 3 | Completed | 2681 | Research Site | 2013-09-19 – 2016-04-05 |
| [NCT02258542](https://clinicaltrials.gov/study/NCT02258542) | A Safety Extension Study to Evaluate the Safety and Tolerability of Benralizumab (MEDI-563) in Asthmatic Adults and Adolescents on Inhaled Corticoster… | Phase 3 | Completed | 2133 | Research Site | 2014-11-19 – 2018-07-02 |
| [NCT02138916](https://clinicaltrials.gov/study/NCT02138916) | Benralizumab Efficacy in Moderate to Very Severe Chronic Obstructive Pulmonary Disease (COPD) With Exacerbation History | Phase 3 | Completed | 1656 | Research Site | 2014-06-13 – 2018-04-10 |
| [NCT03186209](https://clinicaltrials.gov/study/NCT03186209) | Efficacy and Safety Study of Benralizumab in Patients With Uncontrolled Asthma on Medium to High Dose Inhaled Corticosteroid Plus LABA (MIRACLE) | Phase 3 | Completed | 695 | Research Site | 2017-09-07 – 2023-01-30 |
| [NCT04053634](https://clinicaltrials.gov/study/NCT04053634) | Efficacy and Safety of Benralizumab in Moderate to Very Severe Chronic Obstructive Pulmonary Disease (COPD) With a History of Frequent Exacerbations | Phase 3 | Completed | 689 | Research Site | 2019-08-26 – 2025-07-28 |
| [NCT02869438](https://clinicaltrials.gov/study/NCT02869438) | A Study to Evaluate the Onset of Effect and Time Course of Change in Lung Function With Benralizumab in Severe, Uncontrolled Asthma Patients With Eosi… | Phase 3 | Completed | 233 | Research Site | 2016-11-09 – 2018-08-01 |
| [NCT07444567](https://clinicaltrials.gov/study/NCT07444567) | Roll-over Study for Participants Who Have Completed a Previous Clinical Study With Benralizumab (Fasenra) and Benefit From Continued Treatment | Phase 3 | Recruiting | 230 | Research Site | 2026-07-24 – 2029-12-27 |
| [NCT02075255](https://clinicaltrials.gov/study/NCT02075255) | Efficacy and Safety Study of Benralizumab to Reduce OCS Use in Patients With Uncontrolled Asthma on High Dose Inhaled Corticosteroid Plus LABA and Chr… | Phase 3 | Completed | 220 | Research Site | 2014-04-28 – 2016-08-08 |
| [NCT04191304](https://clinicaltrials.gov/study/NCT04191304) | A Phase III Study to Evaluate the Efficacy and Safety of Benralizumab in Patients With Hypereosinophilic Syndrome (HES) | Phase 3 | Active Not Recruiting | 134 | Research Site | 2020-07-20 – 2027-02-28 |
| [NCT05006573](https://clinicaltrials.gov/study/NCT05006573) | Efficacy and Safety of Benralizumab in Patients With Non-cystic Fibrosis Bronchiectasis | Phase 3 | Terminated | 100 | Research Site | 2021-07-21 – 2024-04-16 |
| [NCT05692180](https://clinicaltrials.gov/study/NCT05692180) | A Multicentre, Randomised, Double-blind, Parallel Group, Placebo-controlled, Time-to-first Asthma Exacerbation Phase III Efficacy and Safety Study of… | Phase 3 | Active Not Recruiting | 94 | Research Site | 2023-04-05 – 2026-12-23 |
| [NCT04605094](https://clinicaltrials.gov/study/NCT04605094) | Efficacy and Safety Study of the Use of Benralizumab for Patients With Moderate to Severe Atopic Dermatitis | Phase 2 | Terminated | 194 | Research Site | 2020-11-12 – 2022-09-13 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 13건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-benralizumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201903766 | 파센라프리필드시린지주30밀리그램(벤라리주맙) | 투명 내지 유백색인, 무색 내지 황색 액체가 무색투명한 프리필드시린지에… | 한국아스트라제네카(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201903766/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-benralizumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Benralizumab의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M265000]벤라리주맙 | 1 |
| 업체 | 한국아스트라제네카(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-benralizumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 약리학 정보상 표적은 IL-5 수용체 알파 subunit(IL5RA)이며, 임상적으로 의미 있는 약물 간 상호작용 등급 정보는 없습니다.

그 외 경고·금기 등 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
면역 파괴에 의한 혈소판감소증에 대해 제공된 임상시험과 문헌이 없고, 호산구 고갈과 혈소판 파괴 사이의 기전적 연관성도 확인되지 않았습니다. 모델 점수만으로는 진행 근거가 부족합니다.

**진행하려면 필요한 것:**
- 면역성 혈소판감소증과 IL-5/호산구 경로의 연관성을 보여주는 전임상·기전 연구
- 해당 질환을 직접 다룬 임상시험 또는 문헌 확보
- 허가사항 기반의 경고·금기 등 안전성 정보 확보
- 상세한 작용 기전(MOA) 데이터 보완

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Fasenra (benralizumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=da6aca1a-19ed-44a4-abb7-696c7d58b784) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

