---
layout: default
title: Ramucirumab
parent: 모델 예측만 (L5)
nav_order: 642
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Ramucirumab: 예측 신규 적응증 자궁인대 선암 (uterine ligament adenocarcinoma) (근거 수준 L5). 기존 적응증: 1. 위암 플루오로피리미딘 또는 백금을 포함한 항암화학요법 도중이나 이후에 질병이 진행된 진행성 또는…"
monitor_inn: "Ramucirumab"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "cervical adenosquamous carcinoma, glassy cell variant", "uterine ligament endometrioid adenocarcinoma", "uterine ligament clear cell adenocarcinoma", "uterine ligament mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
---

# Ramucirumab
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

## Ramucirumab: 기존 적응증에서 자궁인대 선암으로
{: .text-alpha }

## 한 문장 요약

Ramucirumab은 VEGFR-2를 표적으로 하는 항체 의약품입니다(한국의 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 다만 이번 데이터에는 허가 적응증의 구체적 내용이 확인되지 않았습니다.
TxGNN 모델은 **자궁인대 선암(uterine ligament adenocarcinoma)**에 효과가 있을 수 있다고 예측하지만, 현재 이 방향을 지지하는 **임상시험과 문헌은 0건**으로, 모델 예측만 존재합니다.

<!-- review:begin kr-lic-20261201s-ramucirumab-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Ramucirumab은 VEGFR-2를 표적으로 하는 항체 의약품으로, 한국에서 허가를 받아 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-ramucirumab-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 위암 플루오로피리미딘 또는 백금을 포함한 항암화학요법 도중이나 이후에 질병이 진행된 진행성 또는 전이성의 위 또는 위식도 접합부 선암 환자에게 단독요법 또는 파클리탁셀과 병용요법으로 사용 2. 비소세포폐암 1) 엘로티닙과 병용하여 EGFR (Epidermal Growth… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502274/EE)) |
| 예측 신규 적응증 | 자궁인대 선암 (uterine ligament adenocarcinoma) |
| TxGNN 예측 점수 | 0.9995 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 데이터베이스에 등록되어 있지 않습니다. 다만 Ramucirumab은 VEGFR-2 길항제로 알려져 있으며, VEGF에 의해 유도되는 혈관신생을 차단합니다. 부인과 영역의 선암은 혈관신생 의존성을 보일 수 있어 기전상 적용 가능성은 있습니다.

같은 계열의 항혈관신생 치료(예: bevacizumab)는 진행성 자궁경부암에서 역할이 확립되어 있어, 부인과 암에 대한 계열 수준의 타당성은 존재합니다. 그러나 이 가설은 TxGNN 예측에만 근거하며, 희귀한 부위 특이적 질환인 자궁인대 선암에 대한 임상시험이나 문헌은 확인되지 않았습니다.

### 참고: 상위 예측 적응증

TxGNN은 아래와 같은 자궁 및 자궁경부 관련 선암을 상위로 예측했습니다. 모두 L5(모델 예측만 존재)이며, 임상시험과 문헌 근거는 없습니다.

| 순위 | 예측 적응증 | 예측 점수 |
|----|-----------|---------|
| 1 | 자궁인대 선암 | 0.9995 |
| 2 | 자궁경부 내막 암종 (endocervical carcinoma) | 0.9995 |
| 3 | 자궁경부 선양낭성 암종 | 0.9995 |
| 4 | 자궁인대 장액성 선암 | 0.9994 |
| 5 | 반지세포형 자궁경부 점액성 선암 | 0.9994 |
| 6 | 자궁경부 선편평상피암 (유리세포형) | 0.9994 |
| 7 | 자궁인대 자궁내막양 선암 | 0.9994 |
| 8 | 자궁인대 투명세포 선암 | 0.9994 |
| 9 | 자궁인대 점액성 선암 | 0.9994 |
| 10 | 장형 자궁경부 점액성 선암 | 0.9994 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201502274 | 사이람자주10밀리그램/밀리리터(라무시루맙,유전자재조합) | 눈에 보이는 입자를 포함하지 않는 투명 내지 연한 유백광을 띄는 무색 내… | 한국릴리(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502274/EE) | 유효 |

<!-- licenses:end -->

제조사는 한국릴리(유)입니다.

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (VEGFR-2 항체) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

## 안전성 고려사항

- **약물 상호작용**: 이번 데이터에서 총 100건의 상호작용이 확인되었으며, 이 중 처음 20건에서 확인된 주요 항목은 다음과 같습니다.
  - **Major (주요)**: 아세틸살리실산(아스피린), 데페라시록스, 이브리투모맙 티욱세탄, 토시투모맙(I-131 포함), 압식시맙, 알테플라제, 항트롬빈 III, 아픽사반, 베트릭사반, 비발리루딘, 캉그렐러, 카플라시주맙, 실로스타졸, 클로피도그렐, 달테파린, 데피브로타이드
  - **Moderate (중등도)**: 덱스펜플루라민, 펜플루라민, 시부트라민
  - 전반적으로 항응고제와 항혈소판제 등 출혈 위험을 높일 수 있는 약물과의 병용에 주의가 필요합니다.

그 외 경고와 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
모든 예측 적응증이 TxGNN 모델 예측(L5)에만 근거하며, 임상시험과 문헌이 전혀 없습니다. 또한 허가 적응증, 작용 기전, 경고와 금기 등 핵심 데이터가 확보되지 않아 안전성 평가를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항 문서를 내려받아 허가 적응증, 경고, 금기 정보 확보
- DrugBank에서 작용 기전(MOA) 데이터 확보
- 자궁경부 및 자궁 부인과 선암에서 Ramucirumab 또는 VEGFR-2 억제제의 임상시험과 문헌 탐색
- 희귀 조직형(자궁인대 선암 등)에 대한 전임상 또는 기전 연구 검토
- 출혈 위험과 관련된 약물 상호작용 관리 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „허가를 받아 시판 중“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

