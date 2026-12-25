---
layout: default
title: Inclisiran
parent: 모델 예측만 (L5)
nav_order: 420
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Inclisiran: 예측 신규 적응증 칼륨 결핍증 (potassium deficiency disease) (근거 수준 L5). 기존 적응증: 원발성 고콜레스테롤혈증 (이형접합 가족형 및 비 가족형) 또는 혼합형 이상지질혈증을 가진 성인…"
monitor_inn: "Inclisiran"
predicted_indications: ["potassium deficiency disease", "esophageal disease", "atypical coarctation of aorta", "migraine disorder", "non-syndromic esophageal malformation", "migraine with brainstem aura", "aortic malformation", "esophageal ulcer", "Raynaud disease"]
---

# Inclisiran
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

## Inclisiran: 이상지질혈증 치료에서 칼륨 결핍증으로
{: .text-alpha }

## 한 문장 요약

Inclisiran은 간세포의 PCSK9 mRNA를 표적으로 하는 siRNA 계열 약물로, LDL 콜레스테롤 저하에 쓰입니다(한국의 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **칼륨 결핍증(potassium deficiency disease)**에 효과가 있을 수 있다고 예측하지만, 이 예측을 지지하는 **임상시험은 0건**, **문헌은 0편**입니다.
따라서 현재는 모델 예측만 있는 단계입니다.

<!-- review:begin kr-lic-20261201s-inclisiran-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Inclisiran은 간세포의 PCSK9 mRNA를 표적으로 하는 siRNA 계열 약물로, 한국에서 LDL 콜레스테롤 저하를 목적으로 허가·시판되고 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-inclisiran-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 원발성 고콜레스테롤혈증 (이형접합 가족형 및 비 가족형) 또는 혼합형 이상지질혈증을 가진 성인 환자에서식이요법에 대한 보조요법으로 투여 - 최대 내약 용량의 스타틴으로 충분히 LDL-콜레스테롤(LDL-C)이 조절되지 않는 환자에서 스타틴 또는 스타틴과 다른 지질 저하요법과 병용 투여… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401494/EE)) |
| 예측 신규 적응증 | 칼륨 결핍증 (potassium deficiency disease) |
| TxGNN 예측 점수 | 0.9993 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Inclisiran 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “인클리시란은 간세포에 의한 흡수를 촉진하기 위해 센스 가닥에 삼지형 N-아세틸갈락토사민(GalNAc)이 접합된 이중가닥 소간섭 리보핵산(siRNA)이다. 간세포에서 인클리시란은 RNA 간섭 기전을 이용하여 PCSK9에 대한 mRNA의 촉매적 분해를 유도한다.” 영어 원문: "Inclisiran is a double-stranded small interfering ribonucleic acid (siRNA), conjugated on the sense strand with triantennary N-Acetylgalactosamine (GalNAc) to facilitate uptake by hepatocytes. In hepatocytes, inclisiran utilizes the RNA interference mechanism and directs catalytic breakdown of mRNA for PCSK9." ([DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44), 버전 2026-08-19; 확인일 2026-11-19). 알려진 정보에 따르면 Inclisiran은 간세포의 PCSK9 mRNA를 억제하여 LDL 콜레스테롤을 낮추는 siRNA 약물입니다.

이 작용은 칼륨 항상성과 직접적인 관련이 없습니다. 기전상 연결고리를 찾기 어려우며, 높은 TxGNN 점수는 모델 예측일 뿐 임상시험이나 문헌으로 뒷받침되지 않습니다.

<!-- review:begin kr-lt-20261225-inclisiran-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Inclisiran을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07799779](https://clinicaltrials.gov/study/NCT07799779) | Early Intensive Lipid-Lowering With Inclisiran for Plaque Stabilization in Acute Coronary Syndrome | Phase 4 | Not Yet Recruiting | 294 | Seoul National University Bundang Hospital | 2026-11-30 – 2029-09 |
| [NCT05030428](https://clinicaltrials.gov/study/NCT05030428) | Study of Inclisiran to Prevent Cardiovascular (CV) Events in Participants With Established Cardiovascular Disease | Phase 3 | Active Not Recruiting | 17004 | Novartis Investigative Site | 2021-11-23 – 2027-05-10 |
| [NCT05360446](https://clinicaltrials.gov/study/NCT05360446) | Coronary Computed Tomography Study to Assess the Effect of Inclisiran in Addition to Maximally Tolerated Statin Therapy on Atherosclerotic Plaque Prog… | Phase 3 | Active Not Recruiting | 610 | Novartis Investigative Site | 2022-07-08 – 2026-10-27 |
| [NCT04765657](https://clinicaltrials.gov/study/NCT04765657) | Study of Efficacy and Safety of Inclisiran in Asian Participants With Atherosclerotic Cardiovascular Disease (ASCVD) or ASCVD High Risk and Elevated L… | Phase 3 | Active Not Recruiting | 345 | Novartis Investigative Site | 2021-03-01 – 2026-12-28 |
| [NCT07102628](https://clinicaltrials.gov/study/NCT07102628) | Evaluation of Efficacy and Safety of Early in Hospital Initiation of Inclisiran Treatment in Patients With Acute Coronary Syndromes | Phase 3 | Active Not Recruiting | 305 | Novartis Investigative Site | 2025-10-03 – 2027-01-16 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-inclisiran-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202401494 | 렉비오프리필드시린지(인클리시란나트륨) | 이 약은 무색 내지 연한 노란색의 주사액이 충전되어 있는 주사침이 부착된… | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401494/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-inclisiran-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Inclisiran의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M284752]인클리시란나트륨 | 1 |
| 업체 | 한국노바티스(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-inclisiran-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
칼륨 결핍증에 대한 임상시험과 문헌이 없고, PCSK9 억제와의 기전적 연관성도 확인되지 않습니다. 근거는 모델 예측(L5)에 그칩니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 적응증 원문) 확보 및 분석
- 상세한 작용 기전(MOA) 데이터 확보
- 칼륨 결핍증과 관련된 전임상 또는 임상 근거 탐색
- 약물 상호작용 정보 확인

*참고: 순위 2~10위 예측(식도 질환, 편두통, 대동맥 기형, 레이노병 등)도 모두 직접적인 근거가 없어 Hold로 평가되었습니다. 8위 대동맥 기형에 연결된 Phase 3 시험 2건은 소아 가족성 고콜레스테롤혈증 시험으로 보이며, 해당 적응증의 직접 근거가 아닙니다.*

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44) |
| 2026-12-01 | „허가·시판되고 있음“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

