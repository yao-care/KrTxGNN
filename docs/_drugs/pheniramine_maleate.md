---
layout: default
title: Pheniramine Maleate
parent: 모델 예측만 (L5)
nav_order: 735
evidence_level: L5
indication_count: 1
drugbank_id: DB01620
monitor_inn: "Pheniramine"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-12-19
description: "Pheniramine Maleate: 예측 신규 적응증 비강 질환 (nasal cavity disease) (근거 수준 L5). 기존 적응증: 이 약은 안자극‧충혈의 일시적 완화에 사용합니다"
---

# Pheniramine Maleate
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

## Pheniramine Maleate: 비강 질환 (nasal cavity disease)
{: .text-alpha }

## 한 문장 요약

Pheniramine Maleate는 1세대 알킬아민계 H1 수용체 길항제 성분으로, 한국에서는 복합제 형태로 허가되어 있습니다.
TxGNN 모델은 **비강 질환(nasal cavity disease)**에 효과가 있을 수 있다고 예측합니다.
다만 현재 이 예측을 직접 뒷받침하는 임상시험과 문헌은 **0건**으로, 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 안자극‧충혈의 일시적 완화에 사용합니다.; 이 약은 감기의 여러 증상(콧물, 코막힘, 재채기, 인후통(목구멍의 통증), 오한(춥고 떨리는 증상), 발열, 두통, 관절통, 근육통의 완화)과 고초열(꽃가루 알레르기비염) 및 기타 상기도 알레르기에 의한 여러 증상(콧물, 재채기, 눈, 코 및 목의 가려움, 눈물)의 완화에 사용합니다. |
| 예측 신규 적응증 | 비강 질환 (nasal cavity disease) |
| TxGNN 예측 점수 | 0.9928 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 3건) |
| 허가증 수 | 3건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Pheniramine Maleate의 작용 기전(비공식 번역): “Histamine H1 수용체 길항제”. 영어 원문: "Histamine H1 receptor antagonist" ([ChEMBL CHEMBL1653 (pheniramine maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1653), CC BY-SA 3.0; 확인일 2026-12-19). 알려진 정보에 따르면 Pheniramine은 1세대 알킬아민계 H1 수용체 길항제입니다. H1 수용체를 차단하면 히스타민이 매개하는 코막힘, 콧물, 재채기, 가려움이 줄어들 수 있습니다.

따라서 알레르기성 비염이나 감기 증상처럼 히스타민 반응이 관여하는 비강 질환에는 생물학적으로 적용 가능성이 있습니다. 다만 "비강 질환"은 범위가 넓고 특정성이 낮은 분류입니다.

또한 Pheniramine은 이미 비강·알레르기 증상용 복합제에 사용되고 있어, 이 예측이 새로운 재창출 기회가 아니라 기존 사용을 반영한 결과일 가능성도 있습니다. 제공된 데이터로는 이를 확인할 수 없습니다. 0.9928이라는 높은 점수도 모델 예측값일 뿐이며, 실제 효과를 보증하지 않습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199302995 | 나조린점안액(1회용),나조린점안액 | 플라스틱 용기에 든 무색투명한 액체 | 한림제약(주) | — | 유효 |
| 200807357 | 테라플루나이트타임건조시럽 | 레몬향의 백색 내지 미황색 가루와 입자가 섞인 건조시럽제 | 헤일리온코리아주식회사 | — | 유효 |

위 표는 허가 3건 중 2건입니다.

<!-- licenses:end -->

위 허가는 모두 복합제이며, 단일 성분 제품의 허가는 없습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측을 직접 뒷받침하는 임상시험과 문헌이 없어 근거 수준이 L5입니다. 안전성 정보와 작용 기전 데이터도 확보되지 않아 현재로서는 진행 여부를 판단하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고·금기 정보 확보 (현재 안전성 검토를 진행할 수 없는 차단 수준의 공백)
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- "비강 질환"을 알레르기성 비염 등 구체적인 질환으로 좁히고, 해당 질환을 직접 다룬 임상시험·문헌 조사
- 기존 복합제 적응증과 이번 예측이 겹치는지 확인

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1653 (pheniramine maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1653) |
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1653 (pheniramine maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1653) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

