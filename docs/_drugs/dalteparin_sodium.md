---
layout: default
title: Dalteparin Sodium
parent: 모델 예측만 (L5)
nav_order: 284
evidence_level: L5
indication_count: 5
drugbank_id: DB06779
monitor_inn: "Dalteparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive", "primary release disorder of platelets", "pseudo-von Willebrand disease", "atypical hemolytic-uremic syndrome with thrombomodulin anomaly", "neuropathy, painful"]
last_modified_at: 2026-12-19
description: "Dalteparin Sodium: 예측 신규 적응증 단백질 C 결핍으로 인한 혈전성향증, 상염색체 열성 (thrombophilia due to protein C deficiency, autosomal recessive) (근거 수준 L5)."
---

# Dalteparin Sodium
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

## Dalteparin Sodium: 단백질 C 결핍으로 인한 혈전성향증, 상염색체 열성 (thrombophilia due to protein C deficiency, autosomal recessive)
{: .text-alpha }

## 한 문장 요약

Dalteparin sodium은 저분자량 헤파린 계열의 주사용 항응고제입니다.
TxGNN 모델은 **단백질 C 결핍으로 인한 혈전성향증, 상염색체 열성(thrombophilia due to protein C deficiency, autosomal recessive)**에 효과가 있을 수 있다고 예측합니다.
다만 이 예측을 직접 뒷받침하는 임상시험과 문헌은 **0건**으로, 근거 수준은 L5(모델 예측 단계)입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200008566/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199806339/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200707686/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200707791/EE) |
| 예측 신규 적응증 | 단백질 C 결핍으로 인한 혈전성향증, 상염색체 열성 (thrombophilia due to protein C deficiency, autosomal recessive) |
| TxGNN 예측 점수 | 0.9988 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 4건) |
| 허가증 수 | 4건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 수집되지 않았습니다. 일반적으로 알려진 바에 따르면, dalteparin은 저분자량 헤파린으로 항트롬빈의 작용을 증강시키고 제Xa인자를 억제합니다. 이 기전은 응고 활성이 높아진 상태를 완화할 가능성이 있습니다.

단백질 C 결핍은 항응고 경로의 한 축이 약해져 혈전 위험이 커지는 질환입니다. 항응고제가 혈전성향증 관리에 이미 쓰이고 있어 생물학적으로는 합리적인 연결이지만, 이는 모델 예측에 기반한 추정일 뿐입니다. 이번에 정리된 자료에는 이를 뒷받침하는 임상시험이나 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199806339 | 프라그민주10000IU/ml(달테파린나트륨) | 무색투명한 앰플에 든 무색-담황색의 투명한 주사액 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199806339/EE) | 유효 |
| 200008566 | 프라그민주4밀리리터(달테파린나트륨) | 무색내지 담황색의 투명한 액이 든 무색 투명한 바이알 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200008566/EE) | 유효 |
| 200707686 | 프라그민주0.2밀리리터(달테파린나트륨) | 무색내지 담황색의 투명한 액이 1회용 시린지에 든 주사제 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200707686/EE) | 유효 |
| 200707791 | 프라그민주25000IU/ml(달테파린나트륨) | 무색내지 담황색의 투명한 액이 1회용 시린지에 든 주사제 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200707791/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 높지만(0.9988) 이 질환을 직접 다룬 임상시험이나 문헌이 없어 근거 수준이 L5에 머뭅니다. 허가사항의 경고·금기 정보와 작용 기전 데이터도 확보되지 않아 안전성 판단을 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항에서 경고 및 금기 정보 확보
- 상세한 작용 기전(MOA) 데이터 확보
- 단백질 C 결핍 혈전성향증에서의 항응고제 사용에 관한 문헌 및 임상시험 조사
- 출혈 위험 등 이 특수 환자군에 대한 안전성 평가 계획 수립
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

