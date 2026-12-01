---
layout: default
title: Cemiplimab
parent: 모델 예측만 (L5)
nav_order: 200
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "Cemiplimab"
predicted_indications: ["gallbladder adenosquamous carcinoma", "rectal cloacogenic carcinoma", "adenosquamous prostate carcinoma", "urethral verrucous carcinoma", "pancreatic adenosquamous carcinoma"]
description: "Cemiplimab: 예측 신규 적응증 담낭 선편평상피암 (gallbladder adenosquamous carcinoma) (근거 수준 L5). 식약처 허가: 1건 (유효 0건)"
---

# Cemiplimab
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

## Cemiplimab: 담낭 선편평상피암 (gallbladder adenosquamous carcinoma)
{: .text-alpha }

## 한 문장 요약

Cemiplimab은 PD-1을 차단하는 항체 의약품입니다. TxGNN 모델은 **담낭 선편평상피암(gallbladder adenosquamous carcinoma)**에 효과가 있을 수 있다고 예측하지만, 이 예측을 뒷받침하는 임상시험과 문헌은 현재 **0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 국내 허가 자료에 적응증 기재 없음 |
| 예측 신규 적응증 | 담낭 선편평상피암 (gallbladder adenosquamous carcinoma) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 미시판 (취소된 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 0건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

Cemiplimab은 PD-1(PDCD1)에 결합하여 PD-1과 PD-L1의 상호작용을 차단하는 항체입니다. 이를 통해 종양에 대한 면역 반응을 회복시키는 것이 기본 개념입니다. 다만 상세한 작용 기전 데이터는 현재 확보되어 있지 않습니다.

담낭 선편평상피암은 편평상피 성분을 포함합니다. 이 성분이 PD-L1을 발현할 가능성이 있어, 편평세포암에서 활성을 보인 항PD-1 치료와 이론적으로 연결됩니다. 그러나 이 연결은 모델 예측에서 추정한 것일 뿐이며, 이 질환을 직접 다룬 임상시험이나 문헌은 제시되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202203904 | 리브타요주(세미플리맙) | 미량의 반투명 내지 흰색 입자를 포함할 수 있는 투명 내지 약간 유백광의… | 지피테라퓨틱스코리아주식회사 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203904/EE) | 취하 |

<!-- licenses:end -->

- 허가 건수와 상태는 빠른 개요와 위 표에 있습니다.

<!-- review:begin kr-lic-20261124c-cemiplimab-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “허가 1건은 단일 성분 제제이며 현재 취소 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-cemiplimab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 10건이 확인되었습니다. 코르티코스테로이드 9종(hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide, prednisolone, prednisone, methylprednisolone, deflazacort)은 모두 중등도(Moderate) 수준입니다. 면역 활성화를 목적으로 하는 항PD-1 항체와 면역억제 작용이 있는 스테로이드를 함께 쓸 때는 주의가 필요합니다.

그 외 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측 점수는 높지만(0.9999), 이 질환을 직접 연구한 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 또한 작용 기전과 안전성 데이터도 부족합니다(국내 허가 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261201s-cemiplimab-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “또한 국내 허가가 취소 상태이며 작용 기전과 안전성 데이터도 부족합니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-cemiplimab-1 -->

**진행하려면 필요한 것:**
- 담낭 선편평상피암에서 항PD-1 치료를 평가한 임상시험 또는 문헌 확보
- 종양의 PD-L1 발현 등 기전 근거 확인
- 허가사항(경고·금기) 원문 확보 및 안전성 검토
- 상세한 작용 기전(MOA) 데이터 보완
- 국내 허가 취소 사유와 현재 공급 가능 여부 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-10-31 | 삭제: “허가되어 시판 중입니다” | 보고서가 다시 생성되어 이 문장이 없음(2026-11-12: 2026년 11월 보고서가 다시 생성되어 이 문장이 더 이상 없음; 원래: 정정) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-24 | 단일·복합 표기: “- 허가 1건은 단일 성분 제제이며 현재 취소 상태입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | „국내 허가가 취소 상태“ → 전제 삭제, 빠른 개요 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

