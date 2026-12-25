---
layout: default
title: Empagliflozin
parent: 모델 예측만 (L5)
nav_order: 307
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Empagliflozin: 예측 신규 적응증 전형적 강직인간증후군 (Classic Stiff Person Syndrome) (근거 수준 L5). 기존 적응증: 이 약은 성인 제 2형 당뇨병 환자의 혈당조절을 향상시키기 위해 식사요법 및 운동요법의 보조제로 투여한다…"
monitor_inn: "EMPAGLIFLOZIN"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia"]
---

# Empagliflozin
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Empagliflozin: 제2형 당뇨병에서 고전형 강직인간증후군으로
{: .text-alpha }

## 한 문장 요약

Empagliflozin은 SGLT2 억제제로, 한국에서 당뇨병 치료제로 허가되어 시판되고 있습니다.
TxGNN 모델은 **전형적 강직인간증후군(Classic Stiff Person Syndrome)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다. 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 성인 제 2형 당뇨병 환자의 혈당조절을 향상시키기 위해 식사요법 및 운동요법의 보조제로 투여한다. 1. 이 약은 단독요법으로 투여한다. 2. 이 약은 다음의 경우 병용요법으로 투여한다. - 이전 당뇨병 약물치료를 받은 경험이 없으며 단독요법으로 충분한 혈당 조절이 어려운 경우… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202102113/EE)) |
| 예측 신규 적응증 | 전형적 강직인간증후군 (Classic Stiff Person Syndrome) |
| TxGNN 예측 점수 | 0.9906 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

> 같은 점수(0.9906)로 국소 강직사지증후군(focal stiff limb syndrome), 0.9903로 옵시스모이형성증(opsismodysplasia)도 예측되었습니다. 이 둘도 근거는 모델 예측뿐입니다.

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Empagliflozin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “엠파글리플로진은 사구체 여과액으로부터 포도당을 순환계로 재흡수하는 데 관여하는 주된 수송체인 SGLT2의 억제제이다. 엠파글리플로진은 SGLT2를 억제함으로써 여과된 포도당의 신장 재흡수를 감소시키고 포도당의 신장 역치를 낮추어 요중 포도당 배설을 증가시킨다.” 영어 원문: "Empagliflozin is an inhibitor of SGLT2, the predominant transporter responsible for reabsorption of glucose from the glomerular filtrate back into the circulation. By inhibiting SGLT2, empagliflozin reduces renal reabsorption of filtered glucose and lowers the renal threshold for glucose, and thereby increases urinary glucose excretion." ([DailyMed: Jardiance (empagliflozin) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=faf3dd6a-9cd0-39c2-0d2e-232cb3f67565), 버전 2026-11-10; 확인일 2026-11-19). 알려진 정보에 따르면 empagliflozin은 SGLT2 억제제로, 신장에서 포도당 재흡수를 막아 소변 포도당 배설을 늘리고 혈당을 낮춥니다.

강직인간증후군은 GABA 신경전달과 글루탐산 탈탄산효소(GAD65)가 관여하는 자가면역성 신경질환입니다. 제1형 당뇨병 등 다른 자가면역질환과 자주 동반됩니다. 이번 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있으나 생물학적 근거는 아닙니다. SGLT2 억제가 이 질환의 병태생리에 직접 작용한다는 경로는 확립되어 있지 않습니다.

