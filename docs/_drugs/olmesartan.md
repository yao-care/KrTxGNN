---
layout: default
title: Olmesartan
parent: 모델 예측만 (L5)
nav_order: 562
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Olmesartan: 예측 신규 적응증 프린츠메탈 협심증 (Prinzmetal angina) (근거 수준 L5). 기존 적응증: 암로디핀과 올메사르탄메독소밀의 복합요법으로 혈압이 적절하게 조절되지 않는 본태성 고혈압"
monitor_inn: "olmesartan"
predicted_indications: ["Prinzmetal angina", "hypotrichosis simplex of the scalp", "migraine disorder", "alopecia", "pulmonary hypertension", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "kyphoscoliotic heart disease", "open-angle glaucoma"]
---

# Olmesartan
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

## Olmesartan: 고혈압에서 프린츠메탈 협심증으로
{: .text-alpha }

## 한 문장 요약

Olmesartan은 안지오텐신 II 수용체 차단제(ARB)로, 한국에서는 단독제 및 암로디핀·히드로클로로티아지드·로수바스타틴과의 복합제 형태로 시판되고 있습니다. TxGNN 모델은 **프린츠메탈 협심증(Prinzmetal angina)**에 효과가 있을 수 있다고 예측하지만, 이를 지지하는 **임상시험과 문헌은 한 건도 확인되지 않았습니다**. 한편 순위 3위의 **편두통(migraine disorder)**은 관련 문헌 3편이 있어 상대적으로 더 탐색할 가치가 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 암로디핀과 올메사르탄메독소밀의 복합요법으로 혈압이 적절하게 조절되지 않는 본태성 고혈압 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201805262/EE)) |
| 예측 신규 적응증 | 프린츠메탈 협심증 (Prinzmetal angina) |
| TxGNN 예측 점수 | 0.9984 |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Olmesartan 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “안지오텐신 II는 안지오텐신 전환효소(ACE, kininase II)가 촉매하는 반응에 의해 안지오텐신 I로부터 생성된다. 안지오텐신 II는 레닌-안지오텐신계의 주요 승압 물질로서, 혈관 수축, 알도스테론의 합성 및 분비 촉진, 심장 자극 및 나트륨의 신장 재흡수 등의 작용을 나타낸다. […] 올메사르탄은 혈관 평활근에서 안지오텐신 II가 AT 1 수용체에 결합하는 것을 선택적으로 차단함으로써 안지오텐신 II의 혈관 수축 작용을 차단한다.” 영어 원문: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation and renal reabsorption of sodium. […] Olmesartan blocks the vasoconstrictor effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in vascular smooth muscle." ([DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df), 버전 2025-09-23; 확인일 2026-12-01). 알려진 정보에 따르면 olmesartan은 AT1 수용체 차단제로, 혈관 긴장도를 낮추고 혈관내피 기능 이상을 완화할 수 있어 혈관 연축성 협심증에도 간접적으로 관련될 가능성이 있습니다.

다만 이는 가설 수준입니다. 이번 평가에서 프린츠메탈 협심증에 대한 임상시험이나 문헌이 확인되지 않았으며, 이 질환의 표준 치료는 칼슘채널차단제와 질산염입니다.

**다른 예측 적응증 참고 (상위 10개 중)**
- **편두통 (3위)**: 레닌-안지오텐신계 조절이 혈관 긴장도, 교감신경 활동, 신경염증에 영향을 줄 수 있다는 가설이 있습니다. 근거 수준 L3이며, 소규모 연구와 메타분석이 있으나 candesartan에 비해 olmesartan 고유의 RCT 근거는 약합니다.
- **폐동맥 고혈압 (5위)**: 쥐 모델에서 폐혈관 리모델링 완화 가능성이 시사되었으나(L4), 사람 대상 효능 데이터는 없습니다.
- **녹내장 (10위)**: 안구 내 레닌-안지오텐신계 가설이 있으나 olmesartan 특이 데이터가 없습니다.
- **탈모 관련 질환 (2, 4, 6, 7위)**, **뇌간 조짐 편두통(8위)**, **척추후만성 심장질환(9위)**: 기전적 연결이 불분명하거나 근거가 없으며, 특히 탈모 관련 예측의 점수는 TxGNN 모델(딥러닝)이 학습한 관련 질환 간 유사성을 반영한 것일 수 있고 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 프린츠메탈 협심증과 관련된 임상시험 등록이 없습니다.

