---
layout: default
title: Cimetropium Bromide
parent: 모델 예측만 (L5)
nav_order: 241
evidence_level: L5
indication_count: 1
drugbank_id: DB09271
monitor_inn: "Cimetropium"
predicted_indications: ["enterocolitis (disease)"]
last_modified_at: 2026-12-19
description: "Cimetropium Bromide: 예측 신규 적응증 Enterocolitis (disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Cimetropium Bromide
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## Cimetropium Bromide: Enterocolitis (disease)
{: .text-alpha }

## 한 문장 요약

Cimetropium bromide는 위장관 평활근의 경련을 완화하는 4차 암모늄 계열 항무스카린(항콜린) 약물입니다.
TxGNN 모델은 **장염(enterocolitis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험과 문헌은 각각 0건**으로 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502477/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200500776/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200002889/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200102370/EE) |
| 예측 신규 적응증 | Enterocolitis (disease) |
| TxGNN 예측 점수 | 0.9936 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 5건) |
| 허가증 수 | 5건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 알려진 약물 분류 정보에 따르면 cimetropium bromide는 무스카린 수용체를 차단하여 위장관 평활근의 경련을 줄이는 항경련제입니다. 이 기전은 장염에서 나타나는 복부 경련과 통증의 증상 완화와 연결될 수 있습니다.

다만 이 연결은 제공된 데이터가 아니라 약물 계열에 대한 일반 지식에서 추론한 것입니다. 또한 감염성 또는 염증성 장염에서는 장 운동 감소가 중독성 거대결장이나 병원체 체류 연장에 기여할 수 있어, 이득이 있을지 오히려 위험이 있을지 방향이 불확실합니다. 높은 예측 점수는 모델 출력일 뿐 임상적 효능을 의미하지 않습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200002889 | 알피트주사(시메트로퓸브롬화물) | 무색투명한 액이 들어 있는 갈색 앰플 주사제 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200002889/EE) | 유효 |
| 200102370 | 알피트정(브롬화시메트로피움)(수출용) | 백색의 원형정제 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200102370/EE) | 유효 |
| 200500776 | 알피움정(시메트로퓸브롬화물) | 백색의 원형 정제 | 동화약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200500776/EE) | 유효 |
| 201502477 | 브로퓸주사(시메트로퓸브롬화물) | 무색 투명한 액이 갈색 앰플에 든 주사제 | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502477/EE) | 유효 |
| 201900710 | 시메트로주사(시메트로퓸브롬화물) | 무색투명한 액이 갈색 앰플에 든 주사제 | 한올바이오파마(주) | — | 유효기간만료 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
장염에 대한 예측 점수는 높지만 직접 뒷받침하는 임상시험과 문헌이 없어 근거 수준이 L5입니다. 항무스카린제가 감염성·염증성 장염에서 오히려 해로울 수 있어 이득의 방향도 불확실합니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고 및 금기 정보 확보
- 상세한 작용 기전(MOA) 데이터 확보
- 장염 환자를 대상으로 한 임상시험 또는 문헌 근거 탐색
- 감염성·염증성 장염에서의 안전성(장 운동 저하 관련 위험) 평가
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

