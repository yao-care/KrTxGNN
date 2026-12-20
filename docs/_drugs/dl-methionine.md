---
layout: default
title: Dl-Methionine
parent: 모델 예측만 (L5)
nav_order: 357
evidence_level: L5
indication_count: 10
drugbank_id: DB00134
monitor_inn: "Methionine"
predicted_indications: ["acne (disease)", "severe nonproliferative diabetic retinopathy", "craniostenosis cataract", "cortical cataract", "diabetes mellitus type 2 associated cataract", "immature cataract", "mature cataract", "nuclear senile cataract", "tetanic cataract", "diabetic cataract"]
last_modified_at: 2026-12-20
description: "Dl-Methionine: 예측 신규 적응증 여드름 (acne (disease)) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Dl-Methionine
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

## Dl-Methionine: 여드름 (acne (disease))
{: .text-alpha }

## 한 문장 요약

DL-메티오닌은 필수 아미노산인 메티오닌의 라세미 혼합물로, 한국에서는 주로 복합 영양제 및 일부 복합제 성분으로 허가되어 있습니다.
TxGNN 모델은 **여드름(acne (disease))**에 효과가 있을 수 있다고 예측하지만, 이 약물 자체를 직접 연구한 임상시험은 없고 관련 문헌 2편도 간접적인 내용에 그칩니다.
따라서 현재로서는 모델 예측 수준의 가설이며, 실제 근거는 매우 제한적입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200502988/EE); 이 약은 자양강장, 허약체질, 육체피로, 병중병후 발열성 소모성 질환, 임신ㆍ수유기 등의 영양보급에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200704896/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200503213/EE); https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201908353/ |
| 예측 신규 적응증 | 여드름 (acne (disease)) |
| TxGNN 예측 점수 | 1.0000 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 최소 20건 (목록은 일부일 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 알려진 정보에 따르면 DL-메티오닌은 단독 제제보다는 비타민·영양 복합제와 복합 진통해열제 등의 성분으로 쓰이고 있습니다. 이 데이터만으로는 여드름에 적용 가능한 기전을 설명하기 어렵습니다.

데이터에서 확인된 여드름 관련 문헌은 이소트레티노인 치료를 받는 낭포성 여드름 환자에서 혈장 호모시스테인이 상승했다는 보고입니다. 이는 다른 약물의 대사 부작용에 관한 것이며, 메티오닌 보충의 이점을 보여주는 근거가 아닙니다. 메티오닌은 호모시스테인의 전구물질이므로, 보충하면 오히려 호모시스테인이 올라 기대 효과와 반대로 작용할 수 있습니다.

TxGNN 점수가 매우 높더라도 이는 모델 예측값일 뿐이며, 임상 자료로 뒷받침되지 않습니다. 근거 수준은 L5로 판정합니다. 이 질환 자체를 직접 다룬 연구가 없고, 인용된 문헌은 다른 약물의 부작용 또는 무관한 유전질환 사례이기 때문입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [11277950](https://pubmed.ncbi.nlm.nih.gov/11277950/) | 2001 | 코호트 | International Journal of Dermatology | 낭포성 여드름에서 이소트레티노인 치료 중인 환자의 혈장 호모시스테인 상승. 메티오닌 치료 효과와는 무관 |
| [39357918](https://pubmed.ncbi.nlm.nih.gov/39357918/) | 2024 | 증례 보고 | BMJ Case Reports | MTHFR 변이로 인한 신생아 뇌병증 증례. 신생아 여드름이 증상 중 하나로 언급되었으나 여드름 치료와는 무관 |

## 한국 시판 정보

허가 목록은 일부일 수 있으며, 아래는 대표 5건입니다. 모두 복합제 허가이므로 단일 성분 DL-메티오닌의 허가 현황을 나타내지 않습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199102142 | 복합써스펜좌약 | 흰색~연한 노란색의 포탄형 좌제이다. | 한미약품(주) | — | 유효 |
| 199202403 | 헤파툼연질캡슐(수출명:BEE-LIVER)(수출용) | 갈색의 내용물이 든 암갈색의 연질캅셀 | 구주제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199202403/EE) | 유효 |
| 199801877 | 아나리바정 | 미황색의 장방형 필름코팅정 | 오스틴제약(주) | — | 유효 |
| 199904753 | 니시콜펜정(수출용) | 흰색의 타원형 정제 | (주)넥스팜코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199904753/EE) | 유효 |
| 200000596 | 아미노탑캡슐(수출용) | 미황색의 분말이 들어있는 상, 하 갈색의 경질캅셀 | 한올바이오파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200000596/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

다만 메티오닌은 호모시스테인의 전구물질이므로, 보충 시 혈중 호모시스테인이 증가할 가능성이 있어 주의가 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
여드름에 대한 직접적인 임상시험이나 문헌이 없고, 유일한 관련 문헌은 메티오닌 보충과 반대 방향의 호모시스테인 상승 우려를 시사합니다. TxGNN 점수는 높지만 모델 예측일 뿐이라 현 단계에서 진행 근거로 삼기 어렵습니다.

**진행하려면 필요한 것:**
- 메티오닌 또는 그 대사 경로와 여드름의 연관성을 직접 검증하는 전임상·임상 연구
- 작용 기전(MOA) 데이터 확보
- 허가사항(경고·금기) 확인 및 호모시스테인 상승 관련 안전성 평가
- 단일 성분 제제의 한국 허가 및 제형 현황 확인
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

