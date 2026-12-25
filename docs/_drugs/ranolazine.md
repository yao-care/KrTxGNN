---
layout: default
title: Ranolazine
parent: 모델 예측만 (L5)
nav_order: 644
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Ranolazine: 예측 신규 적응증 신성 항이뇨호르몬 부적절 분비 증후군 (Nephrogenic Syndrome of Inappropriate Antidiure… (근거 수준 L5). 기존 적응증: 1차 협심증 치료제(예: 베타 차단제 및/또는 칼슘 길항제)로 적절히 조절되지 않거나 내약성이 없는…"
monitor_inn: "RANOLAZINE"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Ranolazine
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## Ranolazine: 허가 적응증에서 신성 항이뇨호르몬 부적절 분비 증후군(NSIAD)으로
{: .text-alpha }

## 한 문장 요약

Ranolazine은 단일 성분 서방정제로, 후기 나트륨 전류(late sodium current)를 억제하는 약물입니다.
TxGNN 모델은 **신성 항이뇨호르몬 부적절 분비 증후군(Nephrogenic Syndrome of Inappropriate Antidiuresis, NSIAD)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험과 문헌은 각각 0건**으로 모델 예측만 존재하는 단계입니다.

<!-- review:begin kr-lic-20261105-ranolazine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Ranolazine은 한국에서 허가된 단일 성분 서방정제로, 후기 나트륨 전류(late sodium current)를 억제하는 약물입니다.” 삭제: 허가가 취소되었거나 허가·시판되지 않는다고 했으나, 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-ranolazine-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1차 협심증 치료제(예: 베타 차단제 및/또는 칼슘 길항제)로 적절히 조절되지 않거나 내약성이 없는 안정형협심증 환자의 증상적 치료를 위한 병용요법 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202001782/EE)) |
| 예측 신규 적응증 | 신성 항이뇨호르몬 부적절 분비 증후군 (Nephrogenic Syndrome of Inappropriate Antidiuresis) |
| TxGNN 예측 점수 | 0.9965 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 미시판 (취소된 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 0건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ranolazine 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “라놀라진의 항협심증 효과의 작용기전은 밝혀지지 않았다. 라놀라진은 심박수 또는 혈압의 감소에 의존하지 않는 항허혈 및 항협심증 효과를 나타낸다. 라놀라진은 최대 운동 시 심근 일의 척도인 심박수-혈압 곱(rate-pressure product)에 영향을 미치지 않는다.” 영어 원문: "The mechanism of action of ranolazine's antianginal effects has not been determined. Ranolazine has anti-ischemic and antianginal effects that do not depend upon reductions in heart rate or blood pressure. It does not affect the rate-pressure product, a measure of myocardial work, at maximal exercise." ([DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e), 버전 2025-01-29; 확인일 2026-11-19). 알려진 정보에 따르면 Ranolazine은 후기 나트륨 전류(INa-late) 억제제이며, hERG 전류와 지방산 산화에도 부분적인 영향을 미칩니다.

NSIAD는 바소프레신 V2 수용체(AVPR2)의 기능획득 돌연변이(R137C/R137L)로 인해 cAMP 경로가 지속적으로 활성화되고, 집합관의 아쿠아포린-2(AQP2)를 통해 수분이 과도하게 재흡수되는 질환입니다. Ranolazine의 나트륨 채널 억제가 V2 수용체 신호전달이나 AQP2 이동과 연결된다고 알려진 기전적 경로는 없습니다.

신세뇨관 이온 수송이나 cAMP 관련 조절을 통한 연관성은 추측 수준이며 전임상 검증이 필요합니다. 이 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 생물학적 근거가 아니라 모델이 관련 질환 사이에서 학습한 유사성을 반영했을 가능성이 있습니다.

<!-- review:begin kr-lic-20261105-ranolazine-2 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “3건 모두 한국메나리니(주)의 유효한 단일 성분 허가입니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-ranolazine-2 -->

<!-- review:begin kr-lt-20261225-ranolazine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ranolazine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02817932](https://clinicaltrials.gov/study/NCT02817932) | A Study of Pharmacokinetics and Safety of Ranolazine PR in Healthy Korean and Caucasian Male Subjects | Phase 1 | Unknown | 120 | Seoul National University Hospital | 2016-03 – 2016-10 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ranolazine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202001782 | 라넥사서방정500밀리그램(라놀라진) | 밝은 주황색의 양면이 볼록한 타원형이며, 한쪽 면에 500가 새겨져 있는… | 한국메나리니(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202001782/EE) | 취하 |
| 202001784 | 라넥사서방정750밀리그램(라놀라진) | 연한 녹색의 양면이 볼록한 타원형이며, 한쪽 면에 750가 새겨져 있는… | 한국메나리니(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202001784/EE) | 취하 |
| 202001783 | 라넥사서방정375밀리그램(라놀라진) | 연한 파랑색의 양면이 볼록한 타원형이며, 한쪽면에 375가 새겨져 있는… | 한국메나리니(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202001783/EE) | 취하 |

<!-- licenses:end -->

## 안전성 고려사항

- **지식 그래프상 금기 질환**: 긴QT증후군, 가족성 긴QT증후군, 토르사드 드 푸앵트, 신장질환, 농뇨관(pyoureter), 간경변. 이는 허가 문구가 아닌 TxGNN 지식 그래프(PrimeKG)의 약물-질환 금기 연결에서 얻은 정보입니다.
- **약물 상호작용**: 총 100건이 확인되었으며, 주요 항목은 다음과 같습니다.
  - **Major**: Aprepitant, Dexamethasone, Clarithromycin, Dolasetron, Eliglustat
  - **Moderate**: Famotidine, Metformin, Loperamide, Bisacodyl, Budesonide, Canagliflozin, Dapagliflozin, Empagliflozin 등
  - **Minor**: Bupropion, Lorcaserin, Cimetidine

NSIAD는 신장 질환과 수분·전해질 균형이 핵심인 질환이므로, 금기 목록에 신장질환과 QT 연장 관련 질환이 포함된 점은 신규 적응증 검토 시 특히 유의해야 합니다. 허가사항의 경고 및 금기 문구는 아직 확인되지 않았으므로 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 매우 높지만(0.9965) 임상시험과 문헌 근거가 전혀 없고, 나트륨 채널 억제와 V2 수용체/AQP2 경로 사이의 기전적 연결도 확립되어 있지 않습니다. 또한 신장질환이 지식 그래프상 금기로 나타나 있어 현 단계에서는 진행을 보류합니다.

**진행하려면 필요한 것:**
- 허가 적응증 및 경고·금기 문구 확인 (MFDS 허가사항 PDF 내려받아 분석)
- 상세한 작용 기전(MOA) 데이터 확보 (DrugBank 조회)
- Ranolazine과 V2 수용체 신호전달/AQP2 이동 간의 연관성을 검증하는 전임상 연구
- 신장 기능 저하 환자 및 QT 연장 위험에 대한 안전성 평가
- 투여 경로 적합성 평가 (현재 미확인)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “한국에서 허가된” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-24 | 삭제: “3건 모두 한국메나리니(주)의 유효한 단일 성분 허가입니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

