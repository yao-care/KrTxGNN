---
layout: default
title: Vancomycin Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 961
evidence_level: L5
indication_count: 10
drugbank_id: DB00512
monitor_inn: "Vancomycin"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "congenital analbuminemia", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "typhoid fever", "blood group incompatibility", "streptococcal pneumonia", "premalignant hematological system disease"]
last_modified_at: 2026-12-19
description: "Vancomycin Hydrochloride: 예측 신규 적응증 미만성 피부경화증 (diffuse scleroderma) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Vancomycin Hydrochloride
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

## Vancomycin Hydrochloride: 미만성 피부경화증 (diffuse scleroderma)
{: .text-alpha }

## 한 문장 요약

Vancomycin Hydrochloride는 세균 세포벽 합성을 억제하는 글리코펩타이드계 항생제입니다.
TxGNN 모델은 **미만성 피부경화증(diffuse scleroderma)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험은 없으며 관련 문헌도 직접적인 근거로 보기 어렵습니다.
따라서 이 예측은 현재 모델 예측 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199801540/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200101410/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199800357/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202106709/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606769/EE);  |
| 예측 신규 적응증 | 미만성 피부경화증 (diffuse scleroderma) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 17건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Vancomycin Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “반코마이신은 항균제이다. […] 반코마이신의 살균 작용은 주로 세포벽 생합성의 저해에 의한 것이다. 또한, 반코마이신은 세균 세포막 투과성 및 RNA 합성을 변화시킨다.” 영어 원문: "Vancomycin is an antibacterial drug. […] The bactericidal action of vancomycin results primarily from inhibition of cell-wall biosynthesis. In addition, vancomycin alters bacterial-cell-membrane permeability and RNA synthesis." ([DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560), 버전 2026-08-19; 확인일 2026-12-19). 알려진 정보에 따르면 Vancomycin은 그람양성균의 세포벽 합성을 억제하는 항생제입니다.

