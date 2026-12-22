---
layout: default
title: Diphenhydramine
parent: 모델 예측만 (L5)
nav_order: 282
drugbank_id: DB01075
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Diphenhydramine: 예측 신규 적응증 주사비 결막염 (Rosacea Conjunctivitis) (근거 수준 L5). 기존 적응증: 일시적 불면증의 완화"
monitor_inn: "DIPHENHYDRAMINE"
predicted_indications: ["rosacea conjunctivitis"]
---

# Diphenhydramine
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

## Diphenhydramine: 일시적 불면증·피부 가려움에서 주사비 결막염으로
{: .text-alpha }

## 한 문장 요약

Diphenhydramine은 1세대 H1 수용체 길항제로, 한국에서 일시적 불면증 완화와 피부 가려움·두드러기·벌레 물림 등에 사용되어 왔습니다.
TxGNN 모델은 **주사비 결막염(Rosacea Conjunctivitis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**으로 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 일시적 불면증의 완화 |
| 예측 신규 적응증 | 주사비 결막염 (Rosacea Conjunctivitis) |
| TxGNN 예측 점수 | 0.9920 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Diphenhydramine 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “디펜히드라민염산염은 항콜린성(건조) 및 진정 부작용을 갖는 항히스타민제이다. 항히스타민제는 효과기 세포의 세포 수용체 부위에 대해 히스타민과 경쟁하는 것으로 보인다. 주사제 형태의 디펜히드라민염산염은 작용 발현이 빠르다.” 영어 원문: "Diphenhydramine hydrochloride is an antihistamine with anticholinergic (drying) and sedative side effects. Antihistamines appear to compete with histamine for cell receptor sites on effector cells. Diphenhydramine hydrochloride in the injectable form has a rapid onset of action." ([DailyMed: diphenhydramine hydrochloride prescribing information, Henry Schein, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af972e71-62ab-40c6-925a-cbcb4d6720a4), 버전 2026-10-28; 확인일 2026-11-19). 알려진 정보에 따르면 Diphenhydramine은 1세대 H1 수용체 길항제이며 항콜린 작용도 일부 가지고 있습니다. 한국에서는 경구제(불면증)와 외용제(가려움, 피부염, 두드러기 등)로 허가되어 있습니다.

주사비 결막염과의 연관 가능성은 히스타민으로 인한 눈 가려움, 충혈, 혈관 투과성 증가를 줄이는 효과에 있습니다. 다만 안구 주사비는 주로 마이봄샘 기능 장애, 눈물막 불안정, Demodex 또는 미생물 집락, 선천면역 활성화와 기질금속단백분해효소(MMP)가 관여하는 염증이 원인입니다. 따라서 히스타민 차단이 해결할 수 있는 부분은 증상의 일부에 그칩니다.

또한 항콜린 작용은 안구 주사비의 핵심 특징인 안구건조를 악화시킬 수 있어, 기전상 이득보다 불리한 점이 더 클 가능성도 있습니다. TxGNN 점수(0.9920)는 계산상 예측일 뿐이며, 이를 뒷받침하는 임상 또는 문헌 자료는 확인되지 않았습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202001554 | 코자미연질캡슐(디펜히드라민염산염) | 무색 내지 연한 청록색의 투명한 액상의 내용물을 함유한 연청록색의 볼록한… | (주)인트로바이오파마 | — | 유효 |
| 201102036 | 둥근머리버물리겔 | 무색의 투명하며 점성이 있는 겔제이다. | 현대약품(주) | — | 유효 |
| 201801542 | 써버쿨플라스타 | 반투명한 흰색의 둥근 원(원지름 28mm) 모양의 첩부제 | 진양제약(주) | — | 유효 |
| 201904772 | 제일쿨키드크림 | 흰색의 균질한 크림제 | 제일헬스사이언스(주) | — | 유효 |
| 200808028 | 단자민정(디펜히드라민염산염) | 흰색의 장방형 필름코팅정제 | 고려제약(주) | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

- **약물 상호작용**: 상호작용 조회 결과 총 100건이 확인되었습니다. 아래는 그중 일부이며, 특히 Major 등급에 유의해야 합니다.
  - **Major**: Potassium citrate, Eliglustat
  - **Moderate**: Hyoscyamine, Atropine, Glycopyrronium, Dicyclomine 등 항콜린 계열 약물, Morphine, Loperamide, Bupropion, Metoclopramide 등
- 항콜린 작용이 겹치는 약물과 병용할 경우 항콜린 부작용이 가중될 수 있으며, 안구건조 악화 가능성도 고려해야 합니다.

경고 및 금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측 점수는 높지만 관련 임상시험과 문헌이 전혀 없는 L5 단계입니다. 주사비 결막염의 주된 병태(마이봄샘 기능 장애, 염증)와 히스타민 차단의 연관성이 약하고, 항콜린 작용이 안구건조를 악화시킬 수 있어 현 시점에서는 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기)의 확보 및 분석 (안전성 1차 검토의 선행 조건)
- 상세한 작용 기전(MOA) 데이터 확보
- 안구 주사비에서 항히스타민제의 효과와 항콜린성 안구건조 악화 위험을 다룬 문헌 검토
- 안구 적용에 적합한 제형(점안제 등)의 가능성 평가 (현재 한국 허가 제형은 경구, 피부 외용, 주사제로 안과용 제형은 없음)
- 전임상 또는 소규모 탐색 임상 근거 확보

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: diphenhydramine hydrochloride prescribing information, Henry Schein, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af972e71-62ab-40c6-925a-cbcb4d6720a4) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

