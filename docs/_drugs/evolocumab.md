---
layout: default
title: Evolocumab
parent: 모델 예측만 (L5)
nav_order: 334
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Evolocumab: 예측 신규 적응증 혈우병 여성 보인자의 증상형 (symptomatic form of hemophilia in female carriers) (근거 수준 L5). 기존 적응증: 허가 적응증 본문은 확인되지 않음 (PCSK9 억제제로서 LDL-C 저하 치료제로 알려져 있음)"
monitor_inn: "Evolocumab"
predicted_indications: ["symptomatic form of hemophilia in female carriers", "familial apolipoprotein C-II deficiency", "thrombocytopenic purpura", "factor XI deficiency", "hemophilia A with vascular abnormality", "disease of catalytic activity"]
---

# Evolocumab
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **6** 건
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

## Evolocumab: 고콜레스테롤혈증에서 혈우병 여성 보인자의 증상형으로?
{: .text-alpha }

## 한 문장 요약

Evolocumab은 PCSK9를 억제하는 단클론항체로, 원래 LDL 콜레스테롤을 낮추는 지질 치료제로 사용되었습니다.
TxGNN 모델은 **혈우병 여성 보인자의 증상형(symptomatic form of hemophilia in female carriers)**에 효과가 있을 수 있다고 예측하지만, 현재 이 방향을 지지하는 **임상시험과 문헌은 없습니다**.
이 점수는 TxGNN 모델(딥러닝)에서 나온 것으로, 생물학적 근거가 아니라 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있어 신중한 해석이 필요합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 허가 적응증 본문은 확인되지 않음 (PCSK9 억제제로서 LDL-C 저하 치료제로 알려져 있음) |
| 예측 신규 적응증 | 혈우병 여성 보인자의 증상형 (symptomatic form of hemophilia in female carriers) |
| TxGNN 예측 점수 | 0.9982 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Evolocumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “에볼로쿠맙은 인간 프로단백질 전환효소 서브틸리신/켁신 9형(PCSK9)을 표적으로 하는 인간 단일클론 IgG2 항체이다. PCSK9는 간세포 표면의 저밀도 지단백 수용체(LDLR)에 결합하여 간 내에서 LDLR의 분해를 촉진한다.” 영어 원문: "Evolocumab is a human monoclonal IgG2 directed against human proprotein convertase subtilisin kexin type 9 (PCSK9). PCSK9 binds to the low-density lipoprotein receptor (LDLR) on the surface of hepatocytes to promote LDLR degradation within the liver." ([DailyMed: Repatha (evolocumab) prescribing information, Amgen USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cd61e902-166d-4aa6-9f3c-a18c1008d07e), 버전 2026-10-12; 확인일 2026-11-19). 다만 약물 상호작용 조회 결과에 따르면 Evolocumab은 PCSK9를 표적으로 하는 항체입니다. PCSK9를 억제하면 LDL 수용체 재순환이 늘어나 혈중 LDL-C가 낮아집니다.

반면 혈우병 보인자의 증상은 X 연관 응고인자(VIII/IX) 결핍으로 생기는 출혈 문제입니다. 지질 대사 경로와 응고 경로 사이에서 알려진 기전적 연결고리는 없습니다. 따라서 높은 TxGNN 점수는 생물학적 근거가 있는 예측이라기보다 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 결과로 보는 것이 합리적입니다.

참고로 상위 10개 예측 중에서는 가족성 아포단백 C-II 결핍증(점수 0.9950)이 지질 대사 질환이라 상대적으로 연관성이 높습니다. 그러나 Evolocumab은 주로 LDL-C를 낮추고 중성지방에는 제한적 효과만 있어, 리포단백 리파아제 보조인자 결함을 해결하지 못합니다. 이 예측도 이론적 수준에 머뭅니다.

