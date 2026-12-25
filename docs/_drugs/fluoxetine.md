---
layout: default
title: Fluoxetine
parent: 모델 예측만 (L5)
nav_order: 360
drugbank_id: DB00472
evidence_level: L5
indication_count: 8
monitor_inn: "Fluoxetine"
predicted_indications: ["paranoid personality disorder", "histrionic personality disorder (disease)", "schizotypal personality disorder", "schizoid personality disorder", "benign paroxysmal torticollis of infancy", "manic bipolar affective disorder", "phobic disorder", "Ohdo syndrome and variants"]
last_modified_at: 2026-11-24
description: "Fluoxetine: 예측 신규 적응증 편집성 인격장애 (paranoid personality disorder) (근거 수준 L5). 기존 적응증: 1. 우울증 이 약의 효과는 DSM-Ⅲ 범주의 우울증과 매우 유사한 것으로 진단 받은 우울증 외래환자의…"
---

# Fluoxetine
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## Fluoxetine: 편집성 인격장애 (paranoid personality disorder)
{: .text-alpha }

## 한 문장 요약

Fluoxetine은 한국에서 단일 성분 제제로 다수 허가되어 시판 중인 약물입니다. 다만 이번 보고서에 사용된 데이터에는 허가 적응증의 본문이 없고 허가사항 PDF 링크만 있습니다.
TxGNN 모델은 **편집성 인격장애(Paranoid Personality Disorder)**에 효과가 있을 수 있다고 예측하며 예측 점수는 매우 높습니다(0.9992).
그러나 이 질환을 직접 다룬 임상시험은 없고, 문헌 7편도 대부분 다른 질환이나 인격장애 전반을 다루므로 **직접적인 근거는 확인되지 않습니다.**

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 우울증 이 약의 효과는 DSM-Ⅲ 범주의 우울증과 매우 유사한 것으로 진단 받은 우울증 외래환자의 치료시 5-6주 이내에 나타났다. 우울증은 보통 일상 기능을 방해하는 정도로 현저한 지속적인 우울상태 또는 불쾌감(최소한 2주간 거의 매일)을 말하며 최소한 다음 8가지 증상 중… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201907013/EE)) |
| 예측 신규 적응증 | 편집성 인격장애 (paranoid personality disorder) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 (이 질환을 직접 연구한 임상시험·문헌 없음) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Fluoxetine 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “PROZAC의 정확한 작용기전은 알려져 있지 않으나, CNS 신경세포의 세로토닌 재흡수 억제와 관련이 있는 것으로 추정된다.” 영어 원문: "Although the exact mechanism of PROZAC is unknown, it is presumed to be linked to its inhibition of CNS neuronal uptake of serotonin." ([DailyMed: Prozac (fluoxetine hydrochloride) prescribing information, Dista Products Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c88f33ed-6dfb-4c5e-bc01-d8e36dd97299), 버전 2026-01-08; 확인일 2026-11-19). 일반적으로 Fluoxetine은 세로토닌 재흡수를 억제하는 약물(SSRI)로 알려져 있습니다. 세로토닌 조절이 충동성, 불안, 동반 우울 증상에 영향을 줄 가능성은 있습니다.

그러나 편집성 인격장애 같은 A군(Cluster A) 인격장애의 핵심 증상이 SSRI의 확립된 치료 표적이라는 근거는 이번 데이터에서 확인되지 않습니다. 수집된 문헌은 대부분 경계성 인격장애, 동반 우울증, 기타 질환을 다루고 있습니다. A군 인격장애 약물치료 리뷰(PMID 29955451)도 Fluoxetine의 편집성 인격장애 효능을 입증하지는 않습니다.

