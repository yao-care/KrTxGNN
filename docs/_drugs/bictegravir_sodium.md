---
layout: default
title: Bictegravir Sodium
parent: 모델 예측만 (L5)
nav_order: 151
evidence_level: L5
indication_count: 3
drugbank_id: DB11799
monitor_inn: "Bictegravir"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-19
description: "Bictegravir Sodium: 예측 신규 적응증 원숭이 면역결핍 바이러스 감염 (simian immunodeficiency virus infection) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Bictegravir Sodium
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Bictegravir Sodium: 원숭이 면역결핍 바이러스 감염 (simian immunodeficiency virus infection)
{: .text-alpha }

## 한 문장 요약

Bictegravir Sodium은 HIV-1 인테그라제 가닥 전달 억제제(INSTI)로, 한국에서는 복합제 형태로 시판되고 있습니다.
TxGNN 모델은 **원숭이 면역결핍 바이러스 감염(simian immunodeficiency virus infection)**에 효과가 있을 수 있다고 예측하며, 현재 임상시험은 없고 **3편의 전임상·구조 연구 문헌**이 이 방향을 뒷받침합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201900267/EE) |
| 예측 신규 적응증 | 원숭이 면역결핍 바이러스 감염 (simian immunodeficiency virus infection) |
| TxGNN 예측 점수 | 0.9982 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 compiled data에 없습니다. 다만 Bictegravir는 HIV-1 인테그라제 가닥 전달 억제제로 알려져 있으며, 바이러스 DNA가 숙주 유전체에 삽입되는 단계를 차단합니다.

SIV의 인테그라제는 HIV-1 인테그라제와 구조적으로 매우 유사합니다. 인타솜(intasome) 구조 연구에서도 두 바이러스에서 INSTI 결합 방식이 공통적으로 나타났습니다. 또한 시험관 연구에서 Bictegravir가 INSTI 내성 SIVmac239에 대해서도 항바이러스 활성을 보였다는 보고가 있어, 기전상 적용 가능성이 있습니다.

다만 근거는 시험관 및 동물 모델 수준에 한정되며, SIV 감염 숙주에서의 임상시험은 없습니다. SIV 감염은 인간 질환이 아니므로, 실질적인 가치는 인간 치료제보다 HIV 연구를 위한 전임상 모델에 있습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [28923862](https://pubmed.ncbi.nlm.nih.gov/28923862/) | 2017 | 전임상 (시험관) | Antimicrob Agents Chemother | Bictegravir와 Cabotegravir가 INSTI 내성 SIVmac239 및 HIV-1에 대해 항바이러스 활성을 보임 |
| [39559349](https://pubmed.ncbi.nlm.nih.gov/39559349/) | 2024 | 전임상 (인간화 마우스 모델) | Front Immunol | SIV와 HIV 모두에 대한 항바이러스 전략을 시험할 수 있는 이중 목적 인간화 마우스 모델 제시 |
| [32506843](https://pubmed.ncbi.nlm.nih.gov/32506843/) | 2021 | 리뷰 | FEBS J | HIV/SIV 인타솜 구조가 INSTI 결합과 바이러스 회피 기전을 설명 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201900267 | 빅타비정 | 자갈색의 장방형 필름코팅정 | 길리어드사이언스코리아(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201900267/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
근거가 시험관·동물 모델 및 구조 연구에 한정되어 있고 임상시험이 없습니다. SIV 감염은 인간 질환이 아니므로 인간 대상 신규 적응증으로 추진할 근거가 부족하며, 전임상 연구 모델로서의 활용 가치가 더 큽니다.

**진행하려면 필요한 것:**
- 상세한 작용 기전(MOA) 데이터 확보
- 허가사항(경고·금기) 확인 및 안전성 검토
- SIV 감염 동물 모델에서의 in vivo 효능 데이터
- 전임상 모델 활용 목적과 인간 치료 목적 중 연구 방향 설정
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

