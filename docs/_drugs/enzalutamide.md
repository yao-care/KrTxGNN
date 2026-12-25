---
layout: default
title: Enzalutamide
parent: 모델 예측만 (L5)
nav_order: 313
evidence_level: L5
indication_count: 5
monitor_inn: "ENZALUTAMIDE"
predicted_indications: ["prostate leiomyoma", "Brenner tumor", "fibroma of prostate", "benign reproductive system neoplasm", "benign prostate phyllodes tumor"]
last_modified_at: 2026-11-25
description: "Enzalutamide: 예측 신규 적응증 전립선 평활근종 (prostate leiomyoma) (근거 수준 L5). 기존 적응증: 1. 무증상 또는 경미한 증상의 전이성 거세저항성 전립선암 환자의 치료 2. 이전에 도세탁셀로 치료받았던…"
---

# Enzalutamide
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Enzalutamide: 안드로겐 수용체 억제제 → 전립선 평활근종 (prostate leiomyoma)
{: .text-alpha }

## 한 문장 요약

Enzalutamide는 안드로겐 수용체를 표적으로 하는 약물로, 한국에서 단일제 허가를 받아 사용되고 있습니다.
TxGNN 모델은 **전립선 평활근종(prostate leiomyoma)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다.
따라서 이 예측은 모델 계산에만 근거한 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 무증상 또는 경미한 증상의 전이성 거세저항성 전립선암 환자의 치료 2. 이전에 도세탁셀로 치료받았던 전이성 거세저항성 전립선암 환자의 치료 3. 고위험 비전이성 거세저항성 전립선암 환자의 치료 4. 호르몬 반응성 전이성 전립선암(mHSPC) 환자의 치료에 안드로겐… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600225/EE)) |
| 예측 신규 적응증 | 전립선 평활근종 (prostate leiomyoma) |
| TxGNN 예측 점수 | 0.9957 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 13건 / 전체 13건) |
| 허가증 수 | 13건 (유효 13건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Enzalutamide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “엔잘루타마이드는 안드로겐 수용체 신호전달 경로의 여러 단계에 작용하는 안드로겐 수용체 억제제이다. 엔잘루타마이드는 안드로겐 수용체에 대한 안드로겐 결합을 경쟁적으로 억제하고, 그 결과 안드로겐 수용체의 핵 내 이동 및 DNA와의 상호작용을 억제하는 것으로 나타났다.” 영어 원문: "Enzalutamide is an androgen receptor inhibitor that acts on different steps in the androgen receptor signaling pathway. Enzalutamide has been shown to competitively inhibit androgen binding to androgen receptors; and consequently, inhibits nuclear translocation of androgen receptors and their interaction with DNA." ([DailyMed: Xtandi (enzalutamide) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b129fdc9-1d8e-425c-a5a9-8a2ed36dfbdf), 버전 2026-07-28; 확인일 2026-11-19). 다만 enzalutamide는 안드로겐 수용체(AR) 신호를 억제하는 계열의 약물로 알려져 있습니다. 전립선 기질 조직에서 AR 신호가 어떤 역할을 할 수 있다는 가설이 가능합니다.

전립선 평활근종은 전립선의 양성 중간엽 종양입니다. AR 억제와의 연결은 어디까지나 추측 수준이며, 이 예측은 전립선암과의 근접성 때문에 높은 점수를 받았을 가능성이 큽니다. 이를 지지하는 임상시험이나 문헌은 확인되지 않았습니다.

<!-- review:begin kr-lt-20261225-enzalutamide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Enzalutamide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01977651](https://clinicaltrials.gov/study/NCT01977651) | A Study to Evaluate the Potential Increased Risk of Seizures Among Metastatic Castration-Resistant Prostate Cancer (mCRPC) Patients Treated With Enzal… | Phase 4 | Completed | 424 | Site KR82006 · Site KR82007 · Site KR82003 외 2곳 | 2013-09-25 – 2019-01-11 |
| [NCT06120491](https://clinicaltrials.gov/study/NCT06120491) | Saruparib (AZD5305) vs Placebo in Men With Metastatic Castration-Sensitive Prostate Cancer Receiving Physician's Choice New Hormonal Agents | Phase 3 | Active Not Recruiting | 1898 | Research Site | 2023-11-21 – 2031-04-30 |
| [NCT01212991](https://clinicaltrials.gov/study/NCT01212991) | A Safety and Efficacy Study of Oral MDV3100 in Chemotherapy-Naive Patients With Progressive Metastatic Prostate Cancer | Phase 3 | Completed | 1717 | National Cancer Center · Seoul National University Bundang Hospital · Chonnam National University Hwasun Hospital 외 4곳 | 2010-09-16 – 2019-02-14 |
| [NCT02003924](https://clinicaltrials.gov/study/NCT02003924) | Safety and Efficacy Study of Enzalutamide in Patients With Nonmetastatic Castration-Resistant Prostate Cancer | Phase 3 | Completed | 1401 | National Cancer Center · Chonnam National University Hwasun Hospital · Gachon University Gil Medical Center 외 5곳 | 2013-10-31 – 2025-11-28 |
| [NCT07711002](https://clinicaltrials.gov/study/NCT07711002) | Saruparib in Combination With Physician's Choice of ARPI in Patients With mHSPC Previously Treated With Docetaxel or 177Lu-PSMA Therapy Without Diseas… | Phase 3 | Recruiting | 1330 | Research Site | 2026-09-15 – 2033-05-27 |
| [NCT06136650](https://clinicaltrials.gov/study/NCT06136650) | A Study of Opevesostat (MK-5684) Versus Alternative Next-generation Hormonal Agent (NHA) in Metastatic Castration-resistant Prostate Cancer (mCRPC) Po… | Phase 3 | Recruiting | 1314 | National Cancer Center-Center for Urologic Cancer ( Site 1254) · Seoul National University Bundang Hospital-Urology ( Site 1253) · Kyungpook National University Chilgok Hospital-Urology ( Site 1252) 외 3곳 | 2023-12-18 – 2030-12-02 |
| [NCT06136624](https://clinicaltrials.gov/study/NCT06136624) | Study of Opevesostat (MK-5684) Versus Alternative NHA in mCRPC (MK-5684-003) | Phase 3 | Recruiting | 1310 | Asan Medical Center-Oncology ( Site 1402) · Seoul National University Hospital-Oncology ( Site 1401) · Severance Hospital, Yonsei University Health System-Medical oncology ( Site 1404) 외 1곳 | 2023-12-31 – 2030-03-29 |
| [NCT04191096](https://clinicaltrials.gov/study/NCT04191096) | Efficacy and Safety of Pembrolizumab (MK-3475) Plus Enzalutamide Plus Androgen Deprivation Therapy (ADT) Versus Placebo Plus Enzalutamide Plus ADT in… | Phase 3 | Terminated | 1251 | Chonnam National University Hwasun Hospital ( Site 0406) · National Cancer Center ( Site 0400) · Seoul National University Bundang Hospital ( Site 0401) 외 4곳 | 2020-02-12 – 2026-04-08 |
| [NCT03834493](https://clinicaltrials.gov/study/NCT03834493) | Study of Pembrolizumab (MK-3475) Plus Enzalutamide Versus Placebo Plus Enzalutamide in Participants With Metastatic Castration-resistant Prostate Canc… | Phase 3 | Terminated | 1244 | National Cancer Center ( Site 0174) · Seoul National University Bundang Hospital ( Site 0175) · Asan Medical Center ( Site 0176) 외 2곳 | 2019-07-28 – 2026-06-08 |
| [NCT02677896](https://clinicaltrials.gov/study/NCT02677896) | A Study of Enzalutamide Plus Androgen Deprivation Therapy (ADT) Versus Placebo Plus ADT in Patients With Metastatic Hormone Sensitive Prostate Cancer… | Phase 3 | Completed | 1150 | Site KR82008 · Site KR82007 · Site KR82004 외 3곳 | 2016-03-09 – 2024-07-31 |
| [NCT02319837](https://clinicaltrials.gov/study/NCT02319837) | Safety and Efficacy Study of Enzalutamide Plus Leuprolide in Patients With Nonmetastatic Prostate Cancer (EMBARK) | Phase 3 | Active Not Recruiting | 1068 | Seoul National University Bundang Hospital · Pusan National University Yangsan Hospital · Chonnam National University Hwasun Hospital 외 5곳 | 2014-12-17 – 2027-07-30 |
| [NCT03395197](https://clinicaltrials.gov/study/NCT03395197) | Talazoparib + Enzalutamide vs. Enzalutamide Monotherapy in mCRPC | Phase 3 | Active Not Recruiting | 1054 | Clinical Trial Pharmacy, National Cancer Center · National Cancer Center · Pusan National University Hospital 외 10곳 | 2017-12-18 – 2027-06-30 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 42건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-enzalutamide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202600225 | 엔잘엑스연질캡슐40밀리그램(엔잘루타미드) | 무색 내지 미황색의 투명한 액체가 든 흰색 내지 미백색의 불투명한 장방형… | 한국메나리니(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600225/EE) | 유효 |
| 202500452 | 아나미드연질캡슐40밀리그램(엔잘루타미드) | 무색 내지 미황색의 투명한 액체가 든 흰색 내지 미백색의 불투명한 장방형… | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500452/EE) | 유효 |
| 202402841 | 엑스탄디정80밀리그램(엔잘루타마이드) | 노란색의 타원형 필름코팅정 | 한국아스텔라스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402841/EE) | 유효 |
| 202402842 | 엑스탄디정40밀리그램(엔잘루타마이드) | 노란색의 원형 필름코팅정 | 한국아스텔라스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402842/EE) | 유효 |
| 201307883 | 엑스탄디연질캡슐40mg(엔잘루타마이드) | 맑은 노란색의 액체가 든 흰색 내지 미백색의 장방형의 연질캡슐 | 한국아스텔라스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307883/EE) | 유효 |

위 표는 허가 13건 중 5건입니다.

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (호르몬 계열, 안드로겐 수용체 억제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-enzalutamide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Enzalutamide의 자료에는 허가 13건이 있고, 그중 13건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | 엔잘루타미드 | 5 |
| 주성분 (MFDS 원문) | [M115674]엔잘루타미드 | 4 |
| 주성분 (MFDS 원문) | [M257255]엔잘루타마이드 | 3 |
| 주성분 (MFDS 원문) | 엔잘루타마이드 | 1 |
| 업체 | 한국아스텔라스제약(주) | 3 |
| 업체 | 한국메나리니(주) | 1 |
| 업체 | 알보젠코리아(주) | 1 |
| 업체 | 한올바이오파마(주) | 1 |
| 업체 | 대원제약(주) | 1 |
| 업체 | 그 밖에 6종 | 6 |
| 제형 구성 | 단일제 | 13 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 13건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-enzalutamide-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 조회에서 총 100건이 확인되었으며, 그중 일부 주요 항목은 다음과 같습니다.
  - 주요(Major) 등급: bupropion, dolasetron, eliglustat
  - 중등도(Moderate) 등급: famotidine, rabeprazole, omeprazole, hydrocortisone, dexamethasone, clarithromycin, aprepitant, loperamide, saxagliptin, linagliptin, empagliflozin 등

경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
전립선 평활근종에 대해 직접 연구한 임상시험이나 문헌이 없으며, 예측은 모델 계산에만 근거합니다. 기전적 연결도 추측 수준입니다.

**진행하려면 필요한 것:**
- 전립선 평활근종에서 안드로겐 수용체 발현과 의존성을 확인하는 전임상 또는 병리 연구
- 작용 기전(MOA) 상세 데이터 보완
- 허가사항(경고·금기) 확인 및 안전성 검토
- 질환의 희귀성을 고려한 임상 근거 확보 가능성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Xtandi (enzalutamide) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b129fdc9-1d8e-425c-a5a9-8a2ed36dfbdf) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 13건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

