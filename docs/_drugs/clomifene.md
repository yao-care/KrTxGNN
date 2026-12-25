---
layout: default
title: Clomifene
parent: 모델 예측만 (L5)
nav_order: 227
drugbank_id: DB00882
evidence_level: L5
indication_count: 10
monitor_inn: "Clomifene"
predicted_indications: ["46,XY disorder of sex development due to testicular steroidogenesis defect", "longitudinal vaginal septum", "transverse vaginal septum", "symptomatic form of fragile X syndrome in female carrier", "blepharophimosis-epicanthus inversus-ptosis", "blepharophimosis-epicanthus inversus-ptosis due to 3q23 rearrangement syndrome", "partial trisomy/tetrasomy of the short arm of chromosome 18", "partial trisomy/tetrasomy of the short arm of chromosome 5", "partial trisomy/tetrasomy of the short arm of chromosome 12", "ovarian remnant syndrome"]
last_modified_at: 2026-11-24
description: "Clomifene: 예측 신규 적응증 46,XY disorder of sex development due to testicular steroidogenesis defect (근거 수준 L5). 기존 적응증: 다음 경우의 배란장애에 의한 불임증의 배란유도 - 프로게스토겐 투여로 인해 출혈이 유도되는 환자로서 내인성…"
---

# Clomifene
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

## Clomifene: 기존 적응증 정보 확인 불가에서 46,XY disorder of sex development due to testicular steroidogenesis defect로
{: .text-alpha }

## 한 문장 요약

Clomifene은 한국 허가 자료에 단일 성분 제제(영풍클로미펜시트르산염정)가 있으나(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조), 이번 보고서용으로 정리된 데이터에는 허가 적응증의 본문이 포함되어 있지 않습니다(링크 주소만 확인됨). TxGNN 모델은 **46,XY 성분화 이상(고환 스테로이드 생성 결함)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 뒷받침하는 **임상시험과 문헌은 각각 0건**입니다. 따라서 근거 수준은 L5(모델 예측만 존재)입니다.

<!-- review:begin kr-lic-20261201s-clomifene-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Clomifene은 한국에서 허가된 단일 성분 제제(영풍클로미펜시트르산염정)가 있으나, 이번 보고서용으로 정리된 데이터에는 허가 적응증의 본문이 포함되어 있지 않습니다(링크 주소만 확인됨).” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-clomifene-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 다음 경우의 배란장애에 의한 불임증의 배란유도 - 프로게스토겐 투여로 인해 출혈이 유도되는 환자로서 내인성 에스트로겐이 정상인 경우 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199502153/EE)) |
| 예측 신규 적응증 | 46,XY 성분화 이상(고환 스테로이드 생성 결함 기인) |
| TxGNN 예측 점수 | 0.9990 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 DrugBank 등에서 확보되지 않았습니다. 다만 약리학 데이터에는 Clomifene이 에스트로겐 수용체 알파(ESR1)에 작용하는 선택적 에스트로겐 수용체 조절제로 기록되어 있습니다. 이 약은 시상하부의 에스트로겐 음성 되먹임을 차단하여 GnRH, LH, FSH 분비를 높이며, 배란 장애에 의한 여성 불임(예: 다낭성 난소 증후군) 치료에 쓰이는 것으로 알려져 있습니다.

이론적으로는 높아진 성선자극호르몬이 잔존 라이디히 세포의 스테로이드 생성을 자극할 수 있습니다. 그러나 이 질환은 스테로이드 합성 효소 자체의 결함이므로 성선자극호르몬을 늘려도 반응하기 어렵습니다. 예측 점수는 높지만 기전은 추측 수준입니다.

참고로 2~10위 예측(세로 질중격, 가로 질중격, 취약 X 증후군 여성 보인자, BPES 및 하위형, 염색체 부분 삼염색체/사염색체, 난소 잔존 증후군)도 모두 L5이며 Hold입니다. 대부분 구조 이상이나 염색체 이상으로 약물 기전과 연결되지 않으며, 이 점수는 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영한 것일 수 있고 생물학적 근거는 아닙니다. 특히 난소 잔존 증후군은 잔존 조직을 자극해 증상을 악화시킬 수 있어 안전성 우려가 큽니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199502153 | 영풍클로미펜시트르산염정 | 등황색 원형의 정제 이다. | 영풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199502153/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-clomifene-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Clomifene의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223221]클로미펜시트르산염 | 1 |
| 업체 | 영풍제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-clomifene-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 3건이 조회되었습니다.
  - Bexarotene: 주요(Major) 등급 상호작용 (DDInter)
  - 에스트로겐 수용체 알파(ESR1) 및 VRAC: 약리학적 표적 정보이며 등급은 제시되지 않았습니다.
- 난소 잔존 증후군 예측에 대해서는 성선자극호르몬 자극으로 통증이나 낭종 등 증상이 악화될 수 있다는 우려가 있습니다.

허가사항의 경고 및 금기는 확보되지 않았으므로 허가사항(패키지 인서트)을 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 질환에 대한 임상시험과 문헌이 모두 없고 기전도 추측 수준이어서 L5에 해당합니다. 또한 허가 적응증 본문과 경고·금기 정보가 없어 안전성 1차 검토도 진행할 수 없습니다.

**진행하려면 필요한 것:**
- MFDS 허가사항(PDF)에서 적응증, 경고, 금기 정보 확보
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 상위 예측 질환(고환 스테로이드 생성 결함 등)에 대한 직접적인 임상시험 및 문헌 조사
- 시판 상태(허가 취소 여부) 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „허가된 단일 성분 제제가 있음“ → 허가 자료에 있음 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

