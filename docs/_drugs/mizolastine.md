---
layout: default
title: Mizolastine
parent: 모델 예측만 (L5)
nav_order: 524
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Mizolastine: 예측 신규 적응증 급성 간헐성 포르피린증 (Acute Intermittent Porphyria) (근거 수준 L5). 기존 적응증: 계절알레르기비결막염(고초열), 연중알레르기비결막염, 두드러기 증상의 완화"
monitor_inn: "MIZOLASTINE"
predicted_indications: ["acute intermittent porphyria", "psychogenic movement disorders", "lingual-facial-buccal dyskinesia", "chronic tic disorder", "benign shuddering attacks", "extrapyramidal and movement disease", "primary orthostatic tremor", "tremor-nystagmus-duodenal ulcer syndrome", "benign paroxysmal tonic upgaze of childhood with ataxia", "carbamoyl phosphate synthetase I deficiency disease"]
---

# Mizolastine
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

## Mizolastine: 알레르기 질환에서 급성 간헐성 포르피린증으로
{: .text-alpha }

## 한 문장 요약

Mizolastine은 2세대 H1 수용체 길항제(항히스타민제)로, 한국 허가 자료의 제품은 단일제입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **급성 간헐성 포르피린증(Acute Intermittent Porphyria)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 지지하는 **임상시험은 0건, 문헌도 0편**입니다.
따라서 이 예측은 모델 계산에만 근거한 가설 수준입니다.

<!-- review:begin kr-lic-20261201s-mizolastine-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Mizolastine은 2세대 H1 수용체 길항제(항히스타민제)로, 한국에서 단일제로 허가되어 시판되고 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-mizolastine-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 계절알레르기비결막염(고초열), 연중알레르기비결막염, 두드러기 증상의 완화 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200001929/EE)) |
| 예측 신규 적응증 | 급성 간헐성 포르피린증 (Acute Intermittent Porphyria) |
| TxGNN 예측 점수 | 0.9976 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Mizolastine의 작용 기전(비공식 번역): “Histamine H1 수용체 길항제”. 영어 원문: "Histamine H1 receptor antagonist" ([ChEMBL CHEMBL94454 (mizolastine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL94454), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면 Mizolastine은 H1 수용체(HRH1)를 표적으로 하는 2세대 항히스타민제이며, 알레르기 질환 치료제로 세계 여러 나라에서 사용됩니다. 미국에서는 승인되지 않았습니다.

급성 간헐성 포르피린증은 헤me 생합성 경로의 포르포빌리노겐 탈아미노효소 결핍으로 생기는 대사 질환입니다. H1 수용체 차단과 이 경로 사이에 확립된 기전적 연결고리는 확인되지 않습니다. 항히스타민제는 일반적으로 이 질환의 관리에 사용되지 않으며, 포르피린증 환자에서 Mizolastine의 안전성(포르피린 생성 유발 가능성)도 평가된 적이 없습니다.

따라서 높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영한 계산상 예측일 뿐 생물학적 근거가 아니며, 약리학적 타당성은 현재 뒷받침되지 않습니다. 같은 약물의 다른 상위 예측들(정신인성 운동장애, 만성 틱 장애, 원발성 기립성 진전 등)도 모두 근거가 없는 L5 수준입니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200001929 | 부광미졸렌정10밀리그램(미졸라스틴) | 흰색의 장방형 필름코팅정 | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200001929/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-mizolastine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Mizolastine의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M089840]미졸라스틴 | 1 |
| 업체 | 부광약품(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-mizolastine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 약리학 데이터상 H1 수용체(HRH1)를 표적으로 하는 길항제로 확인되었습니다. 약물-약물 상호작용 항목은 별도로 보고된 것이 없습니다.

그 외 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
급성 간헐성 포르피린증에 대한 예측은 모델 점수에만 의존하며, 임상시험과 문헌이 전혀 없고 기전적 연결고리도 불분명합니다. 또한 포르피린증 환자에서의 안전성이 평가되지 않아 현 단계에서 진행하기는 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기 포함)의 확보 및 분석 (MFDS 허가 문서)
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 포르피린증 환자에서의 포르피린 생성 가능성 등 안전성 평가
- H1 수용체 길항과 헴 생합성 경로 사이의 연관성을 뒷받침하는 전임상 또는 문헌 근거

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL94454 (mizolastine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL94454) |
| 2026-12-01 | „허가되어 시판“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