국소 경직 사지 증후군은 강직인간증후군 스펙트럼의 변이형으로, 점수가 같아(0.9906) TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성에서 비롯된 것으로 보입니다. 옵시스모이형성증(0.9903)은 INPPL1(SHIP2) 변이로 생기는 희귀 골이형성증입니다. SHIP2는 PI3K/인슐린 신호를 조절하므로 개념적 연결은 가능하지만 추측 수준입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-empagliflozin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Empagliflozin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06642623](https://clinicaltrials.gov/study/NCT06642623) | A Prospective Trial of Enavogliflozin to Evaluate Cardio-renal Outcome in Type 2 Diabetes Mellitus Patients | Phase 4 | Recruiting | 2862 | Department of Internal Medicine, Yonsei University College of Medicine, 50-1 Yonsei-ro, Seodaemun-gu, Seoul 03722, Republic of Korea | 2024-01-22 – 2030-12-31 |
| [NCT03877406](https://clinicaltrials.gov/study/NCT03877406) | Effect of Empagliflozin on Body Composition and Ketones | Phase 4 | Unknown | 200 | Seoul National University Bundang Hospital | 2018-08-01 – 2023-12-31 |
| [NCT07365358](https://clinicaltrials.gov/study/NCT07365358) | Evaluate the Efficacy and Safety of Empagliflozin or Glimepiride Combination Therapy in Type 2 Diabetes Mellitus Patients | Phase 4 | Not Yet Recruiting | 200 | Kyung Hee University Hospital at Gangdong | 2026-03 – 2027-08 |
| [NCT07776054](https://clinicaltrials.gov/study/NCT07776054) | Clinical Impact of SGLT2 Inhibitor After DC Cardioversion in Persistent AF With HFpEF | Phase 4 | Recruiting | 200 | Samsung Medical Center | 2024-02-01 – 2027-09-01 |
| [NCT07442006](https://clinicaltrials.gov/study/NCT07442006) | Glycemic Variability of Combination Therapies in T2DM | Phase 4 | Recruiting | 178 | The Catholic University of Korea, Bucheon St. Mary's Hospital, Principal Investigator | 2025-10-29 – 2027-03-31 |
| [NCT06989723](https://clinicaltrials.gov/study/NCT06989723) | Pioglitazone and Empagliflozin for Fatty Liver Disease in Type 2 Diabetes | Phase 4 | Recruiting | 120 | Seoul National University Bundang Hospital | 2025-01-01 – 2027-06-30 |
| [NCT03208465](https://clinicaltrials.gov/study/NCT03208465) | Empagliflozin Versus Sitagliptin Therapy for Improvement of Myocardial Perfusion Reserve in Diabetic Patients With Coronary Artery Disease | Phase 4 | Completed | 100 | Asan Medical Center | 2017-08-07 – 2019-08-01 |
| [NCT03646292](https://clinicaltrials.gov/study/NCT03646292) | Antidiabetic Drugs for Steatotic Liver Disease | Phase 4 | Completed | 51 | Department of Internal Medicine, Yonsei University College of Medicine, 50-1 Yonsei-ro, Seodaemun-gu, Seoul 03722, Republic of Korea | 2018-12-06 – 2022-06-16 |
| [NCT06846411](https://clinicaltrials.gov/study/NCT06846411) | The EMPA-FIT Study | Phase 4 | Recruiting | 46 | SNUBH | 2024-01-01 – 2025-12-31 |
| [NCT07064473](https://clinicaltrials.gov/study/NCT07064473) | EASi-PROTKT™ - A Study to Test Vicadrostat (BI 690517) Taken Together With Empagliflozin in People With Type 2 Diabetes, High Blood Pressure, and Card… | Phase 3 | Recruiting | 11800 | Korea University Ansan Hospital · The Catholic University of Korea, Bucheon St.Mary's Hospital · Inje University Busan Paik Hospital 외 14곳 | 2025-07-22 – 2029-12-21 |
| [NCT06531824](https://clinicaltrials.gov/study/NCT06531824) | EASi-KIDNEY™ (The Studies of Heart & Kidney Protection With BI 690517 in Combination With Empagliflozin) | Phase 3 | Active Not Recruiting | 8371 | Korea University Ansan Hospital · Pusan National University Hospital · Soon Chun Hyang University Hospital Cheonan 외 15곳 | 2024-08-30 – 2026-12-31 |
| [NCT01131676](https://clinicaltrials.gov/study/NCT01131676) | BI 10773 (Empagliflozin) Cardiovascular Outcome Event Trial in Type 2 Diabetes Mellitus Patients (EMPA-REG OUTCOME). | Phase 3 | Completed | 7064 | 1245.25.82030 Boehringer Ingelheim Investigational Site · 1245.25.82018 Boehringer Ingelheim Investigational Site · 1245.25.82021 Boehringer Ingelheim Investigational Site 외 14곳 | 2010-07 – 2015-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 42건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-empagliflozin-1 -->

## 한국 시판 정보

허가 적응증 본문은 이번 데이터에 포함되지 않아 허가증 문서에서 확인해야 합니다.

<!-- review:begin kr-lic-20261105-empagliflozin-1 -->

> **검토 정정 (2026-11-05)**: 원래 문장: “20건이 모두 유효한 허가입니다. 이 중 주요 5건입니다. 허가 적응증 본문은 이번 데이터에 포함되지 않아 허가증 문서에서 확인해야 합니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-empagliflozin-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202102113 | 엔피앙정25밀리그램(엠파글리플로진) | 연한 노란색의 양면이 볼록한 타원형 필름코팅정 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202102113/EE) | 유효 |
| 202105545 | 네오엠파정25밀리그램(엠파글리플로진) | 연한 노란색의 타원형 필름코팅정 | (주)녹십자 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202105545/EE) | 유효 |
| 202105908 | 셀파엠정10밀리그램(엠파글리플로진) | 연한 노란색의 원형 필름코팅정 | (주)셀트리온제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202105908/EE) | 유효 |
| 202302733 | 엠파메타정12.5/500밀리그램 | 연한 갈색빛이 있는 자주색의 양면이 볼록한 타원형 필름코팅정 | 삼성제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202302733/EE) | 유효 |
| 202302840 | 트라디앙정10/5밀리그램(엠파글리플로진,리나글립틴) | 연한 노란색의 삼각형 필름코팅정 | (주)동구바이오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202302840/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-empagliflozin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Empagliflozin의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M260057]엠파글리플로진\|[M244179]메트포르민염산염 | 11 |
| 주성분 (MFDS 원문) | [M260057]엠파글리플로진 | 5 |
| 주성분 (MFDS 원문) | [M260057]엠파글리플로진\|[M252996]리나글립틴 | 2 |
| 주성분 (MFDS 원문) | [M260057]엠파글리플로진\|[M268745]리나글립틴(미분화) | 1 |
| 업체 | (주)메디카코리아 | 2 |
| 업체 | 아주약품(주) | 2 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | (주)녹십자 | 1 |
| 업체 | (주)셀트리온제약 | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 복합제 | 14 |
| 제형 구성 | 단일제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-empagliflozin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 다음은 일부입니다(DDInter 기준).
  - 중등도(Moderate): phenylephrine, acebutolol, acetazolamide, formoterol, pseudoephedrine, nifedipine, epinephrine, ethinylestradiol, hydrocortisone, salbutamol, ethanol, furosemide 등
  - 경미(Minor): 국소 hydrocortisone, 국소 alclometasone
- **신규 적응증 관련 유의점**: 옵시스모이형성증처럼 소아 골격계 질환에 사용할 경우 체액 감소, 케토산증, 뼈·무기질 대사에 미치는 영향을 신중히 검토해야 합니다.

경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
세 가지 예측 모두 임상시험과 문헌 근거가 없는 모델 예측(L5)뿐이며, SGLT2 억제와 해당 질환 사이에 직접적인 기전 경로도 확립되어 있지 않습니다. 허가사항의 경고·금기 정보도 확보되지 않아 안전성 검토를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(경고, 금기, 적응증) 확보 및 분석
- DrugBank에서 작용 기전(MOA) 데이터 확보
- 강직인간증후군과 SGLT2 억제의 연관성을 다룬 전임상 또는 기전 연구 문헌 조사
- 자가면역 신경질환 환자에서의 안전성 검토 (해당 환자군에서의 사용 경험 포함)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-05 | 삭제: “20건이 모두 유효한 허가입니다. 이 중 주요 5건입니다” | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Jardiance (empagliflozin) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=faf3dd6a-9cd0-39c2-0d2e-232cb3f67565) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

