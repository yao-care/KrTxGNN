---
layout: default
title: Sorafenib
parent: 모델 예측만 (L5)
nav_order: 699
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "sorafenib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "female breast carcinoma", "renal pelvis carcinoma", "vulva sarcoma", "dermatofibrosarcoma protuberans"]
description: "Sorafenib: 예측 신규 적응증 지방육종 (liposarcoma) (근거 수준 L5). 기존 적응증: - 이전의 cytokine 치료에 실패 경험이 있거나, 이러한 치료 요법이 적절치 않은 진행성 신장세포암…"
---

# Sorafenib
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **6** 건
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

## Sorafenib: 지방육종 (liposarcoma)
{: .text-alpha }

## 한 문장 요약

Sorafenib은 RAF/MEK/ERK, VEGFR, PDGFR, KIT 등을 억제하는 다중 키나제 억제제로, 한국에서 시판 중입니다.
TxGNN 모델은 **지방육종(liposarcoma)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 대상으로 한 연구는 확인되지 않아 근거 수준은 **L5**입니다.
육종 전체를 다룬 연성조직육종 2상 시험과 전임상 연구가 간접적으로 참고될 뿐입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | - 이전의 cytokine 치료에 실패 경험이 있거나, 이러한 치료 요법이 적절치 않은 진행성 신장세포암 - 간세포성 암 - 방사성 요오드에 불응한, 국소 재발성 또는 전이성의 진행성 분화 갑상선 암 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200800233/EE)) |
| 예측 신규 적응증 | 지방육종 (liposarcoma) |
| TxGNN 예측 점수 | 0.9982 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

