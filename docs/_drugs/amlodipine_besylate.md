---
layout: default
title: Amlodipine Besylate
parent: 모델 예측만 (L5)
nav_order: 64
evidence_level: L5
indication_count: 9
drugbank_id: DB00381
monitor_inn: "Amlodipine"
predicted_indications: ["brain stem infarction", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "cerebral artery occlusion", "Braddock syndrome", "MRI defined brain infarct", "ABri amyloidosis", "intracerebral hemorrhage"]
last_modified_at: 2026-11-24
description: "Amlodipine Besylate: 예측 신규 적응증 뇌간 경색 (brain stem infarction) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Amlodipine Besylate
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

## Amlodipine Besylate: 뇌간 경색 (brain stem infarction)
{: .text-alpha }

## 한 문장 요약

Amlodipine Besylate는 칼슘 채널 차단제 계열의 약물로, 국내에서 단일제와 복합제 형태로 널리 시판되고 있습니다. TxGNN 모델은 **뇌간 경색(brain stem infarction)**에 효과가 있을 수 있다고 예측합니다. 다만 이 예측을 직접 뒷받침하는 임상시험과 문헌은 **0건**이어서, 현재는 모델 예측 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201805227/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201406182/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201400501/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200807530/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804866/EE);  |
| 예측 신규 적응증 | 뇌간 경색 (brain stem infarction) |
| TxGNN 예측 점수 | 0.9994 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Amlodipine Besylate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “암로디핀은 디히드로피리딘계 칼슘 길항제(칼슘 이온 길항제 또는 서통로 차단제)로서, 혈관 평활근 및 심근으로의 칼슘 이온의 막횡단 유입을 억제한다. 실험 자료에 따르면 암로디핀은 디히드로피리딘 결합 부위와 비디히드로피리딘 결합 부위 모두에 결합하는 것으로 시사된다.” 영어 원문: "Amlodipine is a dihydropyridine calcium antagonist (calcium ion antagonist or slow-channel blocker) that inhibits the transmembrane influx of calcium ions into vascular smooth muscle and cardiac muscle. Experimental data suggest that amlodipine binds to both dihydropyridine and nondihydropyridine binding sites." ([DailyMed: Sdamlo (amlodipine) prescribing information, Pangea Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=886a7f97-60a4-4206-a6c7-5206069ed487), 버전 2026-09-28; 확인일 2026-11-19). 알려진 정보에 따르면 Amlodipine은 혈관 평활근의 칼슘 유입을 차단하는 칼슘 채널 차단제입니다. 이 혈압 강하 작용은 뇌졸중 2차 예방에 기여할 가능성이 있습니다.

