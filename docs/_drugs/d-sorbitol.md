---
layout: default
title: D-Sorbitol
parent: 모델 예측만 (L5)
nav_order: 300
evidence_level: L5
indication_count: 1
drugbank_id: DB01638
monitor_inn: "Sorbitol"
predicted_indications: ["exercise-induced malignant hyperthermia"]
last_modified_at: 2026-12-20
description: "D-Sorbitol: 예측 신규 적응증 운동 유발 악성 고열증 (exercise-induced malignant hyperthermia) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# D-Sorbitol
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

## D-Sorbitol: 운동 유발 악성 고열증 (exercise-induced malignant hyperthermia)
{: .text-alpha }

## 한 문장 요약

D-Sorbitol은 당알코올 계열 성분으로, 한국에서는 주사액, 관주액, 구강 건조 관련 액제, 장 세척제 등 여러 제품에 사용되고 있습니다.
TxGNN 모델은 **운동 유발 악성 고열증(exercise-induced malignant hyperthermia)**에 효과가 있을 수 있다고 예측합니다.
다만 현재 이 예측을 직접 뒷받침하는 **임상시험은 0건, 문헌은 0편**이며 모델 예측 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201369/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197300057/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198000154/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198501017/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199400125/EE);  |
| 예측 신규 적응증 | 운동 유발 악성 고열증 (exercise-induced malignant hyperthermia) |
| TxGNN 예측 점수 | 0.9940 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부만 제시되었을 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. D-Sorbitol은 삼투성 완하제, 감미료, 의약품 첨가제로 알려진 당알코올이며, 이번 보고서용으로 수집된 데이터에는 작용 기전 정보가 포함되어 있지 않습니다.

악성 고열증은 주로 RYR1 또는 CACNA1S 변이와 관련된 골格근 칼슘 조절 이상 질환으로, 휘발성 마취제나 숙시닐콜린 등이 유발 요인이 됩니다. 운동이나 열에 의한 양상도 보고되어 있습니다. 반면 소르비톨은 리아노딘 수용체 기능, 칼슘 방출, 근육 열 생성에 작용한다고 알려진 바가 없어, 두 질환 사이에 확립된 기전적 연결고리는 없습니다.

0.9940이라는 점수는 모델이 계산한 예측값일 뿐이며, 삼투압이나 체액·전해질과 관련된 노드를 통한 간접적 근접성을 반영했을 가능성이 있습니다. 생물학적으로 검증된 기전이 아니며 임상 근거로 취급해서는 안 됩니다. 참고로 이 질환의 표준 치료제는 RyR1에 직접 작용하는 dantrolene입니다.

## 한국 시판 정보

단일 성분 제품과 복합제가 함께 있으며, 아래는 단일 성분 제품 허가입니다. 복합제 허가는 D-Sorbitol 단일 성분의 허가 현황을 설명하지 않으므로 제외했습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197300057 | 대한5%쏠비톨주사액 | 무색투명한 용액을 무색투명한 유리 또는 플라스틱 용기에 충진한 것이다. | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197300057/EE) | 유효 |

위 표는 허가 최소 20건 중 1건입니다.

<!-- licenses:end -->

전체 허가 목록은 일부만 제시되었을 수 있으며, 취소된 허가도 포함되어 있습니다.

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 예측을 직접 다룬 임상시험이나 문헌이 없고 기전적 연결고리도 확인되지 않아 근거 수준은 L5입니다. 높은 모델 점수만으로 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고 및 금기 정보 확보 (현재 누락되어 안전성 선별 불가)
- 작용 기전(MOA) 데이터 보충 및 악성 고열증 병태생리와의 연결 가능성 검토
- 전임상 연구 등 이 질환에 대한 직접적인 근거 확보
- 표준 치료제 dantrolene 대비 임상적 필요성 검토
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

