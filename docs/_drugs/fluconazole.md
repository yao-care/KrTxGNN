---
layout: default
title: Fluconazole
parent: 모델 예측만 (L5)
nav_order: 352
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Fluconazole: 예측 신규 적응증 점상 상피성 각결막염 (Punctate Epithelial Keratoconjunctivitis) (근거 수준 L5). 기존 적응증: 허가 적응증 본문은 이번 데이터에 포함되지 않음 (허가사항 참조)"
monitor_inn: "FLUCONAZOLE"
predicted_indications: ["punctate epithelial keratoconjunctivitis"]
---

# Fluconazole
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

## Fluconazole: 진균 감염에서 점상 상피성 각결막염으로
{: .text-alpha }

## 한 문장 요약

Fluconazole은 트리아졸 계열 항진균제로, 한국에서 진균 감염 치료에 사용되고 있습니다.
TxGNN 모델은 **점상 상피성 각결막염(Punctate Epithelial Keratoconjunctivitis)**에 효과가 있을 수 있다고 예측합니다.
다만 이 예측을 지지하는 **임상시험은 0건**, **문헌도 0편**이어서 현재는 모델 예측만 있는 상태입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 허가 적응증 본문은 이번 데이터에 포함되지 않음 (허가사항 참조) |
| 예측 신규 적응증 | 점상 상피성 각결막염 (Punctate Epithelial Keratoconjunctivitis) |
| TxGNN 예측 점수 | 0.9924 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Fluconazole 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “플루코나졸은 진균의 시토크롬 P450 의존성 효소인 라노스테롤 14-α-탈메틸효소의 고도로 선택적인 억제제이다. 이 효소는 라노스테롤을 에르고스테롤로 전환하는 기능을 한다. 그에 따른 정상 스테롤의 소실은 진균 내 14-α-메틸 스테롤의 축적과 상관관계가 있으며, 플루코나졸의 정진균 활성의 원인일 수 있다.” 영어 원문: "Fluconazole is a highly selective inhibitor of fungal cytochrome P450 dependent enzyme lanosterol 14-α-demethylase. This enzyme functions to convert lanosterol to ergosterol. The subsequent loss of normal sterols correlates with the accumulation of 14-α-methyl sterols in fungi and may be responsible for the fungistatic activity of fluconazole." ([DailyMed: Diflucan (fluconazole) prescribing information, Roerig](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f694c617-3383-416c-91b6-b94fda371204), 버전 2026-04-02; 확인일 2026-11-19). 알려진 정보에 따르면 fluconazole은 트리아졸 계열 항진균제로, 진균의 lanosterol 14-alpha-demethylase(CYP51)를 억제해 에르고스테롤 합성을 차단합니다.

점상 상피성 각결막염은 대개 바이러스(예: 아데노바이러스), 안구건조, 약물 독성 등 비진균성 원인과 관련됩니다. 이런 경우 항진균제를 쓸 기전적 근거가 뚜렷하지 않습니다. 진균성 원인이나 이차 감염 성분이 있다면 연결 고리가 될 수 있지만, 이는 추정에 불과합니다.

따라서 높은 예측 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 모델이 관련 질환 사이에서 학습한 유사성을 반영했을 수 있을 뿐 생물학적 근거는 아닙니다. 기전 연관성은 현재 가설 수준입니다.

