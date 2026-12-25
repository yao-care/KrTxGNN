---
layout: default
title: Vasopressin
parent: 모델 예측만 (L5)
nav_order: 780
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Vasopressin: 예측 신규 적응증 선천성 프로트롬빈 결핍증 (Congenital Prothrombin Deficiency) (근거 수준 L5). 기존 적응증: 뇌하수체성 요붕증, 뇌하수체성 또는 신성 요붕증의 감별진단, 장내가스제거(복부팽만감, 담낭 촬영의 전처리…"
monitor_inn: "VASOPRESSIN"
predicted_indications: ["congenital prothrombin deficiency", "drug-induced osteoporosis"]
---

# Vasopressin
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

## Vasopressin: 허가 적응증 정보 미확인에서 선천성 프로트롬빈 결핍증으로
{: .text-alpha }

## 한 문장 요약

Vasopressin의 한국 허가 자료상 제품은 한림제약의 주사제이지만(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조), 이번 데이터에서는 허가 적응증 본문이 확인되지 않았습니다.
TxGNN 모델은 **선천성 프로트롬빈 결핍증(Congenital Prothrombin Deficiency)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험은 0건**이며 간접적인 **문헌 3편**(사례 보고 2건, 리뷰 1건)만 있습니다.
이 문헌들은 다른 응고인자 결핍증을 다루고 있어 직접적인 근거로 보기 어렵습니다.

<!-- review:begin kr-lic-20261201s-vasopressin-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Vasopressin은 한국에서 한림제약의 주사제로 허가·시판 중인 약물이지만, 이번 데이터에서는 허가 적응증 본문이 확인되지 않았습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-vasopressin-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 뇌하수체성 요붕증, 뇌하수체성 또는 신성 요붕증의 감별진단, 장내가스제거(복부팽만감, 담낭 촬영의 전처리, 신우 촬영의 전처리), 식도정맥류출혈의 긴급 처치 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198401223/EE)) |
| 예측 신규 적응증 | 선천성 프로트롬빈 결핍증 (Congenital Prothrombin Deficiency) |
| TxGNN 예측 점수 | 0.9963 |
| 근거 수준 | L5 (모델 예측 중심, 직접 근거 없음) |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

> 참고: 데이터에는 근거 수준이 L4로 기재되어 있으나, 이 보고서의 판정 규칙(직접적인 기전 연구나 전임상 연구가 없고 간접 문헌만 존재)에 따라 L5로 판정했습니다.

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Vasopressin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “바소프레신은 Gq/11-포스포리파제 C-포스파티딜이노시톨 삼인산 경로와 연결된 혈관 평활근의 V 1 수용체에 결합하여 세포 내 칼슘을 방출시킴으로써 혈관 수축을 일으킨다. 또한 바소프레신은 아데닐 시클라제와 연결된 V 2 수용체를 자극하여 항이뇨를 촉진한다.” 영어 원문: "Vasopressin causes vasoconstriction by binding to V 1 receptors on vascular smooth muscle coupled to the Gq/11-phospholipase C-phosphatidyl-inositol-triphosphate pathway, resulting in the release of intracellular calcium. In addition, vasopressin stimulates antidiuresis via stimulation of V 2 receptors which are coupled to adenyl cyclase." ([DailyMed: Vasostrict (vasopressin) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1147beb-743e-4c62-8927-91192447f8b8), 버전 2026-04-21; 확인일 2026-11-19). 일반적으로 vasopressin과 유사체인 desmopressin(DDAVP)은 V2 수용체를 통해 혈장 factor VIII과 von Willebrand factor 수치를 높이는 것으로 알려져 있습니다. 이는 일부 출혈성 질환에서 타당한 기전입니다.

