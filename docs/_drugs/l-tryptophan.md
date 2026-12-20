---
layout: default
title: L-Tryptophan
parent: 모델 예측만 (L5)
nav_order: 604
evidence_level: L5
indication_count: 8
drugbank_id: DB00150
monitor_inn: "Tryptophan"
predicted_indications: ["restless legs syndrome", "primary hereditary glaucoma", "open-angle glaucoma", "insomnia (disease)", "methemoglobinemia", "methemoglobinemia, alpha type", "methemoglobin reductase deficiency", "congenital prothrombin deficiency"]
last_modified_at: 2026-12-20
description: "L-Tryptophan: 예측 신규 적응증 하지불안 증후군 (restless legs syndrome) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# L-Tryptophan
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## L-Tryptophan: 하지불안 증후군 (restless legs syndrome)
{: .text-alpha }

## 한 문장 요약

L-Tryptophan은 세로토닌과 멜라토닌의 전구체인 필수 아미노산으로, 한국에서는 주로 복합 영양제 및 아미노산 수액 제제의 성분으로 허가되어 있습니다.
TxGNN 모델은 **하지불안 증후군(restless legs syndrome)**에 효과가 있을 수 있다고 예측합니다.
다만 이 질환을 직접 다룬 임상시험은 없고, 1980년대의 소규모 임상 연구 2편을 포함한 문헌 6편이 있을 뿐이어서 근거는 제한적입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200511666/EE); 이 약은 자양강장, 허약체질, 육체피로, 병중병후(병을 앓는 동안이나 회복 후), 위장장해, 영양장해, 발열성소모성질환, 임신수유기 등의 경우의 영양보급에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197700052/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198000154/EE); https://nedrug.mfds.go.kr |
| 예측 신규 적응증 | 하지불안 증후군 (restless legs syndrome) |
| TxGNN 예측 점수 | 0.9972 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부만 제시되었을 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 알려진 정보에 따르면 L-tryptophan은 세로토닌(5-hydroxytryptophan 경유)의 전구체이며, 모노아민 신경전달과 수면-각성 조절에 관여합니다.

하지불안 증후군은 도파민계 기능 이상과 철 대사 이상이 관련된 것으로 알려져 있습니다. 세로토닌 조절이 주기적 사지운동에 영향을 줄 수 있다는 점이 가설상의 연결고리입니다. 1986~1987년의 소규모 임상 보고에서 하지불안 증후군과 주기적 다리 움직임에 대한 L-tryptophan의 효과를 살펴본 바 있습니다.

그러나 이 연결은 간접적입니다. DNAJC12 결핍증 사례나 항우울제 관련 운동장애 연구는 모노아민 경로와의 생물학적 연관성만 시사할 뿐 효능의 직접 증거가 아닙니다. 또한 세로토닌 작용 약물이 오히려 하지불안 증상을 악화시킬 수 있어 효과의 방향도 불확실합니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [3953904](https://pubmed.ncbi.nlm.nih.gov/3953904/) | 1986 | 소규모 임상 연구 | Am J Psychiatry | 하지불안 증후군 치료에 L-tryptophan을 사용한 보고 (초록 없음) |
| [3659737](https://pubmed.ncbi.nlm.nih.gov/3659737/) | 1987 | 임상 연구 | Sleep | 주기적 다리 움직임에서 L-dopa, 5-HTP, L-tryptophan 비교 (초록 없음) |
| [1305630](https://pubmed.ncbi.nlm.nih.gov/1305630/) | 1992 | 리뷰 | Int J Neurosci | 신경정신계 질환에서 L-tryptophan과 세로토닌의 역할 정리 |
| [33836477](https://pubmed.ncbi.nlm.nih.gov/33836477/) | 2021 | 체계적 문헌고찰/메타분석 | Sleep Med Rev | 만성 간질환 환자의 하지불안 증후군 (간접 근거) |
| [36897462](https://pubmed.ncbi.nlm.nih.gov/36897462/) | 2023 | 증례 보고 | Neurol Sci | DNAJC12 결핍증에서의 하지불안 증후군 (간접 근거) |
| [32546134](https://pubmed.ncbi.nlm.nih.gov/32546134/) | 2020 | 약물감시 연구 | BMC Psychiatry | 항우울제와 운동장애의 연관성 (간접 근거) |

## 한국 시판 정보

L-tryptophan 단일 성분 허가는 확인되지 않았고, 수집된 허가는 모두 복합제입니다. 따라서 아래 제품은 단일 성분 L-tryptophan의 허가 현황을 의미하지 않습니다. 허가 목록은 일부만 제시되었을 수 있습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197700052 | 바이타솔주(수출명:CHOONGWAEEVASOLINJ.) | 이 약은 폴리프로필렌제 수성 주사제 용기에 든 무색 내지 미황색의 투명한… | 제이더블유생명과학(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197700052/EE) | 유효 |
| 198000154 | 모아비타주 | 본품은 황색의 투명한 수성주사제이다. | 한올바이오파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198000154/EE) | 유효 |
| 198400056 | 파미솔주사 | 무색 내지 미황색의 액이 무색 투명한 유리병에 든 주사제(내수용) 폴리프… | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400056/EE) | 유효 |
| 198400178 | 푸로아민주 | 무색투명한 액이 무색투명한 바이알에 든 주사제 | 한올바이오파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400178/EE) | 유효 |
| 198500114 | 후리아민8.5%주(수출명:AMINOGOLD8.5%Inj,AMIGOLD8.5%Inj.) | 다층필름플라스틱용기, 폴리프로필렌제 수성 주사제 용기에 든 무색 내지 미… | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500114/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

참고로 수집된 문헌에는 오염된 L-tryptophan 제품과 관련된 호산구증가-근육통 증후군(1991년 보고)이 언급되어 있어, 제품 품질과 공급원 관리가 중요한 과거 안전성 이슈입니다. 또한 세로토닌 작용 물질이 하지불안 증상을 악화시킬 수 있다는 점에 유의해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
하지불안 증후군을 직접 다룬 근거는 1980년대의 소규모 임상 보고 2편이 전부이고 초록도 없어 설계와 규모를 확인할 수 없습니다. 임상시험 등록은 없으며, 효과의 방향도 불확실하므로 현재로서는 모델 예측 수준(L5)에 머뭅니다.

**진행하려면 필요한 것:**
- 1986~1987년 원문 연구의 설계, 규모, 결과 확인
- 하지불안 증후군에서 L-tryptophan의 효능을 평가하는 현대적인 무작위 대조 임상시험
- 작용 기전(MOA) 데이터 확보 및 세로토닌 경로가 증상을 악화시킬 가능성에 대한 검토
- 허가사항의 경고, 금기, 약물 상호작용 정보 확보
- 제품 품질 및 공급원 관리 방안 마련
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

