---
layout: default
title: Ustekinumab
parent: 높은 근거 (L1-L2)
nav_order: 775
evidence_level: L2
indication_count: 10
last_modified_at: 2026-11-24
description: "Ustekinumab: 예측 신규 적응증 피부염 (Dermatitis) (근거 수준 L2). 기존 적응증: 성인 1. 판상 건선 광선 요법 또는 전신치료요법을 필요로 하는 중등도에서 중증의 판상 건선질환을 가지고…"
monitor_inn: "USTEKINUMAB"
predicted_indications: ["dermatitis", "neonatal dermatomyositis", "acne keloid", "acrodermatitis chronica atrophicans", "amyopathic dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "hydroa vacciniforme, familial", "severe nonproliferative diabetic retinopathy", "pityriasis lichenoides", "acute lichenoid pityriasis"]
---

# Ustekinumab
{: .fs-9 }

근거 수준: **L2** | 예측 적응증: **10** 건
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

## Ustekinumab: 건선·크론병 등 기존 적응증에서 피부염으로
{: .text-alpha }

## 한 문장 요약

Ustekinumab은 IL-12/IL-23의 공통 p40 소단위를 차단하는 단클론항체로, 한국에서 여러 제품으로 허가·시판되고 있습니다. TxGNN 모델은 **피부염(dermatitis)**에 효과가 있을 수 있다고 예측하며(점수 0.9999), 현재 **6건의 임상시험**과 **20편의 문헌**이 검토되었습니다. 다만 직접 관련된 근거는 아토피피부염 대상 Phase 2 시험 2건에 한정되며, 효능은 설득력 있게 입증되지 않았습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 성인 1. 판상 건선 광선 요법 또는 전신치료요법을 필요로 하는 중등도에서 중증의 판상 건선질환을 가지고 있는 18세 이상의 성인 환자의 치료 2. 건선성 관절염 이전에 DMARDs 치료에 대한 반응이 적절하지 않은 성인의 활동성 건선성 관절염의 치료 TNF-α 저해제 투여 경험이… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401434/EE)) |
| 예측 신규 적응증 | 피부염 (Dermatitis) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L2 (완료된 Phase 2 무작위 시험이 있으나 효능이 불충분하여 보수적으로 해석) |
| 한국 시판 현황 | 시판 중 (유효 허가 8건 / 전체 8건) |
| 허가증 수 | 8건 (유효 8건) |
| 권장 결정 | Hold (연구 질문 단계) |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ustekinumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “우스테키누맙 제제는 IL-12 및 IL-23 사이토카인이 공통으로 사용하는 p40 단백질 소단위에 특이적으로 결합하는 인간 IgG1κ 단클론항체이다. IL-12 및 IL-23은 자연살해세포 활성화 및 CD4+ T세포 분화와 활성화 등 염증 및 면역 반응에 관여하는 자연 발생 사이토카인이다.” 영어 원문: "Ustekinumab products are human IgG1κ monoclonal antibodies that bind with specificity to the p40 protein subunit used by both the IL-12 and IL-23 cytokines. IL-12 and IL-23 are naturally occurring cytokines that are involved in inflammatory and immune responses, such as natural killer cell activation and CD4+ T-cell differentiation and activation." ([DailyMed: Selarsdi (ustekinumab-aekn) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87f75b59-e48b-47c7-a4c0-5fe5965660e7), 버전 2026-11-11; 확인일 2026-11-19). 알려진 정보에 따르면 ustekinumab은 인간 IL-12/IL-23 길항 단클론항체로, 두 사이토카인이 공유하는 p40 소단위를 차단해 Th1·Th17 경로를 억제합니다.

아토피피부염은 Th2 축이 중심이지만, 만성 병변, 아시아인 환자, 소아 환자에서는 Th22와 Th17/Th1 활성도 일부 관여합니다. 접촉피부염과 홍피증성 건선도 Th1/Th17이 부분적으로 관여합니다. 따라서 기전상 적용 가능성은 있으나 근거는 약한 편입니다.

