---
layout: default
title: Salicylic Acid
parent: 모델 예측만 (L5)
nav_order: 682
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-25
description: "Salicylic Acid: 예측 신규 적응증 유두결막염 (Papillary Conjunctivitis) (근거 수준 L5). 기존 적응증: 여드름 치료"
monitor_inn: "Salicylic acid"
predicted_indications: ["papillary conjunctivitis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "brachyolmia-amelogenesis imperfecta syndrome", "rosacea conjunctivitis", "acromesomelic dysplasia, Hunter-Thompson type", "pseudoachondroplasia", "myosclerosis", "brachyolmia"]
---

# Salicylic Acid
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

## Salicylic acid: 여드름·티눈·사마귀에서 유두결막염(papillary conjunctivitis)으로
{: .text-alpha }

## 한 문장 요약

Salicylic acid(살리실산)는 한국에서 외용제로 여드름, 티눈, 못(굳은살), 사마귀 치료에 사용되어 왔습니다.
TxGNN 모델은 **유두결막염(Papillary Conjunctivitis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다.
따라서 이 예측은 모델 계산 결과일 뿐이며, 실제 연구 근거는 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 여드름 치료 |
| 예측 신규 적응증 | 유두결막염 (Papillary Conjunctivitis) |
| TxGNN 예측 점수 | 0.9988 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Salicylic Acid 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “사마귀 치료에서 살리실산의 정확한 작용 방식은 알려져 있지 않으나, 그 활성은 각질용해 작용과 관련된 것으로 보이며, 이 작용으로 사마귀 바이러스에 감염된 표피 세포가 기계적으로 제거된다.” 영어 원문: "Although the exact mode of action for salicylic acid in the treatment of warts is unknown, its activity appears to be associated with its keratolytic action, which results in mechanical removal of epidermal cells infected with wart viruses." ([DailyMed: Xalix (salicylic acid) prescribing information, Cintex Services, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41369b38-7f15-b597-e063-6394a90a614b), 버전 2025-10-15; 확인일 2026-11-19). 알려진 정보에 따르면 살리실산은 각질용해 작용을 하는 외용 성분이며, COX 억제와 NF-κB 조절 등 항염 작용이 제안되어 있습니다. 다만 공개된 생리활성 데이터로는 이 기전을 확인하지 못했습니다.

항염 작용은 알레르기성 또는 염증성 안구 표면 질환과 이론적으로 연관될 수 있습니다. 그러나 각질용해 외용제는 안구 사용을 전제로 설계되지 않았으며, 자극과 각막 손상 우려가 있습니다. 기존 적응증(여드름, 티눈, 사마귀)과 유두결막염의 병태 생리도 직접적인 연관성이 약합니다.

참고로 예측 상위 10개 중 대부분은 유전성 골격 이형성증 등 희귀 선천성 질환으로, 기전상 연결고리가 확인되지 않아 점수는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성이 반영된 결과일 수 있으며 생물학적 근거는 아닙니다. 비교적 가능성이 있는 후보는 안구 질환(유두결막염, 주사비 결막염)이나, 이들도 근거가 간접적이거나 약합니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201907451 | 아크원팁스왑액(살리실산) | 무색 투명한 액이 흡착된 흰색 원형형태의 탈지면봉 | (주)그린제약 | — | 유효 |
| 200001731 | 티눈스립에이액 | 미등황색의 방향성 액제 | 경남제약(주) | — | 유효 |
| 201703185 | 유클리어톡외용액(살리실산) | 박하향을 가진 무색의 투명한 액 | (주)유유제약 | — | 유효 |
| 201306847 | 클리어틴외용액2%(살리실산) | 페퍼민트향을 가진 무색의 맑은 액이 반투명한 유리병에 든 외용액제 | (주)한독 | — | 유효 |
| 202001351 | 듀오케어액 | 투명 내지 미황색의 휘발성이 있는 액제 | (주)퍼슨 | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

그 외 허가는 경고제, 겔, 연고, 첩부제, 두피 케어액 등이며(허가 건수와 상태는 빠른 개요 참조), 수출용 제품이 일부 포함됩니다.

<!-- review:begin kr-lic-20261125c-salicylic_acid-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “그 외 허가 15건은 경고제, 겔, 연고, 첩부제, 두피 케어액 등이며,” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-salicylic_acid-1 -->

<!-- review:begin kr-lf-20261225-salicylic_acid-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Salicylic Acid의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040264]살리실산 | 13 |
| 주성분 (MFDS 원문) | [M223371]락트산\|[M040264]살리실산 | 5 |
| 주성분 (MFDS 원문) | [M089404]우레아\|[M040264]살리실산 | 1 |
| 주성분 (MFDS 원문) | [M261256]이소프로필메틸페놀\|[M051015]알란토인\|[M040264]살리실산 | 1 |
| 업체 | 신신제약(주) | 3 |
| 업체 | (주)퍼슨 | 3 |
| 업체 | 동아제약(주) | 3 |
| 업체 | (주)그린제약 | 2 |
| 업체 | 경남제약(주) | 1 |
| 업체 | 그 밖에 8종 | 8 |
| 제형 구성 | 단일제 | 13 |
| 제형 구성 | 복합제 | 7 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-salicylic_acid-1 -->

## 안전성 고려사항

- **약물 상호작용**: 약리학 데이터상 ASIC3 표적과의 관련성이 1건 확인되었으나, 임상적 상호작용 등급은 제시되지 않았습니다.
- **재창출 관련 주의**: 현재 허가 제형은 모두 피부 외용제이며, 안구 적용 시 자극과 각막 손상 위험이 우려됩니다.

그 외 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
유두결막염 예측은 TxGNN 점수(0.9988)만 있고 임상시험과 문헌이 없어 근거 수준이 L5입니다. 또한 기존 제형이 안구 사용에 적합하지 않아 안전성 우려가 있습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기)의 확보 및 분석
- 상세한 작용 기전(MOA) 데이터 확보
- 유두결막염 관련 전임상 또는 문헌 근거 탐색
- 안구 적용 가능한 제형 및 투여 경로의 적합성 검토와 안구 안전성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Xalix (salicylic acid) prescribing information, Cintex Services, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41369b38-7f15-b597-e063-6394a90a614b) |
| 2026-11-25 | 허가 건수: “그 외 허가 15건은 경고제, 겔, 연고, 첩부제, 두피 케어액 등이며,” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

