---
layout: default
title: Risperidone
parent: 모델 예측만 (L5)
nav_order: 659
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-25
monitor_inn: "RISPERIDONE"
predicted_indications: ["gaze palsy, familial horizontal, with progressive scoliosis", "amelocerebrohypohidrotic syndrome", "Phelan-McDermid syndrome", "trichotillomania"]
description: "Risperidone: 예측 신규 적응증 가족성 수평 시선마비 및 진행성 척추측만증 (gaze palsy, familial horizontal, with progressive scoliosis) (근거 수준 L5). 기존 적응증: 1. 조현병 2. 중등도에서 중증인 알츠하이머형 치매 환자의 초조, 공격성 또는 정신병 증상의…"
---

# Risperidone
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

## Risperidone: 가족성 수평 시선마비 및 진행성 척추측만증 (gaze palsy, familial horizontal, with progressive scoliosis)
{: .text-alpha }

## 한 문장 요약

Risperidone은 도파민 D2/세로토닌 5-HT2A 수용체 길항제 계열의 비정형 항정신병약으로, 한국에서는 정신질환 치료제로 허가·시판되고 있습니다.
TxGNN 모델은 **가족성 수평 시선마비 및 진행성 척추측만증(gaze palsy, familial horizontal, with progressive scoliosis)**에 효과가 있을 수 있다고 예측하며, 예측 점수는 높지만 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다.
이 예측은 모델 점수에만 근거하고 있어 현재로서는 실제 근거가 없는 가설 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 조현병 2. 중등도에서 중증인 알츠하이머형 치매 환자의 초조, 공격성 또는 정신병 증상의 단기치료(6주까지) 3. 양극성장애과 관련된 조증삽화의 치료를 위한 기분안정제의 부가요법 4. 파괴적 행동 (공격성, 충동성 및 자해적 행동)이 두드러지는 정신지체 또는 평균 이하의 지적… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201701456/EE)) |
| 예측 신규 적응증 | 가족성 수평 시선마비 및 진행성 척추측만증 (gaze palsy, familial horizontal, with progressive scoliosis) |
| TxGNN 예측 점수 | 0.9976 |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Risperidone 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “조현병에서 리스페리돈의 작용기전은 명확하지 않다. 조현병에서 이 약물의 치료 활성은 도파민 2형(D 2 ) 및 세로토닌 2형(5HT 2 ) 수용체 길항작용의 조합을 통해 매개될 수 있다.” 영어 원문: "The mechanism of action of risperidone in schizophrenia is unclear. The drug's therapeutic activity in schizophrenia could be mediated through a combination of dopamine Type 2 (D 2 ) and serotonin Type 2 (5HT 2 ) receptor antagonism." ([DailyMed: Risperdal (risperidone) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e117c7e-02fc-4343-92a1-230061dfc5e0), 버전 2026-10-23; 확인일 2026-11-19). Risperidone은 D2/5-HT2A 길항 작용을 가진 항정신병약으로 알려져 있습니다.

예측된 질환은 ROBO3 관련 희귀 유전질환으로, 축삭 유도와 뇌간 발달의 이상이 원인입니다. Risperidone의 수용체 길항 작용과 이 병리 사이에서는 개연성 있는 기전적 연결고리를 찾지 못했습니다. 높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영한 것일 수 있으며, 생물학적 근거가 아니므로 약리학적·임상적 타당성을 입증하지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 다른 예측 적응증 참고

이 약물에는 다른 예측 적응증도 있으며, 근거 수준은 질환마다 크게 다릅니다.

| 순위 | 예측 적응증 | TxGNN 점수 | 근거 수준 | 권장 결정 | 비고 |
|------|-----------|-----------|---------|---------|------|
| 3 | 아멜로세레브로저한성 증후군 | 0.9969 | L5 | Hold | 기전 근거 및 연구 없음 |
| 4 | Phelan-McDermid 증후군 | 0.9959 | L4 | Research Question | 리뷰 1편, 제브라피시 연구 1편. 인체 시험 없음 |
| 5 | 발모벽 (trichotillomania) | 0.9951 | L4 | Research Question | 증례 보고·증례 시리즈 중심. 대조 시험 없음 |

이 보고서가 다루는 1순위 질환과는 별개의 평가 대상입니다.

