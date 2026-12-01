---
layout: default
title: Dimenhydrinate
parent: 모델 예측만 (L5)
nav_order: 280
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Dimenhydrinate: 예측 신규 적응증 알레르기성 두드러기 (Allergic Urticaria) (근거 수준 L5). 기존 적응증: 멀미에 의한 어지러움·구토·두통의 예방 및 완화"
monitor_inn: "DIMENHYDRINATE"
predicted_indications: ["allergic urticaria", "cold urticaria"]
---

# Dimenhydrinate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Dimenhydrinate: 멀미에서 알레르기성 두드러기로
{: .text-alpha }

## 한 문장 요약

Dimenhydrinate는 diphenhydramine과 8-chlorotheophylline의 염으로, 원래 멀미에 의한 어지러움·구토·두통의 예방 및 완화에 사용되었습니다.
TxGNN 모델은 **알레르기성 두드러기(Allergic Urticaria)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험은 0건**이며 관련 **문헌은 1편**(개를 대상으로 한 약동학 파일럿 연구)뿐입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 멀미에 의한 어지러움·구토·두통의 예방 및 완화 |
| 예측 신규 적응증 | 알레르기성 두드러기 (Allergic Urticaria) |
| TxGNN 예측 점수 | 0.9974 |
| 근거 수준 | L5 (전임상·기전 수준) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Dimenhydrinate 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “디멘히드리네이트의 정확한 작용 양식은 알려져 있지 않으나, 과자극된 미로 기능에 대해 억제 작용을 나타낸다.” 영어 원문: "While the precise mode of action of dimenhydrinate is not known, it has a depressant action on hyperstimulated labyrinthine function." ([DailyMed: dimenhydrinate prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc71539e-1a33-4709-8a24-c2894e8dbc1c), 버전 2025-01-15; 확인일 2026-11-19). 알려진 정보에 따르면 dimenhydrinate는 diphenhydramine과 8-chlorotheophylline의 염이며, 이 중 diphenhydramine은 1세대 H1 수용체 길항제입니다. 멀미 증상 완화에 쓰이는 약물이며, H1 차단은 두드러기의 가려움과 팽진 같은 히스타민 매개 증상을 줄일 수 있는 기전입니다.

다만 이 연관성은 간접적입니다. 유효 성분(diphenhydramine)의 약리에 근거한 추론이며, dimenhydrinate 자체의 두드러기 임상 자료는 없습니다. 0.9974이라는 높은 TxGNN 점수는 컴퓨터 예측일 뿐 임상 근거가 아닙니다.

TxGNN은 두 번째 예측으로 **한랭 두드러기(Cold Urticaria)**(점수 0.9924)도 제시했습니다. 이 역시 히스타민 매개 질환이라 H1 길항이 기전상 가능하지만, 관련 임상시험과 문헌이 없습니다. 이 질환의 표준 치료는 2세대 항히스타민제이므로, 진정 및 항콜린 작용이 있는 1세대 약물을 쓸 근거는 비교 자료 없이는 부족합니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [30779257](https://pubmed.ncbi.nlm.nih.gov/30779257/) | 2019 | 약동학 연구 (개 대상 파일럿) | Veterinary Dermatology | 건강한 개에서 diphenhydramine 경구·정맥 투여와 dimenhydrinate 경구 투여 후 약동학, 히스타민 유발 팽진 형성에 대한 약력학 효과를 평가. dimenhydrinate가 diphenhydramine의 경구 흡수를 더 좋게 한다는 보고가 있음 |

임상시험은 현재 관련 등록이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201303989 | 디카엠정 | 분홍색의 원형 필름코팅정제 | (주)마더스제약 | — | 유효 |
| 201908325 | 해피트립액 | 알루미늄 호일 파우치에 든 포도향이 있는 연한 노란색의 투명한 액제 | 동아제약(주) | — | 유효 |
| 202008047 | 오네론액 | 특이한 향이 있는 담황색의 내용액제 | 경방신약(주) | — | 유효 |
| 199300981 | 이지롱내복액 | 무색의 투명한 액제 | (주)에이프로젠바이오로직스 | — | 유효 |
| 201706970 | 마레오키즈시럽 | 알루미늄 호일파우치에 든 초콜렛향과 단맛을 가진 갈색의 시럽제 | (유)한풍제약 | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

위 표는 허가 중 일부만 나열한 것입니다(허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261124c-dimenhydrinate-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “위 표는 전체 20건 중 5건만 나열한 것이며, 모두 단일제로 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 복합 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-dimenhydrinate-1 -->

## 안전성 고려사항

- **약물 상호작용**: 데이터에 67건이 확인되었으며, 주요 항목은 다음과 같습니다.
  - **Major**: Potassium citrate, Potassium chloride
  - **Moderate**: 항콜린제 계열(Atropine, Scopolamine, Hyoscyamine, Dicyclomine, Glycopyrronium, Trospium 등), Morphine, Opium, Loperamide, Metoclopramide, Nabilone, Eluxadoline, Prucalopride
- **지식 그래프상 금기 관련 질환** (허가사항이 아닌 예측 모델의 지식 그래프 기반): 고혈압, 간질환, 담낭질환, 혈소판감소증, 소화성 궤양, 당뇨병, 양성 전립선 비대증, 통풍, 혈액응고 질환, 관상동맥 질환, 심근경색, 폐쇄각 녹내장, 유문 협착, 갑상선기능항진증, 방광경부 폐색 등

허가사항의 경고 및 금기 정보는 이번 데이터에 포함되지 않았으므로 허가사항을 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
알레르기성 두드러기에 대한 지지 근거는 TxGNN 예측과 diphenhydramine의 H1 차단이라는 간접적 기전뿐이며, 임상시험은 없고 문헌도 동물 약동학 파일럿 1편에 그칩니다. 두드러기에는 2세대 항히스타민제가 표준이라 1세대 복합 성분을 쓸 이점도 불분명합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보 및 분석: 안전성 선별 단계로 넘어가기 위한 필수 조건
- 상세한 작용 기전(MOA) 데이터 확보
- 두드러기 환자 대상 dimenhydrinate 또는 diphenhydramine의 임상 문헌 검토, 2세대 항히스타민제와의 비교 자료
- 진정·항콜린 부작용과 상호작용(특히 칼륨 제제)을 고려한 위험·이득 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: dimenhydrinate prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc71539e-1a33-4709-8a24-c2894e8dbc1c) |
| 2026-11-24 | 단일·복합 표기: “위 표는 전체 20건 중 5건만 나열한 것이며, 모두 단일제로 유효 상태…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

