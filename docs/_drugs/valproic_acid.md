---
layout: default
title: Valproic Acid
parent: 모델 예측만 (L5)
nav_order: 776
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Valproic Acid: 예측 신규 적응증 삼차신경 신생물 (Trigeminal Nerve Neoplasm) (근거 수준 L5). 기존 적응증: 뇌전증[결신발작(소발작), 부분발작(초점발작), 정신운동성발작 및 혼합발작]과 뇌전증에 뒤따르는…"
monitor_inn: "VALPROIC ACID"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia"]
---

# Valproic Acid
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

## Valproic Acid: 간질(뇌전증)에서 삼차신경 신생물로
{: .text-alpha }

## 한 문장 요약

Valproic acid(발프로산)는 한국에서 연질캡슐 제제로 허가되어 시판 중인 항경련제입니다. TxGNN 모델은 **삼차신경 신생물(trigeminal nerve neoplasm)**에 효과가 있을 수 있다고 예측했지만(예측 점수 0.9997), 이 질환을 직접 뒷받침하는 임상시험은 **0건**이고 관련성이 있는 문헌도 없습니다. 검색된 **1편**은 Sturge-Weber 증후군 증례 보고였습니다. 근거는 모델 예측 수준에 머뭅니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 뇌전증[결신발작(소발작), 부분발작(초점발작), 정신운동성발작 및 혼합발작]과 뇌전증에 뒤따르는 성격·행동장애의 예방과 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201402359/EE)) |
| 예측 신규 적응증 | 삼차신경 신생물 (Trigeminal Nerve Neoplasm) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 5건) |
| 허가증 수 | 5건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Valproic Acid 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “발프로산은 위장관에서 발프로에이트 이온으로 해리된다. 발프로에이트가 항뇌전증 효과를 나타내는 기전은 확립되지 않았다. 뇌전증에서의 활성은 뇌 내 감마-아미노부티르산(GABA) 농도의 증가와 관련이 있는 것으로 제시되었다.” 영어 원문: "Valproic acid dissociates to the valproate ion in the gastrointestinal tract. The mechanisms by which valproate exerts its antiepileptic effects have not been established. It has been suggested that its activity in epilepsy is related to increased brain concentrations of gamma-aminobutyric acid (GABA)." ([DailyMed: Valproic (valproic acid) prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34a0d45a-4388-7d8b-e063-6394a90a6c3f), 버전 2025-05-23; 확인일 2026-11-19). 알려진 정보에 따르면 valproic acid는 광범위 항경련제이며, 일부 연구에서는 HDAC 억제를 통한 항증식 효과도 이론적으로 거론됩니다. 그러나 삼차신경 종양에 대한 직접 자료는 없습니다.

이번에 수집된 자료를 분석한 결과, 이 예측의 높은 점수는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 **모델 기반 신호**일 가능성이 큽니다. 생물학적 근거를 의미하지는 않습니다. 기존 적응증과 신규 적응증 사이에 신뢰할 만한 기전적 연결고리는 확인되지 않았습니다.

### 참고: 다른 예측 적응증 (보조 정보)

같은 약물에 대해 신경계 질환 중심의 예측이 더 있었으며, 일부는 삼차신경 신생물보다 근거가 낫습니다.

| 순위 | 예측 질환 | 점수 | 근거 수준 | 비고 |
|------|----------|------|----------|------|
| 3 | 삼차신경통 | 0.9983 | L4 | 리뷰에서 2차 선택 항경련제로 언급, valproate 특이 대조시험 없음 |

순위 5(오르가슴 유발 발작), 6(사고 유발 발작), 7(배뇨 유발 발작)은 근거 수준 L5로 모델 예측뿐이며, 검색된 문헌은 질환 특이성이 없었습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | 증례 연구 | Anales espanoles de pediatria | Sturge-Weber 증후군 14례의 임상 특성, 경과, 치료 반응을 검토. 삼차신경 종양과는 다른 신경피부 혈관 질환이라 직접 관련성은 낮음 |

