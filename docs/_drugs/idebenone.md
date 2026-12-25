---
layout: default
title: Idebenone
parent: 모델 예측만 (L5)
nav_order: 412
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Idebenone: 예측 신규 적응증 간성 포르피린증 (Hepatic Porphyria) (근거 수준 L5). 기존 적응증: 청소년 및 성인의 레베르시신경병증(Leber’s Hereditary Optic Neuropathy…"
monitor_inn: "Idebenone"
predicted_indications: ["hepatic porphyria", "hepatopulmonary syndrome", "primitive portal vein thrombosis", "hepatoportal sclerosis", "idiopathic copper-associated cirrhosis", "early-onset familial noncirrhotic portal hypertension", "immune-mediated necrotizing myopathy", "osteogenesis imperfecta-retinopathy-seizures-intellectual disability syndrome", "antisynthetase syndrome", "focal myositis"]
---

# Idebenone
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

## Idebenone: 기존 적응증 정보 미확인에서 간성 포르피린증으로
{: .text-alpha }

## 한 문장 요약

Idebenone은 합성 단쇄 코엔자임 Q10(CoQ10) 유사체로, 한국 허가 자료의 제품은 단일제(락손필름코팅정 150mg)입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **간성 포르피린증(Hepatic Porphyria)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 지지하는 **임상시험은 0건, 문헌도 0건**입니다.
따라서 이 예측은 모델 예측만 있는 단계(L5)입니다.

<!-- review:begin kr-lic-20261201s-idebenone-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Idebenone은 합성 단쇄 코엔자임 Q10(CoQ10) 유사체로, 한국에서 단일제(락손필름코팅정 150mg)로 허가되어 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-idebenone-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 청소년 및 성인의 레베르시신경병증(Leber’s Hereditary Optic Neuropathy, LHON)으로 인한 시각장애 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201906395/EE)) |
| 예측 신규 적응증 | 간성 포르피린증 (Hepatic Porphyria) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Idebenone의 작용 기전(비공식 번역): “항산화제 및 미토콘드리아 전자 전달체”. 영어 원문: "Antioxidant and mitochondrial electron carrier" ([ChEMBL CHEMBL252556 (idebenone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL252556), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면 Idebenone은 합성 단쇄 CoQ10 유사체로, 미토콘드리아 호흡 사슬에서 전자 전달체 및 항산화제로 작용합니다.

간세포의 산화 스트레스를 줄일 수 있다는 점에서 간 질환에 대한 가설적 연결고리는 생각해 볼 수 있습니다. 그러나 이 작용이 헴(heme) 생합성 결함과 연결된다는 근거는 현재 데이터에 없습니다. 따라서 이 예측은 TxGNN 모델(딥러닝)이 산출한 점수이며, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아니고, 기전적으로 검증되지 않았습니다.

참고로 같은 모델이 예측한 다른 후보(상위 10건)에는 간문맥 관련 질환(비경화성 문맥압항진증, 일차성 문맥 혈전증, 간문맥 경화증), 구리 관련 간경변, 간폐증후군, 근염 계열 질환 등이 있으며, 모두 임상시험·문헌 근거가 없는 L5 단계입니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201906395 | 락손필름코팅정150밀리그램(이데베논) | 이 약은 양면이 볼록한 주황색의 원형 필름코팅정이다 | 광동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201906395/EE) | 유효 |

<!-- licenses:end -->

- 제조사: 광동제약(주)
- 구분: 단일제(허가 상태는 빠른 개요와 위 표 참조)

<!-- review:begin kr-lic-20261201s-idebenone-2 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “구분: 단일제, 유효 상태” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-idebenone-2 -->

<!-- review:begin kr-lf-20261225-idebenone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Idebenone의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M070331]이데베논 | 1 |
| 업체 | 광동제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-idebenone-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
간성 포르피린증에 대한 임상시험과 문헌이 전혀 없고 TxGNN 예측 점수만 있는 상태이며, 헴 생합성 결함과의 기전적 연결도 확인되지 않았습니다. 또한 허가사항의 경고·금기 정보가 확보되지 않아 안전성 1차 검토를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항(경고 및 금기) 확보 및 분석
- 기존 허가 적응증 본문 확인
- DrugBank 등에서 상세 작용 기전(MOA) 확보
- 간성 포르피린증에 대한 전임상 또는 기전 연구 탐색
- 투여 경로 적합성 및 기존 적응증과의 유사성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL252556 (idebenone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL252556) |
| 2026-12-01 | „허가되어 시판 중“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | „유효 상태“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

