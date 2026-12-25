---
layout: default
title: Telmisartan
parent: 모델 예측만 (L5)
nav_order: 721
evidence_level: L5
indication_count: 9
monitor_inn: "Telmisartan"
predicted_indications: ["Prinzmetal angina", "brain stem infarction", "ABri amyloidosis", "cerebral artery occlusion", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "intracerebral hemorrhage", "Braddock syndrome"]
last_modified_at: 2026-11-24
description: "Telmisartan: 예측 신규 적응증 변이형 협심증 (Prinzmetal angina) (근거 수준 L5). 기존 적응증: 텔미사르탄 또는 암로디핀 단독요법으로 혈압이 적절하게 조절되지 않는 본태성 고혈압"
---

# Telmisartan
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

## Telmisartan: 한국 허가 제품에서 변이형 협심증(Prinzmetal angina)으로
{: .text-alpha }

## 한 문장 요약

Telmisartan은 안지오텐신 II 1형(AT1) 수용체 차단제로, 한국에서 단일제와 복합제 형태로 다수 허가되어 있습니다.
TxGNN 모델은 **변이형 협심증(Prinzmetal angina)**에 효과가 있을 수 있다고 예측하지만(점수 0.9998), 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 현재는 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 텔미사르탄 또는 암로디핀 단독요법으로 혈압이 적절하게 조절되지 않는 본태성 고혈압 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201605614/EE)) |
| 예측 신규 적응증 | 변이형 협심증 (Prinzmetal angina) |
| TxGNN 예측 점수 | 0.9998 |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Telmisartan 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Angiotensin II는 안지오텐신 전환효소(ACE, kininase II)가 촉매하는 반응에서 angiotensin I로부터 생성된다. Angiotensin II는 레닌-안지오텐신계의 주요 승압 물질로, 그 작용에는 혈관수축, 알도스테론의 합성 및 분비 자극, 심장 자극, 나트륨의 신장 재흡수가 포함된다. […] Telmisartan은 혈관 평활근 및 부신 등 여러 조직에서 angiotensin II가 AT 1 수용체에 결합하는 것을 선택적으로 차단함으로써 angiotensin II의 혈관수축 및 알도스테론 분비 작용을 차단한다.” 영어 원문: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the reninangiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation, and renal reabsorption of sodium. […] Telmisartan blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in many tissues, such as vascular smooth muscle and the adrenal gland." ([DailyMed: telmisartan prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56a72ddf-c2a2-45ce-91b1-1fcfbff52c10), 버전 2026-11-02; 확인일 2026-11-19). 다만 Telmisartan은 AT1 수용체 차단제이면서 PPAR-gamma를 부분적으로 활성화하는 것으로 알려져 있습니다. 이 두 작용이 혈관 내피 기능을 개선하고 혈관 연축을 줄일 가능성이 있어, 변이형 협심증의 병태(관상동맥 연축)와 이론상 연결됩니다.

