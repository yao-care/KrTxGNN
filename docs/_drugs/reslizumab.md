---
layout: default
title: Reslizumab
parent: 모델 예측만 (L5)
nav_order: 650
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Reslizumab: 예측 신규 적응증 면역 파괴에 의한 혈소판감소증 (Thrombocytopenia due to immune destruction) (근거 수준 L5). 기존 적응증: 성인에서 기존 치료에 적절하게 조절되지 않는 다음의 중증 호산구성 천식 치료의 추가 유지 요법 - 치료…"
monitor_inn: "RESLIZUMAB"
predicted_indications: ["thrombocytopenia due to immune destruction", "primary release disorder of platelets"]
---

# Reslizumab
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Reslizumab: 호산구성 질환에서 면역 파괴에 의한 혈소판감소증으로
{: .text-alpha }

## 한 문장 요약

Reslizumab은 항 IL-5 단일클론항체로, 한국 허가 자료의 제품명은 '싱케어주'입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). TxGNN 모델은 **면역 파괴에 의한 혈소판감소증(thrombocytopenia due to immune destruction)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험은 0건**이며 **문헌도 직접적인 근거가 없습니다**. 모델 예측 외의 근거는 사실상 없는 상태입니다.

<!-- review:begin kr-lic-20261201s-reslizumab-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Reslizumab은 항 IL-5 단일클론항체로, 한국에서는 '싱케어주'라는 이름으로 허가되어 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-reslizumab-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 성인에서 기존 치료에 적절하게 조절되지 않는 다음의 중증 호산구성 천식 치료의 추가 유지 요법 - 치료 시작 시 혈중 호산구 수 400cells/㎕ ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706943/EE)) |
| 예측 신규 적응증 | 면역 파괴에 의한 혈소판감소증 (Thrombocytopenia due to immune destruction) |
| TxGNN 예측 점수 | 0.9953 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Reslizumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “레슬리주맙은 인터루킨-5 길항제(IgG4, kappa)이다. IL-5는 호산구의 성장 및 분화, 동원, 활성화 및 생존을 담당하는 주요 사이토카인이다. 레슬리주맙은 81 pM의 해리상수로 IL-5에 결합하여, 호산구 표면에 발현된 IL-5 수용체 복합체의 알파 사슬에 IL-5가 결합하는 것을 차단함으로써 IL-5의 생물학적 활성을 억제한다.” 영어 원문: "Reslizumab is an interleukin-5 antagonist (IgG4, kappa). IL-5 is the major cytokine responsible for the growth and differentiation, recruitment, activation, and survival of eosinophils. Reslizumab binds to IL-5 with a dissociation constant of 81 pM, inhibiting the bioactivity of IL-5 by blocking its binding to the alpha chain of the IL-5 receptor complex expressed on the eosinophil surface." ([DailyMed: Cinqair (reslizumab) prescribing information, Teva Respiratory, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=053b9158-2a5b-48b9-bf47-5fa78a35ec33), 버전 2020-02-29; 확인일 2026-11-19). 알려진 정보에 따르면 reslizumab은 인터루킨-5(IL-5)를 표적으로 하는 단일클론항체로, 호산구의 생존과 활성화 신호를 차단하여 호산구 수를 줄입니다.

반면 면역성 혈소판감소증(ITP 등)은 주로 자가항체, Fc 감마 수용체를 통한 식세포 작용, T세포 조절 이상으로 발생합니다. IL-5 차단과 혈소판 파괴를 직접 연결하는 확립된 기전은 없습니다. 일부 자가면역 사례에서 Th2/호산구성 염증이 관여할 가능성이 있다는 추정 정도가 가능하며, 이는 어디까지나 가설입니다. 높은 TxGNN 점수(0.9953)는 계산상의 예측일 뿐입니다.

참고로 두 번째 예측 질환인 '혈소판 분비 장애(primary release disorder of platelets, 점수 0.9925)'도 혈소판 자체의 기능 결함이어서 IL-5 차단과 직접적인 기전 연관성이 확인되지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

첫 번째 예측 질환(면역성 혈소판감소증)과 관련된 문헌은 없습니다.

두 번째 예측 질환(혈소판 분비 장애)에서 검색된 문헌은 1편이며, 해당 질환과 직접 관련은 없습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [20565230](https://pubmed.ncbi.nlm.nih.gov/20565230/) | 2010 | Review | Current Medical Research and Opinion | 다른 항 IL-5 항체인 mepolizumab을 포함한 과호산구증후군 치료 전략 리뷰. 호산구성 질환에 관한 것이며 혈소판 질환의 근거는 아님 |

<!-- review:begin kr-lt-20261225-reslizumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Reslizumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01290887](https://clinicaltrials.gov/study/NCT01290887) | Open-Label Extension Study to Evaluate the Long-Term Safety and Efficacy of Reslizumab (3.0 mg/kg) as Treatment for Patients (12 Through 75 Years of A… | Phase 3 | Terminated | 1052 | Teva Investigational Site 682 · Teva Investigational Site 680 · Teva Investigational Site 681 외 3곳 | 2011-06 – 2015-01 |
| [NCT02452190](https://clinicaltrials.gov/study/NCT02452190) | Study of Reslizumab in Participants With Uncontrolled Asthma and Elevated Blood Eosinophils | Phase 3 | Completed | 468 | Teva Investigational Site 87015 · Teva Investigational Site 87016 · Teva Investigational Site 87014 | 2015-09-28 – 2018-01-31 |
| [NCT01285323](https://clinicaltrials.gov/study/NCT01285323) | A Study to Evaluate the Efficacy and Safety of Reslizumab in Patients With Eosinophilic Asthma | Phase 3 | Completed | 464 | Teva Investigational Site 682 · Teva Investigational Site 680 · Teva Investigational Site 681 외 3곳 | 2011-03 – 2014-04 |
| [NCT02501629](https://clinicaltrials.gov/study/NCT02501629) | An Efficacy and Safety Study of Reslizumab Subcutaneous in Patients With Oral Corticosteroid Dependent Asthma and Elevated Blood Eosinophils | Phase 3 | Completed | 177 | Teva Investigational Site 87020 · Teva Investigational Site 87024 · Teva Investigational Site 87025 외 3곳 | 2015-09-29 – 2017-12-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 4건이 확인되었고 그중 4건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-reslizumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201706943 | 싱케어주(레슬리주맙) | 무색 내지 연황색의 맑거나 약간 탁한 액체가 무색투명한 유리바이알에 든… | (주)한독테바 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706943/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-reslizumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Reslizumab의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M266767]레슬리주맙 | 1 |
| 업체 | (주)한독테바 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-reslizumab-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 임상시험과 직접 관련 문헌이 없고, IL-5 차단과 면역성 혈소판 파괴를 잇는 기전적 근거도 확립되어 있지 않아 근거 수준이 L5(모델 예측만 존재)에 머뭅니다. 허가사항의 경고·금기 정보도 확보되지 않아 안전성 평가를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항(경고·금기·이상반응) 확보 및 분석
- DrugBank 등에서 상세 작용 기전(MOA) 확보
- 항 IL-5 치료와 면역성 혈소판감소증(또는 혈소판 기능 장애)의 연관성을 다룬 전임상·관찰 연구 문헌 탐색
- 호산구 증가가 동반된 자가면역성 혈소판감소증 하위군 등 가설 검증을 위한 소규모 탐색 연구 설계 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Cinqair (reslizumab) prescribing information, Teva Respiratory, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=053b9158-2a5b-48b9-bf47-5fa78a35ec33) |
| 2026-12-01 | „허가되어 시판 중“ → 허가 자료의 제품명 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 4건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

