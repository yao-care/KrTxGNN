---
layout: default
title: Sirolimus
parent: 모델 예측만 (L5)
nav_order: 694
evidence_level: L5
indication_count: 6
monitor_inn: "Sirolimus"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "uterine corpus perivascular epithelioid cell tumor", "benign PEComa", "lung PEComa", "vulva sarcoma"]
last_modified_at: 2026-11-24
description: "Sirolimus: 예측 신규 적응증 지방육종 (liposarcoma) (근거 수준 L5). 기존 적응증: 1. 13세 이상 신장이식 환자에서의 장기 거부반응 예방. ○ 면역학적 위험이 낮거나 중등도인 환자:…"
---

# Sirolimus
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

## Sirolimus: 지방육종 (liposarcoma)
{: .text-alpha }

## 한 문장 요약

Sirolimus는 mTOR 억제제 계열의 약물입니다. TxGNN 모델은 **지방육종(liposarcoma)**에 효과가 있을 수 있다고 예측합니다. 다만 이 질환을 직접 검증한 발표된 연구는 아직 없어, 현재 근거 수준은 **L5(모델 예측 단계)**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 13세 이상 신장이식 환자에서의 장기 거부반응 예방. ○ 면역학적 위험이 낮거나 중등도인 환자: 초기에는 사이클로스포린 및 코르티코스테로이드제와의 병용요 법이 권장되며, 이식 후 2~4개월 이내에 사이클로스포린의 투여를 철회한다. ○ 면역학적 위험이 높은 환자: 이식 후 첫 1년… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201803186/EE)) |
| 예측 신규 적응증 | 지방육종 (liposarcoma) |
| TxGNN 예측 점수 | 0.9989 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 sirolimus는 mTORC1을 억제하는 약물입니다.

지방육종을 포함한 연부조직육종에서는 mTOR/PI3K 경로 활성화와 MDM2/CDK4 공동 신호전달이 관련된 것으로 알려져 있습니다. 이 때문에 mTOR 억제가 기전상 시도해 볼 만한 접근으로 볼 수 있습니다. 특히 병용요법에서 가능성이 거론됩니다.

