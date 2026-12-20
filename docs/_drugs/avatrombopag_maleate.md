---
layout: default
title: Avatrombopag Maleate
parent: 모델 예측만 (L5)
nav_order: 107
evidence_level: L5
indication_count: 9
drugbank_id: DB11995
monitor_inn: "Avatrombopag"
predicted_indications: ["marcothrombocytopenia with mitral valve insufficiency", "hereditary thrombocytopenia with normal platelets", "transient neonatal thrombocytopenia", "dense granule disease", "amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "lower motor neuron syndrome with late-adult onset", "Mills syndrome", "monomelic amyotrophy"]
last_modified_at: 2026-12-20
description: "Avatrombopag Maleate: 예측 신규 적응증 Marcothrombocytopenia with mitral valve insufficiency (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Avatrombopag Maleate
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

## Avatrombopag Maleate: Marcothrombocytopenia with mitral valve insufficiency
{: .text-alpha }

---

## 한 문장 요약

Avatrombopag Maleate에 대한 약물 재창출 평가를 시도하였으나, 허가 적응증·작용 기전·TxGNN 예측 결과가 모두 누락된 상태입니다. 현재 Evidence Pack에는 평가를 진행하기 위한 최소 요건이 갖추어져 있지 않으며, **DG001(허가사항·Blocking)**과 **DG002(MOA·High)** 두 건의 데이터 갭이 해소된 후 재수집·재실행이 필요합니다.

---

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402776/EE) |
| 예측 신규 적응증 | Marcothrombocytopenia with mitral valve insufficiency |
| TxGNN 예측 점수 | 1.0000 |
| 근거 수준 | 평가 불가 |
| 한국 시판 현황 | 미시판 (Not marketed) |
| 허가증 수 | 0건 |
| 권장 결정 | **Hold** |

---

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202402776 | 도프텔렛정20밀리그램(아바트롬보팍말레산염) | 한 쪽 면에 “AVA” 다른 쪽 면에 “20” 가 각인된 연한 노란색의… | (주)한독 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402776/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

---

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측 적응증이 없고, 약물 기본 정보(허가 적응증·작용 기전·안전성 경고)가 모두 미수집 상태로 재창출 가능성 평가를 진행할 수 없습니다. DrugBank 쿼리는 성공(result_count: 1)하였으나 DrugBank ID가 반영되지 않아 모델 예측 실행의 선행 조건이 충족되지 않았습니다.

**진행하려면 필요한 것:**
- **DG001 (Blocking)** 허가사항 수집: TFDA 관방 사이트에서 仿單 PDF 다운로드 및 파싱 → 허가 적응증·경고·금기사항 확보
- **DG002 (High)** DrugBank ID 등록: DrugBank API 쿼리 결과(성공 1건)를 바탕으로 `drug.drugbank_id` 확보 및 MOA 입력
- 위 두 항목 해소 후 TxGNN 모델 예측 재실행 및 Evidence Pack v5 재생성
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