## 문헌 근거

현재 프린츠메탈 협심증과 관련된 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-olmesartan-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Olmesartan을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02495324](https://clinicaltrials.gov/study/NCT02495324) | Fimasartan Achieving SBP Target (FAST) Study | Phase 4 | Completed | 369 | The Catholic University of Korea, Seoul St.Mary's Hospital · The Catholic University of Korea, Incheon St.Mary's Hospital · The Catholic University of Korea, St. Paul's Hospital 외 5곳 | 2015-06 – 2017-05 |
| [NCT04061824](https://clinicaltrials.gov/study/NCT04061824) | Clinical Study to Evaluate Adherence Improvement Fixed-dose Combination of Olostar Tab. in Patients With Hypertension and Dyslipidemia | Phase 4 | Completed | 150 | Division of Cardiology, Severance Cardiovascular Hospital, Yonsei University Health System, 50 Yonsei-ro, Seodaemun-gu | 2016-05-24 – 2018-12-20 |
| [NCT04120753](https://clinicaltrials.gov/study/NCT04120753) | Clinical Trial to Evaluate the Efficacy and Safety of OLOMAX Tab | Phase 4 | Completed | 106 | Daewoong pharmatceutical | 2019-08-26 – 2021-07-06 |
| [NCT05189015](https://clinicaltrials.gov/study/NCT05189015) | Effect of Olmesartan on Angiotensin(1-7) Levels and Vascular Functions in Diabetes and Hypertension | Phase 4 | Completed | 80 | Seoul National University Bundang Hospital | 2021-01-01 – 2023-06-30 |
| [NCT02373462](https://clinicaltrials.gov/study/NCT02373462) | Effect of olmesaRtan on Walking distancE and quaLIty of lifE in Peripheral Artery Disease Patients With Hypertension Treated For Intermittent Claudica… | Phase 4 | Terminated | 1 | Division of Cardiology, Department of Internal Medicine, Severance Hospital | 2015-08-25 – 2015-11-17 |
| [NCT01785472](https://clinicaltrials.gov/study/NCT01785472) | Efficacy and Safety of LCZ696 in Comparison to Olmesartan in Asian Patients With Essential Hypertension | Phase 3 | Completed | 1438 | Novartis Investigative Site | 2013-04 – 2014-08 |
| [NCT01615198](https://clinicaltrials.gov/study/NCT01615198) | Efficacy and Safety of LCZ696 in Comparison to Olmesartan in Elderly Patients With Essential Hypertension | Phase 3 | Completed | 588 | Novartis Investigative Site | 2012-08 – 2013-07 |
| [NCT03009487](https://clinicaltrials.gov/study/NCT03009487) | A Clinical Trial to Evaluate the Efficacy and Safety of Olmesartan/Amlodipine/Rosuvastatin Combination Treatment in Patients With Concomitant Hyperten… | Phase 3 | Completed | 265 | Seoul national university bundang hospital | 2017-01 – 2018-04 |
| [NCT04161001](https://clinicaltrials.gov/study/NCT04161001) | Clinical Trail to Evaluate the Efficacy and Safety of DWJ1451 | Phase 3 | Unknown | 237 | Yonsei University Health System, Severance Hospital | 2019-11-20 – 2022-02-02 |
| [NCT01764295](https://clinicaltrials.gov/study/NCT01764295) | Clinical Study for Patients With Hypertension Associated With Dyslipidemia | Phase 3 | Completed | 150 | Seoul National University Hospital | 2012-09 – 2013-07 |
| [NCT02516826](https://clinicaltrials.gov/study/NCT02516826) | The Effect of Rosuvastatin and Olmesartan on the Progression of Coronary Atherosclerotic Disease | Phase 2 | Unknown | 504 | Cardiac and Vascular Center; Samsung Medical Center | 2015-08 – 2018-08 |
| [NCT01692301](https://clinicaltrials.gov/study/NCT01692301) | Study of the Safety and Efficacy of LCZ696 on Arterial Stiffness in Elderly Patients With Hypertension | Phase 2 | Completed | 454 | Novartis Investigative Site | 2012-12 – 2015-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 17건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-olmesartan-1 -->

## 한국 시판 정보

주요 허가 5건입니다. 허가 적응증은 문서 링크로만 제공되어 구체적 문구를 표기하지 못했습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200400472 | 올메텍정20밀리그램(올메사르탄메독소밀) | 흰색의 원형 필름 코팅 정제 | (주)대웅제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400472/EE) | 유효 |
| 201100827 | 벨메텍정10밀리그램(올메사르탄메독소밀) | 흰색의 원형 필름코팅정 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201100827/EE) | 유효 |
| 201805262 | 뉴비카플러스정5/20/12.5밀리그램 | 흰 주황색의 원형 필름코팅정제 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201805262/EE) | 유효 |
| 202000708 | 올로맥스정40/5/10밀리그램(올메사르탄메독소밀, 암로디핀, 로수바스타틴) | 연분홍색의 원형 필름코팅정제 | (주)대웅제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202000708/EE) | 유효 |
| 201405045 | 세비살탄정 10/40밀리그램 | 적갈색의 원형 필름코팅정제 | 동아에스티(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201405045/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-olmesartan-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Olmesartan의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222875]암로디핀베실산염\|[M223356]히드로클로로티아지드\|[M257074]올메사르탄메독소밀 | 4 |
| 주성분 (MFDS 원문) | [M269761]올메사르탄메독소밀\|[M095744]로수바스타틴칼슘 | 2 |
| 주성분 (MFDS 원문) | [M222875]암로디핀베실산염\|[M257074]올메사르탄메독소밀 | 2 |
| 주성분 (MFDS 원문) | [M102509]올메사탄메독소밀\|[M102534]암로디핀오로트산염 | 2 |
| 주성분 (MFDS 원문) | [M257074]올메사르탄메독소밀 | 2 |
| 주성분 (MFDS 원문) | [M102509]올메사탄메독소밀\|[M222875]암로디핀베실산염\|[M223356]히드로클로로티아지드 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 7종 | 7 |
| 업체 | 대우제약(주) | 2 |
| 업체 | 동아에스티(주) | 2 |
| 업체 | (주)대웅제약 | 2 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | 안국약품(주) | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 복합제 | 16 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-olmesartan-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 94건이 확인되었으며, 이 중 주요(Major) 등급은 다음과 같습니다.
  - 탄산수소칼륨(Potassium bicarbonate)
  - 염화칼륨(Potassium chloride)

  이는 고칼륨혈증 위험과 관련된 병용으로 보입니다.
- **중등도(Moderate) 상호작용**: 히드로코르티손, 엘룩사돌린, 엑세나타이드, 다수의 인슐린 제제, 폴리에틸렌글리콜 전해질액 등이 있습니다.
- **참고**: 태아 신장 발달에 영향을 줄 수 있어 임신 중에는 ARB 사용이 금기로 알려져 있으며, 임신 중 olmesartan 중단 후 양수지수가 회복된 사례 보고(2026)가 있습니다. 그 밖의 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
프린츠메탈 협심증은 높은 TxGNN 점수에도 불구하고 임상시험과 문헌이 전무하며(L5), 기존 표준 치료(칼슘채널차단제, 질산염)가 확립되어 있습니다. 다른 예측 중에서는 편두통(L3)이 가장 근거가 있어 별도의 연구 질문으로 검토할 만합니다.

**진행하려면 필요한 것:**
- 허가사항(경고 및 금기)의 확보와 분석: 현재 안전성 선별 단계로 넘어갈 수 없는 상태입니다.
- 작용 기전(MOA) 데이터 보완 (DrugBank 조회)
- 프린츠메탈 협심증에 대한 체계적 문헌 및 임상시험 재검색, 혈관 연축 관련 전임상 근거 확보
- 편두통을 우선 후보로 검토할 경우, olmesartan 단독 대상의 전향적 연구 설계 및 candesartan 근거와의 비교
- 한국 허가 적응증 원문 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

