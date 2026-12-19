---
layout: default
title: L-Lysine Acetate
parent: 모델 예측만 (L5)
nav_order: 543
evidence_level: L5
indication_count: 3
drugbank_id: DB00123
monitor_inn: "L-Lysine"
predicted_indications: ["gastroparesis (disease)", "congenital prothrombin deficiency", "obsolete vitamin D deficiency"]
last_modified_at: 2026-12-19
description: "L-Lysine Acetate: 예측 신규 적응증 위마비 (gastroparesis (disease)) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# L-Lysine Acetate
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

## L-Lysine Acetate: 위마비 (gastroparesis (disease))
{: .text-alpha }

## 한 문장 요약

L-리신 아세테이트는 필수 아미노산인 L-리신의 염 형태로, 주로 아미노산 수액제와 영양보급용 복합제의 성분으로 사용됩니다.
TxGNN 모델은 **위마비(gastroparesis)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험은 0건**이고 직접 관련된 문헌도 없습니다.
따라서 이 예측은 모델 예측 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198000154/EE); 이 약은 자양강장, 허약체질, 육체피로, 병중병후(병을 앓는 동안이나 회복 후), 위장장해, 영양장해, 발열성소모성질환, 임신수유기 등의 경우의 영양보급에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199602442/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200210593/EE); https://nedrug.mfds.go.kr |
| 예측 신규 적응증 | 위마비 (gastroparesis (disease)) |
| TxGNN 예측 점수 | 0.9977 |
| 근거 수준 | L5 |
| 한국 시판 현황 | ✓ 시판 중 |
| 허가증 수 | 최소 20건 (목록은 일부만 포함되었을 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. L-리신은 영양 아미노산이며, 위 운동을 촉진하는 작용(위장관 운동촉진 작용)은 확립되어 있지 않습니다.

검색된 문헌 1편(PMID 29414870)은 젤라틴-알긴산 하이드로겔로 중간엽 줄기세포를 위 내강에 전달하는 전임상 연구입니다. 이는 줄기세포 치료와 생체재료에 관한 연구로, L-리신을 치료제로 다루지 않습니다. 따라서 위마비와 L-리신 사이에서 신뢰할 만한 기전적 연결고리는 확인되지 않았습니다.

높은 TxGNN 점수(0.9977)는 계산 모델의 예측일 뿐이며, 임상적 또는 기전적 근거로 뒷받침되지 않습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [29414870](https://pubmed.ncbi.nlm.nih.gov/29414870/) | 2018 | 전임상 (생체재료/줄기세포 전달) | Bioengineering (Basel) | 위마비에서 소실되는 카할 간질세포와 장신경을 재생하기 위해 하이드로겔로 중간엽 줄기세포를 위 내강에 전달하는 방법을 연구. L-리신 자체는 다루지 않음 |

## 한국 시판 정보

아래는 확인된 허가 중 일부이며, 모두 복합제 허가입니다. 단일 성분 L-리신 아세테이트의 허가 현황을 나타내지 않습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198000154 | 모아비타주 | 본품은 황색의 투명한 수성주사제이다. | 한올바이오파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198000154/EE) | 유효 |
| 198400178 | 푸로아민주 | 무색투명한 액이 무색투명한 바이알에 든 주사제 | 한올바이오파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400178/EE) | 유효 |
| 198500114 | 후리아민8.5%주(수출명:AMINOGOLD8.5%Inj,AMIGOLD8.5%Inj.) | 다층필름플라스틱용기, 폴리프로필렌제 수성 주사제 용기에 든 무색 내지 미… | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500114/EE) | 유효 |
| 198500115 | 후리아민10%주(수출명:AMINOGOLD10%Inj.,AMIGOLD10%Inj.) | 다층필름플라스틱용기, 폴리프로필렌제 수성 주사제 용기에 든 무색 내지 미… | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500115/EE) | 유효 |
| 198500116 | 헤파타민주(군납명:아미노산주사액250밀리리터,AminoacidsInjection250ml) | 이 약은 폴리프로필렌제 수성 주사제 용기에 든 무색 내지 미황색의 투명한… | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500116/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
위마비에 대해 L-리신을 직접 연구한 임상시험이나 문헌이 없고, 기전적 연결고리도 확인되지 않았습니다. 모델 예측 점수만으로는 개발을 진행하기에 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기) 확보: 현재 안전성 데이터가 없어 안전성 선별 단계로 넘어갈 수 없음
- DrugBank 등을 통한 작용 기전(MOA) 데이터 확보
- L-리신과 위 운동 또는 위마비를 직접 연결하는 전임상 및 임상 근거 탐색
- 단일 성분 L-리신 제제의 한국 허가 현황 별도 확인
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