그러나 이번에 수집된 자료에는 뇌간 경색에서 Amlodipine을 검증한 연구가 없습니다. 예측 점수가 높은 것은 다른 뇌혈관 질환과의 연관성이 반영된 결과로 보이며, 뇌간 경색에 특화된 기전적 근거는 확인되지 않았습니다. 따라서 이 예측은 가설 수준으로 보아야 합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-amlodipine_besylate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Amlodipine Besylate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00407537](https://clinicaltrials.gov/study/NCT00407537) | Caduet vs Usual Care in Subjects With Hypertension and Additional Risk Factors | Phase 4 | Completed | 1531 | Pfizer Investigational Site | 2007-03 – 2009-10 |
| [NCT03951207](https://clinicaltrials.gov/study/NCT03951207) | Rosuvastatin/Amlodipine vs Atorvastatin/Amlodipine in Hypertension Patient With Dyslipidemia | Phase 4 | Completed | 259 | Daegu Catholic Univ. Medical Center | 2019-05-30 – 2021-09-29 |
| [NCT02294539](https://clinicaltrials.gov/study/NCT02294539) | Comparison of Effects Between Amlodipine and Hydrochlorothiazide in Combination With Losartan on 24-hr Central Blood Pressure in Hypertensive Patients | Phase 4 | Completed | 231 | Kyung Hee University Hospital at Gangdong | 2014-08 – 2016-05-18 |
| [NCT01120327](https://clinicaltrials.gov/study/NCT01120327) | A Pilot Study Exploring Efficacy and Safety of Amlodipine in the Stented Angina Patients | Phase 4 | Completed | 211 | Seoul National University Hospital | 2011-09 – 2014-12 |
| [NCT00460915](https://clinicaltrials.gov/study/NCT00460915) | Efficacy and Safety of Lacidipine and Amlodipine on Blood Pressure in Korean ISH Patients Aged 60 to 80 Years | Phase 4 | Completed | 204 | Korea University Guro Hospital | 2007-01 – 2010-02 |
| [NCT06041529](https://clinicaltrials.gov/study/NCT06041529) | Study to Evaluate the Efficacy and Safety of TEL/AML/CTD in Elderly Patients With Essential Hypertension | Phase 4 | Active Not Recruiting | 198 | Wonju Severance Christian Hospital · The Catholic University of Korea Bucheon St.Mary's Hospital · Pusan National University Yangsan Hospital 외 12곳 | 2023-10-18 – 2026-02-28 |
| [NCT03226340](https://clinicaltrials.gov/study/NCT03226340) | S-amlodipine+Chlorthalidone vs S-amlodipine+Telmisartan in Hypertension | Phase 4 | Unknown | 170 | Hallym University Medical Center · Kyung Hee University Hospital · Samsung Medical Center 외 6곳 | 2015-12-02 – 2018-03-31 |
| [NCT01964079](https://clinicaltrials.gov/study/NCT01964079) | Comparision of Blood Pressure Variability Between Amlodipine and Losartan | Phase 4 | Completed | 144 | Wonju Severance Christian Hospital | 2013-04 – 2017-05 |
| [NCT03666351](https://clinicaltrials.gov/study/NCT03666351) | Study to Evaluate the Effect on Improvement of LVH by the Control of BP in Hypertension Patients With AV Disease | Phase 4 | Completed | 128 | 10 Institutions Including Asan Medical Center | 2018-10-18 – 2022-07-25 |
| [NCT03847506](https://clinicaltrials.gov/study/NCT03847506) | Evaluate Efficacy and Safety of Ezetimibe/Rosuvastatin and Candesartan Cilexetil/Amlodipine Besylate Combination Tablets | Phase 4 | Completed | 127 | Bundang Seoul National University Hospital | 2018-07-05 – 2020-12-02 |
| [NCT04120753](https://clinicaltrials.gov/study/NCT04120753) | Clinical Trial to Evaluate the Efficacy and Safety of OLOMAX Tab | Phase 4 | Completed | 106 | Daewoong pharmatceutical | 2019-08-26 – 2021-07-06 |
| [NCT02973035](https://clinicaltrials.gov/study/NCT02973035) | Amlodipine Versus Valsartan for Improvement of Diastolic Dysfunction Associated With Hypertension | Phase 4 | Completed | 104 | Busan Baik Hospital · Busan University Hospital · Chungnam University Hospital 외 1곳 | 2016-12 – 2020-01-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 108건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-amlodipine_besylate-1 -->

## 한국 시판 정보

주요 허가 5건입니다. 허가 적응증의 상세 내용은 각 허가사항 문서를 참조하세요.

<!-- review:begin kr-lic-20261124c-amlodipine_besylate-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “단일 성분 제품 중 주요 허가 5건입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목에는 단일 성분 제제와 복합 성분 제제가 함께 있습니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-amlodipine_besylate-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201400501 | 디아딘정(암로디핀베실산염) | 흰색의 팔각형 나정 | 에스피씨(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201400501/EE) | 유효 |
| 201804866 | 로바스크정(암로디핀베실산염) | 흰색의 팔각형 정제 | (주)인트로바이오파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804866/EE) | 유효 |
| 201505922 | 암로베실정5mg(암로디핀베실산염) | 흰색의 팔각형 나정 | 화일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201505922/EE) | 유효 |
| 201500483 | 휴온스암로디핀정5mg(암로디핀베실산염) | 흰색의 팔각형 정제 | (주)휴온스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201500483/EE) | 유효 |
| 201603362 | 에이디핀정(암로디핀베실산염) | 흰색의 팔각형 정제 | 아이큐어(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201603362/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-amlodipine_besylate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Amlodipine Besylate의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222875]암로디핀베실산염 | 8 |
| 주성분 (MFDS 원문) | [M222875]암로디핀베실산염\|[M223356]히드로클로로티아지드\|[M257074]올메사르탄메독소밀 | 3 |
| 주성분 (MFDS 원문) | [M249673]로사르탄칼륨\|[M222875]암로디핀베실산염 | 2 |
| 주성분 (MFDS 원문) | [M222875]암로디핀베실산염\|[M102509]올메사탄메독소밀 | 1 |
| 주성분 (MFDS 원문) | [M222875]암로디핀베실산염\|[M215219]아토르바스타틴칼슘삼수화물 | 1 |
| 주성분 (MFDS 원문) | [M256664]아토르바스타틴칼슘수화물\|[M090403]발사르탄\|[M222875]암로디핀베실산염 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 3종 | 3 |
| 업체 | 제이더블유중외제약(주) | 2 |
| 업체 | 에이치케이이노엔(주) | 2 |
| 업체 | (주)한독 | 1 |
| 업체 | 에스피씨(주) | 1 |
| 업체 | 명인제약(주) | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 복합제 | 11 |
| 제형 구성 | 단일제 | 8 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-amlodipine_besylate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
뇌간 경색에 대해 모델 예측만 있고, 이를 직접 검증한 임상시험이나 문헌이 없습니다(L5). 기전 데이터와 허가사항 기반 안전성 정보도 확보되지 않아 다음 단계로 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 뇌간 경색을 직접 다룬 임상시험 또는 문헌 근거
- 상세한 약물 작용 기전(MOA) 데이터
- 허가사항(경고, 금기)의 안전성 정보 확인
- 뇌졸중 환경에서의 혈압 목표와 저혈압 위험을 검토하는 안전성 계획

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Sdamlo (amlodipine) prescribing information, Pangea Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=886a7f97-60a4-4206-a6c7-5206069ed487) |
| 2026-11-24 | 단일·복합 표기: “단일 성분 제품 중 주요 허가 5건입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

