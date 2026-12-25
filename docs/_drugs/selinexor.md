---
layout: default
title: Selinexor
parent: 모델 예측만 (L5)
nav_order: 687
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Selinexor: 예측 신규 적응증 약물 유발 골다공증 (drug-induced osteoporosis) (근거 수준 L5). 기존 적응증: 1. 이전에 한 가지 이상의 치료를 받은 다발골수종 성인 환자의 치료에 보르테조밉 및 덱사메타손과의…"
monitor_inn: "SELINEXOR"
predicted_indications: ["drug-induced osteoporosis"]
---

# Selinexor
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

## Selinexor: 허가 적응증 정보 미확인에서 약물 유발 골다공증으로
{: .text-alpha }

## 한 문장 요약

Selinexor의 한국 허가 자료상 제품은 단일제 엑스포비오정20밀리그램입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 다만 이번 보고서에 사용된 데이터에는 허가 적응증의 구체적 내용이 확인되지 않았습니다.
TxGNN 모델은 **약물 유발 골다공증(drug-induced osteoporosis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다.

<!-- review:begin kr-lic-20261201s-selinexor-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Selinexor는 국내에서 엑스포비오정20밀리그램으로 허가·시판 중인 단일제입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-selinexor-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 이전에 한 가지 이상의 치료를 받은 다발골수종 성인 환자의 치료에 보르테조밉 및 덱사메타손과의 병용요법 2. 이전에 네 가지의 치료 요법에서 적어도 두 가지 프로테아좀 억제제, 적어도 두 가지 면역조절 이미드 치료제 그리고 적어도 한 가지의 anti-CD38 항체 치료를 받은… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202105598/EE)) |
| 예측 신규 적응증 | 약물 유발 골다공증 (drug-induced osteoporosis) |
| TxGNN 예측 점수 | 0.9922 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Selinexor 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “비임상 연구에서 셀리넥서는 엑스포틴 1(XPO1)을 차단함으로써 종양 억제 단백질(TSP), 성장 조절인자 및 종양 유발 단백질의 mRNA의 핵 외 수송을 가역적으로 억제한다. 셀리넥서에 의한 XPO1 억제는 핵 내 TSP 축적과 c-myc 및 cyclin D1 등 여러 종양 단백질의 감소, 세포 주기 정지 및 암세포의 아폽토시스를 초래한다.” 영어 원문: "In nonclinical studies, selinexor reversibly inhibits nuclear export of tumor suppressor proteins (TSPs), growth regulators, and mRNAs of oncogenic proteins by blocking exportin 1 (XPO1). XPO1 inhibition by selinexor leads to accumulation of TSPs in the nucleus and reductions in several oncoproteins, such as c-myc and cyclin D1, cell cycle arrest, and apoptosis of cancer cells." ([DailyMed: Xpovio (selinexor) prescribing information, Karyopharm Therapeutics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6dd2682-75a6-4863-90a8-a3197f6f78a8), 버전 2026-05-12; 확인일 2026-11-19). 일반적으로 Selinexor는 핵 외 수송 단백질 XPO1(CRM1)을 선택적으로 억제하는 약물로 알려져 있으며, 국내 허가 자료의 제품은 단일제입니다. 다만 이 기전 설명은 수집된 데이터로 확인된 내용이 아닙니다.

<!-- review:begin kr-lic-20261201s-selinexor-2 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “일반적으로 Selinexor는 핵 외 수송 단백질 XPO1(CRM1)을 선택적으로 억제하는 약물로 알려져 있으며, 국내에서는 단일제로 허가되어 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-selinexor-2 -->

골 대사와의 연결고리는 입증되지 않았습니다. 가설로는 XPO1 억제가 파골세포·골芽세포 활동을 조절하는 신호 단백질과 전사인자의 핵 내 잔류를 변화시킬 가능성을 생각해 볼 수 있으나, 이는 검증되지 않은 추정입니다.

또한 Selinexor는 다발골수종에서 보통 덱사메타손과 함께 사용되므로, 골 관련 신호가 관찰되더라도 스테로이드 노출에 의해 교란될 수 있습니다. 현재 유일한 근거는 TxGNN 모델(딥러닝)의 높은 예측 점수이며, 이 점수는 모델이 학습한 관련 질환 간의 유사성을 반영할 수 있을 뿐 생물학적 근거가 아니므로 임상적·실험적 근거가 될 수 없습니다.

