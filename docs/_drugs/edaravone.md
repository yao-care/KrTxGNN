---
layout: default
title: Edaravone
parent: 모델 예측만 (L5)
nav_order: 299
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Edaravone: 예측 신규 적응증 헤파린 보조인자 2 결핍증 (heparin cofactor 2 deficiency) (근거 수준 L5). 기존 적응증: ALS 및 급성 허혈성 뇌졸중 (허가사항 원문 확인 필요)"
monitor_inn: "EDARAVONE"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis"]
---

# Edaravone
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Edaravone: ALS·급성 허혈성 뇌졸중에서 헤파린 보조인자 2 결핍증으로
{: .text-alpha }

## 한 문장 요약

Edaravone은 활성산소(자유라디칼) 제거제로, 원래 근위축성 측삭경화증(ALS)과 급성 허혈성 뇌졸중 치료에 사용되는 약입니다.
TxGNN 모델은 **헤파린 보조인자 2 결핍증(heparin cofactor 2 deficiency)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**이며 모델 예측만 존재합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ALS 및 급성 허혈성 뇌졸중 (허가사항 원문 확인 필요) |
| 예측 신규 적응증 | 헤파린 보조인자 2 결핍증 (heparin cofactor 2 deficiency) |
| TxGNN 예측 점수 | 0.9947 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Edaravone 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “에다라본 주사제가 ALS 환자에서 치료 효과를 나타내는 기전은 알려져 있지 않다.” 영어 원문: "The mechanism by which edaravone injection exert its therapeutic effect in patients with ALS is unknown." ([DailyMed: edaravone prescribing information, Piramal Critical Care Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19862ae9-d6e1-70e6-e063-6394a90ae749), 버전 2025-10-07; 확인일 2026-11-19). 알려진 정보에 따르면, Edaravone은 활성산소를 제거하여 산화 스트레스와 혈관내피 손상을 줄이는 약물이며, ALS와 급성 허혈성 뇌졸중에서 사용됩니다.

헤파린 보조인자 2 결핍증은 더마탄 황산과 헤파린에 의한 트롬빈 억제가 약해져 생기는 유전성 혈전 소인입니다. Edaravone은 이 경로에 작용하지 않습니다. 굳이 연결한다면 혈관내피의 산화 손상 감소나 혈전 관련 신경 보호 효과 같은 간접적 가설 정도입니다.

따라서 이 연관성은 추측 수준이며, 높은 TxGNN 점수(0.9947) 외에는 이를 지지하는 자료가 없습니다.

### 참고: 두 번째 예측 질환

| 순위 | 예측 질환 | TxGNN 점수 | 근거 수준 | 권장 |
|------|---------|-----------|---------|------|
| 2 | 자발성 혈전증을 동반한 factor 5 과다 | 0.9906 | L5 | Hold |

Edaravone의 항산화·항염증 작용이 산화 스트레스에 의한 내피 및 혈소판 활성화를 이론적으로 줄일 수 있습니다. 그러나 factor V, 트롬빈 생성, 응고 경로를 직접 표적으로 하지 않으며, 임상시험과 문헌도 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202503235 | 라디컷현탁액(에다라본) | 갈색 유리병에 든 흰색의 현탁액 | 타나베파마코리아주식회사 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202503235/EE) | 유효 |
| 201508336 | 라디컷주30mg(에다라본) | 무색 맑은 액이 든 무색 투명한 앰플의 주사제 | 타나베파마코리아주식회사 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201508336/EE) | 유효 |

<!-- licenses:end -->

위 표의 제품은 모두 타나베파마코리아주식회사의 단독제입니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261201s-edaravone-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “두 제품 모두 제조사는 타나베파마코리아주식회사이며, 유효한 단독제 허가입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-edaravone-1 -->

<!-- review:begin kr-lf-20261225-edaravone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Edaravone의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M201202]에다라본 | 2 |
| 업체 | 타나베파마코리아주식회사 | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-edaravone-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측은 TxGNN 점수에만 근거하며, 임상시험과 문헌이 없고 기전적 연관성도 간접적이고 추측적입니다. 안전성 및 작용 기전 데이터도 부족해 현 단계에서 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기 등) 확보: 식약처(MFDS) 허가 문서를 내려받아 분석
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 헤파린 보조인자 2 결핍증과 Edaravone의 연관성을 검증할 전임상 또는 기전 연구
- 투여 경로 적합성 평가 (현재 미확인)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: edaravone prescribing information, Piramal Critical Care Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19862ae9-d6e1-70e6-e063-6394a90ae749) |
| 2026-12-01 | „두 제품 모두 유효한 단독제“ → 위 표의 제품은 단독제 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

