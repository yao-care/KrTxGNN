---
layout: default
title: Chlorpheniramine Maleate
parent: 모델 예측만 (L5)
nav_order: 230
evidence_level: L5
indication_count: 1
drugbank_id: DB01114
monitor_inn: "Chlorpheniramine"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-12-19
description: "Chlorpheniramine Maleate: 예측 신규 적응증 비강 질환 (nasal cavity disease) (근거 수준 L5). 기존 적응증: 이 약은 두드러기, 습진, 옻, 가려움증에 사용합니다"
---

# Chlorpheniramine Maleate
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

## Chlorpheniramine Maleate: 비강 질환 (nasal cavity disease)
{: .text-alpha }

## 한 문장 요약

Chlorpheniramine Maleate는 1세대 히스타민 H1 수용체 길항제입니다.
TxGNN 모델은 **비강 질환(nasal cavity disease)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험이나 문헌은 확인되지 않았습니다. 현재 근거는 비강 충혈·알레르기 비염 동물 모델과 사람 히스타민 유발 연구 등 **간접적인 문헌 8편**에 그칩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 두드러기, 습진, 옻, 가려움증에 사용합니다.; 이 약은 눈의 가려움, 눈물, 콧물, 코 또는 인후(목구멍)의 가려움, 재채기, 코막힘 및 부비동 울혈의 일시적 완화에 사용합니다.; 이 약은 감기의 여러 증상(콧물, 코막힘, 재채기, 인후통, 오한, 발열, 두통, 관절통, 근육통)의 완화에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600229/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202501941/EE); http |
| 예측 신규 적응증 | 비강 질환 (nasal cavity disease) |
| TxGNN 예측 점수 | 0.9953 |
| 근거 수준 | L5 |
| 한국 시판 현황 | ✓ 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부일 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 다만 Chlorpheniramine은 1세대 히스타민 H1 수용체 길항제로 알려져 있습니다. 히스타민은 비강 점막의 혈관 확장, 혈관 투과성 증가, 점막 부종, 콧물과 재채기를 일으킵니다. H1 수용체를 차단하면 이러한 증상이 완화될 가능성이 있습니다.

제공된 문헌은 이 기전을 간접적으로 뒷받침합니다. 개·고양이·쥐의 비강 충혈 및 알레르기 비염 모델이 있고, 사람을 대상으로 한 히스타민 비강 유발 연구도 있습니다. 한 고양이 모델 연구에서는 chlorpheniramine과 H3 차단제를 병용했을 때 비강 충혈 완화가 관찰되었습니다.

다만 '비강 질환'은 매우 넓고 비특이적인 용어입니다. 기전상의 근거는 주로 알레르기 비염과 같은 히스타민 매개 질환에 해당하며, 모든 비강 질환에 적용된다고 볼 수 없습니다. 0.9953이라는 점수는 계산 모델의 예측값일 뿐 임상적 근거가 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [2923378](https://pubmed.ncbi.nlm.nih.gov/2923378/) | 1989 | 사람 기전·생리 연구 | Am Rev Respir Dis | 아토피·비아토피 대상자에서 히스타민 비강 유발 시 분비 단백질의 기원과 양측 분비 반응(비-비 반사) 평가 |
| [12962193](https://pubmed.ncbi.nlm.nih.gov/12962193/) | 2003 | 전임상 동물 모델 | Am J Rhinol | 돼지풀 감작 개에서 알레르기성 비강 충혈 모델 확립, 음향 비강통기도검사 활용 |
| [12387934](https://pubmed.ncbi.nlm.nih.gov/12387934/) | 2002 | 전임상 동물 모델 | J Pharmacol Toxicol Methods | 비강 충혈 치료제 기전 연구를 위한 개 만성 모델의 약리학적 특성 규명 |
| [11895194](https://pubmed.ncbi.nlm.nih.gov/11895194/) | 2002 | 전임상 동물 모델 | Am J Rhinol | 비만세포 탈과립 유발 비강 충혈 개 모델 개발 및 약리학적 평가 |
| [10582118](https://pubmed.ncbi.nlm.nih.gov/10582118/) | 1999 | 전임상 동물 모델 | Am J Rhinol | 고양이에서 H1 길항제(chlorpheniramine)와 H3 차단제 병용 시 비강 저항 증가 억제 |
| [10582116](https://pubmed.ncbi.nlm.nih.gov/10582116/) | 1999 | 전임상 동물 모델 | Am J Rhinol | 고양이 비강 충혈 모델에서 압력·음향 비강통기도검사로 비강 저항과 구조 변화 측정 |
| [10822083](https://pubmed.ncbi.nlm.nih.gov/10822083/) | 2000 | 전임상 동물 모델 | Immunopharmacology | 쥐의 국소 감작 알레르기 비염 모델 개발 및 H1 수용체 길항제 평가 |
| [1705288](https://pubmed.ncbi.nlm.nih.gov/1705288/) | 1990 | 전임상 동물 모델 | J Pharmacobio-Dyn | Brown Norway 쥐 알레르기 비염 모델 확립 및 항알레르기 약물 평가 |

## 한국 시판 정보

아래는 단일 성분 제제 허가입니다. 복합제 허가는 단일 성분 약물의 허가 현황으로 해석할 수 없어 제외했습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 196000010 | 페니라민주사(클로르페니라민말레산염) | 무색 투명한 액이 충전된 앰플 | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196000010/EE) | 유효 |
| 199902416 | 아스토신에스정(수출용) | 흑색의 원형당의정 | (주)화이트생명과학 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199902416/EE) | 유효 |

위 표는 허가 최소 20건 중 2건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
비강 질환을 직접 연구한 임상시험이나 문헌이 없고, 근거는 동물 모델과 기전 연구 등 간접적인 자료뿐이어서 근거 수준은 L5입니다. 또한 '비강 질환'이 너무 광범위해 구체적인 대상 질환을 정해야 합니다.

**진행하려면 필요한 것:**
- 대상 질환을 알레르기 비염 등 구체적인 질환으로 좁히고, 해당 질환에 대한 임상시험·문헌 근거 확보
- 허가사항(경고, 금기, 약물 상호작용)을 확인해 안전성 검토 수행
- 상세한 작용 기전 데이터 보완
- 단일 성분 제제의 허가 적응증 텍스트 확인
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

