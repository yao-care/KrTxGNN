---
layout: default
title: Cyclofenil
parent: 모델 예측만 (L5)
nav_order: 239
evidence_level: L5
indication_count: 9
drugbank_id: DB13472
last_modified_at: 2026-11-24
description: "Cyclofenil: 예측 신규 적응증 프린츠메탈 협심증 (Prinzmetal angina) (근거 수준 L5). 기존 적응증: 1. 갱년기장애 2. 제 1도 무월경, 무배란성 월경, 희발월경의 배란 유발"
monitor_inn: "Cyclofenil"
predicted_indications: ["Prinzmetal angina", "nephrogenic syndrome of inappropriate antidiuresis", "obsessive-compulsive disorder", "insomnia (disease)", "histrionic personality disorder (disease)", "schizoid personality disorder", "paranoid personality disorder", "schizotypal personality disorder", "cerebral infarction"]
---

# Cyclofenil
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

## Cyclofenil: 배란 유도·폐경 증상에서 프린츠메탈 협심증으로
{: .text-alpha }

## 한 문장 요약

Cyclofenil은 선택적 에스트로겐 수용체 조절제(SERM)로, 배란 유도와 폐경 증상 치료에 사용되는 약물입니다.
TxGNN 모델은 **프린츠메탈 협심증(Prinzmetal angina)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 지지하는 **임상시험은 0건**, **문헌도 0편**입니다.
이 예측은 모델 계산에만 근거한 것입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 갱년기장애 2. 제 1도 무월경, 무배란성 월경, 희발월경의 배란 유발 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199501039/EE)) |
| 예측 신규 적응증 | 프린츠메탈 협심증 (Prinzmetal angina) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 1건 / 전체 1건) |
| 허가증 수 | 1건 (국내 0건 · 유효 0건 / 수출용 1건 · 유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Cyclofenil의 작용 기전(비공식 번역): “에스트로겐 수용체 조절제”. 영어 원문: "Estrogen receptor modulator" ([ChEMBL CHEMBL141305 (cyclofenil): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL141305), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면 Cyclofenil은 SERM 계열 약물로, 에스트로겐 수용체를 조절하여 배란 유도와 폐경 증상 완화에 쓰입니다.

프린츠메탈 협심증(혈관경련성 협심증)과의 연결 고리는 확립되어 있지 않습니다. 에스트로겐이 혈관 내피 기능과 혈관 긴장도에 영향을 줄 수 있다는 가설은 가능하나, 이는 추측일 뿐 이번에 수집된 데이터로는 뒷받침되지 않습니다. 따라서 0.9997이라는 높은 점수는 TxGNN 모델(딥러닝)의 계산 예측으로만 해석해야 하며, 이 점수는 모델이 관련 질환 간에 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다.

참고로 같은 약물에 대해 신장성 항이뇨호르몬 부적절 분비 증후군, 강박장애, 불면증, 뇌경색, 여러 성격장애 등도 예측되었으나, 모두 임상시험과 문헌이 없고 기전적 연결도 확인되지 않았습니다. 특히 성격장애 4종은 점수가 동일하여 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성이 반영된 결과일 가능성이 있으며, 이는 생물학적 근거가 아닙니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199501039 | 메노클로정(시클로페닐)(수출용) | 백색 내지 엷은 황백색의 원형 정제 | (주)동구바이오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199501039/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-cyclofenil-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cyclofenil의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M050879]시클로페닐 | 1 |
| 업체 | (주)동구바이오제약 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cyclofenil-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

다만 SERM 계열 약물은 일반적으로 혈전색전증 및 뇌졸중 관련 안전성 검토가 필요하며, 뇌경색 등 혈관 질환 쪽으로의 재창출을 고려할 경우 별도의 안전성 검토가 필수입니다. 이번 데이터에서는 약물 상호작용 정보가 확인되지 않았습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
프린츠메탈 협심증에 대한 임상시험과 문헌이 전혀 없고 기전적 연결도 확립되지 않아, 모델 예측만 존재하는 L5 수준입니다. 이 단계에서는 재창출 진행을 뒷받침할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 허가 적응증)의 확보 및 분석 (현재 안전성 선별 진행을 막는 핵심 공백)
- 작용 기전(MOA) 데이터 확보 (DrugBank 조회)
- 에스트로겐 수용체 조절과 혈관경련 사이의 기전적 연관성에 대한 전임상 또는 문헌 근거
- 프린츠메탈 협심증 관련 임상시험 및 문헌 검색 보완
- SERM 계열의 혈전색전증·심혈관 위험에 대한 독립적 안전성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL141305 (cyclofenil): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL141305) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