그러나 이 기전은 프로트롬빈(factor II)을 직접 증가시키지 않습니다. 따라서 매우 높은 TxGNN 점수(0.9963)는 계산상 예측일 뿐, 프로트롬빈 결핍증에 대한 직접적인 기전으로 뒷받침되지 않습니다. 검색된 문헌도 factor VIII/factor V 결핍증과 후천성 혈우병 A를 다루고 있어 간접적, 계열 수준의 관련성만 지지합니다. 또한 DDAVP 보고는 vasopressin이 아닌 desmopressin에 관한 것입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [21115138](https://pubmed.ncbi.nlm.nih.gov/21115138/) | 2011 | Review | Autoimmunity Reviews | 후천성 혈우병 A의 진단, 원인, 임상 양상 및 치료 옵션. factor VIII 자가항체로 인한 중증 출혈 질환 |
| [2607619](https://pubmed.ncbi.nlm.nih.gov/2607619/) | 1989 | Case report | Rinsho Ketsueki | 선천성 factor V·VIII 복합 결핍증 환자에서 DDAVP 투여 사례 |
| [1942544](https://pubmed.ncbi.nlm.nih.gov/1942544/) | 1991 | Case report | Rinsho Ketsueki | factor V·VIII 복합 결핍증 임신부의 factor VIII 농축제 보충 하 제왕절개 관리 |

<!-- review:begin kr-lt-20261225-vasopressin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Vasopressin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01861015](https://clinicaltrials.gov/study/NCT01861015) | Vasopressin Versus Epinephrine in Myomectomy | Phase 3 | Completed | 60 | CHA Gangnam Medical Center | 2013-05 – 2014-03 |
| [NCT03191240](https://clinicaltrials.gov/study/NCT03191240) | AMCPR (Augmented-Medication CardioPulmonary Resuscitation) Trial for OHCA | Phase 2 | Completed | 110 | Chonnam National University Hospital · Asan Medical Center | 2017-12-31 – 2021-08-31 |
| [NCT03590873](https://clinicaltrials.gov/study/NCT03590873) | The Effect of Restrictive Fluid and Vasopressin During Surgery of Burn Patients | N/A | Unknown | 158 | Hangang Sacred Heart Hospital | 2018-07-25 – 2019-06-04 |
| [NCT04214145](https://clinicaltrials.gov/study/NCT04214145) | The Effect of Vasopressors on Cerebral Oxygentaion During Off Pump CABG | N/A | Completed | 90 | Department of Anesthesiology and Pain Medicine, Seoul National University Hospital | 2020-01-07 – 2021-09-03 |
| [NCT01493102](https://clinicaltrials.gov/study/NCT01493102) | Discontinuation Order of Vasopressors in Septic Shock | N/A | Terminated | 78 | Samsung Medical Center | 2011-12 – 2013-12 |
| [NCT04372836](https://clinicaltrials.gov/study/NCT04372836) | Vasopressin Injection Technique to Preserve Ovarian Reserve in Surgery for Unilateral Ovarian Endometriomas | N/A | Unknown | 76 | Department of Obstetrics and Gynecology, Yonsei University College of Medicine | 2018-10-30 – 2021-08 |
| [NCT04170751](https://clinicaltrials.gov/study/NCT04170751) | Effect of Vasopressin vs Norepinephrine on Pulmonary Oxygenation and Lung Mechanics in Patients With Hypertension Therapy During One-lung Ventilation… | N/A | Unknown | 40 | Department of Anaesthesiology and Pain Medicine, Anaesthesia and Pain Research Institute, Yonsei University College of Medicine | 2019-11-18 – 2021-09 |
| [NCT04874246](https://clinicaltrials.gov/study/NCT04874246) | Comparison of Concentration of Vasopressin During Robot-assisted Laparoscopic Myomectomy | N/A | Completed | 39 | Seoul National University Hospital | 2021-05-10 – 2022-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 8건이 확인되었고 그중 8건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-vasopressin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198401223 | 한림바소프레신주사액(수출명1:페트레신주사액,수출명2:헤모프레신주사액) | 무색액체가 들어있는 무색투명한 앰플제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198401223/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-vasopressin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Vasopressin의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M104893]바소프레신 | 1 |
| 업체 | 한림제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-vasopressin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건의 상호작용이 확인되었으며, 이 중 주요(Major) 등급은 다음과 같습니다.
  - Dolasetron
  - Cisapride
  - Papaverine
  - Macimorelin
- 중등도(Moderate) 상호작용 예: Famotidine, Epinephrine, Loperamide, Chlorpropamide, Clarithromycin, Levofloxacin, Ondansetron, Heparin 등
- 경미(Minor) 상호작용 예: Metronidazole

경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 임상시험이 없고, 문헌은 다른 응고인자 결핍증과 다른 약물(desmopressin)을 다루고 있습니다. vasopressin이 프로트롬빈을 직접 증가시키는 기전도 확인되지 않아 현재로서는 진행을 뒷받침하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기 포함) 확보: MFDS 허가 문서를 내려받아 분석
- 작용 기전(MOA) 데이터 보충 (DrugBank 조회)
- 프로트롬빈 결핍증과 vasopressin의 직접적인 기전 연결성 검토
- 프로트롬빈 결핍증을 직접 다룬 임상 또는 전임상 근거 탐색

---

## 참고: 두 번째 예측 적응증 (약인성 골다공증)

두 번째 예측인 **약인성 골다공증(Drug-induced Osteoporosis)**은 TxGNN 점수 0.9962이지만, 제공된 임상시험과 문헌이 모두 없어 근거 수준은 L5이며 권장 결정은 Hold입니다. Vasopressin 수용체가 골세포에서 보고되었고 저나트륨혈증과 골 손실의 연관성도 제기되었으나, 이는 이번에 평가되지 않은 가설 수준입니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Vasostrict (vasopressin) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1147beb-743e-4c62-8927-91192447f8b8) |
| 2026-12-01 | „허가·시판 중인 약물“ → 허가 자료상 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 8건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