아토피피부염 Phase 2 시험 2건이 완료되었지만, 성인 대상 발표 결과(PMID 27304428)는 Th2 표적 약제(dupilumab, IL-13 억제제)에 비해 설득력 있는 효능을 보이지 못했습니다. 높은 TxGNN 점수는 건선 관련 피부과 맥락의 영향을 일부 받은 것으로 보이므로 신중한 해석이 필요합니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT01945086](https://clinicaltrials.gov/study/NCT01945086) | Phase 2 | 완료 | 79 | 일본인 중증 아토피피부염에서 ustekinumab 2개 용량 vs 위약, 무작위 이중맹검 (가장 강력한 대조 근거) |
| [NCT01806662](https://clinicaltrials.gov/study/NCT01806662) | Phase 2 | 완료 | 32 | 이전 치료에 반응이 불충분한 만성 아토피피부염 대상 무작위 파일럿 연구 |
| [NCT05535738](https://clinicaltrials.gov/study/NCT05535738) | Phase 2/3 | 활성, 모집 종료 | 45 | 생물학적 제제(ustekinumab 포함)를 이용한 접촉피부염 모델 연구, 기전 연구 성격 |
| [NCT02074982](https://clinicaltrials.gov/study/NCT02074982) | Phase 3 | 완료 | 676 | 판상 건선에서 secukinumab vs ustekinumab 비교 (피부염 직접 근거 아님) |
| [NCT01356758](https://clinicaltrials.gov/study/NCT01356758) | 해당 없음 | 완료 | 126 | 중증 건선 환자의 생물학적 제제 치료 중 심혈관 위험 평가 (효능 근거 아님) |
| [NCT07352566](https://clinicaltrials.gov/study/NCT07352566) | Phase 4 | 모집 예정 | 10 | 피부 내 약물 시험용 초소형 장치 연구 (기술 연구, 효능 자료 없음) |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [27304428](https://pubmed.ncbi.nlm.nih.gov/27304428/) | 2017 | RCT (Phase 2) | Exp Dermatol | 중등도~중증 아토피피부염 성인 33명 대상 이중맹검 위약대조 연구 |
| [28338223](https://pubmed.ncbi.nlm.nih.gov/28338223/) | 2017 | RCT (Phase 2) | Br J Dermatol | 일본인 중증 아토피피부염에서 ustekinumab의 효능·안전성 평가 |
| [32927498](https://pubmed.ncbi.nlm.nih.gov/32927498/) | 2020 | 네트워크 메타분석 | Cochrane Database Syst Rev | 습진 전신치료제 간 상대적 효과 비교 |
| [33074565](https://pubmed.ncbi.nlm.nih.gov/33074565/) | 2021 | 체계적 문헌고찰·메타분석 | Allergy | 중등도~중증 아토피피부염 전신치료 근거 평가 (EAACI 지침용) |
| [29164954](https://pubmed.ncbi.nlm.nih.gov/29164954/) | 2018 | 체계적 문헌고찰 | J Dermatolog Treat | 아토피피부염에서 ustekinumab의 효능·안전성 평가 |
| [29098604](https://pubmed.ncbi.nlm.nih.gov/29098604/) | 2018 | 체계적 문헌고찰·메타분석 | Am J Clin Dermatol | 아토피피부염에서 생물학적 제제의 효능 평가 |
| [33849369](https://pubmed.ncbi.nlm.nih.gov/33849369/) | 2022 | 실제 임상 근거 분석 | J Dermatolog Treat | 아토피피부염에서 ustekinumab의 실제 효과, 일화적 보고는 결과가 상충 |
| [36208443](https://pubmed.ncbi.nlm.nih.gov/36208443/) | 2022 | Review | Dermatol Ther | ustekinumab의 허가 외 사용 문헌 종합 |
| [32347968](https://pubmed.ncbi.nlm.nih.gov/32347968/) | 2020 | Review | Contact Dermatitis | 알레르기 접촉피부염에서 생물학적 제제 사용 자료 검토 |
| [32172523](https://pubmed.ncbi.nlm.nih.gov/32172523/) | 2020 | Review | Clin Drug Investig | 임상시험에서 실패한 아토피피부염 치료제의 실패 원인 분석 |

<!-- review:begin kr-lt-20261225-ustekinumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ustekinumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07116967](https://clinicaltrials.gov/study/NCT07116967) | Long-Term Safety Study of Deucravacitinib Versus Ustekinumab in Participants With Psoriasis (PRAGMATYK) | Phase 3 | Recruiting | 3040 | CHA Bundang Medical Center, CHA University · Kyung-Hee University Hospital · Seoul National University Hospital 외 5곳 | 2025-09-22 – 2031-01-16 |
| [NCT03466411](https://clinicaltrials.gov/study/NCT03466411) | A Study of the Efficacy and Safety of Guselkumab in Participants With Moderately to Severely Active Crohn's Disease | Phase 2/3 | Active Not Recruiting | 1409 | Korea University Ansan Hospital · Inje University Haeundae Paik Hospital · Dong-A University Hospital 외 15곳 | 2018-04-13 – 2028-01-28 |
| [NCT01369355](https://clinicaltrials.gov/study/NCT01369355) | A Study to Evaluate the Safety and Efficacy of Ustekinumab Maintenance Therapy in Patients With Moderately to Severely Active Crohn's Disease (IM-UNIT… | Phase 3 | Completed | 1282 | Daegu · Gyeonggi-do · Seoul | 2011-09-13 – 2019-10-01 |
| [NCT03926130](https://clinicaltrials.gov/study/NCT03926130) | A Study of Mirikizumab (LY3074828) in Participants With Crohn's Disease | Phase 3 | Completed | 1158 | Yonsei University Wonju Severance Christian Hospital · Ajou University Hospital · Hanyang University Guri Hospital 외 16곳 | 2019-07-23 – 2023-10-02 |
| [NCT02826603](https://clinicaltrials.gov/study/NCT02826603) | Study of Secukinumab Compared to Ustekinumab in Subjects With Plaque Psoriasis | Phase 3 | Completed | 1114 | Novartis Investigative Site | 2016-06-22 – 2018-07-09 |
| [NCT02407236](https://clinicaltrials.gov/study/NCT02407236) | A Study to Evaluate the Safety and Efficacy of Ustekinumab Induction and Maintenance Therapy in Participants With Moderately to Severely Active Ulcera… | Phase 3 | Completed | 961 | Daegu · Guri-si · Seoul 외 1곳 | 2015-07-10 – 2021-11-30 |
| [NCT02203032](https://clinicaltrials.gov/study/NCT02203032) | A Study of Guselkumab in Participants With Moderate to Severe Plaque-type Psoriasis and an Inadequate Response to Ustekinumab | Phase 3 | Completed | 872 | Anyang · Incheon · Seoul | 2014-10-07 – 2016-05-24 |
| [NCT01369329](https://clinicaltrials.gov/study/NCT01369329) | A Study to Evaluate the Safety and Efficacy of Ustekinumab in Patients With Moderately to Severely Active Crohn's Disease Who Have Failed or Are Intol… | Phase 3 | Completed | 769 | Seoul | 2011-07 – 2013-07 |
| [NCT02074982](https://clinicaltrials.gov/study/NCT02074982) | Efficacy of Secukinumab Compared to Ustekinumab in Patients With Plaque-type Psoriasis | Phase 3 | Completed | 676 | Novartis Investigative Site | 2014-02-26 – 2016-06-29 |
| [NCT01369342](https://clinicaltrials.gov/study/NCT01369342) | A Study to Evaluate the Safety and Efficacy of Ustekinumab Induction Therapy in Patients With Moderately to Severely Active Crohn's Disease (UNITI-2) | Phase 3 | Completed | 640 | Daegu · Gyeonggi-do · Seoul | 2011-07 – 2014-10 |
| [NCT04524611](https://clinicaltrials.gov/study/NCT04524611) | Study Comparing Intravenous (IV)/Subcutaneous (SC) Risankizumab to IV/SC Ustekinumab to Assess Change in Crohn's Disease Activity Index (CDAI) in Adul… | Phase 3 | Active Not Recruiting | 527 | Duplicate_The Catholic University of Korea, Daejeon St.Mary's Hospital /ID# 223456 · Duplicate_Dong-A University Hospital /ID# 223455 · Duplicate_Kangbuk Samsung Hospital /ID# 223452 외 1곳 | 2020-09-30 – 2028-02 |
| [NCT03517722](https://clinicaltrials.gov/study/NCT03517722) | A Study of Ustekinumab in Participants With Active Systemic Lupus Erythematosus | Phase 3 | Terminated | 516 | Daegu Catholic University Medical Center · Chonbuk National Univ Hospital · Seoul National University Hospital 외 2곳 | 2018-04-16 – 2020-11-05 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 21건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ustekinumab-1 -->

## 한국 시판 정보

허가 적응증 원문은 MFDS 허가 문서 링크로만 제공되어 본문 요약이 불가능합니다. 각 허가번호의 허가 문서를 참조하세요.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202401434 | 스테키마프리필드주(우스테키누맙) | 무색 내지 연황색이고 투명에서 약한 유백광의 용액이 안전가드가 장착된 무… | (주)셀트리온 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401434/EE) | 유효 |
| 201607286 | 스텔라라피하주사(우스테키누맙) | 무색 내지 연황색의 액이 무색투명한 바이알에 든 주사제 | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201607286/EE) | 유효 |
| 202402336 | 스테키마정맥주사(우스테키누맙) | 무색 내지 연황색이고 투명에서 약한 유백광의 용액이 무색투명한 유리바이알… | (주)셀트리온 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402336/EE) | 유효 |
| 201801521 | 스텔라라정맥주사(우스테키누맙) | 무색 내지 연황색에 투명 내지 유백광의 액이 무색투명한 유리바이알에 든… | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201801521/EE) | 유효 |
| 201103892 | 스텔라라프리필드주(우스테키누맙) | 무색 내지 연황색의 액이 투명한 프리필드시린지에 든 주사제 | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201103892/EE) | 유효 |

위 표는 허가 8건 중 5건입니다.

<!-- licenses:end -->

이 외에 삼성바이오에피스의 에피즈텍 제품(프리필드주, 프리필드펜주, 정맥주사)도 허가 자료에 있습니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261201s-ustekinumab-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “이 외에 삼성바이오에피스의 에피즈텍 3개 제품(프리필드주, 프리필드펜주, 정맥주사)이 허가되어 총 8건이 유효합니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-ustekinumab-1 -->

<!-- review:begin kr-lf-20261225-ustekinumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ustekinumab의 자료에는 허가 8건이 있고, 그중 8건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M252411]우스테키누맙 | 8 |
| 업체 | (주)한국얀센 | 3 |
| 업체 | 삼성바이오에피스(주) | 3 |
| 업체 | (주)셀트리온 | 2 |
| 제형 구성 | 단일제 | 8 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 8건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ustekinumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 주요 항목은 다음과 같습니다.
  - 중등도: 코르티코스테로이드 계열(hydrocortisone, prednisone, prednisolone, dexamethasone, betamethasone, triamcinolone, budesonide), simvastatin, 항응고제(warfarin, apixaban, rivaroxaban, dicoumarol), 방사성의약품(iobenguane I-131, ibritumomab tiuxetan, tositumomab)
  - 경미: 아연 제제(zinc sulfate, acetate, gluconate, chloride)
- **참고**: 면역억제 작용으로 감염 위험이 있으므로, 소아·신생아 등 취약 집단에서는 특히 주의가 필요합니다. 경고·금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold (연구 질문 단계)**

**사유:**
아토피피부염에서 완료된 Phase 2 시험 2건이 있으나, 성인 대상 발표 결과는 Th2 표적 약제에 비해 설득력 있는 효능을 보이지 못했습니다. 높은 TxGNN 점수도 건선 관련 맥락의 영향을 받았을 가능성이 있어, 현재로서는 임상 도입보다 추가 연구 질문으로 다루는 것이 적절합니다.

**진행하려면 필요한 것:**
- MFDS 허가사항(경고·금기·허가 적응증)을 확보하여 안전성 검토 진행 (현재 안전성 선별을 진행할 수 없는 상태)
- 상세한 작용 기전(MOA) 데이터 보완 (DrugBank 조회)
- 아토피피부염 Phase 2 결과의 재분석, 그리고 Th17/Th22 우세 하위집단(만성 병변, 아시아인, 소아)에 대한 표적 임상시험 설계 검토
- 접촉피부염 등 하위 유형별로 근거를 구분하여 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Selarsdi (ustekinumab-aekn) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87f75b59-e48b-47c7-a4c0-5fe5965660e7) |
| 2026-12-01 | „3개 제품, 총 8건 유효“ → 에피즈텍 제품도 있음 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 8건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

