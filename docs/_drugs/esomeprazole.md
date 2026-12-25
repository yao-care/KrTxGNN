---
layout: default
title: Esomeprazole
parent: 모델 예측만 (L5)
nav_order: 318
drugbank_id: DB00736
evidence_level: L5
indication_count: 1
monitor_inn: "ESOMEPRAZOLE"
predicted_indications: ["duodenal obstruction"]
last_modified_at: 2026-11-24
description: "Esomeprazole: 예측 신규 적응증 십이지장 폐쇄 (duodenal obstruction) (근거 수준 L5). 기존 적응증: 비스테로이드성 소염진통제(나프록센 등)와 관련한 위궤양 및/또는 십이지장궤양의 발생 위험이 있으면서 저용량…"
---

# Esomeprazole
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

## Esomeprazole: 양성자 펌프 억제제 → 십이지장 폐쇄 (duodenal obstruction)
{: .text-alpha }

## 한 문장 요약

Esomeprazole은 위산 분비를 억제하는 양성자 펌프 억제제 계열의 약물입니다.
TxGNN 모델은 **십이지장 폐쇄(duodenal obstruction)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건**, **문헌은 0편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 비스테로이드성 소염진통제(나프록센 등)와 관련한 위궤양 및/또는 십이지장궤양의 발생 위험이 있으면서 저용량 나프록센 또는 다른 비스테로이드성 소염진통제에 의해 충분하지 않은 환자에서의 골관절염, 류마티스성 관절염, 강직성척추염의 증상 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403894/EE)) |
| 예측 신규 적응증 | 십이지장 폐쇄 (duodenal obstruction) |
| TxGNN 예측 점수 | 0.9945 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Esomeprazole 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “에스오메프라졸은 치환 벤즈이미다졸계에 속하는 항분비 화합물로, 위 벽세포의 분비 표면에 있는 H+/K+ ATPase 효소계를 특이적으로 억제하여 위산 분비를 억제한다. 에스오메프라졸은 벽세포의 산성 구획에서 양성자화되고 전환되어 활성 억제제인 비키랄성 설펜아미드를 형성한다.” 영어 원문: "Esomeprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the H+/K+ ATPase enzyme system at the secretory surface of the gastric parietal cell. Esomeprazole is protonated and converted in the acidic compartment of the parietal cell forming the active inhibitor, the achiral sulphenamide." ([DailyMed: Nexium (esomeprazole magnesium) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f4853677-1622-4037-688b-fdf533a11d96), 버전 2025-12-19; 확인일 2026-11-19). 알려진 정보에 따르면 esomeprazole은 위산 분비를 줄이는 계열의 약물이며, 산 관련 상부 위장관 질환에서 사용됩니다.

다만 십이지장 폐쇄는 종양, 협착, 윤상 췌장 등 기계적 원인으로 생기는 경우가 많아, 위산 억제만으로 치료되기 어렵습니다. 궤양과 연관된 협착처럼 이차적인 소화성 합병증에서만 보조적 도움이 될 가능성이 있습니다. 따라서 뚜렷한 기전적 연결고리는 확인되지 않으며, 높은 모델 점수는 어디까지나 예측값일 뿐입니다.

