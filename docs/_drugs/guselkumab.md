---
layout: default
title: Guselkumab
parent: 모델 예측만 (L5)
nav_order: 397
evidence_level: L5
indication_count: 8
monitor_inn: "Guselkumab"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "renal osteodystrophy", "congenital hypotrichosis with juvenile macular dystrophy", "primary release disorder of platelets", "Glanzmann thrombasthenia", "non-renal secondary hyperparathyroidism"]
last_modified_at: 2026-11-24
description: "Guselkumab: 예측 신규 적응증 약물 유발 골다공증 (drug-induced osteoporosis) (근거 수준 L5). 기존 적응증: 1. 판상 건선 광선 요법 또는 전신치료요법을 필요로 하는 중등도에서 중증의 성인 판상 건선의 치료 2…"
---

# Guselkumab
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

## Guselkumab: IL-23 억제 단클론항체 → 약물 유발 골다공증 (drug-induced osteoporosis)
{: .text-alpha }

## 한 문장 요약

Guselkumab은 IL-23를 표적으로 하는 유전자재조합 단클론항체 주사제입니다.
TxGNN 모델은 **약물 유발 골다공증(drug-induced osteoporosis)**에 효과가 있을 수 있다고 예측하지만, 현재 이 방향을 직접 지지하는 **임상시험은 0건**, **문헌도 0편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 판상 건선 광선 요법 또는 전신치료요법을 필요로 하는 중등도에서 중증의 성인 판상 건선의 치료 2. 손발바닥 농포증 보편적인 치료에 반응이 불충분한 중등도에서 중증의 성인 손발바닥 농포증의 치료 3. 건선성 관절염 이전에 DMARDs(disease-modifying… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202104066/EE)) |
| 예측 신규 적응증 | 약물 유발 골다공증 (drug-induced osteoporosis) |
| TxGNN 예측 점수 | 0.9984 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Guselkumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “구셀쿠맙은 인터루킨 23(IL-23)의 p19 소단위에 선택적으로 결합하여 IL-23 수용체와의 상호작용을 억제하는 인간 단클론 IgG1λ 항체이다. IL-23은 정상적인 염증 및 면역 반응에 관여하는 자연 발생 사이토카인이다.” 영어 원문: "Guselkumab is a human monoclonal IgG1λ antibody that selectively binds to the p19 subunit of interleukin 23 (IL-23) and inhibits its interaction with the IL-23 receptor. IL-23 is a naturally occurring cytokine that is involved in normal inflammatory and immune responses." ([DailyMed: Tremfya (guselkumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6dc9ae-1c4c-42d9-87aa-c315ecc51b56), 버전 2026-10-20; 확인일 2026-11-19). Guselkumab은 IL-23 신호 경로를 억제하는 단클론항체로 알려져 있으며, IL-23/IL-17 축은 뼈 재형성과 이론적으로 연관될 수 있습니다.

그러나 글루코코르티코이드 등 약물로 인한 골소실에 guselkumab이 효과가 있다는 직접 근거는 제공된 데이터에 없습니다. 이 예측은 현 단계에서 모델 점수에만 의존합니다.

<!-- review:begin kr-lt-20261225-guselkumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Guselkumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03466411](https://clinicaltrials.gov/study/NCT03466411) | A Study of the Efficacy and Safety of Guselkumab in Participants With Moderately to Severely Active Crohn's Disease | Phase 2/3 | Active Not Recruiting | 1409 | Korea University Ansan Hospital · Inje University Haeundae Paik Hospital · Dong-A University Hospital 외 15곳 | 2018-04-13 – 2028-01-28 |
| [NCT04033445](https://clinicaltrials.gov/study/NCT04033445) | A Study of Guselkumab in Participants With Moderately to Severely Active Ulcerative Colitis | Phase 2/3 | Active Not Recruiting | 1064 | Inje University Haeundae Paik Hospital · Yeungnam University Hospital · Korea University Ansan Hospital 외 10곳 | 2019-09-26 – 2027-07-16 |
| [NCT04882098](https://clinicaltrials.gov/study/NCT04882098) | A Study of Guselkumab in Participants With Active Psoriatic Arthritis | Phase 3 | Active Not Recruiting | 1054 | Soonchunhyang University Cheonan Hospital · Chonnam National University Hospital · Hanyang University Hospital 외 4곳 | 2021-06-17 – 2027-10-06 |
| [NCT02207244](https://clinicaltrials.gov/study/NCT02207244) | A Study of Guselkumab in the Treatment of Participants With Moderate to Severe Plaque-Type Psoriasis With Randomized Withdrawal and Retreatment | Phase 3 | Completed | 992 | Busan · Daejeon · Gwangju 외 4곳 | 2014-11-03 – 2020-07-01 |
| [NCT02203032](https://clinicaltrials.gov/study/NCT02203032) | A Study of Guselkumab in Participants With Moderate to Severe Plaque-type Psoriasis and an Inadequate Response to Ustekinumab | Phase 3 | Completed | 872 | Anyang · Incheon · Seoul | 2014-10-07 – 2016-05-24 |
| [NCT02207231](https://clinicaltrials.gov/study/NCT02207231) | A Study of Guselkumab in the Treatment of Participants With Moderate to Severe Plaque-Type Psoriasis | Phase 3 | Completed | 837 | Bundang · Busan · Daejeon 외 2곳 | 2014-11-26 – 2020-06-17 |
| [NCT07577856](https://clinicaltrials.gov/study/NCT07577856) | A Study of JNJ-78934804 in Participants With Moderately to Severely Active Ulcerative Colitis | Phase 3 | Recruiting | 644 | Korea University Ansan Hospital · Inje University Haeundae Paik Hospital · The Catholic University of Korea Daejeon St Mary's Hospital 외 4곳 | 2026-05-23 – 2030-10-16 |
| [NCT07577843](https://clinicaltrials.gov/study/NCT07577843) | A Study of JNJ-78934804 in Participants With Moderately to Severely Active Crohn's Disease | Phase 3 | Recruiting | 460 | Inje University Haeundae Paik Hospital · The Catholic University of Korea Daejeon St Mary's Hospital · Samsung Medical Center 외 3곳 | 2026-05-22 – 2030-07-12 |
| [NCT05528510](https://clinicaltrials.gov/study/NCT05528510) | A Study of Guselkumab Therapy in Participants With Moderately to Severely Active Ulcerative Colitis | Phase 3 | Active Not Recruiting | 418 | Inje University Haeundae Paik Hospital · Yeungnam University Hospital · National Cancer Center 외 8곳 | 2022-09-13 – 2028-10-06 |
| [NCT03162796](https://clinicaltrials.gov/study/NCT03162796) | A Study Evaluating the Efficacy and Safety of Guselkumab Administered Subcutaneously in Participants With Active Psoriatic Arthritis Including Those P… | Phase 3 | Completed | 383 | Seoul National University Bundang Hospital · Hanyang University Hospital for rheumatic Diseases · The Catholic University of Korea Seoul St. Mary's Hospital 외 2곳 | 2017-08-24 – 2019-11-18 |
| [NCT05197049](https://clinicaltrials.gov/study/NCT05197049) | A Study of Guselkumab Subcutaneous Therapy in Participants With Moderately to Severely Active Crohn's Disease | Phase 3 | Active Not Recruiting | 350 | Kyungpook National University Chilgok Hospital · Inje University Haeundae Paik Hospital · Kosin University Gospel Hospital 외 15곳 | 2022-01-19 – 2028-03-27 |
| [NCT05347095](https://clinicaltrials.gov/study/NCT05347095) | A Study of Guselkumab in Participants With Fistulizing, Perianal Crohn's Disease | Phase 3 | Active Not Recruiting | 288 | Inje University Haeundae Paik Hospital · Yeungnam University Hospital · Seoul National University Bundang Hospital 외 2곳 | 2022-09-27 – 2027-03-25 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 16건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-guselkumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202104066 | 트렘피어원프레스오토인젝터주(구셀쿠맙,유전자재조합) | 무색 내지 노란 빛을 띠는 갈색의 투명 내지 유백광의 액이 든 무색투명한… | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202104066/EE) | 유효 |
| 201801604 | 트렘피어프리필드시린지주(구셀쿠맙,유전자재조합) | 무색 내지 노란 빛을 띄는 갈색의 투명 내지 유백광의 액이 무색투명한 프… | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201801604/EE) | 유효 |
| 202502173 | 트렘피어정맥주사(구셀쿠맙, 유전자재조합) | 무색 내지 노란 빛을 띄는 갈색의 투명 내지 유백광의 액이 무색투명한 유… | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502173/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-guselkumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Guselkumab의 자료에는 허가 3건이 있고, 그중 3건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M266258]구셀쿠맙 | 3 |
| 업체 | (주)한국얀센 | 3 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-guselkumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 조회된 상호작용은 총 100건이며, 그중 일부는 다음과 같습니다.
  - **Major**: Adalimumab
  - **Moderate**: Simvastatin, Apixaban, Warfarin, Rivaroxaban, Dicoumarol, Lidocaine, Hydrocodone, Theophylline, Roflumilast, Aminophylline, Oxtriphylline, Tacrolimus, Fentanyl, Nifedipine, 파상풍 톡소이드 항원
  - **Minor**: 아연 제제(Zinc sulfate, acetate, gluconate, chloride)

주요 경고와 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 약물 유발 골다공증에 대한 임상시험과 문헌이 모두 없어 근거 수준이 L5(모델 예측만 존재)입니다.
- IL-23 억제와 약물 유발 골소실 사이의 기전적 연결도 입증되지 않았습니다.

**진행하려면 필요한 것:**
- 약물 유발 골다공증과 IL-23/IL-17 축의 관련성을 다루는 전임상 및 기전 연구
- 허가사항(경고, 금기)의 확인과 안전성 검토
- 상세한 작용 기전(MOA) 데이터 확보
- 한국 시판 상태(허가 유지 여부) 확인
- 골 관련 평가변수를 포함한 임상 연구 설계 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Tremfya (guselkumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6dc9ae-1c4c-42d9-87aa-c315ecc51b56) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