미만성 피부경화증은 자가면역성 섬유화 질환으로, 세균 감염과는 병태생리가 다릅니다. 항균 기전과 이 질환을 연결할 만한 생물학적 근거는 확인되지 않았습니다. 0.9992라는 높은 점수는 모델 예측값일 뿐이며, 임상 또는 기전 자료로 뒷받침되지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [31541072](https://pubmed.ncbi.nlm.nih.gov/31541072/) | 2019 | 증례 보고 | The American Journal of Case Reports | 패혈증과 호산구증가를 동반한 미만성 박탈성 발진(홍피증 의심) 증례이며, 피부경화증에 대한 vancomycin 효능 근거는 아님 |

<!-- review:begin kr-lt-20261225-vancomycin_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Vancomycin Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00084266](https://clinicaltrials.gov/study/NCT00084266) | Nosocomial Pneumonia With Suspected Or Proven Methicillin-Resistant Staphylococcus Aureus (MRSA) | Phase 4 | Completed | 1225 | Pfizer Investigational Site | 2004-10 – 2010-03 |
| [NCT01984684](https://clinicaltrials.gov/study/NCT01984684) | Delafloxacin vs Vancomycin and Aztreonam for the Treatment of Acute Bacterial Skin and Skin Structure Infections | Phase 3 | Completed | 850 | Melinta 303 Study Site | 2014-05 – 2016-01 |
| [NCT01499277](https://clinicaltrials.gov/study/NCT01499277) | Evaluation of Ceftaroline Fosamil Versus Vancomycin Plus Aztreonam in the Treatment of Patients With Skin Infections | Phase 3 | Completed | 802 | Research Site | 2012-05 – 2015-01 |
| [NCT03595553](https://clinicaltrials.gov/study/NCT03595553) | Comparison of Ridinilazole Versus Vancomycin Treatment for Clostridium Difficile Infection | Phase 3 | Completed | 759 | Hallym University Chuncheon Sacred Heart Hospital · Wonju Severance Christian Hospital · Korea University Ansan Hospital 외 12곳 | 2019-01-28 – 2021-11-17 |
| [NCT01431339](https://clinicaltrials.gov/study/NCT01431339) | Efficacy and Safety of Dalbavancin for the Treatment of Acute Bacterial Skin and Skin Structure Infections | Phase 3 | Completed | 739 | Durata Clinical Site · Durata Study Site | 2011-07 – 2012-12 |
| [NCT05225558](https://clinicaltrials.gov/study/NCT05225558) | A Phase 2a Study, Effect of Vancomycin With vs Without Delpazolid (LCB01-0371) in Patients With MRSA Bacteremia | Phase 2 | Terminated | 40 | Chosun University Hospital · Chonnam National University Hospital · Seoul National University Bundang Hospital 외 3곳 | 2022-04-26 – 2024-03-18 |
| [NCT01925066](https://clinicaltrials.gov/study/NCT01925066) | Aerosolized Vancomycin in Methicillin-Resistant Staphylococcus Aureus Pneumonia Under Mechanical Ventilation | Phase 2 | Completed | 20 | Seoul National University Bundang Hospital | 2013-08 – 2017-12 |
| [NCT01623817](https://clinicaltrials.gov/study/NCT01623817) | Effectiveness of Vancomycin Loading Therapy | N/A | Completed | 20 | Samsung Medical Center | 2012-06 – 2012-12 |
| [NCT03809260](https://clinicaltrials.gov/study/NCT03809260) | A Clinical Trial for Analysis of Intestinal Microbiome Affecting PK, PD, and Safety of Metformin | N/A | Completed | 20 | SNUBH Clinical trial centor | 2018-12-01 – 2019-02-28 |
| [NCT03403972](https://clinicaltrials.gov/study/NCT03403972) | Evaluate the Effects of the Environmental Change in Intestine by Antibiotics on the Pharmacokinetic Characteristics of Simvastatin in Healthy Male Vol… | Phase 1 | Completed | 6 | Seoul National University Hospital Clinical Trial Center | 2017-12-06 – 2018-01-11 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 10건이 확인되었고 그중 10건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-vancomycin_hydrochloride-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199401145 | 오스코반코마이신주0.5g(반코마이신염산염) | 엷은 황갈색의 분말이 든 바이알 주사제 | (주)오스코리아제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199401145/EE) | 유효 |
| 199800357 | 반코트린주1g(반코마이신염산염) | 흰색 내지 연한 황갈색의 동결건조 분말이 무색투명한 바이알에 든 주사제 | (주)에이프로젠바이오로직스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199800357/EE) | 유효 |
| 199801381 | 이노엔반코마이신염산염주1그램 | 무색투명 바이알에 흰색 내지 연한 황갈색의 동결건조 분말이 충진된 주사제… | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199801381/EE) | 유효 |
| 199801540 | 반코진캡슐250밀리그램(반코마이신염산염) | 엷은 갈색의 분말이 충진된 상부 암갈색, 하부 암자색의 캅셀제 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199801540/EE) | 유효 |
| 200101410 | 유니온반코마이신주500밀리그람(반코마이신염산염)(수출명:SANCOMYCIN Inj.500mg) | 엷은 황갈색의 분말이 든 바이알 주사제 | 한국유니온제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200101410/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

허가증 목록은 일부일 수 있습니다.

<!-- review:begin kr-lf-20261225-vancomycin_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Vancomycin Hydrochloride의 자료에는 허가 20건이 있고, 그중 17건이 유효하며 3건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223574]반코마이신염산염 | 17 |
| 업체 | 한국유나이티드제약(주) | 3 |
| 업체 | 한국유니온제약(주) | 2 |
| 업체 | (주)비씨월드제약 | 2 |
| 업체 | 주식회사제뉴원사이언스 | 2 |
| 업체 | (주)에이프로젠바이오로직스 | 1 |
| 업체 | 그 밖에 7종 | 7 |
| 제형 구성 | 단일제 | 17 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 17건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-vancomycin_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
미만성 피부경화증을 직접 다룬 임상시험이나 문헌이 없고, 항균 기전과 이 질환 사이의 생물학적 연결고리도 확인되지 않습니다. 높은 모델 점수만으로는 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기)과 작용 기전 데이터 확보
- 미만성 피부경화증과 관련된 전임상 또는 기전 연구 근거
- 항균제가 섬유화 자가면역 질환에 작용할 수 있다는 가설의 생물학적 검증

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 17건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 10건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

