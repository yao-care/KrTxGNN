---
layout: default
title: Doripenem
parent: 모델 예측만 (L5)
nav_order: 289
evidence_level: L5
indication_count: 5
monitor_inn: "Doripenem"
predicted_indications: ["primitive portal vein thrombosis", "early-onset familial noncirrhotic portal hypertension", "idiopathic copper-associated cirrhosis", "hepatopulmonary syndrome", "hepatoportal sclerosis"]
last_modified_at: 2026-11-24
description: "Doripenem: 예측 신규 적응증 원발성 문맥 혈전증 (근거 수준 L5). 기존 적응증: 이 약 도리페넴에 감수성이 있는 포도구균속, 연쇄구균속, 폐렴구균, 장구균속(엔테로콕쿠스 파이키움 제외)…"
---

# Doripenem
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Doripenem: 세균 감염에서 원발성 문맥혈전증으로
{: .text-alpha }

## 한 문장 요약

Doripenem은 카바페넴계 항생제로, 한국 허가 자료에는 주사제가 있습니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **원발성 문맥 혈전증(primitive portal vein thrombosis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험과 문헌은 각각 0건**입니다.
따라서 이 예측은 모델 계산에 근거한 가설 단계입니다.

<!-- review:begin kr-lic-20261201s-doripenem-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Doripenem은 카바페넴계 항생제로, 한국에서 주사제로 허가되어 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-doripenem-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약 도리페넴에 감수성이 있는 포도구균속, 연쇄구균속, 폐렴구균, 장구균속(엔테로콕쿠스 파이키움 제외), 모락셀라(브란하멜라) 카타랄리스, 대장균, 시트로박터속, 클레브시엘라속, 엔테로박터속, 세라티아속,프로테우스속, 모르가넬라 모르가니, 프로비덴시아속, 인플루엔자균, 녹농균… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201701862/EE)) |
| 예측 신규 적응증 | 원발성 문맥 혈전증 |
| TxGNN 예측 점수 | 0.9900 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 2건) |
| 허가증 수 | 2건 (유효 1건) |
| 권장 결정 | Hold |

> 참고: 동일 점수(0.9900)로 예측된 다른 후보는 조기발병 가족성 비간경변성 문맥압항진증, 특발성 구리 관련 간경변, 간폐증후군, 간문맥 경화증입니다. 모두 근거 수준은 L5이며 권장 결정은 Hold입니다.

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Doripenem의 작용 기전(비공식 번역): “세균 페니실린 결합 단백질 억제제”. 영어 원문: "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL491571 (doripenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL491571), CC BY-SA 3.0; 확인일 2026-11-19). 일반적으로 Doripenem은 세균 세포벽 합성을 억제하는 카바페넴계 항생제로 알려져 있으며, 이 설명은 이번에 정리된 데이터가 아닌 일반 약리 지식에 따른 것입니다.

문맥 혈전증은 혈액 응고·혈류와 관련된 질환으로, 항균 기전과 직접적인 연결고리가 확인되지 않습니다. 굳이 연결한다면 문맥염(pylephlebitis)이나 복강 내 패혈증 같은 감염성 유발 요인을 치료하는 간접적 경로뿐이며, 이는 원발성 문맥 혈전증 자체의 치료를 뒷받침하지 못합니다.

다른 예측 질환들(가족성 비간경변성 문맥압항진증, 구리 관련 간경변, 간폐증후군, 간문맥 경화증)도 마찬가지로 뚜렷한 기전적 연관성이 확인되지 않았습니다. 간폐증후군의 세균 전위 가설이 있으나 추측 수준이며, 정맥 투여 광범위 항생제인 Doripenem이 장기 장관 제균에 적합하지도 않습니다.

<!-- review:begin kr-lt-20261225-doripenem-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Doripenem을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01599806](https://clinicaltrials.gov/study/NCT01599806) | Ceftazidime-Avibactam Compared With Doripenem Followed by Oral Therapy for Hospitalized Adults With Complicated UTIs (Urinary Tract Infections) | Phase 3 | Completed | 641 | Research Site | 2012-10 – 2014-08 |
| [NCT01595438](https://clinicaltrials.gov/study/NCT01595438) | Ceftazidime-Avibactam Compared With Doripenem Followed by Oral Therapy for Hospitalized Adults With Complicated UTIs (Urinary Tract Infections) | Phase 3 | Completed | 598 | Research Site | 2012-10 – 2014-08 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-doripenem-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201701862 | 피니페넴주사0.25그램(도리페넴) | 흰색~미황색의 결정성 분말을 충전한 무색투명한 유리바이알 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201701862/EE) | 유효 |

위 표는 허가 2건 중 1건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-doripenem-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Doripenem의 자료에는 허가 2건이 있고, 그중 1건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M265772]도리페넴 | 1 |
| 업체 | 제이더블유중외제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-doripenem-1 -->

## 안전성 고려사항

허가사항 기반의 경고 및 금기 정보는 확인되지 않았습니다. 안전성 정보는 허가사항을 참조하세요.

- **지식 그래프상 금기 관계** (허가 문서가 아닌 지식 그래프에 기록된 관계): Clostridium difficile 대장염, 신생아 괴사성 장염, 신기능 장애
- **약물 상호작용** (DDInter, 모두 중등도, 총 4건):
  - Picosulfuric acid
  - Ethinylestradiol
  - Mycophenolic acid
  - Pemetrexed

## 결론 및 다음 단계

**결정: Hold**

**사유:**
모든 예측 질환에 대해 직접 연구가 없고 기전상 연관성도 불분명하며, 점수는 모델 예측에 불과합니다. 허가 적응증 본문과 안전성 정보도 확보되지 않아 다음 단계로 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항 문서에서 적응증, 경고, 금기 정보 확보
- DrugBank에서 작용 기전(MOA) 정보 보완
- 예측 질환을 직접 다루는 전임상 연구나 임상 연구 근거 탐색
- 문맥 혈전증 관련 감염성 유발 요인 치료와 질환 자체 치료를 구분한 타당성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL491571 (doripenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL491571) |
| 2026-12-01 | „주사제로 허가되어 있음“ → 허가 자료에 있음 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

