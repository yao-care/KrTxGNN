---
layout: default
title: Insulin Lispro
parent: 모델 예측만 (L5)
nav_order: 428
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Insulin Lispro: 예측 신규 적응증 자가면역성 난소염 (autoimmune oophoritis) (근거 수준 L5). 기존 적응증: 인슐린 요법이 요구되는 당뇨병"
monitor_inn: "INSULIN LISPRO"
predicted_indications: ["autoimmune oophoritis", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "pancreatic agenesis", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy"]
---

# Insulin Lispro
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

## Insulin Lispro: 당뇨병에서 자가면역성 난소염으로
{: .text-alpha }

## 한 문장 요약

Insulin lispro는 속효성 인슐린 유사체로, 원래 혈당 조절을 위한 당뇨병 치료에 사용되어 왔습니다.
TxGNN 모델은 **자가면역성 난소염(autoimmune oophoritis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 지지하는 **임상시험은 0건**, **직접 관련 문헌도 없습니다**.
이 예측은 모델 점수만 있는 단계이며, 실제 치료 효과를 뒷받침하는 근거는 확인되지 않았습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 인슐린 요법이 요구되는 당뇨병 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200209624/EE)) |
| 예측 신규 적응증 | 자가면역성 난소염 (autoimmune oophoritis) |
| TxGNN 예측 점수 | 0.9978 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 6건 / 전체 6건) |
| 허가증 수 | 6건 (유효 6건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Insulin Lispro 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “포도당 대사의 조절은 인슐린 리스프로 제품을 포함한 인슐린 및 인슐린 유사체의 주된 작용이다. 인슐린은 골격근과 지방에서 말초 포도당 흡수를 촉진하고 간의 포도당 생성을 억제함으로써 혈당을 낮춘다.” 영어 원문: "Regulation of glucose metabolism is the primary activity of insulins and insulin analogs, including insulin lispro products. Insulins lower blood glucose by stimulating peripheral glucose uptake by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Admelog (insulin lispro) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12ec9e3f-e2ac-43a1-b334-8b6538cf2bb0), 버전 2026-09-03; 확인일 2026-11-19). 알려진 정보에 따르면, Insulin lispro는 인슐린 수용체에 작용해 혈당을 낮추는 속효성 인슐린 유사체이며, 당뇨병에서의 효능이 확립되어 있습니다.

자가면역성 난소염은 면역 매개성 난소 질환으로, 제1형 당뇨병이 포함된 자가면역 다내분비 증후군과 함께 나타나는 경우가 많습니다. 높은 TxGNN 점수는 이러한 자가면역·내분비 연관성에 따른 네트워크상의 근접성을 반영한 것으로 보입니다. 치료 기전이 확인된 것은 아닙니다.

인슐린은 동반된 당뇨병을 치료할 수는 있어도 난소염 자체를 치료한다고 보기는 어렵습니다. 따라서 직접적인 기전상 연결고리는 확립되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-insulin_lispro-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Insulin Lispro을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00377858](https://clinicaltrials.gov/study/NCT00377858) | Comparison of Two Approaches to Insulin Therapy in Patients With Type 2 Diabetes (IOOX) | Phase 4 | Completed | 484 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2006-08 – 2008-09 |
| [NCT01175824](https://clinicaltrials.gov/study/NCT01175824) | Comparison of the Efficacy and Safety of Two Insulin Intensification Strategies | Phase 4 | Completed | 478 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2011-04 – 2012-11 |
| [NCT00548808](https://clinicaltrials.gov/study/NCT00548808) | A Study for Type 2 Diabetic Patients | Phase 4 | Completed | 426 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2007-11 – 2009-08 |
| [NCT01773473](https://clinicaltrials.gov/study/NCT01773473) | Comparison of Insulin Mix25 Versus Mix50 | Phase 4 | Completed | 403 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2013-01 – 2014-08 |
| [NCT01175811](https://clinicaltrials.gov/study/NCT01175811) | A Study Comparing Insulin Intensification Therapies in Patients With Type 2 Diabetes Mellitus | Phase 4 | Completed | 402 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2011-02 – 2012-11 |
| [NCT00607087](https://clinicaltrials.gov/study/NCT00607087) | Effect of Insulin Glulisine Compared to Insulin Aspart and Insulin Lispro When Administered by Continuous Subcutaneous Insulin Infusion (CSII) on Spec… | Phase 4 | Completed | 289 | Sanofi-Aventis Administrative Office | 2008-01 – 2009-06 |
| [NCT00960661](https://clinicaltrials.gov/study/NCT00960661) | A Trial Comparing Two Therapies: Basal Insulin/Glargine, Exenatide and Metformin Therapy (BET) or Basal Insulin/Glargine, Bolus Insulin Lispro and Met… | Phase 3 | Completed | 1036 | Research Site | 2009-09 – 2012-08 |
| [NCT03214380](https://clinicaltrials.gov/study/NCT03214380) | A Study of LY900014 Compared to Insulin Lispro in Participants With Type 2 Diabetes | Phase 3 | Completed | 933 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2017-07-14 – 2019-03-13 |
| [NCT02229227](https://clinicaltrials.gov/study/NCT02229227) | Safety and Efficacy of Albiglutide + Insulin Glargine Versus Insulin Lispro + Insulin Glargine Subjects With Type 2 Diabetes Mellitus | Phase 3 | Completed | 814 | GSK Investigational Site | 2014-11-21 – 2017-07-24 |
| [NCT00976391](https://clinicaltrials.gov/study/NCT00976391) | A Study to Determine the Safety and Efficacy of Albiglutide Administered in Combination With Insulin Glargine | Phase 3 | Completed | 586 | GSK Investigational Site | 2009-09 – 2012-05 |
| [NCT02294474](https://clinicaltrials.gov/study/NCT02294474) | Comparison of SAR342434 to Humalog as the Rapid Acting Insulin in Adult Patients With Type 2 Diabetes Mellitus Also Using Insulin Glargine | Phase 3 | Completed | 505 | Investigational Site Number 410202 · Investigational Site Number 410204 · Investigational Site Number 410205 외 1곳 | 2015-01 – 2016-02 |
| [NCT00494013](https://clinicaltrials.gov/study/NCT00494013) | Comparison of Two Basal Insulins for Patients With Type 2 Diabetes (IOOY) | Phase 3 | Completed | 442 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2007-08 – 2008-09 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 12건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-insulin_lispro-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200209624 | 휴마로그믹스25퀵펜주100단위/밀리리터(유전자재조합,인슐린라이스프로25%와 인슐린라이스프로프로타민현탁액75%혼합액) | 백색 멸균 현탁액이 충진된 펜모양의 프리필드 주사제 | 한국릴리(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200209624/EE) | 유효 |
| 200606924 | 휴마로그퀵펜주100단위/밀리리터(인슐린라이스프로,유전자재조합) | 무색투명한 액이 충진된 주사침이 없는 프리필드 펜 주입기 | 한국릴리(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606924/EE) | 유효 |
| 199806403 | 휴마로그주100단위/밀리리터(인슐린라이스프로) | 무색투명한 액이 충진된 바이알 | 한국릴리(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199806403/EE) | 유효 |
| 200807601 | 휴마로그믹스50퀵펜주100단위/밀리리터(인슐린라이스프로50%와 인슐린라이스프로프로타민현탁액50%혼합액) | 흰색 멸균 현탁액이 충진된 주사침이 없는 프리필드 펜 주입기 | 한국릴리(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200807601/EE) | 유효 |
| 201905666 | 휴마로그에이치디퀵펜주100단위/밀리리터(인슐린라이스프로,유전자재조합) | 무색투명한 액이 충진된 주사침이 없는 프리필드 펜 주입기 | 한국릴리(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201905666/EE) | 유효 |

위 표는 허가 6건 중 5건입니다.

<!-- licenses:end -->

이 밖에 룸제브퀵펜주(허가번호 202009277)도 있으며, 모두 한국릴리(유)가 허가받았습니다(허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261124c-insulin_lispro-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “이 밖에 룸제브퀵펜주(허가번호 202009277)를 포함해 총 6건이 유효하며, 모두 한국릴리(유)가 허가받은 단일제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-insulin_lispro-1 -->

<!-- review:begin kr-lf-20261225-insulin_lispro-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Insulin Lispro의 자료에는 허가 6건이 있고, 그중 6건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M281992]인슐린라이스프로 | 5 |
| 주성분 (MFDS 원문) | [M251028]인슐린라이스프로(숙주:EㆍcoliㆍK12RV308,벡터:pHKY694) | 1 |
| 업체 | 한국릴리(유) | 6 |
| 제형 구성 | 단일제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 6건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-insulin_lispro-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건의 상호작용이 조회되었으며, 이 중 일부를 아래에 정리했습니다.
  - 중등도: phenylephrine, acebutolol, acetazolamide, formoterol, pseudoephedrine, doxycycline, epinephrine, levonorgestrel, hydrocortisone, albiglutide, salbutamol, ethanol, hydrochlorothiazide, alogliptin, metformin, estradiol, alpelisib, ethinylestradiol
  - 경미: hydrocortisone (외용), alclometasone (외용)

주요 경고와 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
임상시험과 문헌이 전혀 없고 모델 예측(L5)만 있습니다. 인슐린은 동반 당뇨병을 치료할 수는 있지만, 난소염 자체에 대한 치료 기전은 확인되지 않았습니다.

**진행하려면 필요한 것:**
- 허가사항(MFDS 첨부문서)의 경고·금기 정보 확보 (현재 안전성 심사를 진행할 수 없는 상태)
- 작용 기전(MOA) 데이터 보충
- 자가면역성 난소염에서 인슐린의 직접적 효과를 시사하는 전임상 또는 임상 근거
- 자가면역 다내분비 증후군에 동반된 당뇨병 관리와 난소염 자체의 치료를 구분하는 분석

## 참고: 다른 예측 적응증

같은 약물에 대해 다음 적응증도 예측되었으나 모두 Hold 상태입니다.

| 순위 | 예측 적응증 | TxGNN 점수 | 근거 수준 | 비고 |
|-----|-----------|-----------|---------|------|
| 2 | 티아민 반응성 기능장애 증후군 | 0.9937 | L5 | 동반 당뇨병에 대한 대증 치료일 뿐, 새로운 적응증이 아닙니다. |
| 3 | 국소 강직 사지 증후군 | 0.9936 | L5 | 동반 당뇨병과 연관되며 신경학적 증상에는 효과가 없습니다. |
| 4 | 전형적 강직인간증후군 | 0.9936 | L5 | 항 GAD65 항체 및 제1형 당뇨병과의 연관성 때문으로 보입니다. |
| 5 | 옵시스모이형성증 | 0.9934 | L5 | INPPL1(SHIP2)을 통한 인슐린 신호 연관성은 추측 수준입니다. |
| 6 | 약물 유발 국소 지방이영양증 | 0.9909 | L5 | 인슐린 주사가 원인이 될 수 있어 연관성이 역전된 것으로 보이며, 오히려 해로울 수 있습니다. |
| 7 | 췌장 무형성증 | 0.9909 | L5 | 인슐린 보충은 표준 치료이나 인슐린 계열의 기존 용도이며, 확보된 문헌 1편(2형 당뇨병 인슐린 치료 리뷰, 2002)은 간접적으로만 관련됩니다. |
| 8 | 원심성 지방이영양증 | 0.9904 | L5 | 인슐린 치료와의 연관성이 확립되지 않았습니다. |
| 9 | 압박 유발 국소 지방위축증 | 0.9903 | L5 | 인슐린 주사 부위 지방위축과의 연관성으로 인한 모델상의 착시일 가능성이 있습니다. |

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Admelog (insulin lispro) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12ec9e3f-e2ac-43a1-b334-8b6538cf2bb0) |
| 2026-11-24 | 단일·복합 표기: “이 밖에 룸제브퀵펜주(허가번호 202009277)를 포함해 총 6건이 유…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 6건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

