---
layout: default
title: Hemin
parent: 모델 예측만 (L5)
nav_order: 399
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Hemin: 예측 신규 적응증 혈소판감소성 자반증 (Thrombocytopenic Purpura) (근거 수준 L5). 기존 적응증: 급성포르피린증 발작의 회복"
monitor_inn: "Hemin"
predicted_indications: ["thrombocytopenic purpura", "hemophilia", "C1 inhibitor deficiency", "acquired coagulation factor deficiency", "serpinopathy with toxic serpin polymerization", "hereditary angioedema with C1Inh deficiency", "inherited thrombophilia", "symptomatic form of hemophilia in female carriers", "hereditary von Willebrand disease", "congenital factor XI deficiency"]
---

# Hemin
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

## Hemin: 급성 간성 포르피린증에서 혈소판감소성 자반증으로
{: .text-alpha }

## 한 문장 요약

Hemin은 헴(heme) 보충 요법제로, 주사제(놀모상주)로 알려져 있습니다. TxGNN 모델(딥러닝)은 **혈소판감소성 자반증(thrombocytopenic purpura)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 이 예측은 TxGNN 모델(딥러닝)의 계산 결과로, 관련 질환 사이에서 모델이 학습한 유사성을 반영할 뿐이며 실제 근거는 아직 없습니다.

<!-- review:begin kr-lic-20261031-hemin-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Hemin은 헴(heme) 보충 요법제로, 주사제(놀모상주)로 알려져 있으나 한국에서는 현재 시판되지 않습니다(허가 취소 여부는 출처에 정보가 없어 확인되지 않음).” 삭제: 허가가 취소되었거나 허가·시판되지 않는다고 했으나, 성분 기준으로 다시 맞춘 2026-10-31 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261031-hemin-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 급성포르피린증 발작의 회복 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201110836/EE)) |
| 예측 신규 적응증 | 혈소판감소성 자반증 (Thrombocytopenic Purpura) |
| TxGNN 예측 점수 | 0.9979 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Hemin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “헴은 간 및/또는 골수에서의 포르피린 합성을 제한하는 작용을 한다. 이 작용은 포르피린/헴 생합성 경로의 속도를 제한하는 효소인 δ-아미노레불린산 합성효소의 억제에 기인하는 것으로 보인다.” 영어 원문: "Heme acts to limit the hepatic and/or marrow synthesis of porphyrin. This action is likely due to the inhibition of δ-aminolevulinic acid synthetase, the enzyme which limits the rate of the porphyrin/heme biosynthetic pathway." ([DailyMed: Panhematin (hemin) prescribing information, Recordati Rare Diseases, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9984267a-4d57-4444-9bb5-16bca7dea691), 버전 2026-02-26; 확인일 2026-11-19). 다만 Hemin은 헴 보충 요법제로, 포르피린증에서 헴 산화효소-1(HO-1)을 유도하고 간의 ALAS1 발현을 낮추는 것으로 알려져 있습니다.

이 기전과 혈소판감소성 자반증(면역성 또는 혈전성) 사이에 확립된 연관성은 없습니다. TxGNN 모델(딥러닝)의 높은 점수(0.9979)는 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있으나, 생물학적 근거나 기전상 타당성, 임상적 효과를 의미하지 않습니다.

참고로 같은 모델이 예측한 다른 후보(혈우병, C1 억제제 결핍, 후천성 응고인자 결핍, 유전성 혈관부종, 유전성 혈전성향증, 폰빌레브란트병, 선천성 제XI인자 결핍 등)도 모두 L5 수준이며 Hold입니다. 특히 후천성 응고인자 결핍과 유전성 혈전성향증의 경우, Hemin 주입이 혈전정맥염이나 응고 이상을 일으킬 수 있어 치료 근거보다 안전성 우려가 큽니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201110836 | 놀모상주(헤민) | 진한 갈색 액이 투명한 앰플에 든 주사제 | (주)삼오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201110836/EE) | 유효 |

<!-- licenses:end -->

제조사는 (주)삼오제약이며, 단일제입니다(허가 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261201s-hemin-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “제조사는 (주)삼오제약이며, 단일제로 유효 상태입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-hemin-1 -->

<!-- review:begin kr-lf-20261225-hemin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Hemin의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M093087]헤민 | 1 |
| 업체 | (주)삼오제약 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-hemin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 74건이 확인되었으며, 일부 주요 항목은 다음과 같습니다.
  - **주요(Major) 등급**: 에티닐에스트라디올, 에스트라디올, 결합형 에스트로겐, 부탈비탈, 아모바르비탈, 페노바르비탈
  - **중등도(Moderate) 등급**: 아세틸살리실산, 알테플라제, 압식시맙, 아픽사반, 디피리다몰, 아나그렐리드, 아칼라브루티닙, 항트롬빈 III, 이브리투모맙 티욱세탄 등 (항응고·항혈소판 계열이 다수)
- **응고 관련 우려**: 데이터에 따르면 Hemin 주입 시 혈전정맥염과 응고 이상이 알려진 이상반응입니다. 출혈·혈전 질환에 사용할 때는 특히 주의가 필요합니다.

경고 및 금기 사항의 상세 내용은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
혈소판감소성 자반증에 대한 임상시험과 문헌이 전혀 없고, 확립된 작용 기전도 없어 근거 수준은 L5(모델 예측만 존재)입니다. 상위 10개 예측 모두 같은 상태이며, 일부는 Hemin의 이상반응(혈전·응고 이상)과 충돌할 가능성이 있습니다.

**진행하려면 필요한 것:**
- 허가 적응증과 경고·금기 내용의 정확한 확인 (MFDS 허가 문서 내용 확보)
- Hemin의 작용 기전 데이터 (DrugBank 등)
- 혈소판감소성 자반증과 Hemin의 연관성을 보여주는 전임상 또는 기전 연구
- 혈전 및 응고 이상 위험을 고려한 안전성 평가
- 관련 임상시험 또는 문헌이 확인될 경우 근거 수준 재평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “있으나 한국에서는 현재 시판되지 않습니다(허가 취소 여부는 출처에 정보가 없어 확인되지 않음)” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Panhematin (hemin) prescribing information, Recordati Rare Diseases, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9984267a-4d57-4444-9bb5-16bca7dea691) |
| 2026-12-01 | „단일제로 유효 상태“ → 단일제 + 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

