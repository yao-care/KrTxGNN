---
layout: default
title: Clomipramine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 260
evidence_level: L5
indication_count: 8
drugbank_id: DB01242
monitor_inn: "Clomipramine"
predicted_indications: ["anxiety disorder", "benign paroxysmal torticollis of infancy", "schizotypal personality disorder", "histrionic personality disorder (disease)", "paranoid personality disorder", "schizoid personality disorder", "agoraphobia", "attention deficit-hyperactivity disorder"]
last_modified_at: 2026-12-19
description: "Clomipramine Hydrochloride: 예측 신규 적응증 불안장애 (anxiety disorder) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Clomipramine Hydrochloride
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

## Clomipramine Hydrochloride: 불안장애 (anxiety disorder)
{: .text-alpha }

## 한 문장 요약

Clomipramine Hydrochloride는 세로토닌 재흡수를 강하게 억제하는 삼환계 약물입니다. TxGNN 모델은 **불안장애(anxiety disorder)**에 효과가 있을 수 있다고 예측하며, 이 예측에는 **8건의 임상시험**과 **20편의 문헌**이 연결되어 있습니다. 다만 이 중 불안장애 자체를 직접 다룬 연구는 확인되지 않았습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900901/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401196/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900993/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306329/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402179/EE);  |
| 예측 신규 적응증 | 불안장애 (anxiety disorder) |
| TxGNN 예측 점수 | 0.9993 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 9건 / 전체 9건) |
| 허가증 수 | 9건 (유효 9건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Clomipramine Hydrochloride 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “클로미프라민(CMI)은 세로토닌성 신경전달에 대한 효과를 통해 강박적 사고 및 강박적 행동에 영향을 미치는 것으로 추정된다. 실제 신경화학적 기전은 알려져 있지 않으나, 세로토닌(5-HT)의 재흡수를 억제하는 CMI의 능력이 중요한 것으로 생각된다.” 영어 원문: "Clomipramine (CMI) is presumed to influence obsessive and compulsive behaviors through its effects on serotonergic neuronal transmission. The actual neurochemical mechanism is unknown, but CMI's capacity to inhibit the reuptake of serotonin (5-HT) is thought to be important." ([DailyMed: Anafranil (clomipramine hydrochloride) prescribing information, SpecGx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4074b555-7635-41a9-809d-fae3b3610059), 버전 2024-11-26; 확인일 2026-12-19). 알려진 정보에 따르면 Clomipramine은 강력한 세로토닌 재흡수 억제제이며, 활성 대사체(desmethylclomipramine)를 통해 노르아드레날린 작용도 나타냅니다. 세로토닌 조절은 강박장애와 공황장애 등 불안 스펙트럼 질환에서 검증된 기전입니다.

수집된 임상시험과 문헌은 대부분 강박장애(OCD)를 다룹니다. OCD는 역사적으로 불안장애와 함께 분류되었지만 DSM-5에서는 별도 범주입니다. 공황장애에 대한 근거는 이를 뒷받침하지만 상대적으로 약합니다. 따라서 이 신호가 실제 재창출이 아니라 이미 허가된 용도를 반영했을 가능성이 있어, 허가 사항과의 대조가 필요합니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00004310](https://clinicaltrials.gov/study/NCT00004310) | Phase 2 | 불명 | 76 | 강박장애에서 정맥 vs 경구 clomipramine 비교. 결과 미확인 |
| [NCT01404871](https://clinicaltrials.gov/study/NCT01404871) | 해당 없음 | 완료 | 26 | 강박장애 약물 반응 예측 연구(clomipramine 또는 escitalopram 배정) |
| [NCT00466609](https://clinicaltrials.gov/study/NCT00466609) | Phase 4 | 완료 | 54 | 1차 치료에 반응 없는 강박장애에서 fluoxetine 병용 전략 비교 |
| [NCT00564564](https://clinicaltrials.gov/study/NCT00564564) | Phase 4 | 완료 | 21 | SSRI 무반응 강박장애에서 quetiapine vs clomipramine 증강 비교 |
| [NCT00074815](https://clinicaltrials.gov/study/NCT00074815) | Phase 3 | 완료 | 124 | 소아 강박장애에서 SRI 부분 반응자에 대한 인지행동치료 병용 |
| [NCT00254735](https://clinicaltrials.gov/study/NCT00254735) | Phase 3 | 완료 | 44 | 중증 강박장애에서 quetiapine 증강(clomipramine은 기저 치료) |
| [NCT02374567](https://clinicaltrials.gov/study/NCT02374567) | Phase 3 | 종료 | 407 | 노인 정신과 환자의 약물 이상반응 모니터링 |
| [NCT05737511](https://clinicaltrials.gov/study/NCT05737511) | Phase 4 | 모집 예정 | 80 | 공황장애에서 hydroxyzine vs 통상 치료 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [38014714](https://pubmed.ncbi.nlm.nih.gov/38014714/) | 2023 | 네트워크 메타분석 | Cochrane Database Syst Rev | 성인 공황장애 약물치료 비교 |
| [40788541](https://pubmed.ncbi.nlm.nih.gov/40788541/) | 2026 | 네트워크 메타분석 | Eur Arch Psychiatry Clin Neurosci | 불안장애 항불안제의 효능과 수용성 비교 |
| [40946318](https://pubmed.ncbi.nlm.nih.gov/40946318/) | 2026 | 체계적 문헌고찰 | Psychother Psychosom | 치료저항성 불안장애의 약물·정신치료·신경자극 치료 |
| [35900217](https://pubmed.ncbi.nlm.nih.gov/35900217/) | 2023 | 가이드라인 | World J Biol Psychiatry | WFSBP 불안·강박·외상후스트레스장애 약물치료 지침 |
| [15625214](https://pubmed.ncbi.nlm.nih.gov/15625214/) | 2005 | RCT | Am J Psychiatry | 강박장애에서 노출·의식방지, clomipramine 및 병용 비교 |
| [11277602](https://pubmed.ncbi.nlm.nih.gov/11277602/) | 2001 | RCT | J Psychopharmacol | 공황장애에서 clomipramine 용량 탐색 및 중단 연구 |
| [22290995](https://pubmed.ncbi.nlm.nih.gov/22290995/) | 1993 | RCT | J Psychopharmacol | 공황장애·광장공포증에서 clomipramine의 정신운동·인지 효과 |
| [3282481](https://pubmed.ncbi.nlm.nih.gov/3282481/) | 1988 | 대조시험 | Arch Gen Psychiatry | 광장공포증 여성에서 clomipramine 8주 위약대조 시험 |
| [36740347](https://pubmed.ncbi.nlm.nih.gov/36740347/) | 2023 | Review | Psychiatr Clin North Am | 강박장애 약물치료에서 SSRI와 clomipramine의 근거 |
| [15450126](https://pubmed.ncbi.nlm.nih.gov/15450126/) | 2005 | 문헌고찰 | Int J Neuropsychopharmacol | 강박장애 근거 기반 약물치료 |

<!-- review:begin kr-lt-20261225-clomipramine_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Clomipramine Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01439984](https://clinicaltrials.gov/study/NCT01439984) | Trial of PED-1 in Male Patients With Premature Ejaculation | Phase 3 | Completed | 159 | Inje University Ilsan Paik Hospital · National Health Insurance Corporation Ilsan Hospital · Uijeongbu St.Marry's Hospital 외 2곳 | 2011-09 – 2012-06 |
| [NCT01203202](https://clinicaltrials.gov/study/NCT01203202) | Phase 2 Trial of PED-1 and PED-2 in Male Patients With Premature Ejaculation | Phase 2 | Completed | 104 | Ewha University Mok-dong Hospital · Seoul St. Marry's Hospital | 2010-09 – 2011-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-clomipramine_hydrochloride-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198900901 | 그로민캡슐10밀리그램(클로미프라민염산염) | 흰색-연한 노란색의 분말이 든 (상)노란색, (하)흰색의 경질캡슐제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900901/EE) | 유효 |
| 198900902 | 그로민캡슐25밀리그램(클로미프라민염산염) | 백색-미황색 분말이 든 (상)녹색, (하)백색의 경질캡슐제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900902/EE) | 유효 |
| 198900993 | 환인염산클로미프라민캡슐25밀리그램 | 미황색 내지 백색의 분말이 든 상:청색, 하:백색의 경질캅셀 | 환인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900993/EE) | 유효 |
| 201306326 | 클로잭정(클로미프라민염산염) | 엷은 주황색의 타원형 필름코팅정 | 진양제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306326/EE) | 유효 |
| 201306327 | 네노마정15밀리그램(클로미프라민염산염) | 엷은 주황색의 타원형 필름코팅정 | (주)휴온스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306327/EE) | 유효 |

위 표는 허가 9건 중 5건입니다.

<!-- licenses:end -->

위 표는 단일제 허가 중 5건만 나열한 것입니다. 이 외에 단일제 1건(클로잭정)과 실데나필 복합제 3건이 허가되어 있습니다.

<!-- review:begin kr-lf-20261225-clomipramine_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Clomipramine Hydrochloride의 자료에는 허가 9건이 있고, 그중 9건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223223]클로미프라민염산염 | 6 |
| 주성분 (MFDS 원문) | [M223223]클로미프라민염산염\|[M252789]실데나필시트르산염 | 3 |
| 업체 | (주)씨티씨바이오 | 3 |
| 업체 | 명인제약(주) | 2 |
| 업체 | (주)동구바이오제약 | 1 |
| 업체 | 환인제약(주) | 1 |
| 업체 | (주)휴온스 | 1 |
| 업체 | 그 밖에 1종 | 1 |
| 제형 구성 | 단일제 | 6 |
| 제형 구성 | 복합제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 9건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-clomipramine_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
수집된 연구는 주로 강박장애와 공황장애·광장공포증에 관한 것이며, 불안장애 자체를 직접 다룬 임상시험이나 문헌은 확인되지 않아 근거 수준은 L5입니다. 또한 허가사항과 작용 기전 데이터가 모두 비어 있어 재창출 여부를 판단하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(적응증, 경고, 금기)을 확보하여 기존 허가 용도와 중복되는지 확인
- DrugBank 등에서 작용 기전 데이터 보완
- 불안장애를 직접 대상으로 한 임상시험 또는 문헌 검토
- 불안장애의 세부 유형(공황장애, 광장공포증 등)별 근거 정리 및 SSRI 대비 내약성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Anafranil (clomipramine hydrochloride) prescribing information, SpecGx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4074b555-7635-41a9-809d-fae3b3610059) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 9건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

