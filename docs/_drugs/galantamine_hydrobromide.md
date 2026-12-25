---
layout: default
title: Galantamine Hydrobromide
parent: 모델 예측만 (L5)
nav_order: 445
evidence_level: L5
indication_count: 9
drugbank_id: DB00674
monitor_inn: "Galantamine"
predicted_indications: ["psychogenic movement disorders", "chronic tic disorder", "primary orthostatic tremor", "extrapyramidal and movement disease", "benign shuddering attacks", "tremor-nystagmus-duodenal ulcer syndrome", "lingual-facial-buccal dyskinesia", "benign paroxysmal tonic upgaze of childhood with ataxia", "acute intermittent porphyria"]
last_modified_at: 2026-12-19
description: "Galantamine Hydrobromide: 예측 신규 적응증 심인성 운동장애 (psychogenic movement disorders) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Galantamine Hydrobromide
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

## Galantamine Hydrobromide: 심인성 운동장애 (psychogenic movement disorders)
{: .text-alpha }

## 한 문장 요약

Galantamine Hydrobromide는 아세틸콜린에스테라제 억제 및 니코틴 수용체 조절 작용을 가진 약물입니다.
TxGNN 모델은 **심인성 운동장애(psychogenic movement disorders)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 임상시험은 없고 문헌은 **1편(증례 보고)**뿐입니다. 이 증례 보고는 효능이 아니라 갈란타민이 Pisa 증후군을 유발한 안전성 신호를 다룹니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200904340/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200710849/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201006172/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202104931/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201007257/EE);  |
| 예측 신규 적응증 | 심인성 운동장애 (psychogenic movement disorders) |
| TxGNN 예측 점수 | 0.9990 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 12건 / 전체 12건) |
| 허가증 수 | 12건 (유효 12건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Galantamine Hydrobromide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “알츠하이머병(AD)에서 인지 장애의 병인은 완전히 이해되지 않았으나, 알츠하이머병 환자의 뇌에서 아세틸콜린을 생성하는 뉴런이 변성되는 것으로 보고되었다. 이러한 콜린성 소실의 정도는 인지 장애의 정도 및 아밀로이드 판(알츠하이머병의 신경병리학적 특징)의 밀도와 상관관계가 있는 것으로 나타났다. […] 3차 알칼로이드인 갈란타민은 아세틸콜린에스테라아제의 경쟁적·가역적 억제제이다.” 영어 원문: "Although the etiology of cognitive impairment in Alzheimer's disease (AD) is not fully understood, it has been reported that acetylcholine-producing neurons degenerate in the brains of patients with Alzheimer's disease. The degree of this cholinergic loss has been correlated with degree of cognitive impairment and density of amyloid plaques (a neuropathological hallmark of Alzheimer's disease). […] Galantamine, a tertiary alkaloid, is a competitive and reversible inhibitor of acetylcholinesterase." ([DailyMed: galantamine prescribing information, Slate Run Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56f365e5-0a23-4f69-e054-00144ff8d46c), 버전 2026-12-03; 확인일 2026-12-19). 알려진 정보에 따르면 갈란타민은 콜린성 신경전달을 높이는 약물로, 이론적으로는 기저핵의 도파민-아세틸콜린 균형에 영향을 줄 수 있습니다.

그러나 이 예측을 직접 지지하는 근거는 없습니다. 제시된 유일한 문헌(PMID 18506913)은 갈란타민이 근긴장이상성 운동장애인 Pisa 증후군을 **유발**했고 메만틴을 대안으로 사용했다는 증례입니다. 콜린성 작용이 운동장애를 개선하기보다 악화시킬 수 있다는 점에서, 높은 예측 점수는 임상 자료로 뒷받침되지 않습니다.

이 질환 자체를 직접 다룬 연구가 없으므로 근거 수준은 L5로 판정했습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [18506913](https://pubmed.ncbi.nlm.nih.gov/18506913/) | 2008 | 증례 보고 | International Journal of Geriatric Psychiatry | 갈란타민으로 유발된 Pisa 증후군에서 메만틴을 대안으로 사용. 효능이 아닌 안전성 신호 |

<!-- review:begin kr-lt-20261225-galantamine_hydrobromide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Galantamine Hydrobromide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01677754](https://clinicaltrials.gov/study/NCT01677754) | A Study of RO4602522 in Participants With Moderate Severity Alzheimer Disease on Background Alzheimer Disease Therapy | Phase 2 | Completed | 542 | Dong-A University Hospital · Seoul National University Bundang Hospital · Ajou University Hospital 외 6곳 | 2012-10-24 – 2015-06-12 |
| [NCT01029132](https://clinicaltrials.gov/study/NCT01029132) | Characteristics of Treatment Responders to Galantamine | N/A | Completed | 66 | Samsung Medical Center | 2007-04 – 2009-10 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-galantamine_hydrobromide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200710849 | 타미린서방정24밀리그램(갈란타민브롬화수소산염) | 연한갈색 원형의 필름코팅정 | 현대약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200710849/EE) | 유효 |
| 200810508 | 명인갈란타민서방캡슐8밀리그램(갈란타민브롬화수소산염) | 흰색 내지 거의 흰색의 서방코팅된 펠렛이 들어있는 불투명한 상·하 흰색의… | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200810508/EE) | 유효 |
| 200810509 | 뉴멘타민서방캡슐8밀리그램(갈란타민브롬화수소산염) | 흰색 내지 거의 흰색의 서방코팅된 펠렛이 들어있는 불투명한 상·하 흰색의… | 고려제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200810509/EE) | 유효 |
| 200904340 | 타미린서방정16밀리그램(갈란타민브롬화수소산염) | 분홍색의 원형 필름코팅정 | 현대약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200904340/EE) | 유효 |
| 200904349 | 타미린서방정8밀리그램(갈란타민브롬화수소산염) | 백색 원형의 필름코팅정 | 현대약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200904349/EE) | 유효 |

위 표는 허가 12건 중 5건입니다.

<!-- licenses:end -->

이 외에도 타미린, 뉴멘타민, 명인갈란타민, 레미닐피알 제품의 다른 함량 허가가 있습니다(총 12건).

<!-- review:begin kr-lf-20261225-galantamine_hydrobromide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Galantamine Hydrobromide의 자료에는 허가 12건이 있고, 그중 12건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M243021]갈란타민브롬화수소산염 | 12 |
| 업체 | 현대약품(주) | 3 |
| 업체 | 고려제약(주) | 3 |
| 업체 | 클리니젠코리아(유) | 3 |
| 업체 | 명인제약(주) | 3 |
| 제형 구성 | 단일제 | 12 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 12건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-galantamine_hydrobromide-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

다만 검토된 문헌에서 콜린에스테라제 억제제(갈란타민 포함)가 Pisa 증후군 등 운동장애를 유발할 수 있다는 보고가 있어, 운동장애 관련 적응증을 검토할 때 주의가 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
유일한 문헌은 갈란타민이 운동장애를 유발한 증례로, 효능 근거가 아니라 위해 신호입니다. 임상시험도 없어 예측 점수만으로 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 심인성 운동장애에서 갈란타민의 효능을 직접 평가한 임상 또는 전임상 연구
- 작용 기전 데이터 확보
- 허가사항(경고·금기) 확인 및 운동장애 악화 위험에 대한 안전성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: galantamine prescribing information, Slate Run Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56f365e5-0a23-4f69-e054-00144ff8d46c) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 12건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

