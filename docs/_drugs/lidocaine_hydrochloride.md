---
layout: default
title: Lidocaine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 634
evidence_level: L5
indication_count: 10
drugbank_id: DB00281
monitor_inn: "Lidocaine"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "papillary conjunctivitis", "rosacea conjunctivitis", "exposure keratitis", "atopic conjunctivitis", "conjunctival disorder", "nephrotic syndrome", "non-human animal disease", "tinea corporis", "sporadic idiopathic steroid-resistant nephrotic syndrome"]
last_modified_at: 2026-12-20
description: "Lidocaine Hydrochloride: 예측 신규 적응증 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Lidocaine Hydrochloride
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

## Lidocaine Hydrochloride: 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## 한 문장 요약

Lidocaine Hydrochloride는 나트륨 채널을 차단하는 국소마취제 계열의 약물입니다.
TxGNN 모델은 **점상 상피성 각결막염(punctate epithelial keratoconjunctivitis)**에 효과가 있을 수 있다고 예측하지만(예측 점수 0.9999), 이 질환을 직접 다룬 임상시험이나 문헌은 **한 건도 없습니다**.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201402047/EE); 이 약은 남성 성기 촉각의 예민성 감소에 사용합니다.; 이 약은 가려움, 벌레물린데, 두드러기, 땀띠, 옻 등에 의한 접촉피부염, 동창, 습진, 피부염, 미란(짓무름)에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200500350/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202007038/EE); https://nedrug.mf |
| 예측 신규 적응증 | 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 최소 20건 (일부 목록만 확인됨, 실제 허가증 수는 더 많을 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 수집되지 않았습니다. 일반적으로 Lidocaine은 신경세포막의 나트륨 채널을 차단하여 통증 신호 전달을 막는 국소마취제로 알려져 있으며, 안구 표면 마취에도 쓰입니다.

이론적으로는 각막 표면의 통증을 일시적으로 줄이는 증상 완화 효과를 기대할 수 있습니다. 그러나 점상 상피성 각결막염의 근본 원인인 상피 질환을 치료하는 기전은 확인되지 않았습니다. 오히려 국소마취제를 장기간 사용하면 각막 상피에 독성을 일으킬 수 있는 것으로 알려져 있어, 높은 예측 점수는 모델 예측일 뿐 임상적 뒷받침이 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

이 목록은 일부이며, 전체 허가증은 최소 20건 이상입니다. 단일 성분 제제만 기재합니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200500350 | 레스카인크림 | 흰색의 크림제 | 삼성제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200500350/EE) | 유효 |
| 200809992 | 리도칸크림(리도카인) | 흰색의 크림제 | 대한뉴팜(주) | — | 유효 |
| 200901703 | 아토미겔 | 무색~미황색 투명으로 방향을 갖는 겔제 | 대화제약(주) | — | 유효 |
| 201206967 | 제이카인크림10.56%(리도카인)(수출용) | 흰색-미황색 크림제 | (주)비보존제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206967/EE) | 유효 |
| 201308292 | 리도엠크림9.6%(리도카인) | 흰색-미황색의 크림제 | (주)마더스제약 | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
점상 상피성 각결막염에 대한 임상시험과 문헌이 없어 모델 예측만 존재합니다(L5). 또한 국소마취제의 장기 사용은 각막 상피에 독성이 있을 수 있어 질환 치료 목적으로는 오히려 부적절할 수 있습니다.

**진행하려면 필요한 것:**
- 이 질환에서 Lidocaine의 효과를 직접 평가한 전임상 또는 임상 연구
- 각막 상피 독성에 대한 안전성 평가
- 작용 기전(MOA) 데이터 보완
- 허가사항(경고, 금기) 정보 확보
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

