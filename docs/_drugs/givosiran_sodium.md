---
layout: default
title: Givosiran Sodium
parent: 모델 예측만 (L5)
nav_order: 499
evidence_level: L5
indication_count: 9
drugbank_id: DB15066
monitor_inn: "Givosiran"
predicted_indications: ["primitive portal vein thrombosis", "idiopathic copper-associated cirrhosis", "hepatopulmonary syndrome", "early-onset familial noncirrhotic portal hypertension", "hepatoportal sclerosis", "chronic hepatitis C virus infection", "glycogen storage disease due to hepatic glycogen synthase deficiency", "chronic hepatitis B virus infection", "disorder of phenylalanine metabolism"]
last_modified_at: 2026-12-20
description: "Givosiran Sodium: 예측 신규 적응증 없음 (TxGNN 예측 미수행) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Givosiran Sodium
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

**Evidence Pack 분석 결과:**

| 항목 | 값 | 비고 |
|------|-----|------|
| `drug.inn` | GIVOSIRAN SODIUM | ✓ |
| `drug.original_indications` | https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600588/EE |
| 한국 시판 현황 | 국내 허가 자료에 적응증 기재 없음 |
| `drug.original_moa` | https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600588/EE |
| `predicted_indications` | `[]` | **예측 결과 없음** |
| `taiwan_regulatory.market_status` | `Not marketed` | 미시판 |
| `taiwan_regulatory.total_licenses` | `0` | |
| `safety.*` | 전부 `[Data Gap]` | 누락 |
| 데이터 갭 | DG001 (Blocking), DG002 (High) | |

`predicted_indications`가 빈 배열이므로 표준 재창출 평가 보고서 형식 적용 불가. 가용 데이터 기반으로 최대한 작성하고, 진행 불가 항목은 규칙에 따라 생략합니다.

---

## Givosiran Sodium: Primitive portal vein thrombosis
{: .text-alpha }

## 한 문장 요약

GIVOSIRAN SODIUM은 DrugBank 조회에서 1건이 확인되었으나, 기존 적응증·작용 기전·안전성 정보가 모두 수집되지 않은 상태입니다.
TxGNN 모델의 신규 적응증 예측이 아직 수행되지 않아 약물 재창출 평가를 진행할 수 없으며,
Blocking 수준 데이터 갭(DG001)이 해소될 때까지 **모든 평가 단계가 보류**됩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 데이터 없음 |
| 예측 신규 적응증 | 없음 (TxGNN 예측 미수행) |
| TxGNN 예측 점수 | 없음 |
| 근거 수준 | L5 미만 (예측 데이터 부재) |
| 대만 시판 현황 | ✗ 미시판 |
| 허가증 수 | 0건 |
| 권장 결정 | **Hold** |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202600588 | 기브라리주(기보시란나트륨) | 무색 내지 노란색의 투명한 용액이 무색 투명한 유리 바이알에 든 주사제 | (주)메디팁 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600588/EE) | 유효 |

<!-- licenses:end -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 모델 예측 결과가 존재하지 않고, 기존 적응증·작용 기전·허가사항 경고·금기 등 평가에 필수적인 핵심 데이터가 모두 누락되어 있습니다. Blocking 수준 데이터 갭(DG001)이 해소되지 않는 한 S1 안전성 초평가를 포함한 모든 후속 단계 진행이 불가합니다.

**진행하려면 필요한 것:**

| 갭 ID | 심각도 | 누락 항목 | 해소 방법 |
|-------|--------|-----------|----------|
| DG001 | **Blocking** | TFDA 허가사항 경고·금기 | MFDS website에서 仿單 PDF 다운로드 후 파싱 |
| DG002 | High | 작용 기전 (MOA) | DrugBank API 조회 (`drugbank_id` 수동 확인 필요) |
| — | Critical | TxGNN 예측 결과 | `scripts/run_kg_prediction.py` 실행 후 Evidence Pack 재생성 |
| — | High | 기존 적응증 | DrugBank 또는 TFDA 허가사항에서 확인 |
| — | Medium | 안전성 정보 (DDI) | DDI 데이터베이스 재조회 (현재 `not_found`) |

> **참고:** `query_log` 기준 DrugBank 조회는 성공(result\_count = 1)했으나 `drugbank_id`가 null로 기록되어 있습니다. 수동으로 매핑 결과를 확인하여 DrugBank ID를 확정한 뒤 MOA 및 안전성 데이터를 재수집하십시오.
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

