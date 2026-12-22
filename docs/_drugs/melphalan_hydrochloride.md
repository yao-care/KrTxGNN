---
layout: default
title: Melphalan Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 670
evidence_level: L5
indication_count: 5
drugbank_id: DB01042
monitor_inn: "Melphalan"
predicted_indications: ["rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "cervical mucinous adenocarcinoma", "endometrial mucinous adenocarcinoma"]
last_modified_at: 2026-12-20
description: "Melphalan Hydrochloride: 예측 신규 적응증 직장 점액성 선암 (rectum mucinous adenocarcinoma) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Melphalan Hydrochloride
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

## Melphalan Hydrochloride: 직장 점액성 선암 (rectum mucinous adenocarcinoma)
{: .text-alpha }

## 한 문장 요약

Melphalan Hydrochloride는 DNA 가교를 형성하는 이관능성 알킬화제 계열의 항암 성분입니다.
TxGNN 모델은 **직장 점액성 선암(rectum mucinous adenocarcinoma)**에 효과가 있을 수 있다고 예측합니다.
그러나 현재 이 질환을 직접 다룬 **임상시험은 0건, 문헌도 0편**으로, 근거는 모델 예측에 한정됩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202106448/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202000405/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200307781/EE) |
| 예측 신규 적응증 | 직장 점액성 선암 (rectum mucinous adenocarcinoma) |
| TxGNN 예측 점수 | 0.9938 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 3건) |
| 허가증 수 | 3건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 확보되지 않았습니다. 알려진 일반 정보에 따르면 melphalan은 DNA 가닥 사이에 가교를 만들어 DNA 복제와 전사를 억제하는 알킬화제이며, 빠르게 분열하는 세포에 세포독성을 나타냅니다. 이는 고형암 전반에 적용될 수 있는 일반적인 논리입니다.

다만 직장 점액성 선암에 특이적인 기전은 확립되어 있지 않습니다. 점액성 조직형은 일반적으로 항암제 감수성이 낮은 것으로 알려져 있어, 오히려 근거를 약화시킬 수 있습니다. 높은 예측 점수(0.9938)는 계산상의 예측일 뿐이며, 이를 뒷받침하는 임상시험이나 문헌은 확인되지 않았습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200307781 | 알케란정(멜팔란) | 흰색-회백색의 양면이 볼록한 원형 필름코팅정 | 삼일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200307781/EE) | 유효 |
| 202000405 | 메그발주50밀리그램(멜팔란염산염) | 1) 주성분 바이알 : 흰색 내지 연한노란색의 동결건조 분말이 무색투명한… | (주)에이스파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202000405/EE) | 유효 |
| 202106448 | 멜스팔주50밀리그램(멜팔란염산염) | 1) 주성분 바이알 : 흰색 또는 연한노란색의 동결건조 분말이 무색투명한… | 위너마크팜 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202106448/EE) | 유효기간만료 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (알킬화제 계열) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 (일반적으로 혈구검사, 간·신기능 확인) |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
직장 점액성 선암을 직접 다룬 임상시험과 문헌이 없어 근거 수준이 L5(모델 예측만 존재)입니다. 점액성 조직형의 항암제 저감수성 가능성도 있어, 현재 단계에서 진행을 권하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 적응증) 문서를 확보하여 안전성 검토
- 작용 기전(MOA) 데이터 보완
- 직장 점액성 선암에 대한 전임상 연구 또는 임상 문헌 탐색
- 표준 요법 대비 melphalan의 타당성을 평가하는 근거 확보
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

