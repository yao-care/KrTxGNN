---
layout: default
title: Decitabine
parent: 모델 예측만 (L5)
nav_order: 255
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Decitabine: 예측 신규 적응증 소아 불응성 혈구감소증 (Refractory Cytopenia of Childhood) (근거 수준 L5). 기존 적응증: 1. 다음과 같은 골수형성이상증후군의 치료 이전 치료 경험 여부에 상관없이, 원발성 또는 속발성…"
monitor_inn: "DECITABINE"
predicted_indications: ["refractory cytopenia of childhood"]
---

# Decitabine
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

## Decitabine: 골수이형성증후군에서 소아 불응성 혈구감소증으로
{: .text-alpha }

## 한 문장 요약

Decitabine은 DNA 메틸기전이효소를 억제하는 저메틸화제로, 골수이형성증후군(MDS) 치료에 사용되는 약물입니다.
TxGNN 모델은 **소아 불응성 혈구감소증(Refractory Cytopenia of Childhood)**에 효과가 있을 수 있다고 예측하며, 현재 등록된 임상시험은 없고 **2편의 문헌**(코호트 연구 1편, 증례 보고 1편)이 이 방향을 지지합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 다음과 같은 골수형성이상증후군의 치료 이전 치료 경험 여부에 상관없이, 원발성 또는 속발성 골수형성이상증후군으로서 French-American-British (FAB) 분류에 따른 불응성빈혈(RA), 불응성 철아구성 빈혈(RARS), 골수아구과잉불응성빈혈(RAEB), 형질… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201708127/EE)) |
| 예측 신규 적응증 | 소아 불응성 혈구감소증 (Refractory Cytopenia of Childhood) |
| TxGNN 예측 점수 | 0.9903 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold (연구 질문 단계) |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Decitabine 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “데시타빈은 인산화된 후 DNA에 직접 삽입되고 DNA methyltransferase를 억제하여 DNA의 저메틸화와 세포 분화 또는 세포자멸사를 유발함으로써 항종양 효과를 나타내는 것으로 여겨진다. 데시타빈은 시험관 내에서 DNA 메틸화를 억제하며, 이는 DNA 합성을 크게 억제하지 않는 농도에서 달성된다.” 영어 원문: "Decitabine is believed to exert its antineoplastic effects after phosphorylation and direct incorporation into DNA and inhibition of DNA methyltransferase, causing hypomethylation of DNA and cellular differentiation or apoptosis. Decitabine inhibits DNA methylation in vitro, which is achieved at concentrations that do not cause major suppression of DNA synthesis." ([DailyMed: decitabine prescribing information, BluePoint Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5975fa81-1e29-4d56-e063-6394a90a9cd5), 버전 2026-11-03; 확인일 2026-11-19). 알려진 약리학에 따르면 Decitabine은 DNA 메틸기전이효소를 억제하는 저메틸화제이며, 이미 MDS 치료에 쓰이고 있습니다. 아래 기전 설명은 제공된 원자료가 아니라 이 일반 지식에 근거한 추론입니다.