<!-- review:begin kr-lt-20261225-selinexor-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Selinexor을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06158841](https://clinicaltrials.gov/study/NCT06158841) | Study Assessing Activity of Intravenous (IV) Etentamig Monotherapy Versus Standard Available Therapies in Adult Participants With Relapsed or Refracto… | Phase 3 | Active Not Recruiting | 421 | Seoul National University Hospital /ID# 245491 · Samsung Medical Center /ID# 245492 · The Catholic University of Korea, Seoul St. Marys Hospital /ID# 245493 외 2곳 | 2024-05-19 – 2027-12 |
| [NCT04562389](https://clinicaltrials.gov/study/NCT04562389) | Study of Selinexor in Combination With Ruxolitinib in Myelofibrosis | Phase 3 | Active Not Recruiting | 353 | Pusan National University Hospital · Seoul National University Bundang Hospital · Chonnam National University Hwasun Hospital 외 5곳 | 2021-03-11 – 2028-03 |
| [NCT05611931](https://clinicaltrials.gov/study/NCT05611931) | Selinexor in Maintenance Therapy After Systemic Therapy for Participants With p53 Wild-Type, Advanced or Recurrent Endometrial Carcinoma | Phase 3 | Active Not Recruiting | 257 | CHA University/Bundang CHA General Hospital · Seoul National University Hospital · Korea University Anam Hospital | 2023-04-18 – 2028-01 |
| [NCT05980806](https://clinicaltrials.gov/study/NCT05980806) | A Study of Selinexor Monotherapy in Subjects With JAK Inhibitor-naïve Myelofibrosis and Moderate Thrombocytopenia | Phase 2 | Active Not Recruiting | 60 | Seoul St. Mary's Hospital, The Catholic University of Korea · Seoul National University Hospital · Severance Hospital 외 1곳 | 2024-04-22 – 2028-10 |
| [NCT06552559](https://clinicaltrials.gov/study/NCT06552559) | Selinexor With ICE Chemotherapy in Secondary Central Nervous System Involving B-cell Non-Hodgkin Lymphoma | Phase 1/2 | Recruiting | 37 | Samsung Cancer Research Institute · Samsung Medical Center | 2024-05-01 – 2028-12-30 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-selinexor-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202105598 | 엑스포비오정20밀리그램(셀리넥서) | 파란색의 원형 필름코팅정 | 안텐진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202105598/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-selinexor-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Selinexor의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M281242]셀리넥서 | 1 |
| 업체 | 안텐진제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-selinexor-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 보고서용으로 조회된 상호작용은 총 81건입니다. 주요(Major) 등급으로 확인된 약물은 다음과 같습니다.
  - Deferiprone
  - Samarium (153Sm) lexidronam
  - Adalimumab
  - Baricitinib
  - Certolizumab pegol
  - Cladribine
  - Clozapine
- 중등도(Moderate) 등급에는 다음과 같은 약물이 포함됩니다.
  - Strontium chloride Sr-89
  - Roflumilast
  - Chloramphenicol
  - Zidovudine
  - Azathioprine
  - Alemtuzumab
  - Anakinra
  - Canakinumab
  - 일부 백신류(파상풍 톡소이드, 탄저 백신, 콜레라 생백신 등)
- 위 목록은 조회된 상호작용 중 일부입니다. 전체 목록은 별도 확인이 필요합니다.
- 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
유일한 근거가 TxGNN 예측 점수(0.9922)이며 임상시험과 문헌이 모두 없어 근거 수준이 L5입니다. 작용 기전과 허가 적응증, 허가사항상 경고·금기 정보도 확인되지 않아 현 단계에서 안전성 선별과 기전 분석을 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(첨부문서) PDF를 내려받아 허가 적응증, 경고, 금기 정보 확보
- DrugBank 등에서 작용 기전(MOA) 데이터 확보 및 XPO1 억제와 골 대사의 연관성 검토
- 약물 유발 골다공증과 관련된 전임상·임상 문헌 및 임상시험 탐색
- 덱사메타손 병용에 따른 교란 요인 평가
- 투여 경로 적합성 및 기존 적응증과의 유사성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Xpovio (selinexor) prescribing information, Karyopharm Therapeutics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6dd2682-75a6-4863-90a8-a3197f6f78a8) |
| 2026-12-01 | „허가·시판 중인 단일제“ → 허가 자료상 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | „국내에서는 단일제로 허가되어 있음“ → 국내 허가 자료의 제품은 단일제 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

