---
layout: default
title: Brivaracetam
parent: 모델 예측만 (L5)
nav_order: 157
evidence_level: L5
indication_count: 1
monitor_inn: "BRIVARACETAM"
predicted_indications: ["beta-ketothiolase deficiency"]
last_modified_at: 2026-11-24
description: "Brivaracetam: 예측 신규 적응증 베타-케토티올라제 결핍증 (beta-ketothiolase deficiency) (근거 수준 L5). 기존 적응증: 16세 이상의 뇌전증 환자에서 2차성 전신발작을 동반하거나 동반하지 않는 부분 발작치료의 부가요법"
---

# Brivaracetam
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

## Brivaracetam: 항간질 약물(SV2A 조절제) → 베타-케토티올라제 결핍증 (beta-ketothiolase deficiency)
{: .text-alpha }

## 한 문장 요약

Brivaracetam은 시냅스 소포 단백질 SV2A에 작용하는 계열의 항경련제입니다.
TxGNN 모델은 **베타-케토티올라제 결핍증(beta-ketothiolase deficiency)**에 효과가 있을 수 있다고 예측하지만, 현재 이 방향을 지지하는 **임상시험은 0건, 문헌도 0편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 16세 이상의 뇌전증 환자에서 2차성 전신발작을 동반하거나 동반하지 않는 부분 발작치료의 부가요법 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502767/EE)) |
| 예측 신규 적응증 | 베타-케토티올라제 결핍증 (beta-ketothiolase deficiency) |
| TxGNN 예측 점수 | 0.9914 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 16건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Brivaracetam 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “BRIVIACT가 항경련 활성을 나타내는 정확한 기전은 알려져 있지 않다. 브리바라세탐은 뇌의 시냅스 소포 단백질 2A(SV2A)에 대해 높고 선택적인 친화성을 나타내며, 이것이 항경련 효과에 기여할 수 있다.” 영어 원문: "The precise mechanism by which BRIVIACT exerts its anticonvulsant activity is not known. Brivaracetam displays a high and selective affinity for synaptic vesicle protein 2A (SV2A) in the brain, which may contribute to the anticonvulsant effect." ([DailyMed: Briviact (brivaracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cf2f439-0e97-443e-8e33-25ecef616f6c), 버전 2026-11-05; 확인일 2026-11-19). 작용 기전은 출처와 함께 위에 인용되어 있습니다 ([DailyMed](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cf2f439-0e97-443e-8e33-25ecef616f6c)).

베타-케토티올라제 결핍증은 케톤체 및 이소류신 대사에 관여하는 유전성 대사 질환입니다. SV2A 조절과의 뚜렷한 기전적 연결고리는 확인되지 않으며, 높은 예측 점수는 모델 구조에서 비롯된 인공적 결과일 가능성이 큽니다. 기존 약물과의 유사성 분석 역시 아직 수행되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-brivaracetam-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Brivaracetam을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00175916](https://clinicaltrials.gov/study/NCT00175916) | Follow-up Trial to Evaluate Long-term Safety and Efficacy of Brivaracetam in Subjects Suffering From Epilepsy | Phase 3 | Completed | 853 | 655 · 652 · 653 외 2곳 | 2005-09 – 2019-05 |
| [NCT01261325](https://clinicaltrials.gov/study/NCT01261325) | Brivaracetam Efficacy and Safety Study in Subjects With Partial Onset Seizures | Phase 3 | Completed | 768 | 753 · 752 · 750 외 2곳 | 2010-12 – 2014-05 |
| [NCT01339559](https://clinicaltrials.gov/study/NCT01339559) | Brivaracetam Safety and Efficacy Follow-up Study in Subjects With Epilepsy | Phase 3 | Completed | 767 | 753 · 750 · 751 외 1곳 | 2011-05-11 – 2019-04-18 |
| [NCT00504881](https://clinicaltrials.gov/study/NCT00504881) | Brivaracetam as add-on Treatment in Adolescents and Adults Suffering From Epilepsy | Phase 3 | Completed | 480 | Gwangju · Seoul | 2007-10 – 2008-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 4건이 확인되었고 그중 4건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-brivaracetam-1 -->

## 한국 시판 정보

허가 건수와 상태는 빠른 개요에 있으며, 아래는 주요 5건입니다. 허가 적응증은 PDF 링크로만 제공되어 본문을 확인할 수 없습니다. 목록은 일부일 수 있습니다.

<!-- review:begin kr-lic-20261124c-brivaracetam-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “총 20건의 단일 성분 허가가 유효 상태로 기록되어 있으며, 아래는 주요 5건입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-brivaracetam-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201901308 | 브리비액트정25밀리그램(브리바라세탐) | 회색의 타원형 필름코팅정 | 한국유씨비제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201901308/EE) | 행정(취소) |
| 201901306 | 브리비액트액(브리바라세탐) | 갈색유리병에 든 약간의 점성이 있는 무색투명한 또는 노란빛을 띄는 액제 | 한국유씨비제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201901306/EE) | 행정(취소) |
| 201901309 | 브리비액트정50밀리그램(브리바라세탐) | 노란색의 타원형 필름코팅정 | 한국유씨비제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201901309/EE) | 행정(취소) |
| 201901307 | 브리비액트정10밀리그램(브리바라세탐) | 흰색 혹은 유백색의 원형 필름코팅정 | 한국유씨비제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201901307/EE) | 행정(취소) |
| 202502491 | 브리바정10밀리그램(브리바라세탐) | 흰색 혹은 유백색의 원형 필름코팅정 | 환인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502491/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-brivaracetam-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Brivaracetam의 자료에는 허가 20건이 있고, 그중 16건이 유효하며 4건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M267686]브리바라세탐 | 16 |
| 업체 | 명인제약(주) | 3 |
| 업체 | 환인제약(주) | 3 |
| 업체 | (주)종근당 | 3 |
| 업체 | 삼진제약(주) | 3 |
| 업체 | 부광약품(주) | 2 |
| 업체 | 그 밖에 2종 | 2 |
| 제형 구성 | 단일제 | 16 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 16건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-brivaracetam-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 69건의 상호작용이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - 중등도: morphine, opium, dronabinol, nabilone, metoclopramide, promethazine, ethanol, diphenoxylate, difenoxin, sibutramine, clopidogrel
  - 경미: omeprazole, esomeprazole, lansoprazole, pantoprazole, dexlansoprazole, chlorpropamide, tolbutamide, cilostazol

경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
지지하는 임상시험과 문헌이 전혀 없고(근거 수준 L5), 기전적 연결고리도 불분명하여 높은 예측 점수만으로는 진행 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 적응증)의 확보 및 분석
- 상세한 약물 작용 기전(MOA) 데이터
- 베타-케토티올라제 결핍증과 SV2A 조절 사이의 기전적 타당성에 대한 전임상 근거
- 해당 질환을 직접 다룬 임상시험 또는 문헌 근거

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Briviact (brivaracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cf2f439-0e97-443e-8e33-25ecef616f6c) |
| 2026-11-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [DailyMed: Briviact (brivaracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cf2f439-0e97-443e-8e33-25ecef616f6c) |
| 2026-11-24 | 단일·복합 표기: “총 20건의 단일 성분 허가가 유효 상태로 기록되어 있으며, 아래는 주요…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 16건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 4건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