그러나 이는 가설 수준의 설명입니다. 이 질환과 Telmisartan을 직접 연구한 임상시험이나 문헌이 확인되지 않았습니다. 기존 적응증과 신규 적응증의 유사성도 아직 평가되지 않았습니다. 높은 TxGNN 점수만으로 효능을 기대하기는 어렵습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-telmisartan-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Telmisartan을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00153101](https://clinicaltrials.gov/study/NCT00153101) | Effectiveness and Safety of Ramipril Alone Compared With Telmisartan Alone and in Combination With Ramipril in Patients at High Risk for Cardiovascula… | Phase 4 | Completed | 31546 | 502.373.0763 Boehringer Ingelheim Investigational Site · 502.373.0764 Boehringer Ingelheim Investigational Site · 502.373.0755 Boehringer Ingelheim Investigational Site 외 7곳 | 2001-11 |
| [NCT00926289](https://clinicaltrials.gov/study/NCT00926289) | Telmisartan 80mg Plus Hydrochlorothiazide 25mg First Line in Moderate or Severe Hypertension | Phase 4 | Completed | 894 | 502.550.82008 Boehringer Ingelheim Investigational Site · 502.550.82009 Boehringer Ingelheim Investigational Site · 502.550.82001 Boehringer Ingelheim Investigational Site 외 10곳 | 2009-06 |
| [NCT00153023](https://clinicaltrials.gov/study/NCT00153023) | 1 Year Trial Telmisartan 80 mg Versus Valsartan 160 mg in Hypertensive Type 2 Diabetic Patients With Overt Nephropathy | Phase 4 | Completed | 885 | Keimyung University Dongsan Medical Center · Yonsei University Medical Center | 2003-04 – 2005-12 |
| [NCT00168857](https://clinicaltrials.gov/study/NCT00168857) | A Prospective, Randomised, Double-blind, Double-dummy, Forced-titration, Multicentre, Parallel Group, One Year Treatment Trial to Compare Telmisartan… | Phase 4 | Completed | 860 | Dongsan Medical Center · National Health Insurance Corporation, Ilsan Hospital · Yongdong Severance Hospital | 2003-07-09 |
| [NCT00239538](https://clinicaltrials.gov/study/NCT00239538) | SMOOTH - Blood Pressure Control in Diabetic/Obese Patients | Phase 4 | Completed | 840 | Inje University Pusan Hospital · Yeungnam University Medical Center · Korea University Medical Center | 2003-01 – 2004-12 |
| [NCT00865020](https://clinicaltrials.gov/study/NCT00865020) | Efficacy and Safety of Aliskiren 300 mg Compared to Telmisartan 80 mg After 1 Week of Treatment Withdrawal | Phase 4 | Completed | 822 | Investigative Site | 2009-03 – 2010-06 |
| [NCT03550859](https://clinicaltrials.gov/study/NCT03550859) | HMG-CoA Reductase add-on in Chronic Kidney Disease Patients With Proteinuria | Phase 4 | Unknown | 374 | Wonju Severance Christian Hospital · Hallym University Sacred Heart Hospital · Seoul National University Bundang Hospital 외 13곳 | 2018-06-05 – 2021-12 |
| [NCT06041529](https://clinicaltrials.gov/study/NCT06041529) | Study to Evaluate the Efficacy and Safety of TEL/AML/CTD in Elderly Patients With Essential Hypertension | Phase 4 | Active Not Recruiting | 198 | Wonju Severance Christian Hospital · The Catholic University of Korea Bucheon St.Mary's Hospital · Pusan National University Yangsan Hospital 외 12곳 | 2023-10-18 – 2026-02-28 |
| [NCT03226340](https://clinicaltrials.gov/study/NCT03226340) | S-amlodipine+Chlorthalidone vs S-amlodipine+Telmisartan in Hypertension | Phase 4 | Unknown | 170 | Hallym University Medical Center · Kyung Hee University Hospital · Samsung Medical Center 외 6곳 | 2015-12-02 – 2018-03-31 |
| [NCT06431477](https://clinicaltrials.gov/study/NCT06431477) | Efficacy and Safety of Telmisartan Compared With Losartan | Phase 4 | Unknown | 98 | Severance Hospital | 2023-04-19 – 2025-10-31 |
| [NCT03267329](https://clinicaltrials.gov/study/NCT03267329) | Duowell® vs. Telmisartan Monotherapy in Mild Dyslipidemia Patients With Hypertension | Phase 4 | Completed | 80 | Seoul National University Hospital | 2017-09-11 – 2020-09-02 |
| [NCT00599885](https://clinicaltrials.gov/study/NCT00599885) | Comparison of Effects of Telmisartan and Valsartan on Neointima Volume in Diabetes | Phase 4 | Completed | 72 | Korea University Anam Hospital | 2007-09 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 58건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-telmisartan-1 -->

## 한국 시판 정보

확인된 허가는 최소 20건이며 목록이 일부일 수 있습니다. 제품명에 암로디핀, 히드로클로로티아지드 등 병용 성분이 드러나는 복합제는 단일 성분 Telmisartan의 허가 근거로 쓰지 않으므로 아래 표에서 제외했습니다. 단일 성분으로 확인되는 제품은 다음과 같습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201701087 | 미르텔정80밀리그램(텔미사르탄) | 백색 또는 미백색의 양쪽이 볼록한 원형 정제 | 삼천당제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201701087/EE) | 유효 |
| 201209572 | 텔미칸정80밀리그램(텔미사르탄) | 흰색 또는 거의 흰색의 양면이 볼록한 원형 정제 | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201209572/EE) | 유효 |
| 201605171 | 텔미카르정40밀리그램(텔미사르탄) | 흰색의 장타원형 정제 | (주)경보제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201605171/EE) | 유효 |

위 표는 허가 최소 20건 중 3건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-telmisartan-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Telmisartan의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M090395]텔미사르탄\|[M223356]히드로클로로티아지드 | 6 |
| 주성분 (MFDS 원문) | [M090395]텔미사르탄\|[M222875]암로디핀베실산염 | 4 |
| 주성분 (MFDS 원문) | [M090395]텔미사르탄\|[M095744]로수바스타틴칼슘 | 3 |
| 주성분 (MFDS 원문) | [M090395]텔미사르탄 | 3 |
| 주성분 (MFDS 원문) | [M090395]텔미사르탄\|[M095744]로수바스타틴칼슘\|[M222875]암로디핀베실산염 | 2 |
| 주성분 (MFDS 원문) | [M090395]텔미사르탄\|[M095744]로수바스타틴칼슘\|[M097492]에제티미브 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 1종 | 1 |
| 업체 | 일동제약(주) | 2 |
| 업체 | 한국코러스(주) | 2 |
| 업체 | 일양약품(주) | 2 |
| 업체 | (주)녹십자 | 1 |
| 업체 | (주)셀트리온제약 | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 복합제 | 17 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-telmisartan-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 확인되지 않았으므로 허가사항을 참조하세요.

**약물 상호작용** (총 100건 중 일부 확인)
- **Major**: Potassium citrate, Potassium bicarbonate
- **Moderate**: Hydrocortisone, Dexamethasone, Betamethasone, Budesonide, Triamcinolone, Acetylsalicylic acid, Bupropion, Morphine, Dronabinol, Canagliflozin, Dapagliflozin, Empagliflozin, Exenatide, Insulin human, Insulin aspart, Picosulfuric acid, Sodium sulfate, Polyethylene glycol (3350 with electrolytes 포함)

## 결론 및 다음 단계

**결정: Hold**

**사유:**
변이형 협심증에 대해 Telmisartan을 직접 연구한 임상시험이나 문헌이 없고 모델 예측만 있어 근거 수준이 L5입니다. 허가사항의 경고와 금기 정보도 확인되지 않아 안전성 검토를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 변이형 협심증 또는 관상동맥 연축에 대한 Telmisartan의 전임상·임상 연구 확보
- 작용 기전(MOA) 데이터 보강 (예: DrugBank)
- 식약처 허가사항(적응증, 경고, 금기)의 내용 확인
- 동일 약물의 다른 예측 질환(예: 뇌내출혈)은 별도 평가 필요

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: telmisartan prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56a72ddf-c2a2-45ce-91b1-1fcfbff52c10) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

