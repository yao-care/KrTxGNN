---
layout: default
title: Pioglitazone Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 747
evidence_level: L5
indication_count: 9
drugbank_id: DB01132
monitor_inn: "Pioglitazone"
predicted_indications: ["opsismodysplasia", "classic stiff person syndrome", "focal stiff limb syndrome", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
last_modified_at: 2026-12-19
description: "Pioglitazone Hydrochloride: 예측 신규 적응증 옵시스모이형성증 (opsismodysplasia) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Pioglitazone Hydrochloride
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

## Pioglitazone Hydrochloride: 옵시스모이형성증 (opsismodysplasia)
{: .text-alpha }

## 한 문장 요약

Pioglitazone Hydrochloride는 PPAR-감마 작용 기전의 인슐린 감수성 개선제 계열 약물입니다.
TxGNN 모델은 **옵시스모이형성증(opsismodysplasia)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 뒷받침하는 임상시험이나 문헌은 **0건**으로 모델 예측 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200703463/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201603241/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200703462/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202002025/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706791/EE);  |
| 예측 신규 적응증 | 옵시스모이형성증 (opsismodysplasia) |
| TxGNN 예측 점수 | 0.9959 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Pioglitazone Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “ACTOS는 작용기전상 인슐린의 존재에 의존하는 티아졸리딘디온이다. ACTOS는 말초 및 간에서 인슐린 저항성을 감소시켜 인슐린 의존성 포도당 처리를 증가시키고 간의 포도당 생성을 감소시킨다. […] 피오글리타존은 인슐린 분비촉진제가 아니다.” 영어 원문: "ACTOS is a thiazolidinedione that depends on the presence of insulin for its mechanism of action. ACTOS decreases insulin resistance in the periphery and in the liver resulting in increased insulin-dependent glucose disposal and decreased hepatic glucose output. […] Pioglitazone is not an insulin secretagogue." ([DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c), 버전 2025-03-28; 확인일 2026-12-19). 알려진 정보에 따르면 이 약은 PPAR-감마 작용제로서 인슐린 감수성을 높이는 약물입니다.

옵시스모이형성증은 INPPL1 변이(SHIP2 결핍)로 발생하는 희귀 골격 이형성증으로, PI3K/인슐린 신호 경로와 관련이 있습니다. 인슐린 감수성 경로와의 이론적 연결은 상상할 수 있으나, PPAR-감마 작용이 성장판 병리에 관련된다는 근거는 현재 확인되지 않았습니다.

따라서 높은 예측 점수(0.9959)는 모델 계산값일 뿐이며, 이를 뒷받침하는 실제 연구 자료는 없습니다.

