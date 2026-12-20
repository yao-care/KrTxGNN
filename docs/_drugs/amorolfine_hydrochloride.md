---
layout: default
title: Amorolfine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 67
evidence_level: L5
indication_count: 10
drugbank_id: DB09056
monitor_inn: "Amorolfine"
predicted_indications: ["drug-induced osteoporosis", "disease of retroperitoneum", "disease of uterine broad ligament", "lumbar spinal stenosis", "abdominal ectopic pregnancy", "celiac trunk compression syndrome", "abdominal cystic lymphangioma", "sacrum chordoma", "lymph node palisaded myofibroblastoma", "urethral disease"]
last_modified_at: 2026-12-20
description: "Amorolfine Hydrochloride: 예측 신규 적응증 Drug-induced osteoporosis (근거 수준 L5). 기존 적응증: 이 약은 족부백선(무좀, 한포상백선), 고부백선(대퇴부백선)(완선(사타구니백선)), 서혜부백선, 체부백선(도장 부스럼…"
---

# Amorolfine Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **10** 건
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

Evidence Pack을 분석합니다. `predicted_indications`가 비어 있고, 기존 적응증 및 MOA 데이터도 부재한 극히 제한적인 데이터셋임을 확인했습니다. 가용 데이터 기반으로 보고서를 작성합니다.

---

## Amorolfine Hydrochloride: Drug-induced osteoporosis
{: .text-alpha }

## 한 문장 요약

TxGNN 파이프라인에서 DrugBank 조회는 1건 성공했으나, DrugBank ID·작용 기전·기존 적응증이 Evidence Pack에 기록되지 않아 예측이 생성되지 않았습니다.
데이터 공백이 다수 존재하여 재창출 평가를 현 시점에서 수행할 수 없습니다.

<!-- review:begin kr-lic-20261105-amorolfine_hydrochloride-1 -->

> **검토 정정 (2026-11-05)**: 원래 문장: “Amorolfine Hydrochloride는 현재 한국에 허가 이력이 없는 약물입니다. / TxGNN 파이프라인에서 DrugBank 조회는 1건 성공했으나, DrugBank ID·작용 기전·기존 적응증이 Evidence Pack에 기록되지 않아 예측이 생성되지 않았습니다.” 삭제: 허가가 취소되었거나 허가·시판되지 않는다고 했으나, 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-amorolfine_hydrochloride-1 -->

---

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 족부백선(무좀, 한포상백선), 고부백선(대퇴부백선)(완선(사타구니백선)), 서혜부백선, 체부백선(도장 부스럼, 소수포성 반상백선), 수부백선 등 피부사상균증(백선)에 사용합니다.; 이 약은 감염부위가 조갑 표면의 80% 이하인 경우의 피부사상균, 효모균 및 곰팡이에 의한 조갑진균증(손발톱진균증)에 사용합니다.; 이 약은 감염부위가 조갑(손발톱) 표면의 80% 이하인 경우의 피부사상균, 효모균 및 곰팡이에 의한 조갑진균증(손발톱진균증)에 사용합니다.; 이 약은 족부백선(무좀, 한포상백선), 고부백선(완선), 서혜부백선, 체부 |
| 예측 신규 적응증 | Drug-induced osteoporosis |
| TxGNN 예측 점수 | 1.0000 |
| 근거 수준 | L5 (예측 미생성) |
| 한국 시판 현황 | 미시판 |
| 허가증 수 | 0건 |
| 권장 결정 | Hold |

---

## 파이프라인 현황

| 조회 항목 | 상태 | 비고 |
|----------|------|------|
| DrugBank 조회 | ✓ 성공 (1건) | DrugBank ID가 Evidence Pack에 미기록 |
| DDI 조회 | 결과 없음 | — |
| TxGNN 예측 | 미생성 | 입력 데이터(DrugBank ID, MOA) 누락으로 인한 파이프라인 미실행 |
| 한국 허가 데이터 | 없음 | 미시판 약물 |
| 작용 기전 (MOA) | 없음 | DrugBank 데이터 연계 필요 |
| 임상시험 / 문헌 | 없음 | 예측 없으므로 수집 미진행 |

---

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199907226 | 로세릴네일라카(아모롤핀염산염) | 이 약은 무색 또는 거의 무색의 투명한 액제이다. | 갈더마코리아(주) | — | 유효 |
| 200210173 | 로세릴크림(아모롤핀염산염) | 거의 백색의 불투명한 크림 | 갈더마코리아(주) | — | 유효 |
| 201207362 | 로마릴크림(아모롤핀염산염) | 흰색 또는 거의 흰색의 불투명한 크림제 | 주식회사제뉴원사이언스 | — | 유효 |
| 201309119 | 파마아모롤핀네일라카(아모롤핀염산염) | 이 약은 무색 또는 거의 무색의 투명한 액제이다. | (주)한국파마 | — | 유효 |
| 201403139 | 클리넬네일라카(아모롤핀염산염) | 이 약은 무색 또는 거의 무색의 투명한 액제이다. | 알보젠코리아(주) | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

---

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측이 생성되지 않았고, 약물의 핵심 기본 정보(DrugBank ID, MOA, 기존 적응증)가 확보되지 않아 재창출 평가의 어떤 단계도 수행할 수 없습니다.

**진행하려면 필요한 것:**
- DrugBank ID 확보 → Evidence Pack의 `drugbank_id` 필드 보완
- 작용 기전(MOA) 수집 → DrugBank API 또는 문헌 검색
- 기존 적응증 확정 → TFDA·EMA·FDA 허가 데이터 조회
- TxGNN 파이프라인 재실행 → 위 3개 항목 보완 후 재처리

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-05 | 삭제: “Amorolfine Hydrochloride는 현재 한국에 허가 이력이 없는 약물입니다” | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