<!-- review:begin kr-lt-20261225-fluconazole-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Fluconazole을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00496197](https://clinicaltrials.gov/study/NCT00496197) | Study Will Evaluate The Safety And Efficacy Of Anidulafungin In Patients With Candidemia Or Invasive Candidiasis | Phase 4 | Completed | 282 | Pfizer Investigational Site | 2007-07 – 2010-06 |
| [NCT05421858](https://clinicaltrials.gov/study/NCT05421858) | A Phase 3 Efficacy and Safety Study of Fosmanogepix for the Treatment of Adult Participants With Candidemia and/or Invasive Candidiasis. | Phase 3 | Recruiting | 450 | Kyungpook National University Hospital · Severance Hospital, Yonsei University Health System · Samsung Medical Center 외 1곳 | 2024-12-11 – 2028-01-30 |
| [NCT03667690](https://clinicaltrials.gov/study/NCT03667690) | Study of Rezafungin Compared to Caspofungin in Subjects With Candidemia and/or Invasive Candidiasis | Phase 3 | Completed | 199 | Wonju Severance Christian Hospital · Dong-A University Hospital · Severance Hospital, Yonsei University Health System 외 3곳 | 2018-10-07 – 2021-10-07 |
| [NCT01974375](https://clinicaltrials.gov/study/NCT01974375) | Micafungin Versus Fluconazole for Prevention of Invasive Fungal Disease in Living Donor Liver Transplant Recipients | Phase 3 | Unknown | 172 | Asan Medical Center | 2012-08 – 2014-12 |
| [NCT00761267](https://clinicaltrials.gov/study/NCT00761267) | Study To Assess Pharmacokinetics, Safety & Efficacy of Anidulafungin When Treating Children With Invasive Candidiasis | Phase 3 | Completed | 70 | Asan Medical Center · Severance Hospital, Yonsei University Health System · Asan Medical Center, Department of Pharmacy | 2009-02 – 2018-02 |
| [NCT05178862](https://clinicaltrials.gov/study/NCT05178862) | A Phase 3, Randomized, Double-blind Study for Patients With Invasive Candidiasis Treated With IV Echinocandin Followed by Either Oral Ibrexafungerp or… | Phase 3 | Terminated | 68 | Keimyung University - Dongsan Medical Center · CHA Bundang Medical Center, CHA University · Gangnam Severance Hospital 외 2곳 | 2022-08-03 – 2025-12-16 |
| [NCT01683760](https://clinicaltrials.gov/study/NCT01683760) | Pharmacokinetic Study of Fluconazole in Premature Infants | Phase 2 | Completed | 80 | Seoul National University Children's Hospital | 2012-09 – 2014-10 |
| [NCT00964106](https://clinicaltrials.gov/study/NCT00964106) | Validation Study of Multiple Probe Compounds for Drug Interaction Evaluation | Phase 1 | Completed | 87 | GSK Investigational Site | 2009-08-26 – 2011-08-29 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 8건이 확인되었고 그중 8건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-fluconazole-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200400359 | 한올플루코나졸캡슐 | 백색 내지 유백색의 분말을 함유하는 상부-청록색, 하부-미백색의 경질캡슐… | 한올바이오파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400359/EE) | 유효 |
| 201400853 | 플루졸캡슐(플루코나졸) | 흰색의 분말이 든 상부 파란색, 하부 흰색의 경질캡슐제 | 알리코제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201400853/EE) | 유효 |
| 200403937 | 푸졸캡슐(플루코나졸)(수출명:NewfuconacCap.) | 백색분말이 충진된 상부 담청색, 하부 백색의 캡슐제 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200403937/EE) | 유효 |
| 201300893 | 푸로날캡슐(플루코나졸) | 백색 분말이 충진된 상부 청색, 하부 백색의 경질캡슐 | 삼성제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201300893/EE) | 유효 |
| 200202782 | 플로졸캡슐(플루코나졸) | 흰색의 분말이 든 상부 파란색, 하부 흰색의 경질캡슐제 | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200202782/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

허가 건수와 상태는 빠른 개요와 위 표에 있습니다. 위 표는 주요 5건만 나열한 것입니다.

<!-- review:begin kr-lic-20261124c-fluconazole-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “전체 20건이 모두 단일 성분 제제로 유효하며, 취소된 허가는 없습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-fluconazole-1 -->

<!-- review:begin kr-lf-20261225-fluconazole-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Fluconazole의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M084154]플루코나졸 | 20 |
| 업체 | (주)라이트팜텍 | 2 |
| 업체 | 한올바이오파마(주) | 1 |
| 업체 | 알리코제약(주) | 1 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | 삼성제약(주) | 1 |
| 업체 | 그 밖에 14종 | 14 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-fluconazole-1 -->

## 안전성 고려사항

- **지식 그래프상 금기 관련 질환**: QT 연장 증후군, 가족성 QT 연장 증후군, 신장 질환, 요관농양, 간 질환, 담낭 질환 (허가사항 문구가 아니라 지식 그래프의 약물-질환 금기 관계에서 가져온 정보)
- **약물 상호작용**: 총 100건이 확인되었으며, 일부는 다음과 같습니다.
  - **주요(Major)**: Chlorpropamide
  - **중등도(Moderate)**: Famotidine, Rabeprazole, Omeprazole, Dexlansoprazole, Hydrocortisone, Dexamethasone, Betamethasone, Triamcinolone, Budesonide, Loperamide, Aprepitant, Bisacodyl, Saxagliptin
  - **경미(Minor)**: Amphotericin B, Clarithromycin

허가사항의 경고 및 금기 항목은 별도로 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 매우 높지만 임상시험과 문헌이 전혀 없고(근거 수준 L5), 비진균성이 많은 질환 특성상 기전적 근거도 약합니다. 현재 단계에서 진행을 권장하기 어렵습니다.

**진행하려면 필요한 것:**
- 점상 상피성 각결막염에서 진균 원인이나 이차 진균 감염이 관여하는지 확인하는 기전 및 문헌 검토
- 작용 기전(MOA) 데이터 보완
- 허가사항의 경고·금기 및 허가 적응증 확인
- 안과 투여 경로(국소 점안 등) 적합성 평가. 현재 한국 허가 제형은 경구 캡슐·정제가 대부분이며 주사제, 건조시럽, 크림도 있습니다.
- 관련 임상시험이나 전임상 연구 근거 확보

<!-- review:begin kr-lic-20261201f-fluconazole-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “현재 한국 허가 제형은 경구 캡슐과 정제뿐입니다.” 정정: 원래 문장은 일부 허가 품목만 보고 제형을 단정하거나 일부 제형만 적었습니다. 같은 성분의 허가 품목 전체(원래 수집 규칙으로 집계된 품목; 식품의약품안전처 품목허가 상세 자료 2026-03과 현행 nedrug 허가 목록)의 제형으로 확인해 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201f-fluconazole-1 -->

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Diflucan (fluconazole) prescribing information, Roerig](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f694c617-3383-416c-91b6-b94fda371204) |
| 2026-11-24 | 단일·복합 표기: “전체 20건이 모두 단일 성분 제제로 유효하며, 취소된 허가는 없습니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | 제형: 경구 외에 주사제·건조시럽·크림 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 8건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