<!-- review:begin kr-lt-20261225-valproic_acid-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Valproic Acid을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01399515](https://clinicaltrials.gov/study/NCT01399515) | Efficacy and Safety of Oral Valproic Acid for Retinitis Pigmentosa | Phase 2 | Completed | 200 | Department of Ophthalmology, Seoul National University Hospital | 2011-03 – 2015-11 |
| [NCT01548066](https://clinicaltrials.gov/study/NCT01548066) | The Efficacy and Safety of Topical Valproic Acid in Preventing Hair Loss | Phase 2 | Completed | 40 | Department of Dermatology, Seoul National University Hospital | 2011-09 – 2012-06 |
| [NCT01073059](https://clinicaltrials.gov/study/NCT01073059) | Pharmacokinetic Interactions in Combination Treatment of Valproic Acid and Ertapenem in Normal Subjects | Phase 1 | Completed | 10 | Chonbuk National University Hospital | 2009-08 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-valproic_acid-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201402359 | 발핀연질캡슐500mg(발프로산)(수출용) | 투명한 유상물질이 충진된 암갈색의 장방형 연질캡슐 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201402359/EE) | 유효 |
| 198900925 | 발핀연질캡슐250mg(발프로산)(수출용) | 무색 내용물이 든 일면:주황색, 일면:흑갈색의 연질캅셀제. | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900925/EE) | 유효 |

위 표는 허가 5건 중 2건입니다.

<!-- licenses:end -->

두 제품 모두 제조사는 명인제약(주)이며, 수출용 허가로 표시되어 있습니다.

<!-- review:begin kr-lf-20261225-valproic_acid-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Valproic Acid의 자료에는 허가 5건이 있고, 그중 4건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M083547]발프로산 | 2 |
| 주성분 (MFDS 원문) | [M070676]발프로산나트륨\|[M083547]발프로산 | 2 |
| 업체 | 명인제약(주) | 2 |
| 업체 | (주)한독 | 2 |
| 제형 구성 | 단일제 | 2 |
| 제형 구성 | 복합제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 4건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-valproic_acid-1 -->

## 안전성 고려사항

- **지식 그래프상 금기 관련 질환**: 이번 데이터에서 확인된 항목으로, 허가 문서가 아니라 TxGNN 지식 그래프의 약물-질환 금기 연결에 근거합니다. 간 질환, 신장 질환, 췌장염, 혈소판감소증 및 기타 혈액 질환, 담낭 질환, 포르피린증(유전성 포함), 요소회로 이상(카르바모일 인산 합성효소 I 결핍증, 시트룰린혈증, 고아르기닌혈증), 인지 장애, 불안·신경증·기분부전 장애 등이 포함됩니다.
- **약물 상호작용**: 조회된 상호작용은 총 100건입니다. 주요 항목은 다음과 같습니다.
  - **Major**: glycerol phenylbutyrate
  - **Moderate**: bupropion, morphine, acetylsalicylic acid(아스피린), clarithromycin, difenoxin, diphenoxylate, activated charcoal, dronabinol, metoclopramide, nabilone
  - **Minor**: cimetidine, 제산제류(수산화알루미늄, 탄산칼슘, 산화마그네슘 등), esomeprazole
- 문헌에서는 carbapenem계 항생제와의 상호작용도 보고되었습니다.

허가사항의 경고 및 금기 원문은 이번 데이터에 포함되지 않았으므로 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
삼차신경 신생물에 대한 임상시험과 직접 관련 문헌이 없고 기전적 연결도 확인되지 않아, 높은 TxGNN 점수는 모델 예측 수준(L5)의 근거에 불과합니다. 같은 약물의 다른 예측 적응증(놀람 뇌전증, 삼차신경통 등)이 상대적으로 근거가 낫습니다.

**진행하려면 필요한 것:**
- 허가사항(MFDS 첨부문서)의 경고·금기 원문 확보. 현재 안전성 심사를 진행할 수 없는 차단 수준의 공백입니다.
- 상세한 작용 기전(MOA) 데이터 확보 (DrugBank 조회)
- 삼차신경 종양에 대한 전임상 또는 기전 연구 (HDAC 억제 등) 탐색
- 근거가 더 나은 대안 적응증(놀람 뇌전증 L3, 삼차신경통 L4 등)의 우선 평가 검토
- 허가 적응증의 구체적 내용 확인 (현재 원문 링크만 제공됨)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Valproic (valproic acid) prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34a0d45a-4388-7d8b-e063-6394a90a6c3f) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 4건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