<!-- review:begin kr-lt-20261225-risperidone-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Risperidone을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00304616](https://clinicaltrials.gov/study/NCT00304616) | SWitching to Abilify Trial (SWAT) | Phase 4 | Completed | 500 | Asan Medical Center | 2004-10 – 2007-10 |
| [NCT00946985](https://clinicaltrials.gov/study/NCT00946985) | 28-30 Month Study Comparing Paliperidone Palmitate With Oral Risperidone for Treating Adults Diagnosed With Schizophrenia Within the Past 5 Years | Phase 4 | Terminated | 163 | Gwangju · Gyeonggi-do · Jeonju 외 1곳 | 2009-06 – 2010-03 |
| [NCT00498004](https://clinicaltrials.gov/study/NCT00498004) | Quality of Life (QOL) in Female Patient With Schizophrenia | Phase 4 | Terminated | 100 | Busan Paik Hospital | 2007-08 – 2008-09 |
| [NCT00992407](https://clinicaltrials.gov/study/NCT00992407) | An Efficacy and Safety Study of Long Acting Injectable Risperidone and Oral Risperidone in Participants With Schizophrenia or Schizoaffective Disorder | Phase 4 | Completed | 75 | Ansan | 2007-12 – 2010-12 |
| [NCT00827840](https://clinicaltrials.gov/study/NCT00827840) | Paliperidone Extended-Release (ER) Versus Risperidone for Neurocognitive Function in Patients With Schizophrenia | Phase 4 | Completed | 58 | Dept. of Psychiatry, Chonnam National Univeristy Hospital | 2008-11 – 2011-02 |
| [NCT00269919](https://clinicaltrials.gov/study/NCT00269919) | An Efficacy and Safety Study of Long-Term Risperidone Microspheres in Participants With Schizophrenia | Phase 4 | Completed | 40 | Seoul | 2005-08 – 2008-08 |
| [NCT01284959](https://clinicaltrials.gov/study/NCT01284959) | Different Safety Profile of Risperidone and Paliperidone Extended-release | Phase 4 | Completed | 34 | Chonbuk national university hospital | 2010-06 – 2010-12 |
| [NCT01592201](https://clinicaltrials.gov/study/NCT01592201) | A Comparative Study of Patient Satisfaction Between Continued Administration of Previous Antipsychotics Versus Switched Administration to Paliperidone… | Phase 4 | Terminated | 13 | Busan · Cheonan · Chuncheon 외 6곳 | 2012-07 – 2013-06 |
| [NCT01129674](https://clinicaltrials.gov/study/NCT01129674) | A Long-Term, Open-Label, Study on Schizophrenia | Phase 2/3 | Terminated | 560 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-06 – 2012-10 |
| [NCT01625000](https://clinicaltrials.gov/study/NCT01625000) | Safety and Efficacy of MP-214 in Patients With Schizophrenia | Phase 2/3 | Completed | 512 | Seoul | 2012-05 – 2015-10 |
| [NCT00711269](https://clinicaltrials.gov/study/NCT00711269) | Study of SM-13496 (Lurasidone HCl) in Patients With Schizophrenia | Phase 3 | Completed | 460 | Korea: 14 sites | 2008-06-27 – 2010-04-27 |
| [NCT01626872](https://clinicaltrials.gov/study/NCT01626872) | Long-Term Study of MP-214 in Patients With Schizophrenia | Phase 2/3 | Completed | 254 | Seoul | 2012-09 – 2016-10 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 13건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-risperidone-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201701456 | 리스펜오디정1밀리그램(리스페리돈) | 흰색의 원형 구강붕해정 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201701456/EE) | 유효 |
| 200400317 | 리스프리정2밀리그램(리스페리돈) | 장방형의 연한 오렌지색 필름코팅정제 | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400317/EE) | 취하 |
| 201707618 | 리스달정2밀리그램(리스페리돈) | 장방형의 연한 오렌지색 필름코팅정제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201707618/EE) | 유효 |
| 202102658 | 리스페달정0.5밀리그램(리스페리돈) | 갈적색의 장방형 필름코팅정제 | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202102658/EE) | 유효 |
| 202502344 | 유제디원엠주50밀리그램(리스페리돈) | 냉장 조건에서 흰색 내지 밝은 회색의 불투명한 고체이며, 실온에서 흰색… | (주)한독테바 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502344/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

허가 중 5건만 표시했습니다(허가 건수와 상태는 빠른 개요 참조). 허가 적응증 본문은 이번 데이터에 텍스트로 수록되어 있지 않고 허가사항 PDF 링크로만 제공됩니다.

<!-- review:begin kr-lic-20261125c-risperidone-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “전체 20건 중 5건만 표시했습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-risperidone-1 -->

<!-- review:begin kr-lf-20261225-risperidone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Risperidone의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M086310]리스페리돈 | 19 |
| 업체 | 명인제약(주) | 5 |
| 업체 | 한림제약(주) | 2 |
| 업체 | (주)한독테바 | 2 |
| 업체 | 제일약품(주) | 2 |
| 업체 | (주)제뉴파마 | 2 |
| 업체 | 그 밖에 6종 | 6 |
| 제형 구성 | 단일제 | 19 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-risperidone-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 본문은 이번 데이터에 포함되지 않았으므로 허가사항을 참조하세요.

- **지식 그래프 기반 금기 질환 (허가 문구가 아님)**: 기립성 저혈압, 다계통 위축증, 간부전·간질환, 간질, 당뇨병·고혈당·당뇨병성 케톤산증, 호중구감소증·무과립구증, 고지혈증, 비만, 뇌졸중·뇌혈관 질환, 심근경색, 심장 전도 질환 등 30개 질환이 연결되어 있습니다. 실제 금기 여부는 허가사항으로 확인해야 합니다.
- **약물 상호작용**: 총 100건이 조회되었습니다. 이 중 **주요(Major) 상호작용**으로 확인된 약물은 Bupropion, Morphine입니다. 중등도(Moderate) 상호작용에는 Metformin, Epinephrine, Hydrocortisone, Atropine, Canagliflozin, Alogliptin 등이 있습니다. 경미(Minor) 상호작용에는 Ranitidine이 있습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 임상시험과 문헌이 전혀 없고, 질환의 병리(ROBO3 관련 축삭 유도 이상)와 risperidone의 약리 작용 사이에서 기전적 연결고리도 찾지 못했습니다. 모델 예측만으로는 진행 근거가 되지 않습니다.

**진행하려면 필요한 것:**
- 허가사항 PDF에서 경고·금기·적응증 본문 확보 (현재 안전성 1차 검토의 차단 요소)
- 상세한 작용 기전(MOA) 데이터 확보
- 이 질환과 risperidone을 연결하는 전임상·기전 연구 또는 증례 근거

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Risperdal (risperidone) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e117c7e-02fc-4343-92a1-230061dfc5e0) |
| 2026-11-25 | 허가 건수: “전체 20건 중 5건만 표시했습니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

