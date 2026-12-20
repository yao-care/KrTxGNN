---
layout: default
title: Atropine Sulfate Hydrate
parent: 모델 예측만 (L5)
nav_order: 105
evidence_level: L5
indication_count: 2
drugbank_id: DB00572
monitor_inn: "Atropine"
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
last_modified_at: 2026-12-20
description: "Atropine Sulfate Hydrate: 예측 신규 적응증 Migraine disorder (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Atropine Sulfate Hydrate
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

## Atropine Sulfate Hydrate: Migraine disorder
{: .text-alpha }

## 한 문장 요약

Atropine Sulfate Hydrate는 항콜린성 약물 계열로 알려진 성분이나, 이번 Evidence Pack에는 기존 적응증 및 TxGNN 예측 결과가 모두 포함되어 있지 않습니다.
작용 기전(MOA)·경고·금기 등 핵심 데이터가 누락되어 있어 **현재 상태로는 약물 재창출 평가를 진행할 수 없습니다.**
데이터 수집 완료 후 파이프라인 재실행이 선행되어야 합니다.

<!-- review:begin kr-lic-20261105-atropine_sulfate_hydrate-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “한국 내 허가 이력이 전무하고, 작용 기전(MOA)·경고·금기 등 핵심 데이터가 누락되어 있어 **현재 상태로는 약물 재창출 평가를 진행할 수 없습니다.**” 삭제: 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-atropine_sulfate_hydrate-1 -->

---

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198100655/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202104961/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500932/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196400054/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502791/EE);  |
| 예측 신규 적응증 | Migraine disorder |
| TxGNN 예측 점수 | 0.9956 |
| 근거 수준 | L5 (실제 연구 없음, 모델 예측조차 없음) |
| 한국 시판 현황 | 미허가 |
| 허가증 수 | 0건 |
| 권장 결정 | Hold |

---

## 이 예측이 타당한 이유는?

이번 Evidence Pack에는 TxGNN 예측 결과(`predicted_indications`)가 포함되어 있지 않아 기전 연관성 분석을 수행할 수 없습니다. 해당 약물이 한국 의약품 데이터베이스에 등록되어 있지 않아 TxGNN 파이프라인이 DrugBank ID 매핑 단계를 통과하지 못했을 가능성이 높습니다.

작용 기전(MOA) 데이터 역시 누락(`[Data Gap]`)되어 있습니다. 조회 로그(query_log)를 보면 DrugBank 쿼리는 성공(`result_status: success`, `result_count: 1`)으로 기록되어 있으나 `drugbank_id`가 최종적으로 채워지지 않았습니다. 이 불일치를 먼저 해소해야 MOA 및 안전성 분석이 가능합니다.

---

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 196900033 | 대한아트로핀황산염주사액 | 무색투명한 액을 앰플에 충진한 것 | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196900033/EE) | 유효 |
| 197500147 | 제일아트로핀황산염주사액(수출용) | 무색 투명한 액이 든 갈색 투명한 앰플주사제 | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197500147/EE) | 유효 |
| 198100655 | 삼양아트로핀주사제 | 무색 또는 밝은 갈색의 액이 스테인리스 용기의 1회용 프리필드 자동주사기… | 삼양화학공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198100655/EE) | 유효 |
| 199403253 | 알콘아트로핀황산염1%점안제(아트로핀황산염수화물) | 무색의 용액이 무색투명한 플라스틱 용기에 든 점안제 | 한국알콘(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403253/EE) | 유효 |
| 200400582 | 제일제약아트로핀황산염주사액0.1%(수출용) | 무색 투명한 액이 든 무색 투명한 앰플주사제 | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400582/EE) | 유효 |

위 표는 허가 20건 중 5건입니다.

<!-- licenses:end -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측 결과가 없고, MOA·경고·금기 등 평가에 필수적인 데이터가 모두 누락되어 있어 재창출 가능성을 판단할 근거가 전혀 없습니다.

<!-- review:begin kr-lic-20261105-atropine_sulfate_hydrate-2 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “TxGNN 예측 결과가 없고, 한국 내 허가 이력이 없으며, MOA·경고·금기 등 평가에 필수적인 데이터가 모두 누락되어 있어 재창출 가능성을 판단할 근거가 전혀 없습니다.” 삭제: 허가가 취소되었거나 허가·시판되지 않는다고 했으나, 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-atropine_sulfate_hydrate-2 -->

**진행하려면 필요한 것:**

- **[DG002 해소]** DrugBank API 재조회를 통해 `drugbank_id` 및 MOA 데이터 확보 (query_log에 성공 기록이 있으나 ID 미수집 — 원인 규명 필요)
- **[DG001 해소]** 한국 MFDS 또는 해외 규제기관(FDA, EMA 등) 허가사항에서 경고·금기 데이터 수집
- **TxGNN 파이프라인 재실행** — DrugBank ID 확보 후 예측 재실행하여 `predicted_indications` 생성
- **기존 적응증 정의** — 허가사항 기반으로 `original_indications` 필드 보완 후 재평가 의뢰

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “한국 내 허가 이력이 전무하고” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-24 | 삭제: “한국 내 허가 이력이 없으며” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

