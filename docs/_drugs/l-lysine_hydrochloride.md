---
layout: default
title: L-Lysine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 544
evidence_level: L5
indication_count: 3
drugbank_id: DB00123
monitor_inn: "L-Lysine"
predicted_indications: ["gastroparesis (disease)", "congenital prothrombin deficiency", "obsolete vitamin D deficiency"]
last_modified_at: 2026-12-19
description: "L-Lysine Hydrochloride: 예측 신규 적응증 위마비 (gastroparesis (disease)) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# L-Lysine Hydrochloride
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

## L-Lysine Hydrochloride: 위마비 (gastroparesis (disease))
{: .text-alpha }

## 한 문장 요약

L-리신 염산염(L-Lysine Hydrochloride)은 필수 아미노산 성분으로, 주로 복합 영양제와 수액제의 성분으로 사용됩니다.
TxGNN 모델은 **위마비(gastroparesis)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 뒷받침하는 임상시험은 **0건**이며 관련 문헌 **1편**도 리신의 효과를 다룬 연구가 아닙니다.
따라서 현재는 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198000154/EE); 이 약은 자양강장, 허약체질, 육체피로, 병중병후(병을 앓는 동안이나 회복 후), 위장장해, 영양장해, 발열성소모성질환, 임신수유기 등의 경우의 영양보급에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199602442/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200210593/EE); https://nedrug.mfds.go.kr |
| 예측 신규 적응증 | 위마비 (gastroparesis (disease)) |
| TxGNN 예측 점수 | 0.9977 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부만 제시되었을 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 이 보고서를 위해 수집된 데이터에서는 L-리신과 위마비를 잇는 신뢰할 만한 기전적 연결고리를 확인하지 못했습니다.

연결된 문헌 1편(PMID 29414870)은 젤라틴-알긴산 하이드로겔로 중간엽 줄기세포를 위 내강에 전달하는 전임상 연구입니다. 리신을 치료 성분으로 평가한 연구가 아니며, 젤라틴에 리신 잔기가 포함되어 있다는 점 때문에 나타난 키워드·구성 성분상의 우연한 연관일 가능성이 큽니다.

따라서 높은 예측 점수에도 불구하고, 이 예측은 약리학적 근거로 뒷받침되지 않은 가설 수준으로 보아야 합니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [29414870](https://pubmed.ncbi.nlm.nih.gov/29414870/) | 2018 | 전임상 연구 | Bioengineering (Basel) | 젤라틴-알긴산 하이드로겔로 중간엽 줄기세포를 위 내강에 전달하는 방법 연구. 리신 자체의 효과를 평가한 연구가 아님 |

## 한국 시판 정보

아래는 확인된 허가 중 일부이며, 모두 복합제 허가입니다. 단일 성분 L-리신의 허가 현황을 나타내지 않습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197400262 | 트레스탄캡슐 | 연한 분홍색 가루가 충전된 상부 연등색, 하부 연주홍색의 경질캡슐제 | 삼진제약(주) | — | 유효 |
| 197700052 | 바이타솔주(수출명:CHOONGWAEEVASOLINJ.) | 이 약은 폴리프로필렌제 수성 주사제 용기에 든 무색 내지 미황색의 투명한… | 제이더블유생명과학(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197700052/EE) | 유효 |
| 198000154 | 모아비타주 | 본품은 황색의 투명한 수성주사제이다. | 한올바이오파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198000154/EE) | 유효 |

위 표는 허가 최소 20건 중 3건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 임상시험이 없고, 연결된 유일한 문헌도 리신의 효과와 무관한 줄기세포 전달 연구입니다. 작용 기전 자료도 없어 약리학적 근거를 세울 수 없습니다.

**진행하려면 필요한 것:**
- 작용 기전(MOA) 데이터 확보 (DrugBank 조회)
- 허가사항(경고·금기) 확인 — 현재 안전성 선별 단계로 진행할 수 없음
- L-리신과 위마비의 연관성을 직접 다룬 전임상 또는 임상 연구 근거
- 단일 성분 제제의 허가 및 투여 경로 확인
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

