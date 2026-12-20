---
layout: default
title: L-Methionine
parent: 모델 예측만 (L5)
nav_order: 602
evidence_level: L5
indication_count: 10
drugbank_id: DB00134
monitor_inn: "Methionine"
predicted_indications: ["acne (disease)", "severe nonproliferative diabetic retinopathy", "craniostenosis cataract", "cortical cataract", "diabetes mellitus type 2 associated cataract", "immature cataract", "mature cataract", "nuclear senile cataract", "tetanic cataract", "diabetic cataract"]
last_modified_at: 2026-12-20
description: "L-Methionine: 예측 신규 적응증 여드름 (acne (disease)) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# L-Methionine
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

## L-Methionine: 여드름 (acne (disease))
{: .text-alpha }

## 한 문장 요약

L-메티오닌은 필수 아미노산으로, 주로 복합 영양제와 아미노산 수액제의 성분으로 사용되어 왔습니다.
TxGNN 모델은 **여드름(acne (disease))**에 효과가 있을 수 있다고 예측하지만, 이를 직접 뒷받침하는 임상시험은 **0건**이며 관련 문헌 **2편**도 치료 효과를 입증하지 못합니다.
근거는 모델 예측 수준에 머물러 있어 현재로서는 보류가 적절합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200502988/EE); 이 약은 자양강장, 허약체질, 육체피로, 병중병후 발열성 소모성 질환, 임신ㆍ수유기 등의 영양보급에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200704896/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200503213/EE); https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201908353/ |
| 예측 신규 적응증 | 여드름 (acne (disease)) |
| TxGNN 예측 점수 | 1.0000 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부만 포함되었을 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 이번 보고서용으로 수집된 데이터에서 L-메티오닌과 여드름 사이의 직접적인 기전적 연결고리는 확인되지 않았습니다.

여드름과 관련된 유일한 문헌은 이소트레티노인 치료를 받는 낭포성 여드름 환자에서 혈장 호모시스테인이 높아졌다는 보고입니다. 이는 약물 치료와 관련된 연관성일 뿐, 메티오닌이 여드름을 치료한다는 근거가 아닙니다. 오히려 메티오닌은 호모시스테인의 전구체이므로 보충 시 호모시스테인이 상승할 수 있어, 방향성 면에서 불리할 가능성이 있습니다.

따라서 매우 높은 TxGNN 점수는 모델의 예측값일 뿐이며, 임상 자료로 뒷받침되지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [11277950](https://pubmed.ncbi.nlm.nih.gov/11277950/) | 2001 | 코호트 | Int J Dermatol | 낭포성 여드름에서 이소트레티노인 치료 중인 환자의 혈장 호모시스테인 상승 보고 |
| [39357918](https://pubmed.ncbi.nlm.nih.gov/39357918/) | 2024 | 증례 보고 | BMJ Case Rep | 신생아 뇌병증, 탈모, 마르판양 특징을 보인 새로운 MTHFR 변이 사례(신생아 여드름 동반) |

두 문헌 모두 여드름에 대한 L-메티오닌의 효과를 직접 평가한 연구가 아닙니다.

## 한국 시판 정보

허가 목록은 일부만 포함되었을 수 있으며, 아래는 주요 허가 5건입니다. 모두 복합제 허가이므로 L-메티오닌 단일 성분의 허가 현황을 의미하지 않습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197700052 | 바이타솔주(수출명:CHOONGWAEEVASOLINJ.) | 이 약은 폴리프로필렌제 수성 주사제 용기에 든 무색 내지 미황색의 투명한… | 제이더블유생명과학(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197700052/EE) | 유효 |
| 198000154 | 모아비타주 | 본품은 황색의 투명한 수성주사제이다. | 한올바이오파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198000154/EE) | 유효 |
| 198400056 | 파미솔주사 | 무색 내지 미황색의 액이 무색 투명한 유리병에 든 주사제(내수용) 폴리프… | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400056/EE) | 유효 |
| 198400178 | 푸로아민주 | 무색투명한 액이 무색투명한 바이알에 든 주사제 | 한올바이오파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400178/EE) | 유효 |
| 198500114 | 후리아민8.5%주(수출명:AMINOGOLD8.5%Inj,AMIGOLD8.5%Inj.) | 다층필름플라스틱용기, 폴리프로필렌제 수성 주사제 용기에 든 무색 내지 미… | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500114/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
여드름에 대해 L-메티오닌을 직접 연구한 임상시험이나 문헌이 없어 근거 수준은 L5이며, 호모시스테인 상승 가능성 때문에 효과 방향도 불확실합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보 및 안전성 검토
- 작용 기전(MOA) 데이터 확보
- 메티오닌과 피부·피지 대사의 연관성을 검증하는 전임상 연구
- 호모시스테인 모니터링을 포함한 안전성 평가 계획
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