다만 이는 기전에 근거한 추정일 뿐입니다. 지방육종에서 sirolimus의 효능을 직접 확인한 발표된 연구는 현재 확인되지 않았습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT02821507](https://clinicaltrials.gov/study/NCT02821507) | Phase 2 | 완료 | 70 | 전이성 또는 절제 불가능한 점액성 지방육종·연골육종에서 sirolimus + cyclophosphamide 병용의 단일군 시험. 결과는 공개되지 않았고, 병용요법이라 sirolimus 단독 기여를 분리할 수 없음 |

이 시험은 결과가 게시·발표되지 않아 근거 수준 판정에는 반영하지 않았습니다.

## 문헌 근거

지방육종에서 sirolimus의 효과를 직접 검증한 문헌은 없습니다. 아래는 간접적인 참고 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [39796641](https://pubmed.ncbi.nlm.nih.gov/39796641/) | 2024 | Review | Cancers | 연부조직육종의 새로운 치료제 전반을 정리한 종설 |
| [37222206](https://pubmed.ncbi.nlm.nih.gov/37222206/) | 2023 | Review | Current Opinion in Oncology | 진행성 육종에 대한 최근 표적치료 임상시험 개관 |
| [16434506](https://pubmed.ncbi.nlm.nih.gov/16434506/) | 2006 | RCT | JASN | 신장이식 환자에서 cyclosporine 조기 중단 후 sirolimus 사용 시 암 발생 위험 감소 (육종 직접 근거 아님) |
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Review | Bulletin du Cancer | 희귀 결합조직 종양과 육종의 표적치료 종설 |

<!-- review:begin kr-lt-20261225-sirolimus-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Sirolimus을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00698607](https://clinicaltrials.gov/study/NCT00698607) | Efficacy of Xience/Promus Versus Cypher in rEducing Late Loss After stENTing | Phase 4 | Completed | 1466 | Seoul National University Hospital | 2008-06 – 2014-04 |
| [NCT01145079](https://clinicaltrials.gov/study/NCT01145079) | A New Strategy Regarding Discontinuation of Dual Antiplatelet | Phase 4 | Completed | 982 | Severance Cardiovascular Hospital, Yonsei University College of Medicine | 2009-05 – 2012-01 |
| [NCT01363752](https://clinicaltrials.gov/study/NCT01363752) | A Study Looking at Kidney Function in Kidney Transplant Recipients Who Are Taking Anti-rejection Medication Including Tacrolimus and With or Without S… | Phase 4 | Completed | 853 | 5245 · 5243 · 5242 외 2곳 | 2011-03-08 – 2013-09-18 |
| [NCT05193565](https://clinicaltrials.gov/study/NCT05193565) | Study to Compare the Efficacy and Safety After Conversion to RaparoBell® or My-Rept® in Kidney Transplant Patients | Phase 4 | Active Not Recruiting | 206 | Samsung Medical Center, Sungkyunkwan University School of Medicine, 81 Irwon-ro, Gangnam-gu, Seoul 06351, South Korea | 2021-11-19 – 2026-11 |
| [NCT04700709](https://clinicaltrials.gov/study/NCT04700709) | Efficacy and Safety of Sirolimus Plus CNI Compared With MMF Plus CNI in ABO-i Kidney Transplant Recipients. | Phase 4 | Unknown | 158 | Severance Hospital | 2021-01 – 2025-01 |
| [NCT01502904](https://clinicaltrials.gov/study/NCT01502904) | Neointimal Coverage After Implantation of Biolimus Eluting Stent With Biodegradable Polymer: Optical Coherence Tomographic Assessment According to the… | Phase 4 | Completed | 120 | Severance Hospital | 2010-07 – 2015-06 |
| [NCT01180049](https://clinicaltrials.gov/study/NCT01180049) | Comparison Of 2 Doses Of Temsirolimus (Torisel) In Patients With Mantle Cell Lymphoma | Phase 4 | Completed | 101 | Severance Hospital, Yonsei University · Samsung Medical Center | 2011-03 – 2018-06 |
| [NCT00485004](https://clinicaltrials.gov/study/NCT00485004) | Focal In-stent Restenosis After Drug-Eluting Stent | Phase 4 | Completed | 100 | Soonchunhyang University Bucheon Hospital · Choeng Ju St.Mary's Hospital · Kangwon National University Hospital 외 11곳 | 2007-03 – 2011-03 |
| [NCT01856374](https://clinicaltrials.gov/study/NCT01856374) | Serial EValuation of multiplE Coronary Artery Diseases by an Optical Coherence Tomography; Assessment of the Changes of de Novo Lesions and Comparison… | Phase 4 | Completed | 60 | Severance Hospital | 2011-08 – 2014-10 |
| [NCT02688881](https://clinicaltrials.gov/study/NCT02688881) | Study to Evaluate the Safety and Efficacy of Sirolimus, in Subject With Refractory Solid Tumors | Phase 4 | Completed | 6 | Samsung Medical Center | 2017-02-05 – 2021-02-24 |
| [NCT00631371](https://clinicaltrials.gov/study/NCT00631371) | Study Comparing Bevacizumab + Temsirolimus vs. Bevacizumab + Interferon-Alfa In Advanced Renal Cell Carcinoma Subjects | Phase 3 | Completed | 791 | Samsung Medical Center · Yonsei University Health System-Severance Hospital | 2008-04 – 2015-04 |
| [NCT00474786](https://clinicaltrials.gov/study/NCT00474786) | Temsirolimus Versus Sorafenib As Second-Line Therapy In Patients With Advanced RCC Who Have Failed First-Line Sunitinib | Phase 3 | Completed | 512 | Pfizer Investigational Site | 2007-09 – 2013-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 28건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-sirolimus-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201803186 | 라파로벨정2밀리그램(시롤리무스) | 삼각형의 황색 또는 미황색 당의정 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201803186/EE) | 유효 |
| 201904571 | 라파로벨정1밀리그램(시롤리무스) | 삼각형의 흰색 또는 거의 흰색의 당의정 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201904571/EE) | 유효 |
| 202000918 | 라파로벨정0.5밀리그램(시롤리무스) | 삼각형의 옅은 갈색 당의정 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202000918/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-sirolimus-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Sirolimus의 자료에는 허가 3건이 있고, 그중 3건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M096307]시롤리무스 | 2 |
| 주성분 (MFDS 원문) | [M269901]시롤리무스 | 1 |
| 업체 | (주)종근당 | 3 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-sirolimus-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었습니다. 주요(Major) 등급 예시는 다음과 같습니다.
  - Amphotericin B 및 Amphotericin B (lipid complex)
  - Mesalazine
  - Balsalazide
  - Clarithromycin
- 중등도(Moderate) 등급에는 Acarbose, Hydrocortisone, Metformin, Pioglitazone, Dexamethasone, Cimetidine 등이 있습니다.

경고 및 금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 지방육종에서 sirolimus를 직접 검증한 발표된 연구가 없어 근거 수준은 L5입니다. 유일한 관련 시험(NCT02821507)은 병용요법 단일군 시험이며 결과가 공개되지 않았습니다.
- 기전상 타당성은 있으나, 이것만으로 임상 적용을 권고하기는 어렵습니다.

**진행하려면 필요한 것:**
- NCT02821507의 결과 공개 여부 확인 및 sirolimus 단독 기여도 평가
- 지방육종 환자를 대상으로 한 sirolimus 직접 연구(전임상 또는 임상)
- 상세한 작용 기전 데이터 확보
- 허가사항의 경고·금기 정보 확인 및 약물 상호작용 관리 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

