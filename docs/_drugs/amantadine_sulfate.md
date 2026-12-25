---
layout: default
title: Amantadine Sulfate
parent: 모델 예측만 (L5)
nav_order: 52
evidence_level: L5
indication_count: 4
drugbank_id: DB00915
monitor_inn: "Amantadine"
predicted_indications: ["Rasmussen subacute encephalitis", "transaldolase deficiency", "myelitis", "PLA2G6-associated neurodegeneration"]
last_modified_at: 2026-11-24
description: "Amantadine Sulfate: 예측 신규 적응증 라스무센 아급성 뇌염 (Rasmussen subacute encephalitis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Amantadine Sulfate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Amantadine Sulfate: 라스무센 아급성 뇌염 (Rasmussen subacute encephalitis)
{: .text-alpha }

## 한 문장 요약

아만타딘황산염(Amantadine Sulfate)은 한국에서 단일 성분 제제로 허가되어 시판 중인 약물입니다.
TxGNN 모델은 **라스무센 아급성 뇌염(Rasmussen subacute encephalitis)**에 효과가 있을 수 있다고 예측합니다.
다만 이 질환을 직접 다룬 임상시험과 문헌은 **0건**이어서, 현재는 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200510972/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198701132/EE) |
| 예측 신규 적응증 | 라스무센 아급성 뇌염 (Rasmussen subacute encephalitis) |
| TxGNN 예측 점수 | 0.9948 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 3건) |
| 허가증 수 | 3건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Amantadine Sulfate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “파킨슨병 환자의 이상운동증 치료에서, 또는 '오프(off)' 삽화를 경험하는 파킨슨병 환자에서 레보도파/카르비도파의 보조요법으로서 아만타딘이 효능을 나타내는 기전은 알려져 있지 않다. 아만타딘은 NMDA 수용체의 약한 비경쟁적 길항제이다.” 영어 원문: "The mechanism by which amantadine exerts efficacy in the treatment of dyskinesia in patients with Parkinson's disease or as adjunctive treatment to levodopa/carbidopa in patients with Parkinson's disease experiencing 'off' episodes is unknown. Amantadine is a weak uncompetitive antagonist of the NMDA receptor." ([DailyMed: Gocovri (amantadine) prescribing information, Adamas Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82ff865f-78f3-4c94-b6a9-727a54944b28), 버전 2026-10-05; 확인일 2026-11-19).

다만 아만타딘이 NMDA 수용체 길항 작용을 가진다는 점에서 가설을 세워 볼 수 있습니다. 이 작용은 면역 매개성 뇌염과 간질성 뇌병증에서 글루타메이트 매개 흥분독성을 줄일 수 있다는 추론입니다. 그러나 이 가설을 뒷받침하는 임상시험이나 문헌은 이번에 수집된 자료에 없습니다.

따라서 이 예측은 모델 점수에만 근거한 탐색적 가설이며, 기존 약물과 이 질환의 연관성도 아직 검토되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-amantadine_sulfate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Amantadine Sulfate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01313845](https://clinicaltrials.gov/study/NCT01313845) | Effect of Intravenous Amantadine on Gait Freezing in Parkinson's Disease | Phase 4 | Completed | 46 | Seoul National University Bundang Hospital · Hanyang University Medical Center · Samsung Medical Center 외 1곳 | 2011-02 – 2012-06 |
| [NCT01313819](https://clinicaltrials.gov/study/NCT01313819) | The Effect of IV Amantadine on Freezing of Gait (FOG) Resistant to Dopaminergic Therapy | Phase 4 | Unknown | 20 | Seoul National University Hospital | 2011-04 – 2011-12 |
| [NCT00401973](https://clinicaltrials.gov/study/NCT00401973) | Assessment of Safety and Efficacy of Therapy for the Prevention of Weight Gain Associated With Olanzapine | Phase 3 | Completed | 199 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2006-11 – 2008-09 |
| [NCT04260581](https://clinicaltrials.gov/study/NCT04260581) | Is Long-term Use of Amantadine Effective in PD? | N/A | Unknown | 32 | Seoul National University Hospital | 2020-03-01 – 2021-02-28 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 4건이 확인되었고 그중 4건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-amantadine_sulfate-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200510972 | 피케이멜즈인퓨전주(아만타딘황산염) | 무색 투명한 폴리에칠렌 플라스틱용기에 든 무색 투명한 수액용 주사제 | 한화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200510972/EE) | 유효 |
| 198701132 | 피케이멜즈정(아만타딘황산염) | 흰색의 필름코팅 원형정제 | 한화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198701132/EE) | 유효 |
| 200704626 | 아만타정(아만타딘황산염) | 주황색의 장방형 필름코팅정제 | 고려제약(주) | — | 취하 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-amantadine_sulfate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Amantadine Sulfate의 자료에는 허가 3건이 있고, 그중 2건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M258880]아만타딘황산염 | 2 |
| 업체 | 한화제약(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-amantadine_sulfate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
라스무센 아급성 뇌염을 직접 다룬 임상시험과 문헌이 없고, 근거 수준은 L5(모델 예측만 있음)입니다. 작용 기전 및 안전성 데이터도 확보되지 않아 현재로서는 진행을 권고하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고 및 금기 정보 확보
- 아만타딘의 작용 기전 데이터 확보
- 라스무센 아급성 뇌염에서의 아만타딘 관련 전임상 연구, 증례 보고, 임상시험 탐색
- NMDA 수용체 길항을 통한 가설을 검증할 수 있는 기전 연구
- 주사제와 경구제 중 어떤 제형이 적합한지에 대한 투여 경로 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-05 | 삭제: “현재 한국 내 허가 기록이 없는 약물로” | 보고서가 다시 생성되어 이 문장이 없음(2026-11-16: 2026년 11월 16일 보고서가 새 예측(DrugBank ID로 찾은 TxGNN 예측)으로 다시 생성되어 이 문장이 더 이상 없음; 원래: 정정) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-05 | 삭제: “현재 AMANTADINE SULFATE의 한국 허가 기록이 없습니다 (총 0건)” | 보고서가 다시 생성되어 이 문장이 없음(2026-11-16: 2026년 11월 16일 보고서가 새 예측(DrugBank ID로 찾은 TxGNN 예측)으로 다시 생성되어 이 문장이 더 이상 없음; 원래: 정정) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Gocovri (amantadine) prescribing information, Adamas Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82ff865f-78f3-4c94-b6a9-727a54944b28) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 4건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

