---
layout: default
title: Prasugrel Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 855
evidence_level: L5
indication_count: 9
drugbank_id: DB06209
monitor_inn: "Prasugrel"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura", "kyphoscoliotic heart disease", "rheumatoid arthritis", "homozygous familial hypercholesterolemia", "hypoalphalipoproteinemia", "brachydactyly-syndactyly syndrome", "leprosy"]
last_modified_at: 2026-12-20
description: "Prasugrel Hydrochloride: 예측 신규 적응증 폐고혈압 (pulmonary hypertension) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Prasugrel Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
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

## Prasugrel Hydrochloride: 폐고혈압 (pulmonary hypertension)
{: .text-alpha }

## 한 문장 요약

Prasugrel Hydrochloride는 P2Y12 혈소판 억제제 계열의 약물입니다.
TxGNN 모델은 **폐고혈압(pulmonary hypertension)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험은 없고 **2편의 문헌**도 폐고혈압에서 이 약을 시험한 연구가 아니어서 근거는 모델 예측 수준(L5)에 머뭅니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201004754/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201004753/EE) |
| 예측 신규 적응증 | 폐고혈압 (pulmonary hypertension) |
| TxGNN 예측 점수 | 0.9988 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 2건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 확보되지 않았습니다. 알려진 정보에 따르면 Prasugrel은 P2Y12 수용체를 차단하여 혈소판 활성화와 응집을 억제하는 약물입니다.

혈소판 활성화와 폐혈관 내 국소 혈전 형성은 폐혈관 리모델링과 관련이 있다고 알려져 있어, 기전상 연결 가능성은 있습니다. 다만 이는 입증되지 않은 가설 단계입니다.

이번에 확인된 문헌 2편은 코로나19 환자의 기저질환 치료제 영향 분석과 급성 관상동맥증후군 환자의 clopidogrel 복약 순응도 연구로, 폐고혈압에서 prasugrel의 효과를 검증한 연구가 아닙니다. 높은 TxGNN 점수는 계산상의 예측일 뿐입니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [34713782](https://pubmed.ncbi.nlm.nih.gov/34713782/) | 2021 | 코호트 | Kardiologiia | 코로나19 이전 기저질환 치료제가 사망 위험에 미치는 영향을 국제 레지스트리 자료로 분석. 폐고혈압에서의 prasugrel 효과는 다루지 않음 |
| [21241206](https://pubmed.ncbi.nlm.nih.gov/21241206/) | 2011 | 코호트 | Current Medical Research and Opinion | 경피적 관상동맥 중재술을 받은 급성 관상동맥증후군 환자의 clopidogrel 사용·순응도 관련 요인 분석. 폐고혈압과 무관 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201004753 | 에피언트정5밀리그램(프라수그렐염산염) | 황색의 육각형 모양 필름 코팅 정제 | 한국다이이찌산쿄(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201004753/EE) | 유효 |
| 201004754 | 에피언트정10밀리그램(프라수그렐염산염) | 미황색의 육각형 모양 필름 코팅 정제 | 한국다이이찌산쿄(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201004754/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
폐고혈압을 직접 다룬 임상시험이나 문헌이 없고, 확인된 근거는 모델 예측과 가설적 기전뿐입니다. 안전성 정보(경고·금기)도 확보되지 않아 다음 단계로 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가 문서에서 경고 및 금기 등 안전성 정보 확보
- DrugBank 등에서 작용 기전 데이터 보완
- 폐고혈압에서 P2Y12 억제제의 효과를 검증한 전임상 또는 임상 연구 탐색
- 출혈 위험 등 항혈소판제 특성을 고려한 폐고혈압 환자 대상 안전성 평가
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

