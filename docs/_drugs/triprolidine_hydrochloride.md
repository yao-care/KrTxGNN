---
layout: default
title: Triprolidine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 950
evidence_level: L5
indication_count: 5
drugbank_id: DB00427
monitor_inn: "Triprolidine"
predicted_indications: ["nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "recalcitrant atopic dermatitis", "IgE responsiveness, atopic"]
last_modified_at: 2026-12-19
description: "Triprolidine Hydrochloride: 예측 신규 적응증 비강 질환 (nasal cavity disease) (근거 수준 L5). 기존 적응증: 이 약은 코감기, 알레르기 및 혈관운동성 코염에 의한 재채기, 콧물, 코막힘, 눈물의 완화에 사용합니다"
---

# Triprolidine Hydrochloride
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

## Triprolidine Hydrochloride: 비강 질환 (nasal cavity disease)
{: .text-alpha }

## 한 문장 요약

Triprolidine Hydrochloride는 1세대 H1 수용체 길항제 계열의 항히스타민제입니다.
TxGNN 모델은 **비강 질환(nasal cavity disease)**에 효과가 있을 수 있다고 예측하지만, 현재 이 질환을 직접 다룬 임상시험이나 문헌은 확인되지 않았습니다. 따라서 근거 수준은 모델 예측만 있는 **L5**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 코감기, 알레르기 및 혈관운동성 코염에 의한 재채기, 콧물, 코막힘, 눈물의 완화에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201201103/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200906803/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200102667/EE); 이 약은 감기, 급성·아급성 부비동염과 관련된 비충혈(코막힘), 콧물, 두통과 발열 증상의 완화에 사용합니다 |
| 예측 신규 적응증 | 비강 질환 (nasal cavity disease) |
| TxGNN 예측 점수 | 0.9983 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부일 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Triprolidine Hydrochloride의 작용 기전(비공식 번역): “Histamine H1 수용체 길항제”. 영어 원문: "Histamine H1 receptor antagonist" ([ChEMBL CHEMBL3188034 (triprolidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3188034), CC BY-SA 3.0; 확인일 2026-12-19). 알려진 정보에 따르면 Triprolidine은 1세대 H1 수용체 길항제이며, 한국에서는 모두 복합제 형태로 허가되어 있습니다. 히스타민이 매개하는 코막힘, 콧물, 재채기를 차단하는 것은 알레르기성 비염 등 비강 질환에서 생물학적으로 타당합니다.

다만 "비강 질환"은 범위가 넓고 비특이적인 용어입니다. 예측 점수는 매우 높지만, 이는 약물의 기존 증상 완화 용도와 겹치는 부분이 클 수 있어 진정한 의미의 재창출로 보기는 어렵습니다. 이 질환을 직접 연구한 임상시험과 문헌이 없으므로 현재로서는 모델 예측 수준에 머뭅니다.

## 한국 시판 정보

목록은 일부일 수 있으며, 아래는 주요 허가 5건입니다. 모두 복합제 허가이므로 Triprolidine 단일 성분의 허가 현황을 나타내지는 않습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197000053 | 액티피드정 | 흰색의 원형 정제 | 삼일제약(주) | — | 유효 |
| 197600174 | 액티피드시럽 | 무색 내지 연한노란색의 시럽제 | 삼일제약(주) | — | 유효 |
| 197700322 | 액티페린정 | 백색의 원형 정제 | 영일제약(주) | — | 유효 |
| 198601398 | 가네카정 | 백색의 원형 정제. | 지엘파마(주) | — | 유효 |
| 199703384 | 엑코스정 | 가운데 분할선이 있는 흰색의 원형정제 | 한국코러스(주) | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
비강 질환에 대한 TxGNN 점수는 높지만(0.9983), 이 질환을 직접 다룬 임상시험이나 문헌이 없어 근거 수준이 L5입니다. 질환 용어가 비특이적이고, 기존 증상 완화 용도와 구분되는 새로운 가치가 불분명합니다.

**진행하려면 필요한 것:**
- 더 구체적인 비강 질환(예: 알레르기성 비염)으로 질환 범위를 좁힌 근거 검토
- 해당 질환을 직접 평가한 임상시험 및 문헌 확보
- 작용 기전(MOA) 데이터 확보
- 허가사항(경고·금기) 확인 및 안전성 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL3188034 (triprolidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3188034) |
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL3188034 (triprolidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3188034) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