<!-- review:begin kr-lt-20261225-evolocumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Evolocumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05661552](https://clinicaltrials.gov/study/NCT05661552) | Effect of Early Initiation of Evolocumab on Lipid Profiles Changes in Patients With ACS Undergoing PCI | Phase 4 | Completed | 108 | Yongcheol Kim | 2022-12-01 – 2025-02-05 |
| [NCT04719221](https://clinicaltrials.gov/study/NCT04719221) | Impact of Evolocumab as an Additional Lipid-lowering Therapy to Changes in Lipid Core Burden Index of Non-culprit Vulnerable Plaque in Patients Who Un… | Phase 4 | Unknown | 60 | Korea University Anam Hospital | 2021-03-01 – 2024-12 |
| [NCT01764633](https://clinicaltrials.gov/study/NCT01764633) | Further Cardiovascular Outcomes Research With PCSK9 Inhibition in Subjects With Elevated Risk | Phase 3 | Completed | 27564 | Research Site | 2013-02-08 – 2016-11-11 |
| [NCT03872401](https://clinicaltrials.gov/study/NCT03872401) | Effect of Evolocumab in Patients at High Cardiovascular Risk Without Prior Myocardial Infarction or Stroke | Phase 3 | Completed | 12301 | Inje University Busan Paik Hospital · Dong-A University Hospital · Chungbuk National University Hospital 외 16곳 | 2019-06-11 – 2025-07-25 |
| [NCT01854918](https://clinicaltrials.gov/study/NCT01854918) | Open-label Extension Study of Evolocumab (AMG 145) in Adults With Hyperlipidemia and Mixed Dyslipidemia | Phase 3 | Completed | 3681 | Research Site | 2013-04-23 – 2018-05-31 |
| [NCT01763866](https://clinicaltrials.gov/study/NCT01763866) | LDL-C Assessment With PCSK9 Monoclonal Antibody Inhibition Combined With Statin Therapy-2 | Phase 3 | Completed | 2067 | Research Site | 2013-01-15 – 2013-12-04 |
| [NCT02662569](https://clinicaltrials.gov/study/NCT02662569) | Safety and Efficacy of Evolocumab in Combination With Statin Therapy in Adults With Diabetes and Hyperlipidemia or Mixed Dyslipidemia | Phase 3 | Completed | 986 | Research Site | 2016-04-14 – 2017-12-06 |
| [NCT01813422](https://clinicaltrials.gov/study/NCT01813422) | GLobal Assessment of Plaque reGression With a PCSK9 antibOdy as Measured by intraVascular Ultrasound | Phase 3 | Completed | 970 | Research Site | 2013-04-18 – 2016-07-29 |
| [NCT02304484](https://clinicaltrials.gov/study/NCT02304484) | Open-label Extension (OLE) Study to Assess Safety and Efficacy of Evolocumab | Phase 3 | Completed | 770 | Research Site | 2014-11-24 – 2018-03-09 |
| [NCT01763827](https://clinicaltrials.gov/study/NCT01763827) | Monoclonal Antibody Against PCSK9 to Reduce Elevated LDL-C in Subjects Currently Not Receiving Drug Therapy for Easing Lipid Levels-2 | Phase 3 | Completed | 615 | Research Site | 2013-01-21 – 2013-10-29 |
| [NCT06081803](https://clinicaltrials.gov/study/NCT06081803) | Evolocumab in STEMI | Phase 3 | Active Not Recruiting | 166 | Sejong General Hospital | 2020-12-05 – 2025-12-31 |
| [NCT03337698](https://clinicaltrials.gov/study/NCT03337698) | A Study Of Multiple Immunotherapy-Based Treatment Combinations In Participants With Metastatic Non-Small Cell Lung Cancer (Morpheus- Non-Small Cell Lu… | Phase 1/2 | Terminated | 314 | Seoul National University Hospital · Severance Hospital, Yonsei University Health System · Korea University Guro Hospital 외 1곳 | 2017-12-27 – 2025-11-25 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 12건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-evolocumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201701842 | 레파타주프리필드시린지(에볼로쿠맙) | 투명 내지 유백색, 무색 내지 미황색의 주사액이 충전되어 있는 주사침이… | 암젠코리아유한회사 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201701842/EE) | 유효 |
| 201701843 | 레파타주프리필드펜(에볼로쿠맙) | 투명 내지 유백색, 무색 내지 미황색의 주사액이 충전되어 있는 주사침이… | 암젠코리아유한회사 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201701843/EE) | 유효 |

<!-- licenses:end -->

두 제품 모두 암젠코리아유한회사가 허가받았습니다.

<!-- review:begin kr-lic-20261124c-evolocumab-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “두 제품 모두 암젠코리아유한회사가 허가받은 단일제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-evolocumab-1 -->

<!-- review:begin kr-lf-20261225-evolocumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Evolocumab의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M265974]에볼로쿠맙 | 2 |
| 업체 | 암젠코리아유한회사 | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-evolocumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 조회 결과 1건이 확인되었으나 이는 약리학적 표적 정보입니다. 상대 성분은 PCSK9(proprotein convertase subtilisin/kexin type 9)이며, 임상적 상호작용 등급은 제시되지 않았습니다.

그 외 경고·금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 임상시험과 문헌이 전혀 없고(근거 수준 L5), 지질 저하 기전과 응고인자 결핍 사이에 타당한 연결고리도 없습니다. 상위 10개 예측 모두 근거 수준 L5, 권고 Hold입니다.

**진행하려면 필요한 것:**
- 상세한 약물 작용 기전 데이터(MOA) 확보
- 허가사항(경고·금기·적응증 본문) 수집 및 안전성 검토
- 예측 적응증과 관련된 전임상 또는 임상 근거 탐색
- 지질 대사 질환(예: 가족성 아포단백 C-II 결핍증)처럼 기전적 연관성이 상대적으로 높은 후보를 우선 재평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Repatha (evolocumab) prescribing information, Amgen USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cd61e902-166d-4aa6-9f3c-a18c1008d07e) |
| 2026-11-24 | 단일·복합 표기: “두 제품 모두 암젠코리아유한회사가 허가받은 단일제입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