<!-- review:begin kr-lt-20261225-pioglitazone_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Pioglitazone Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01882907](https://clinicaltrials.gov/study/NCT01882907) | Safety and Efficacy Study to Compare Vildagliptin to Pioglitazone as Adding on Metformin in Type 2 Diabetes | Phase 4 | Completed | 287 | Busan Saint Mary's Medical Center · Dong-AUniversity Medical Center · Inje University Baik Hospital 외 12곳 | 2009-12 – 2013-03 |
| [NCT00494559](https://clinicaltrials.gov/study/NCT00494559) | The Effect of Pioglitazone on Neointima Volume and Inflammatory Markers | Phase 4 | Completed | 240 | Korea University Anam Hospital | 2007-07 – 2015-07 |
| [NCT02231021](https://clinicaltrials.gov/study/NCT02231021) | The Practical Evidence of Antidiabetic Combination Therapy in Korea | Phase 4 | Completed | 216 | Seoul St Mary's Hospital, The Catholic University of Korea | 2014-09 – 2019-01-28 |
| [NCT06972732](https://clinicaltrials.gov/study/NCT06972732) | A Phase IV Clinical Trial to Compare the Efficacy and Safety of Metformin+Sodium-Glucose Cotransporter 2 Inhibitor(SGLT2-i)+Thiazolidinedione (TZD) in… | Phase 4 | Recruiting | 204 | The Catholic University of Korea, Seoul St. Mary's Hospital | 2025-06-11 – 2026-10-01 |
| [NCT02315287](https://clinicaltrials.gov/study/NCT02315287) | Comparison of Lobeglitazone With Pioglitazone as Initial Triple Therapy for Diabetes Management | Phase 4 | Unknown | 190 | Seoul National University Bundang Hospital | 2014-09 – 2021-12-31 |
| [NCT02426294](https://clinicaltrials.gov/study/NCT02426294) | Comparison of Pioglitazone Versus Glimepiride in Type 2 Diabetes Inadequately Controlled With Metformin Plus Alogliptin | Phase 4 | Unknown | 154 | Pusan National University Hospital | 2015-02 – 2016-05 |
| [NCT03499704](https://clinicaltrials.gov/study/NCT03499704) | A Study to Evaluate the Effect of add-on Pioglitazone or Dapagliflozin in Participants With Type 2 Diabetes Mellitus Inadequately Controlled by DPP-4… | Phase 4 | Completed | 133 | The Catholic University of Korea, Bucheon, St. Marys Hospital · Seoul National University Bundang Hospital · The Catholic University of Korea, ST. Vincents Hospital 외 12곳 | 2020-02-11 – 2024-01-16 |
| [NCT06399835](https://clinicaltrials.gov/study/NCT06399835) | Enavogliflozin vs. Pioglitazone on Glucose and Atherosclerosis | Phase 4 | Recruiting | 120 | Seoul National University Bundang Hospital | 2024-02-01 – 2027-12-31 |
| [NCT06989723](https://clinicaltrials.gov/study/NCT06989723) | Pioglitazone and Empagliflozin for Fatty Liver Disease in Type 2 Diabetes | Phase 4 | Recruiting | 120 | Seoul National University Bundang Hospital | 2025-01-01 – 2027-06-30 |
| [NCT01972724](https://clinicaltrials.gov/study/NCT01972724) | Efficacy of Pioglitazone in Participants With Inadequately Controlled Type 2 Diabetes Mellitus Treated With Stable Triple Oral Therapy | Phase 4 | Completed | 114 | Chagwon · Daegu · Daejeon 외 6곳 | 2013-12-16 – 2016-10-17 |
| [NCT01331967](https://clinicaltrials.gov/study/NCT01331967) | The Effect of Pioglitazone on Neointima Volume and Characteristics Observed by Optical Coherence Tomography (OCT) | Phase 4 | Completed | 94 | Korea University Anam Hospital | 2011-02 – 2013-08 |
| [NCT01339143](https://clinicaltrials.gov/study/NCT01339143) | Compare the Effect of DPP-IV Inhibitor or TZD on Glycemic Variability and Oxidative Stress in Patient With 2 Diabetes | Phase 4 | Unknown | 80 | Korea University Anam Hospital | 2010-04 – 2013-05 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 31건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-pioglitazone_hydrochloride-1 -->

## 한국 시판 정보

단일 성분 제제 중 주요 허가는 다음과 같습니다. (전체 목록이 아닌 일부입니다.)

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200703201 | 케이토스정(피오글리타존염산염) | 이 약은 흰색의 원형정제이다. | 주식회사제뉴원사이언스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200703201/EE) | 유효 |
| 200703202 | 피오글리정(피오글리타존염산염) | 흰색 내지 회백색의 둥글고 볼록한 정제 | 성원애드콕제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200703202/EE) | 유효 |
| 200703230 | 글리타정(피오글리타존염산염) | 흰색의 원형 정제 | 풍림무약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200703230/EE) | 유효 |
| 200703462 | 피오나정(피오글리타존염산염) | 흰색의 원형 정제 | (주)휴온스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200703462/EE) | 유효 |
| 200703463 | 피오스타정(피오글리타존염산염) | 백색 내지 회백색의 볼록한 원통형 정제 | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200703463/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-pioglitazone_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pioglitazone Hydrochloride의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M235069]피오글리타존염산염 | 16 |
| 주성분 (MFDS 원문) | [M258339]다파글리플로진프로판디올수화물\|[M235069]피오글리타존염산염 | 2 |
| 주성분 (MFDS 원문) | [M223014]메트포르민염산염\|[M235069]피오글리타존염산염 | 1 |
| 업체 | 동국제약(주) | 1 |
| 업체 | (주)휴온스 | 1 |
| 업체 | 제이더블유중외제약(주) | 1 |
| 업체 | 경동제약(주) | 1 |
| 업체 | (주)다림바이오텍 | 1 |
| 업체 | 그 밖에 14종 | 14 |
| 제형 구성 | 단일제 | 16 |
| 제형 구성 | 복합제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pioglitazone_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
옵시스모이형성증에 대한 임상시험과 문헌이 없고 기전적 연결도 확립되지 않아, 모델 예측만 존재하는 L5 단계입니다.

**진행하려면 필요한 것:**
- 옵시스모이형성증을 직접 다루는 전임상 또는 임상 연구 자료
- PPAR-감마 작용과 INPPL1/SHIP2 경로 및 골격 성장 간의 기전 검증
- 약물의 작용 기전(MOA) 상세 데이터 확보
- 허가사항의 경고·금기 정보 확보

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