<!-- review:begin kr-lt-20261225-esomeprazole-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Esomeprazole을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01792700](https://clinicaltrials.gov/study/NCT01792700) | Long-term Follow up Helicobacter Pylori Reinfection Rate After Second-Line Treatment: Bismuth-Containing Quadruple Therapy Versus Moxifloxacin-Based T… | Phase 4 | Completed | 648 | Seoul National University Bundang Hospital | 2003-01 – 2010-12 |
| [NCT03220542](https://clinicaltrials.gov/study/NCT03220542) | The Effect of Broccoli Sprout Extract and Probiotics for Eradication of Helicobacter Pylori | Phase 4 | Unknown | 360 | Kyung Hee University Hospital | 2016-01 – 2019-12-31 |
| [NCT05701540](https://clinicaltrials.gov/study/NCT05701540) | A Study to Evaluate the Efficacy and Safety of Tegoprazan in GERD Patients With Nighttime Heartburn | Phase 4 | Unknown | 338 | Severance Hospital | 2023-03-24 – 2024-12-31 |
| [NCT01887249](https://clinicaltrials.gov/study/NCT01887249) | 15-day Sequential Therapy for Helicobacter Pylori Infection in Korea | Phase 4 | Completed | 287 | Seoul National University Bundang Hospital | 2010-05 – 2013-07 |
| [NCT07268820](https://clinicaltrials.gov/study/NCT07268820) | Heartburn, Gastroesophageal Reflux Disease | Phase 4 | Recruiting | 160 | Korea University Ansan Hospital · Pusan National University Hospital · Kyungpook National University Chilgok Hospital 외 7곳 | 2025-07-07 – 2026-09-30 |
| [NCT04309916](https://clinicaltrials.gov/study/NCT04309916) | Study to Evaluate the Efficacy and Safety of Tegoprazan in ERD Patients With Nighttime Heartburn and Sleep Disturbance | Phase 4 | Completed | 46 | Severance Hospital | 2020-05-22 – 2021-11-30 |
| [NCT00441727](https://clinicaltrials.gov/study/NCT00441727) | Study of Esomeprazole 20 mg or 40 mg vs Placebo Effectiveness on the Occurrence of Peptic Ulcers in Subjects on Low Dose Acetylsalicylic Acid (LDA) | Phase 3 | Completed | 2426 | Research Site | 2007-02 – 2008-08 |
| [NCT01069939](https://clinicaltrials.gov/study/NCT01069939) | Comparative Efficacy & Safety Study of D961H Versus Placebo for the Prevention of Gastric and Duodenal Ulcers With Low-dose Aspirin | Phase 3 | Completed | 427 | Research Site | 2010-02 – 2011-11 |
| [NCT07931521](https://clinicaltrials.gov/study/NCT07931521) | Clinical Trial to Evaluate the Safety and Efficacy of DW4421 in Patients With Erosive Reflux Disease | Phase 3 | Completed | 328 | The Catholic University of Korea, Incheon, St. Mary's Hospital | 2025-11-17 – 2026-09-14 |
| [NCT03006874](https://clinicaltrials.gov/study/NCT03006874) | Study to Confirm the Safety and Efficacy of CJ-12420 in Patients With Erosive Esophagitis | Phase 3 | Completed | 302 | Samsung Medical Center | 2016-05-02 – 2017-03-24 |
| [NCT05443984](https://clinicaltrials.gov/study/NCT05443984) | JP-1366 20mg Versus Esomeprazole 40mg in Patients With Erosive Esophagitis | Phase 3 | Completed | 300 | Asan Medical Center and 26 hospitals | 2022-01-17 – 2023-01-05 |
| [NCT02456935](https://clinicaltrials.gov/study/NCT02456935) | Study to Evaluate the Safety and Efficacy of CJ-12420 in Patients With Erosive Esophagitis | Phase 3 | Completed | 280 | Seoul National University Hospital | 2015-05 – 2016-09 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 35건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-esomeprazole-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201403894 | 나프라졸정 | 세 개의 층으로 이루어진 노란색의 장방형 필름코팅정 | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403894/EE) | 유효 |
| 201403728 | 에소록센정(나프록센, 에스오메프라졸) | 세 개의 층으로 이루어진 노란색의 장방형 필름코팅정 | 고려제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403728/EE) | 유효 |
| 201403085 | 나프메드정500/20밀리그램 | 세 개의 층으로 이루어진 노란색의 장방형 필름코팅정 | 에스케이케미칼(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403085/EE) | 유효 |
| 201606894 | 오엠피에스주40밀리그램(에스오메프라졸나트륨) | 무색의 유리 바이알에 들어있는 흰색 혹은 거의 흰색의 동결 건조물 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201606894/EE) | 유효 |
| 200009026 | 넥시움정40밀리그램(에스오메프라졸마그네슘) | 분홍색 장방형 필름코팅정 | 한국아스트라제네카(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200009026/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

위 표는 주요 5건만 나열한 것이며, 전체 허가 건수는 빠른 개요에 있습니다.

<!-- review:begin kr-lic-20261124b-esomeprazole-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “전체 허가증은 8건입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않아, 건수를 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-esomeprazole-1 -->

<!-- review:begin kr-lf-20261225-esomeprazole-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Esomeprazole의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M092321]에스오메프라졸마그네슘삼수화물 | 9 |
| 주성분 (MFDS 원문) | [M249554]에스오메프라졸\|[M050116]나프록센 | 4 |
| 주성분 (MFDS 원문) | [M100498]에스오메프라졸나트륨 | 2 |
| 주성분 (MFDS 원문) | [M259375]에스오메프라졸마그네슘이수화물 | 2 |
| 주성분 (MFDS 원문) | [M249554]에스오메프라졸 | 1 |
| 주성분 (MFDS 원문) | [M092321]에스오메프라졸마그네슘삼수화물\|[M050116]나프록센 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 1종 | 1 |
| 업체 | (주)종근당 | 4 |
| 업체 | 한국아스트라제네카(주) | 2 |
| 업체 | 대원제약(주) | 2 |
| 업체 | 삼진제약(주) | 2 |
| 업체 | 신풍제약(주) | 2 |
| 업체 | 그 밖에 8종 | 8 |
| 제형 구성 | 단일제 | 14 |
| 제형 구성 | 복합제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-esomeprazole-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 그중 주요(Major) 등급으로는 acalabrutinib, atazanavir 등이 있습니다. 중등도(Moderate) 등급으로는 hydrochlorothiazide, amphotericin B, amikacin, amphetamine, fenofibrate, apalutamide, armodafinil, atorvastatin, bendamustine, bosutinib, bumetanide 등이 있습니다. 경미(Minor) 등급으로는 acetylsalicylic acid, axitinib, bortezomib, brivaracetam, cyanocobalamin 등이 있습니다.

허가사항상의 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
십이지장 폐쇄에 대한 임상시험과 문헌이 전혀 없고, 기전상으로도 연결고리가 불분명하여 근거 수준은 L5(모델 예측만 있음)입니다.

**진행하려면 필요한 것:**
- 십이지장 폐쇄(특히 궤양성 협착 등 산 관련 원인)에 대한 임상 또는 관찰 연구 근거
- 상세한 작용 기전(MOA) 데이터
- 허가사항(경고·금기)의 확인 및 정리
- 적용 가능한 투여 경로(주사/경구)에 대한 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Nexium (esomeprazole magnesium) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f4853677-1622-4037-688b-fdf533a11d96) |
| 2026-11-24 | 허가 건수: “전체 허가증은 8건입니다.” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

