---
layout: default
title: Potassium Bicarbonate
parent: 모델 예측만 (L5)
nav_order: 616
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Potassium Bicarbonate: 예측 신규 적응증 위십이지장염 (Gastroduodenitis) (근거 수준 L5). 기존 적응증: 1. 다음과 같은 저칼륨혈증 환자의 치료 - 대사성 알칼리혈증을 동반하거나 동반하지 않은 환자 -…"
monitor_inn: "POTASSIUM BICARBONATE"
predicted_indications: ["gastroduodenitis"]
---

# Potassium Bicarbonate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## 탄산수소칼륨(Potassium Bicarbonate): 기존 적응증 미확인에서 위십이지장염으로
{: .text-alpha }

## 한 문장 요약

탄산수소칼륨은 알칼리화제로, 한국에서는 발포정 제품(수출용)으로 허가되어 있습니다.
TxGNN 모델은 **위십이지장염(Gastroduodenitis)**에 효과가 있을 수 있다고 예측하지만,
현재 이를 뒷받침하는 **임상시험은 0건**, **문헌도 0편**이며 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 다음과 같은 저칼륨혈증 환자의 치료 - 대사성 알칼리혈증을 동반하거나 동반하지 않은 환자 - 디기탈리스 중독 환자 - 저칼륨혈증성 가족성 주기성 마비 환자 만약, 저칼륨혈증이 이뇨제 치료에 의해 유발된다면 저칼륨혈증을 유발하지 않으면서 이뇨제의 효과가 나 타날 수 있도록 이뇨제의… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201102475/EE)) |
| 예측 신규 적응증 | 위십이지장염 (Gastroduodenitis) |
| TxGNN 예측 점수 | 0.9972 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 2건 / 전체 2건) |
| 허가증 수 | 2건 (국내 0건 · 유효 0건 / 수출용 2건 · 유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Potassium Bicarbonate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “탄산수소나트륨 정맥 투여 요법은 혈장 중탄산염을 증가시키고, 과도한 수소 이온 농도를 완충하며, 혈액 pH를 상승시킨다.” 영어 원문: "Intravenous sodium bicarbonate therapy increases plasma bicarbonate, buffers excess hydrogen ion concentration, raises blood pH." ([DailyMed: sodium bicarbonate prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b50c858a-00c8-4cb2-ad73-8797f19e656d), 버전 2026-08-14; 확인일 2026-11-19). 알려진 정보에 따르면 탄산수소칼륨은 알칼리화제이자 칼륨 공급원입니다. 중탄산 이온이 위산의 수소 이온을 완충하여 이산화탄소와 물로 바꾸므로, 제산제와 같은 원리로 작용할 수 있습니다.

따라서 위산과 관련된 위·십이지장 점막 자극 증상을 완화하는 증상 조절 목적의 근거는 어느 정도 설명할 수 있습니다. 다만 이는 기전에 기반한 추정일 뿐입니다. 헬리코박터 파일로리 연관 염증이나 NSAID 유발 염증 같은 위십이지장염 자체를 개선한다는 근거는 제공된 데이터에 없습니다. 0.9972이라는 TxGNN 점수도 계산상의 예측값입니다.

<!-- review:begin kr-lt-20261225-potassium_bicarbonate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Potassium Bicarbonate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00284128](https://clinicaltrials.gov/study/NCT00284128) | AVE7688 in Patients With Mild to Moderate Blood Pressure | Phase 2/3 | Completed | 1940 | Sanofi-Aventis Administrative Office | 2005-12 – 2008-03 |
| [NCT03006705](https://clinicaltrials.gov/study/NCT03006705) | Study of Adjuvant ONO-4538 With Resected Gastric Cancer | Phase 3 | Completed | 800 | Busan Clinical Site1 · Busan Clinical Site2 · Busan Clinical Site3 외 21곳 | 2017-01-31 – 2023-03-31 |
| [NCT02746796](https://clinicaltrials.gov/study/NCT02746796) | Study of ONO-4538 in Gastric Cancer | Phase 2/3 | Completed | 680 | Gyeongnam Clinical Site · Busan Clinical Site · Daegu Clinical Site 1 외 20곳 | 2016-03 – 2022-11-17 |
| [NCT00985556](https://clinicaltrials.gov/study/NCT00985556) | Oxaliplatin and S-1 or Oxaliplatin and Capecitabine in Treating Patients With Recurrent, Metastatic, or Unresectable Gastric Cancer | Phase 2 | Unknown | 130 | Yonsei Cancer Center at Yonsei University Medical Center | 2009-01 |
| [NCT00994968](https://clinicaltrials.gov/study/NCT00994968) | Doxorubicin Hydrochloride, Cyclophosphamide, Docetaxel, and S-1 Before Surgery in Treating Women With Stage II or Stage III Breast Cancer | Phase 2 | Unknown | 49 | Yonsei Cancer Center at Yonsei University Medical Center | 2009-07 |
| [NCT00625937](https://clinicaltrials.gov/study/NCT00625937) | Docetaxel and S-1 Followed By Radiation Therapy and Low-Dose Cisplatin in Treating Patients With Stage III or Stage IV Head and Neck Cancer | Phase 2 | Unknown | 46 | Yonsei Cancer Center at Yonsei University Medical Center | 2006-11 |
| [NCT00659113](https://clinicaltrials.gov/study/NCT00659113) | S-1, Cisplatin, and Radiation Therapy in Treating Patients With Stage IIA, Stage III, or Stage IVA Esophageal Cancer That Can Be Removed by Surgery | Phase 2 | Unknown | 32 | Yonsei Cancer Center at Yonsei University Medical Center | 2008-03 |
| [NCT01914224](https://clinicaltrials.gov/study/NCT01914224) | Combined Dietary Education of Low Sodium and High Potassium Consumption | N/A | Unknown | 200 | Dongguk University Ilsan Hospital | 2013-03 – 2014-12 |
| [NCT01825720](https://clinicaltrials.gov/study/NCT01825720) | Effect of Glucose-Insulin-Potassium on Hyperlactatemia in Patients Undergoing Valvular Heart Surgery | N/A | Completed | 106 | Department of Anesthesiology and Pain Medicine, Anesthesia and Pain Research Institute | 2013-03 – 2013-05 |
| [NCT03912285](https://clinicaltrials.gov/study/NCT03912285) | The Pharmacokinetic Interaction Between Amlodipine and Losartan | Phase 1 | Completed | 24 | Dept. of Clinical Pharmacology & Toxicology, Anam Hospital, Korea University College of Medicine | 2008-01-10 – 2009-06-09 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 10건이 확인되었고 그중 10건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-potassium_bicarbonate-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201102475 | 유로발포정(탄산수소칼륨)(수출용) | 백색의 원형 발포정 | (주)한국팜비오 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201102475/EE) | 유효 |

위 표는 허가 2건 중 1건입니다.

<!-- licenses:end -->

- 제조사: (주)한국팜비오
- 단일제(허가 상태는 빠른 개요와 위 표 참조)

<!-- review:begin kr-lic-20261201s-potassium_bicarbonate-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “단일제, 유효 상태” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-potassium_bicarbonate-1 -->

<!-- review:begin kr-lf-20261225-potassium_bicarbonate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Potassium Bicarbonate의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040632]탄산수소칼륨 | 1 |
| 주성분 (MFDS 원문) | [M040385]알긴산나트륨\|[M040632]탄산수소칼륨 | 1 |
| 업체 | (주)한국팜비오 | 1 |
| 업체 | 동아제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-potassium_bicarbonate-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 59건이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - **Major**: Fosinopril, Benazepril, Captopril, Enalapril (ACE 억제제), Olmesartan, Valsartan, Azilsartan medoxomil, Eprosartan (ARB), Amiloride, Spironolactone, Eplerenone (칼륨보존 이뇨제 및 항알도스테론제)
  - **Moderate**: Ketorolac, Ibuprofen, Diclofenac, Oxaprozin, Bromfenac, Diflunisal, Etodolac (NSAID), Aliskiren, Drospirenone
  - 이들 약물과 병용하면 칼륨 축적에 따른 고칼륨혈증 위험이 커질 수 있습니다.
- **지식그래프 기반 금기 질환** (허가사항이 아닌 TxGNN 지식그래프 정보): 울혈성 심부전, 무뇨, 房室(방실) 차단, 고칼륨혈증성 주기성 마비, 주기성 마비, 저알도스테론증, 선천성 근긴장증
- 신장 기능이 저하된 환자에서는 고칼륨혈증 위험이 있고, 가스 발생과 위 팽만도 고려해야 합니다.

허가사항의 경고 및 금기 정보는 이번 보고서에 반영되지 않았으므로 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
임상시험과 문헌 근거가 전혀 없고 모델 예측(L5)만 있습니다. 허가 적응증과 작용 기전 데이터도 확인되지 않았으며, 칼륨 부하와 다수의 상호작용으로 안전성 우려도 있습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항 PDF를 내려받아 적응증, 경고, 금기 정보 확보 (안전성 선별 진행의 필수 선행 조건)
- DrugBank에서 작용 기전(MOA) 데이터 보완
- 위십이지장염에 대한 임상시험 및 문헌 탐색
- 신기능 저하 환자와 고칼륨혈증 위험 병용약물에 대한 안전성 관리 계획 수립
- 투여 경로와 제형(발포정) 적합성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: sodium bicarbonate prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b50c858a-00c8-4cb2-ad73-8797f19e656d) |
| 2026-12-01 | „유효 상태“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 10건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

