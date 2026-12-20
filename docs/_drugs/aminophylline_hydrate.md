---
layout: default
title: Aminophylline Hydrate
parent: 모델 예측만 (L5)
nav_order: 60
evidence_level: L5
indication_count: 9
drugbank_id: DB01223
monitor_inn: "Aminophylline"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "atrophoderma vermiculata", "ulerythema ophryogenesis", "Prinzmetal angina", "pulmonary hypertension", "sciatic neuropathy", "hyperthyroidism", "kyphoscoliotic heart disease"]
last_modified_at: 2026-12-20
description: "Aminophylline Hydrate: 예측 신규 적응증 Migraine disorder (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Aminophylline Hydrate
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

## Aminophylline Hydrate: Migraine disorder
{: .text-alpha }

## 한 문장 요약

AMINOPHYLLINE HYDRATE는 Xanthine 계열 기관지 확장제로, 기존에 천식 및 만성 폐쇄성 폐질환(COPD) 치료에 사용되어 왔습니다.
그러나 이번 Evidence Pack에는 **TxGNN 예측 결과가 포함되어 있지 않으며**, 한국 허가 이력 및 안전성 데이터도 존재하지 않아 정식 재창출 평가를 진행할 수 없습니다.
현재 상태에서는 **Hold** 결정이 권장되며, 아래 기재된 데이터 보완 후 재평가가 필요합니다.

---

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200001785/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197100030/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200102995/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197500144/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197000102/EE);  |
| 예측 신규 적응증 | Migraine disorder |
| TxGNN 예측 점수 | 0.9988 |
| 근거 수준 | L5 (모델 예측 없음, 실제 연구 미확인) |
| 한국 시판 현황 | 미상 (한국 허가 현황 미포함) |
| 허가증 수 | 0건 (데이터 부재) |
| 권장 결정 | **Hold** |

---

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197000102 | 대원아미노필린정(아미노필린수화물) | 백색 또는 약간 황색의 정제 (수출용 : 백색 또는 약간 황색의 타원형… | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197000102/EE) | 유효 |
| 197100030 | 대한아미노필린주사액(2.5%) | 무색 투명한 액이 든 갈색유리앰플 주사제 | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197100030/EE) | 유효 |
| 197500144 | 제일아미노필린주사액 | 무색 투명한 액이 든 갈색 투명한 앰플주사제 | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197500144/EE) | 유효 |
| 199902416 | 아스토신에스정(수출용) | 흑색의 원형당의정 | (주)화이트생명과학 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199902416/EE) | 유효 |
| 200001781 | 소아용아스콘틴서방정(아미노필린수화물) | 엷은 오렌지색의 둥근모양을 갖는 정제이다 | 동광제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200001781/EE) | 유효 |

위 표는 허가 9건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

---

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측 결과가 포함되어 있지 않으며, 허가 정보·MOA·안전성 데이터 등 평가에 필수적인 핵심 항목이 모두 누락되어 있어 재창출 가능성 평가 자체가 불가능합니다.

**진행하려면 필요한 것:**
- **TxGNN 예측 재실행**: `predicted_indications` 결과 생성 (현재 빈 배열)
- **DrugBank 데이터 보완**: DrugBank ID 확인 및 MOA, 적응증, 독성 데이터 수집 (`query_log` 상 DrugBank 조회 성공(1건) 기록이 있으나 결과 미반영 — 재확인 필요)
- **규제 데이터 수집**: 한국 MFDS 허가 현황 조회 (aminophylline hydrate 제품 포함 여부 확인)
- **안전성 데이터 확보**: 허가사항 PDF 수집 및 경고·금기 항목 파싱
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

