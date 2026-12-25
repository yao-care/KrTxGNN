---
layout: default
title: Artemether
parent: 모델 예측만 (L5)
nav_order: 90
evidence_level: L5
indication_count: 8
monitor_inn: "ARTEMETHER"
predicted_indications: ["acquired angioedema", "angioedema", "hereditary angioedema", "nephrogenic syndrome of inappropriate antidiuresis", "acute contagious conjunctivitis", "scleroderma (disease)", "conjunctivitis", "renin-angiotensin-aldosterone system-blocker-induced angioedema"]
last_modified_at: 2026-11-24
description: "Artemether: 예측 신규 적응증 후천성 혈관부종 (acquired angioedema) (근거 수준 L5). 기존 적응증: 급성의 단순 말라리아 감염 치료"
---

# Artemether
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## Artemether: 아르테미시닌 계열 약물 → 후천성 혈관부종 (acquired angioedema)
{: .text-alpha }

## 한 문장 요약

Artemether는 아르테미시닌 계열 약물로, 국내에는 수출용 정제 2건의 허가가 등록되어 있습니다.
TxGNN 모델은 **후천성 혈관부종(acquired angioedema)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험과 문헌은 한 건도 없습니다**.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 급성의 단순 말라리아 감염 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401012/EE)) |
| 예측 신규 적응증 | 후천성 혈관부종 (acquired angioedema) |
| TxGNN 예측 점수 | 0.9990 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 2건 / 전체 2건) |
| 허가증 수 | 2건 (국내 0건 · 유효 0건 / 수출용 2건 · 유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Artemether의 작용 기전(비공식 번역): “페리프로토포르피린 IX 억제제”. 영어 원문: "Ferriprotoporphyrin IX inhibitor" ([ChEMBL CHEMBL566534 (artemether): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL566534), CC BY-SA 3.0; 확인일 2026-11-19). 이번 평가에 사용한 데이터에서는 Artemether와 후천성 혈관부종 사이의 뚜렷한 기전적 연결고리를 확인하지 못했습니다.

혈관부종은 브래디키닌 또는 보체 경로와 관련되어 있으나, 이는 Artemether의 알려진 표적이 아닙니다. 0.9990이라는 높은 예측 점수는 네트워크 기반의 계산 결과일 뿐이며, 이를 뒷받침하는 임상시험이나 문헌이 없습니다. 따라서 이 예측은 가설 단계로 보아야 합니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202401012 | 루마트-이정(수출용) | 황색의 원형정제 | 초당약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401012/EE) | 유효 |
| 202401013 | 루마트정(수출용) | 황색의 장방형정제 | 초당약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401013/EE) | 유효 |

<!-- licenses:end -->

허가 건수와 상태는 빠른 개요와 위 표에 있습니다.

<!-- review:begin kr-lic-20261124c-artemether-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “두 허가 모두 단일 성분 제품이며 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 복합 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-artemether-1 -->

<!-- review:begin kr-lf-20261225-artemether-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Artemether의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M283047]아르테메테르\|[M284632]루메판트린 | 2 |
| 업체 | 초당약품공업(주) | 2 |
| 제형 구성 | 복합제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-artemether-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 95건이 확인되었으며, 주요 항목은 다음과 같습니다.
  - 중대(Major): Clarithromycin, Cobicistat, Amprenavir, Apalutamide, Atazanavir, Boceprevir
  - 중등도(Moderate): Dexamethasone, Miconazole, Troglitazone, Deferasirox, Bosentan, Brigatinib 등

허가사항의 경고 및 금기 정보는 이번 데이터에 포함되지 않았으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
후천성 혈관부종에 대한 임상시험과 문헌이 없고 기전적 연결고리도 확인되지 않아, 근거는 모델 예측뿐인 L5 수준입니다.

**진행하려면 필요한 것:**
- 후천성 혈관부종과 Artemether의 연관성을 다룬 전임상 또는 기전 연구
- 작용 기전(MOA) 데이터 확보
- 허가사항의 경고·금기 정보 확보 및 안전성 검토
- 약물 상호작용(특히 중대 등급 항목)에 대한 위험 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL566534 (artemether): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL566534) |
| 2026-11-24 | 단일·복합 표기: “두 허가 모두 단일 성분 제품이며 유효 상태입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

