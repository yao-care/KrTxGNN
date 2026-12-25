---
layout: default
title: Liothyronine
parent: 모델 예측만 (L5)
nav_order: 478
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Liothyronine: 예측 신규 적응증 신장 저형성/무형성 (renal hypodysplasia/aplasia) (근거 수준 L5). 기존 적응증: 갑상선기능저하증(원발성 및 뇌하수체성), 점액부종, 크레틴병, 단순성 갑상선종, 결절성 갑상선종, 만성…"
monitor_inn: "Liothyronine"
predicted_indications: ["renal hypodysplasia/aplasia", "bilateral renal agenesis", "Carney complex", "peripheral dysostosis", "Potter sequence", "acrodysostosis with or without hormone resistance", "myxoma", "angiomyxoma", "hypotrichosis simplex of the scalp"]
---

# Liothyronine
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

## Liothyronine: 갑상선호르몬 보충에서 신장 저형성/무형성으로
{: .text-alpha }

## 한 문장 요약

Liothyronine은 합성 삼요오드티로닌(T3) 제제로, 한국에서 갑상선호르몬 제제로 허가되어 시판되고 있습니다. TxGNN 모델은 **신장 저형성/무형성(renal hypodysplasia/aplasia)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 **임상시험은 0건, 문헌도 0편**이어서 모델 예측 외의 근거는 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 갑상선기능저하증(원발성 및 뇌하수체성), 점액부종, 크레틴병, 단순성 갑상선종, 결절성 갑상선종, 만성 갑상선염 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503196/EE)) |
| 예측 신규 적응증 | 신장 저형성/무형성 (renal hypodysplasia/aplasia) |
| TxGNN 예측 점수 | 0.9995 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Liothyronine 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “갑상선 호르몬은 DNA 전사 및 단백질 합성의 조절을 통해 생리적 작용을 나타낸다. Triiodothyronine(T3) 및 L-thyroxine(T4)은 세포핵 내로 확산되어 DNA에 부착된 갑상선 수용체 단백질에 결합한다.” 영어 원문: "Thyroid hormones exert their physiologic actions through control of DNA transcription and protein synthesis. Triiodothyronine (T3) and L-thyroxine (T4) diffuse into the cell nucleus and bind to thyroid receptor proteins attached to DNA." ([DailyMed: Cytomel (liothyronine sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51452b31-ff68-4e0c-b982-c15502ebf1d3), 버전 2026-05-18; 확인일 2026-11-19). 알려진 정보에 따르면 Liothyronine은 활성형 갑상선호르몬(T3)의 단일 성분 제제이며, 갑상선호르몬 신호는 전반적인 장기 발생에 관여하는 것으로 알려져 있습니다.

그러나 출생 후 투여하는 liothyronine이 선천성 신장 기형을 되돌릴 수 있는 확립된 기전은 없습니다. 높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영할 수 있는 값일 뿐 생물학적 근거는 아니며, 이를 뒷받침하는 임상시험이나 문헌이 없습니다.

참고로 같은 약물에 대한 다른 상위 예측 질환(양측 신장 무형성, Potter 연쇄, Carney complex, 점액종 등)도 모두 L5 수준이며 Hold로 평가되었습니다. 결절성 갑상선종은 TSH 억제라는 역사적 근거가 있으나, 확인된 문헌은 1980년 고양이 갑상선기능항진증 사례 보고뿐이어서 인체 근거로 볼 수 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

(참고: 7위 예측 질환인 말단이골증(acrodysostosis)에는 20편의 문헌이 연결되어 있으나, 갑상선기능저하증 병용요법, 우울증 보강요법, 갑상선호르몬 저항성 등 다른 질환을 다룬 것이어서 신장 질환 예측의 근거가 되지 않습니다.)

<!-- review:begin kr-lt-20261225-liothyronine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Liothyronine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01153360](https://clinicaltrials.gov/study/NCT01153360) | Peri-operative Oral Triiodothyronine Replacement Therapy to Decrease the Risk of Transient Atrial Fibrillation After Off-pump Coronary Artery Bypass S… | N/A | Completed | 100 | Severance Hospital | 2010-06 – 2011-09 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-liothyronine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201503196 | 테트로닌정5㎍(리오티로닌나트륨) | 흰색의 타원형 정제 | (주)다림바이오텍 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503196/EE) | 유효 |
| 201707572 | 테트로닌정(리오티로닌나트륨)(수출용) | 흰색의 원형정제 | (주)다림바이오텍 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201707572/EE) | 유효 |

<!-- licenses:end -->

두 제품 모두 (주)다림바이오텍이 제조합니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261124c-liothyronine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “두 제품 모두 (주)다림바이오텍이 제조하는 단일제이며 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-liothyronine-1 -->

<!-- review:begin kr-lf-20261225-liothyronine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Liothyronine의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222999]리오티로닌나트륨 | 2 |
| 업체 | (주)다림바이오텍 | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-liothyronine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 확인되었으며, 표시된 상위 항목은 모두 중등도(Moderate)입니다. 주요 항목은 다음과 같습니다.
  - 당뇨병 치료제: acarbose, metformin, pioglitazone, alogliptin, linagliptin, canagliflozin, dapagliflozin, empagliflozin, chlorpropamide, albiglutide, dulaglutide
  - 위산억제제: omeprazole, rabeprazole, dexlansoprazole
  - 미네랄 제제: calcium phosphate, calcium acetate, magnesium oxide
  - 교감신경 작용 약물: epinephrine, isometheptene, diethylpropion
- **지식 그래프상 금기 질환** (허가사항 문구가 아닌 TxGNN 지식 그래프 기반): 고혈압, 뇌하수체기능저하증 및 관련 유전질환, 선천성 성선자극호르몬저하성 성선기능저하증(Kallmann 증후군 포함), 골다공증, 당뇨병 및 당뇨병성 케톤산증, 관상동맥질환, 심근경색, 흉선 질환

허가사항의 경고 및 금기 문구는 확인되지 않았으므로 반드시 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
신장 저형성/무형성에 대한 임상시험과 문헌이 없고, 구조적 발생 이상을 호르몬 제제로 교정할 수 있다는 기전적 근거도 없습니다. 근거는 모델 예측(L5)에 그칩니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 적응증) 확보 및 분석. 안전성 선별 단계로 넘어가기 위한 필수 선행 과제입니다.
- DrugBank 등에서 상세 작용 기전(MOA) 확보
- 신장 발생 이상과 갑상선호르몬 신호의 연관성을 보여주는 전임상 또는 임상 근거
- 신장 질환 예측을 대신해 인체 근거가 있는 후보 질환(예: 결절성 갑상선종의 TSH 억제요법)을 재검토하는 방안
- 투여 경로 적합성 평가(현재 미평가 상태)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Cytomel (liothyronine sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51452b31-ff68-4e0c-b982-c15502ebf1d3) |
| 2026-11-24 | 단일·복합 표기: “두 제품 모두 (주)다림바이오텍이 제조하는 단일제이며 유효 상태입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