소아 불응성 혈구감소증(RCC)은 소아 MDS에서 가장 흔한 아형입니다. 비정상적인 DNA 메틸화와 클론성 조혈, 비효율적 조혈이라는 질환 생물학이 성인 MDS와 겹치므로, 기전상 적용 가능성이 있습니다. 다만 소아 환자의 약동학, 안전성, 장기 영향은 별도 검증이 필요합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [35624441](https://pubmed.ncbi.nlm.nih.gov/35624441/) | 2022 | 코호트 연구 | BMC Pediatrics | 소아 MDS에서 동종 조혈모세포이식 전 가교요법으로 Decitabine과 최소 골수억제 요법을 병용한 단일 기관 10년 경험 보고 |
| [42125547](https://pubmed.ncbi.nlm.nih.gov/42125547/) | 2026 | 증례 보고 | Experimental and Therapeutic Medicine | 조혈모세포이식이나 면역억제요법을 받을 수 없는 8세 소아 MDS(RCC) 환자에서 Decitabine 단독요법 사례 |

<!-- review:begin kr-lt-20261225-decitabine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Decitabine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02472145](https://clinicaltrials.gov/study/NCT02472145) | An Efficacy and Safety Study of Decitabine (DACOGEN) Plus Talacotuzumab (JNJ-56022473; Anti CD123) Versus Decitabine (DACOGEN) Alone in Participants W… | Phase 2/3 | Completed | 326 | Busan · Daegu · Hwasun Gun 외 1곳 | 2015-08-04 – 2018-01-25 |
| [NCT02785900](https://clinicaltrials.gov/study/NCT02785900) | Vadastuximab Talirine (SGN-CD33A; 33A) Combined With Azacitidine or Decitabine in Older Patients With Newly Diagnosed Acute Myeloid Leukemia | Phase 3 | Terminated | 240 | Keimyung University Dongsan Medical Center · Yeungnam University Medical Center · Chungnam National University Hospital 외 7곳 | 2016-05 – 2017-10-03 |
| [NCT02608268](https://clinicaltrials.gov/study/NCT02608268) | Phase I-Ib/II Study of MBG453 as Single Agent and in Combination With PDR001 in Patients With Advanced Malignancies | Phase 1/2 | Terminated | 252 | Novartis Investigative Site | 2015-11-23 – 2022-08-30 |
| [NCT04113616](https://clinicaltrials.gov/study/NCT04113616) | An Open-Label, Multicenter, Phase 1b/2 Study of the Safety and Efficacy of KRT-232 When Administered Alone and in Combination With Low-Dose Cytarabine… | Phase 1/2 | Terminated | 70 | Inje University Busan Paik Hospital · Seoul National University Hospital · Samsung Medical Center 외 1곳 | 2019-09-25 – 2023-09-27 |
| [NCT06712121](https://clinicaltrials.gov/study/NCT06712121) | Venetoclax and Decitabine in R/R T-ALL | Phase 2 | Recruiting | 28 | Seoul National University Bundang Hospital · Seoul National University Hospital | 2025-01-30 – 2028-08-31 |
| [NCT06941688](https://clinicaltrials.gov/study/NCT06941688) | Evaluating the Effectiveness of Decitabine With Gemcitabine, Oxaliplatin for Relapsed/Refractory Peripheral T-cell Lymphoma | Phase 2 | Terminated | 17 | Seoul National University Hospital | 2020-11-13 – 2024-12-30 |
| [NCT01277484](https://clinicaltrials.gov/study/NCT01277484) | Dose Finding Study of Post-BMT Decitabine Maintenance Treatment in Higher-risk MDS and MDS/AML | Phase 1 | Unknown | 19 | Seoul St. Mary's Hospital | 2011-01 – 2015-12 |
| [NCT03282825](https://clinicaltrials.gov/study/NCT03282825) | Clinical Study of Decitabine and Paclitaxel Combination Therapy | Phase 1 | Unknown | 18 | Yonsei University Health System, Severance Hospital | 2017-03-28 – 2018-05 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 8건이 확인되었고 그중 8건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-decitabine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201708127 | 데비킨주(데시타빈) | 흰색 또는 거의 흰색의 동결건조 분말이 무색투명한 유리 바이알에 들어 있… | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201708127/EE) | 유효 |
| 201803088 | 데시리드주40밀리그램(데시타빈) | 흰색 또는 거의 흰색의 가루가 투명한 바이알에 들어있는 쓸 때 녹여 쓰는… | (주)삼양바이오팜 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201803088/EE) | 유효 |
| 200906541 | 다코젠주(데시타빈) | 흰색의 덩어리 또는 가루가 무색 유리 바이알에 들어 있는 주사제 | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200906541/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 계열의 뉴클레오시드 유사체 (저메틸화제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 (지식 그래프상 호중구감소증, 혈소판감소증, 무과립구증이 금기 관련 질환으로 연결되어 있어 골수억제 가능성에 유의) |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | CBC(분류 포함), 간·신기능 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-decitabine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Decitabine의 자료에는 허가 3건이 있고, 그중 3건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M213782]데시타빈 | 3 |
| 업체 | (주)보령 | 1 |
| 업체 | (주)삼양바이오팜 | 1 |
| 업체 | (주)한국얀센 | 1 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-decitabine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 조회에서 총 100건이 확인되었으며, 이 중 일부를 나열합니다.
  - 주요(Major): Deferiprone, Samarium (153Sm) lexidronam, Adalimumab, Baricitinib
  - 중등도(Moderate): Palifermin, Strontium chloride Sr-89, Mercaptopurine, Roflumilast, Chloramphenicol, Zidovudine, Ganciclovir, Gemcitabine, Azathioprine, Aldesleukin, Alemtuzumab 등
- **지식 그래프 기반 금기 관련 질환** (허가 문구가 아닌 지식 그래프 연결 정보): 신장 질환, 간 질환, 담낭 질환, 혈소판감소증, 당뇨병, 당뇨병성 케톤산증, 호중구감소증, 무과립구증, 농뇨관(pyoureter)

주요 경고와 금기 등 허가사항 기반 정보는 이번 데이터에 포함되지 않았으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold (연구 질문 단계)**

**사유:**
TxGNN 점수는 높지만 등록된 임상시험이 없고, 문헌도 소규모 코호트 1편과 증례 보고 1편에 그칩니다. 허가사항 기반 안전성 정보와 작용 기전 데이터도 확보되지 않아 안전성 심사를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항 문서 확보 및 경고·금기 정보 분석 (현재 진행을 막는 핵심 공백)
- DrugBank 등에서 상세 작용 기전(MOA) 데이터 확보
- 소아 RCC에서 Decitabine의 효능과 안전성을 평가하는 전향적 연구 설계 검토
- 소아 환자 대상 용량, 골수억제 모니터링 계획 수립
- 기존 허가 적응증의 정확한 문구 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: decitabine prescribing information, BluePoint Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5975fa81-1e29-4d56-e063-6394a90a9cd5) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 8건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