따라서 이 예측은 높은 모델 점수에 비해 기전적·임상적 뒷받침이 부족한 계산 기반 예측으로 보아야 합니다. 이득이 있다 해도 동반 우울증을 통한 간접적인 효과일 가능성이 큽니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [29955451](https://pubmed.ncbi.nlm.nih.gov/29955451/) | 2016 | Review | The Mental Health Clinician | 편집성·분열성·분열형 인격장애를 포함한 A군 인격장애의 약물치료 리뷰. Fluoxetine의 편집성 인격장애 효능을 확립하지는 않음 |
| [36853245](https://pubmed.ncbi.nlm.nih.gov/36853245/) | 2023 | Review | JAMA | 경계성 인격장애 리뷰. 편집성 인격장애와 직접 관련 없음 |
| [12524634](https://pubmed.ncbi.nlm.nih.gov/12524634/) | 2003 | Cohort | Comprehensive Psychiatry | 우울증 환자 183명 대상 Fluoxetine·Nortriptyline 장기 치료 시험 중 경계성 인격장애 하위군 분석. 편집성 인격장애는 대상이 아님 |
| [12214786](https://pubmed.ncbi.nlm.nih.gov/12214786/) | 2002 | Review | Psychological Medicine | 우울증 외래환자에서 Fluoxetine 치료 전후 인격장애 진단 변화 평가. 우울 증상과의 관련성 중심 |
| [21371699](https://pubmed.ncbi.nlm.nih.gov/21371699/) | 2011 | Cohort | Comprehensive Psychiatry | 소아·청소년·성인 발병 우울증의 임상 특성 비교. 직접 관련성 낮음 |
| [17637578](https://pubmed.ncbi.nlm.nih.gov/17637578/) | 2000 | Cohort | CNS Spectrums | Clozapine으로 치료받는 편집형 조현병 환자의 사회불안과 병전 인격장애. 직접 관련성 낮음 |
| [26703328](https://pubmed.ncbi.nlm.nih.gov/26703328/) | 2016 | Review | J Dev Behav Pediatr | 다낭성 난소 증후군과 정신과 진단에 대한 사례 논의. 직접 관련성 낮음 |

<!-- review:begin kr-lt-20261225-fluoxetine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Fluoxetine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02709746](https://clinicaltrials.gov/study/NCT02709746) | Active Reference (Fluoxetine) Fixed-dose Study of Vortioxetine in Paediatric Patients Aged 12 to 17 Years With Major Depressive Disorder (MDD) | Phase 3 | Completed | 784 | KR1035 · UA1037 · KR1032 외 1곳 | 2016-05 – 2019-07-30 |
| [NCT02709655](https://clinicaltrials.gov/study/NCT02709655) | Active Reference (Fluoxetine) Fixed-dose Study of Vortioxetine in Paediatric Participants Aged 7 to 11 Years With Major Depressive Disorder (MDD) | Phase 3 | Completed | 683 | Seoul National University Hospital | 2016-05-18 – 2022-01-21 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-fluoxetine-1 -->

## 한국 시판 정보

허가 건수와 상태는 빠른 개요와 아래 표에 있습니다. 아래는 주요 5건이며 전체 목록은 일부일 수 있습니다. 허가 적응증은 본문 없이 허가사항 PDF 링크만 제공되어 요약할 수 없습니다.

<!-- review:begin kr-lic-20261124c-fluoxetine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “단일 성분 제제 허가가 최소 20건 확인되며, 전부 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-fluoxetine-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201907013 | 유니작캡슐20밀리그램(플루옥세틴염산염) | 회백색의 분말을 충진한 상부 녹색, 하부 미황색의 경질캡슐 | 유니메드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201907013/EE) | 유효 |
| 201500735 | 디프렌캡슐10mg(플루옥세틴염산염) | 흰색 또는 회백색의 분말을 충진한 상하부 녹색의 캡슐 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201500735/EE) | 유효 |
| 201805198 | 플록센캡슐(플루옥세틴염산염) | 회백색의 분말을 충진한 상.하부 미황색의 경질캡슐 | 화일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201805198/EE) | 유효 |
| 199801099 | 푸로세틴캡슐(플루옥세틴염산염) | 백색 ~ 회백색의 분말이 충진된 상부 녹색 하부 미황색의 경질캅셀제 | 안국약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199801099/EE) | 유효 |
| 200700022 | 로랑캡슐10밀리그램(플루옥세틴염산염) | 백색 또는 회백색의 분말을 충진한 상하부 녹색의 캡슐 | (주)서울제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200700022/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-fluoxetine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Fluoxetine의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222903]플루옥세틴염산염 | 20 |
| 업체 | 명문제약(주) | 2 |
| 업체 | 유니메드제약(주) | 1 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | 화일약품(주) | 1 |
| 업체 | 안국약품(주) | 1 |
| 업체 | 그 밖에 14종 | 14 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-fluoxetine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 이 중 확인된 일부 항목은 다음과 같습니다.
  - **Major(중대)**: Bupropion, Lorcaserin, Diethylpropion, Dolasetron, Eliglustat, Palonosetron, Cisapride
  - **Moderate(중등도)**: Famotidine, Loperamide, Morphine, Acetylsalicylic acid(아스피린), Clarithromycin, Chlorpropamide 등

주요 경고와 금기 정보는 이번 데이터에 포함되어 있지 않으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측 점수는 매우 높지만, 편집성 인격장애에서 Fluoxetine을 직접 평가한 임상시험이나 문헌이 없고 기전적 근거도 불충분합니다. 따라서 근거 수준은 L5이며, 현재 단계에서는 추가 개발을 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 허가사항 PDF에서 기존 적응증, 경고, 금기 정보 확보 (현재 안전성 검토를 진행할 수 없는 상태)
- 작용 기전(MOA) 데이터 확보 (DrugBank 조회 등)
- 편집성 인격장애에서 Fluoxetine을 평가한 임상 연구 또는 체계적 문헌고찰 탐색

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Prozac (fluoxetine hydrochloride) prescribing information, Dista Products Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c88f33ed-6dfb-4c5e-bc01-d8e36dd97299) |
| 2026-11-24 | 단일·복합 표기: “단일 성분 제제 허가가 최소 20건 확인되며, 전부 유효 상태입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

