---
layout: default
title: Ferric Maltol
parent: 모델 예측만 (L5)
nav_order: 344
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "FERRIC MALTOL"
predicted_indications: ["vitamin B12- and folate-independent constitutional megaloblastic anemia", "IRIDA syndrome"]
description: "Ferric Maltol: 예측 신규 적응증 Vitamin B12- and folate-independent constitutional megaloblastic anemia (근거 수준 L5). 기존 적응증: 성인에서 철 결핍증의 치료"
---

# Ferric Maltol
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

## Ferric Maltol: Vitamin B12- and folate-independent constitutional megaloblastic anemia
{: .text-alpha }

## 한 문장 요약

Ferric Maltol(제이철말톨)은 경구 철분 보충제로, 한국 허가 자료의 제품명은 아크루퍼캡슐입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).

<!-- review:begin kr-lic-20261201s-ferric_maltol-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Ferric Maltol(제이철말톨)은 경구 철분 보충제로, 한국에서는 아크루퍼캡슐로 허가되어 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-ferric_maltol-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 성인에서 철 결핍증의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502868/EE)) |
| 예측 신규 적응증 | Vitamin B12- and folate-independent constitutional megaloblastic anemia |
| TxGNN 예측 점수 | 0.9998 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ferric Maltol 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “ACCRUFER는 장벽을 통한 흡수 및 트랜스페린과 페리틴으로의 전달을 위해 철을 공급한다.” 영어 원문: "ACCRUFER delivers iron for uptake across the intestinal wall and transfer to transferrin and ferritin." ([DailyMed: Accrufer (ferric maltol) prescribing information, Shield TX (UK) Ltd](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=367ac157-2d25-4f34-99ce-b126e0f03851), 버전 2026-01-02; 확인일 2026-11-19). 알려진 정보에 따르면 Ferric Maltol은 경구 철분 대체 요법제로, 장에서 흡수되는 형태로 철분을 공급합니다.

플러머-빈슨 증후군은 철결핍성 빈혈, 연하곤란, 식도 막(esophageal web)을 특징으로 합니다. 철분을 보충하면 근본 원인인 철결핍을 교정할 수 있어 기전상 적용 가능성이 있습니다. 다만 철분 보충이 식도 막을 직접 치료하지는 못하며, 결핍이 해소되면서 증상이 완화될 가능성이 있는 정도입니다.

TxGNN 점수는 매우 높지만 이를 검증한 임상시험이나 문헌이 없어, 기전상 그럴듯하나 아직 검증되지 않은 가설입니다.

**참고: 같은 모델이 예측한 다른 후보**

| 순위 | 예측 질환 | 점수 | 평가 |
|------|---------|------|------|
| 2 | 비타민 B12·엽산 비의존성 체질성 거대적아구성 빈혈 | 0.9998 | 철분은 거대적아구성 빈혈의 인정된 치료가 아니며(DNA 합성 장애가 원인), 이 점수는 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영한 것일 수 있으며 생물학적 근거는 아님. Hold |
| 3 | IRIDA 증후군(철불응성 철결핍성 빈혈) | 0.9933 | TMPRSS6 변이로 헵시딘이 상승해 철 흡수가 저하됨. Ferric Maltol은 흡수 경로가 달라 가능성은 있으나, 헵시딘에 의한 페로포르틴 억제를 우회하는지는 미검증. 소규모 탐색 연구 필요 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202502868 | 아크루퍼캡슐30밀리그램(제이철말톨) | 적갈색의 분말이 들어있는 빨간색의 캡슐제 | (주)한국파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502868/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-ferric_maltol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ferric Maltol의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M285923]제이철말톨 | 1 |
| 업체 | (주)한국파마 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ferric_maltol-1 -->

## 안전성 고려사항

- **지식그래프상 금기 질환**: 유전성 혈색소침착증, 혈철소침착증, 철대사 질환, 윌슨병. 이는 허가사항 문구가 아니라 TxGNN 지식그래프(PrimeKG)의 약물-질환 금기 연결에 근거한 정보이며, 철 과잉 상태에서 철분 보충이 부적절하다는 일반 원리와 부합합니다.

그 외 경고, 금기, 약물 상호작용 정보는 이번에 취합된 데이터에서 확인되지 않았습니다. 상세 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
철결핍 교정이라는 기전은 그럴듯하나 식도 막에 대한 직접 효과는 기대하기 어렵습니다. 또한 허가사항 기반 안전성 정보가 확보되지 않아 안전성 선별을 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 한국 허가사항(첨부문서) 내 적응증, 경고, 금기 정보 확보 (식약처 사이트에서 PDF 다운로드 및 분석)
- 상세 작용 기전(MOA) 데이터 확보 (DrugBank 조회)
- 플러머-빈슨 증후군에서 철분 보충의 효과를 다룬 기존 문헌 및 임상시험 조사
- 투여 경로 적합성 및 기존 적응증과의 유사성 평가
- IRIDA 증후군은 소규모 코호트에서 안전성과 철 반응 지표 중심의 탐색 연구 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Accrufer (ferric maltol) prescribing information, Shield TX (UK) Ltd](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=367ac157-2d25-4f34-99ce-b126e0f03851) |
| 2026-12-01 | „허가되어 시판 중“ → 허가 자료의 제품명 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