Sorafenib은 RAF/MEK/ERK 신호전달과 VEGFR, PDGFR, KIT를 억제하는 다중 키나제 억제제입니다. 이 기전은 연성조직육종에서 혈관신생과 MAPK 신호를 억제할 가능성이 있습니다. 미국 FDA가 승인한 Sorafenib 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Sorafenib은 in vitro에서 종양 세포 증식을 감소시키는 키나아제 억제제이다. Sorafenib은 여러 세포 내 키나아제(c-CRAF, BRAF 및 변이 BRAF)와 세포 표면 키나아제(KIT, FLT- 3, RET, RET/PTC, VEGFR-1, VEGFR- 2, VEGFR- 3 및 PDGFR-ß)를 억제하는 것으로 나타났다.” 영어 원문: "Sorafenib is a kinase inhibitor that decreases tumor cell proliferation in vitro. Sorafenib was shown to inhibit multiple intracellular (c-CRAF, BRAF and mutant BRAF) and cell surface kinases (KIT, FLT- 3, RET, RET/PTC, VEGFR-1, VEGFR- 2, VEGFR- 3, and PDGFR-ß)." ([DailyMed: Nexavar (sorafenib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b50667e4-5ebc-4968-a646-d605058dbef0), 버전 2023-08-28; 확인일 2026-11-19).

전임상 연구에서는 악성 말초신경초종 세포주와 탈분화 지방육종 세포주에서 성장 억제가 보고되었습니다. 그러나 이는 세포 수준의 결과이며, 지방육종 환자를 대상으로 sorafenib을 직접 평가한 시험은 없습니다.

임상 신호는 연성조직육종 전체를 대상으로 한 2상 시험에서만 나왔습니다. 지방육종은 이 시험에서 소수 하위군에 불과했고, 효과는 제한적이며 미미했습니다. 따라서 지방육종에 대한 근거는 약합니다.

## 임상시험 근거

지방육종만을 대상으로 한 임상시험은 없습니다. 아래는 연성조직육종 전체를 대상으로 한 시험으로, 간접 근거일 뿐입니다.

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00217620](https://clinicaltrials.gov/study/NCT00217620) | Phase 2 | 완료 | 51 | 진행성 연성조직육종에서 sorafenib 단독 단일군 시험. 지방육종 특이적 결과가 아니며 조직형이 혼합됨 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [21751200](https://pubmed.ncbi.nlm.nih.gov/21751200/) | 2012 | Phase 2 시험 (SWOG S0505) | Cancer | 진행성 연성조직육종에서 sorafenib 평가 |
| [24554062](https://pubmed.ncbi.nlm.nih.gov/24554062/) | 2014 | Phase 1 시험 | Ann Surg Oncol | 사지 국소 진행 연성조직육종에서 수술 전 방사선 + sorafenib 병용 |
| [22987955](https://pubmed.ncbi.nlm.nih.gov/22987955/) | 2012 | Review | Ann Oncol | 연성조직육종의 조직형별 치료 동향 |
| [24712007](https://pubmed.ncbi.nlm.nih.gov/24712007/) | 2014 | Review | Magyar Onkologia | 조직형에 따른 연성조직육종 약물치료 |
| [18413802](https://pubmed.ncbi.nlm.nih.gov/18413802/) | 2008 | 전임상 | Mol Cancer Ther | 악성 말초신경초종 및 탈분화 지방육종 세포주에서 성장 및 MAPK 신호 억제 |
| [23416162](https://pubmed.ncbi.nlm.nih.gov/23416162/) | 2013 | 전임상 | Am J Pathol | 탈분화 지방육종 이종이식 모델과 PI3K 경로 억제 반응 |
| [36003796](https://pubmed.ncbi.nlm.nih.gov/36003796/) | 2022 | Review (전임상) | Front Oncol | 육종 PDOX 마우스 모델과 palbociclib 병용 전략 |

<!-- review:begin kr-lt-20261225-sorafenib-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Sorafenib을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03518502](https://clinicaltrials.gov/study/NCT03518502) | Sorafenib Monotherapy vs. TACE-sorafenib Sequential Therapy for HCC With Metastasis | Phase 4 | Unknown | 130 | Korea University Ansan Hospital · Soonchunghyang University Bucheon Hospital · Keimyung University Dongsan Hospital 외 3곳 | 2012-03-01 – 2022-02-28 |
| [NCT00858871](https://clinicaltrials.gov/study/NCT00858871) | First Line Hepato Cellular Carcinoma (HCC) | Phase 3 | Completed | 1714 | Local Institution | 2009-05 – 2013-09 |
| [NCT03298451](https://clinicaltrials.gov/study/NCT03298451) | Study of Durvalumab and Tremelimumab as First-line Treatment in Patients With Advanced Hepatocellular Carcinoma | Phase 3 | Active Not Recruiting | 1324 | Research Site | 2017-10-11 – 2027-12-31 |
| [NCT00692770](https://clinicaltrials.gov/study/NCT00692770) | Sorafenib as Adjuvant Treatment in the Prevention Of Recurrence of Hepatocellular Carcinoma (STORM) | Phase 3 | Completed | 1114 | Goyang-si · Seoul · Busan 외 2곳 | 2008-08-15 – 2014-11-28 |
| [NCT00699374](https://clinicaltrials.gov/study/NCT00699374) | Study Of Sunitinib Malate Versus Sorafenib In Patients With Inoperable Liver Cancer | Phase 3 | Terminated | 1075 | Pfizer Investigational Site | 2008-07 – 2011-12 |
| [NCT01009593](https://clinicaltrials.gov/study/NCT01009593) | Efficacy and Tolerability of ABT-869 Versus Sorafenib in Advanced Hepatocellular Carcinoma (HCC) | Phase 3 | Terminated | 1035 | Site Reference ID/Investigator# 23447 · Site Reference ID/Investigator# 39003 · Site Reference ID/Investigator# 23445 외 9곳 | 2010-01 – 2012-07 |
| [NCT01761266](https://clinicaltrials.gov/study/NCT01761266) | A Multicenter, Open-Label, Phase 3 Trial to Compare the Efficacy and Safety of Lenvatinib (E7080) Versus Sorafenib in First-line Treatment of Particip… | Phase 3 | Completed | 954 | Facility # 1 · Facility # 2 · Facility # 3 외 5곳 | 2013-03-01 – 2021-03-10 |
| [NCT00300885](https://clinicaltrials.gov/study/NCT00300885) | A Randomized Controlled Trial Comparing Safety and Efficacy of Carboplatin and Paclitaxel Plus or Minus Sorafenib (BAY 43-9006) in Chemonaive Patients… | Phase 3 | Terminated | 926 | Seoul | 2006-02 – 2009-02 |
| [NCT03755791](https://clinicaltrials.gov/study/NCT03755791) | Study of Cabozantinib in Combination With Atezolizumab Versus Sorafenib in Participants With Advanced Hepatocellular Carcinoma (HCC) Who Have Not Rece… | Phase 3 | Active Not Recruiting | 837 | Exelixis Clinical Site #157 · Exelixis Clinical Site #127 · Exelixis Clinical Site #77 외 8곳 | 2018-06-10 – 2026-07-31 |
| [NCT02576509](https://clinicaltrials.gov/study/NCT02576509) | An Investigational Immuno-therapy Study of Nivolumab Compared to Sorafenib as a First Treatment in Patients With Advanced Hepatocellular Carcinoma | Phase 3 | Completed | 743 | Local Institution - 0117 · Local Institution - 0125 · Local Institution - 0116 외 5곳 | 2015-12-07 – 2024-02-07 |
| [NCT00901901](https://clinicaltrials.gov/study/NCT00901901) | Nexavar-Tarceva Combination Therapy for First Line Treatment of Patients Diagnosed With Hepatocellular Carcinoma | Phase 3 | Completed | 732 | Goyang-si · Seoul | 2009-05-21 – 2018-05-23 |
| [NCT04039607](https://clinicaltrials.gov/study/NCT04039607) | A Study of Nivolumab in Combination With Ipilimumab in Participants With Advanced Hepatocellular Carcinoma | Phase 3 | Completed | 732 | Local Institution - 0143 · Local Institution - 0167 · Local Institution - 0062 외 6곳 | 2019-09-30 – 2026-07-09 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 60건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-sorafenib-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200800233 | 넥사바정200밀리그램(소라페닙토실레이트(미분화)) | 빨강색의 원형 필름코팅정 | 바이엘코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200800233/EE) | 유효 |
| 202007416 | 소라닙정200밀리그램(소라페닙토실레이트(미분화)) | 분홍색의 원형 필름코팅정 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202007416/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (다중 키나제 억제제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-sorafenib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Sorafenib의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M257069]소라페닙토실레이트(미분화) | 2 |
| 업체 | 바이엘코리아(주) | 1 |
| 업체 | 한미약품(주) | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-sorafenib-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 조회에서 총 509건이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - Major: Dolasetron
  - Moderate: Famotidine, Loperamide, Dexamethasone, Bisacodyl, Cholic Acid, Clarithromycin, Picosulfuric acid, Levofloxacin, Palonosetron, Naltrexone, Lactulose 등
  - Minor: Dapagliflozin, Naloxegol, Metronidazole

허가사항상의 경고 및 금기는 이번 데이터에 포함되지 않았으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
지방육종을 직접 대상으로 한 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 연성조직육종 전체 2상 시험에서도 지방육종 하위군의 효과는 제한적이고 미미했습니다.

**진행하려면 필요한 것:**
- 지방육종 환자를 대상으로 한 직접적인 임상 또는 전임상 근거
- 연성조직육종 2상 시험에서 지방육종 하위군 결과의 별도 분석
- 허가사항(경고, 금기)과 상세 작용 기전 데이터 확보

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Nexavar (sorafenib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b50667e4-5ebc-4968-a646-d605058dbef0) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

