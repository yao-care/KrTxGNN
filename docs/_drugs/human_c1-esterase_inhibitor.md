---
layout: default
title: Human C1-Esterase Inhibitor
parent: 모델 예측만 (L5)
nav_order: 400
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "HUMAN C1-ESTERASE INHIBITOR"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "primary release disorder of platelets", "diabetic retinopathy", "pseudo-von Willebrand disease"]
description: "Human C1-Esterase Inhibitor: 예측 신규 적응증 중증 비증식성 당뇨망막병증 (severe nonproliferative diabetic retinopathy) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Human C1-Esterase Inhibitor
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Human C1-Esterase Inhibitor: 중증 비증식성 당뇨망막병증 (severe nonproliferative diabetic retinopathy)
{: .text-alpha }

## 한 문장 요약

사람 C1-에스테라제 억제제는 혈장 유래 단백질 주사제로, 한국 허가 자료의 제품명은 "베리너트주500아이유"입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **중증 비증식성 당뇨망막병증(Severe Nonproliferative Diabetic Retinopathy)**에 효과가 있을 수 있다고 예측하지만, 현재 이 방향을 지지하는 **임상시험과 문헌은 한 건도 확인되지 않았습니다**.

<!-- review:begin kr-lic-20261201s-human_c1-esterase_inhibitor-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “사람 C1-에스테라제 억제제는 국내에서 "베리너트주500아이유"로 허가되어 시판 중인 혈장 유래 단백질 주사제입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-human_c1-esterase_inhibitor-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201109899/EE) |
| 예측 신규 적응증 | 중증 비증식성 당뇨망막병증 (severe nonproliferative diabetic retinopathy) |
| TxGNN 예측 점수 | 0.9961 |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 일반적으로 C1-에스테라제 억제제는 칼리크레인-키닌계와 보체·접촉 활성화 경로를 조절하는 혈장 단백질로 알려져 있으나, 이번 자료로는 이를 확인할 수 없습니다.

가설적 연결고리는 다음과 같습니다. 혈장 칼리크레인에 의한 혈관 투과성 증가와 염증이 당뇨망막병증의 망막 혈관 누출에 관여한다고 알려져 있습니다. C1-에스테라제 억제제가 이 경로를 억제한다면 이론상 적용 가능성이 있습니다.

다만 이는 검증되지 않은 가설입니다. 전신 투여된 혈장 유래 단백질이 혈액-망막 장벽을 통과해 망막에 도달할 수 있는지도 불분명합니다. 이 예측은 TxGNN 모델(딥러닝)의 결과일 뿐이며, 모델이 학습한 관련 질환 간의 유사성을 반영할 수 있으나 생물학적 근거는 아닙니다.

같이 예측된 다른 질환의 성격은 다음과 같습니다.
- **당뇨망막병증(상위 질환)**: 위와 동일한 가설이 적용되며 독립적인 근거가 아닙니다. (점수 0.9925)
- **혈소판 분비 장애 및 슈도 폰빌레브란트병**: 기전적으로 뚜렷한 연결고리가 없어 매우 추측적입니다. (각각 0.9931, 0.9909)

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201109899 | 베리너트주500아이유(사람 C1-에스테라제 억제제) | 흰색의 동결건조 분말이 무색의 바이알에 든 주사제로서 주사용수에 용해 시… | 씨에스엘코리아(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201109899/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-human_c1-esterase_inhibitor-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Human C1-Esterase Inhibitor의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M253397]사람 C1-에스테라제 억제제 | 1 |
| 업체 | 씨에스엘코리아(유) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-human_c1-esterase_inhibitor-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 41건이 확인되었으며, 이 중 주요 항목은 다음과 같습니다.
  - **Major**: Carfilzomib
  - **Moderate**: 안드로겐·동화 스테로이드(Oxandrolone, Oxymetholone, Stanozolol, Testosterone, Danazol), 에스트로겐 및 호르몬제(Ethinylestradiol, Estradiol, Conjugated estrogens, Diethylstilbestrol, Drospirenone), 혈전용해제(Alteplase, Anistreplase), 조혈인자(Darbepoetin alfa, Erythropoietin) 등

경고 및 금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
높은 TxGNN 점수(0.9961)에도 불구하고, 뒷받침하는 임상시험과 문헌이 전혀 없는 모델 예측 단계(L5)입니다. 작용 기전 데이터도 없어 기전적 타당성을 확인할 수 없고, 혈액-망막 장벽 통과 문제 등 약동학적 의문도 남아 있습니다.

**진행하려면 필요한 것:**
- 작용 기전(MOA) 데이터 확보
- 허가사항(경고, 금기, 허가 적응증) 원문 확보 및 분석
- 칼리크레인-키닌계와 당뇨망막병증 관련 전임상·문헌 근거 조사
- 망막 전달 가능성(전신 투여 시 혈액-망막 장벽 투과, 대안 투여경로) 평가
- 관련 임상시험 및 문헌 재검색

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „허가되어 시판 중“ → 허가 자료의 제품명 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

