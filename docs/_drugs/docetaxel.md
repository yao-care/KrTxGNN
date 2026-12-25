---
layout: default
title: Docetaxel
parent: 높은 근거 (L1-L2)
nav_order: 284
drugbank_id: DB01248
evidence_level: L2
indication_count: 7
monitor_inn: "Docetaxel"
predicted_indications: ["Ewing sarcoma", "primary pulmonary lymphoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "pulmonary blastoma", "rhabdomyosarcoma (disease)", "embryonal extrahepatic bile duct rhabdomyosarcoma", "parameningeal embryonal rhabdomyosarcoma"]
last_modified_at: 2026-11-24
description: "Docetaxel: 예측 신규 적응증 유잉 육종 (Ewing sarcoma) (근거 수준 L2). 기존 적응증: １. 유방암 ○ 국소적으로 진행된 또는 전이성 유방암 1) 독소루비신과 병용하여 국소적으로 진행된 또는…"
---

# Docetaxel
{: .fs-9 }

근거 수준: **L2** | 예측 적응증: **7** 건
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

## Docetaxel: 미세소관 안정화 항종양제 → 유잉 육종 (Ewing sarcoma)
{: .text-alpha }

## 한 문장 요약

Docetaxel은 미세소관을 안정화하여 세포분열을 막는 항종양 약물입니다.
TxGNN 모델은 **유잉 육종(Ewing sarcoma)**에 효과가 있을 수 있다고 예측하며(예측 점수 0.9990), 이 방향과 관련된 **임상시험 8건**과 **문헌 20편**이 확인되었습니다. 다만 대부분 gemcitabine 등과 병용한 소규모 2상 연구입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | １. 유방암 ○ 국소적으로 진행된 또는 전이성 유방암 1) 독소루비신과 병용하여 국소적으로 진행된 또는 전이된 유방암의 1차 치료 2) HER2(Human Epidermal growth factor Receptor 2 protein)가 과발현(IHC 3+ 또는 FISH 양성)되고… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201001267/EE)) |
| 예측 신규 적응증 | 유잉 육종 (Ewing sarcoma) |
| TxGNN 예측 점수 | 0.9990 |
| 근거 수준 | L2 |
| 한국 시판 현황 | 시판 중 (유효 허가 13건 / 전체 13건) |
| 허가증 수 | 13건 (유효 13건) |
| 권장 결정 | Proceed with Guardrails |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 수집되어 있지 않습니다. 알려진 정보에 따르면 docetaxel은 탁산 계열 항종양제로, 미세소관을 안정화하여 증식이 빠른 암세포의 분열을 억제합니다.

유잉 육종은 증식 속도가 빠른 소아·청소년 육종입니다. 전임상 연구에서는 gemcitabine을 먼저 투여한 뒤 docetaxel을 투여하면 육종 세포에서 상승적인 세포독성이 나타났습니다(PMID 15117993). 재발·불응성 소아 육종에서 gemcitabine + docetaxel 병용을 평가한 2상 연구가 여러 건 있습니다.

다만 이들 연구는 대부분 규모가 작고 여러 조직형이 섞여 있으며 병용요법 기반이어서, docetaxel 단독의 기여도는 분명하지 않습니다. 3상 근거는 없습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00073983](https://clinicaltrials.gov/study/NCT00073983) | Phase 2 | 완료 | 54 | 재발성 유잉 육종·골육종·연골육종에서 gemcitabine 후 docetaxel 순차 투여 |
| [NCT03449901](https://clinicaltrials.gov/study/NCT03449901) | Phase 2 | 완료 | 98 | 연부조직 육종·골육종·유잉 육종 등에서 ADI-PEG 20 + gemcitabine + docetaxel |
| [NCT00002825](https://clinicaltrials.gov/study/NCT00002825) | Phase 2 | 완료 | 20 | 소아 재발성 고형암에서 docetaxel 단독 |
| [NCT00014456](https://clinicaltrials.gov/study/NCT00014456) | Phase 1 | 완료 | 35 | 진행성 고형암에서 docetaxel + gemcitabine + filgrastim 용량 증량 |
| [NCT02511132](https://clinicaltrials.gov/study/NCT02511132) | Phase 2 | 완료 | 22 | 전이성 유잉 육종에서 Vigil vs gemcitabine + docetaxel (docetaxel 관련성 불명확) |
| [NCT00049296](https://clinicaltrials.gov/study/NCT00049296) | Phase 1 | 완료 | 26 | 진행성 암에서 thalidomide + docetaxel 약동학 |
| [NCT05116800](https://clinicaltrials.gov/study/NCT05116800) | Phase 2 | 철회 | 0 | 9-ING-41 + gemcitabine/docetaxel (등록 없음) |
| [NCT04183062](https://clinicaltrials.gov/study/NCT04183062) | Phase 2 | 철회 | 0 | BIO-11006 + gemcitabine/docetaxel (등록 없음) |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [22363068](https://pubmed.ncbi.nlm.nih.gov/22363068/) | 2012 | Phase 2 | The Oncologist | 재발성 유잉 육종·골육종·연골육종에서 gemcitabine 후 docetaxel (SARC 003) |
| [28787430](https://pubmed.ncbi.nlm.nih.gov/28787430/) | 2017 | Phase 2 | Br J Cancer | 고위험 신규 진단 유잉 육종에서 gemcitabine + docetaxel 포함 강화 화학요법 (GEIS-21) |
| [25164234](https://pubmed.ncbi.nlm.nih.gov/25164234/) | 2014 | Phase 2 | BMC Cancer | 재발·불응성 유잉 육종 계열 종양에서 docetaxel + irinotecan |
| [18521364](https://pubmed.ncbi.nlm.nih.gov/18521364/) | 2003 | Phase 2 | Sarcoma | 재발·불응성 유잉 종양에서 docetaxel 단독 (14명) |
| [18484657](https://pubmed.ncbi.nlm.nih.gov/18484657/) | 2008 | 코호트/증례군 | Cancer | 소아·청년 불응성 골육종에서 gemcitabine + docetaxel |
| [22302783](https://pubmed.ncbi.nlm.nih.gov/22302783/) | 2012 | 후향 연구 | Pediatr Blood Cancer | 재발·불응성 소아 육종에서 GEMDOX |
| [15117993](https://pubmed.ncbi.nlm.nih.gov/15117993/) | 2004 | 전임상·임상 | J Clin Oncol | gemcitabine → docetaxel 순차 투여의 상승적 세포독성 |
| [32386107](https://pubmed.ncbi.nlm.nih.gov/32386107/) | 2020 | Phase 2 | Pediatr Blood Cancer | 재발성 유잉 육종에서 gemcitabine + nab-paclitaxel (docetaxel 아님) |
| [20132000](https://pubmed.ncbi.nlm.nih.gov/20132000/) | 2010 | Review | Expert Rev Anticancer Ther | 연부조직 육종 화학요법의 역할 |

<!-- review:begin kr-lt-20261225-docetaxel-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Docetaxel을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01660542](https://clinicaltrials.gov/study/NCT01660542) | An Open-label, Multi-center Phase Ⅳ Trial to Evaluate the Efficacy and Safety of Sequential Neoadjuvant Chemotherapy With Docetaxel(Monotaxel®) After… | Phase 4 | Completed | 96 | Severance hospital | 2011-04 – 2015-06 |
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Seoul National University Bundang Hospital · Seoul National Uni Hospital · Yonsei University Severance Hospital 외 3곳 | 2011-11-08 – 2024-11-28 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Seoul National University Bundang Hospital · Seoul National University Hospital · Severance Hospital 외 2곳 | 2008-04 – 2014-07 |
| [NCT00312208](https://clinicaltrials.gov/study/NCT00312208) | Docetaxel in Breast Cancer | Phase 3 | Completed | 3299 | Sanofi-Aventis | 2001-11 – 2013-10 |
| [NCT00021255](https://clinicaltrials.gov/study/NCT00021255) | Combination Chemotherapy With or Without Trastuzumab in Treating Women With Breast Cancer | Phase 3 | Completed | 3222 | Sanofi-Aventis Administrative Office | 2001-04 – 2014-12 |
| [NCT00744497](https://clinicaltrials.gov/study/NCT00744497) | Randomized Study Comparing Docetaxel Plus Dasatinib to Docetaxel Plus Placebo in Castration-resistant Prostate Cancer | Phase 3 | Completed | 1930 | Local Institution | 2008-10 – 2015-07 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | National Cancer Center; Medical Oncology · Ajou Uni Hospital; Medical Oncology · Seoul National Uni Hospital; Dept. of Internal Medicine/Hematology/Oncology 외 2곳 | 2014-01-31 – 2021-06-04 |
| [NCT00312377](https://clinicaltrials.gov/study/NCT00312377) | ZACTIMA (an Anti-EGFR / Anti-VEGF Agent) Combined With Docetaxel Compared to Docetaxel in Non-small Cell Lung Cancer | Phase 3 | Completed | 1690 | Research Site | 2006-05 – 2014-03 |
| [NCT00617669](https://clinicaltrials.gov/study/NCT00617669) | A Phase III Trial of ZD4054 (Zibotentan) (Endothelin A Antagonist) and Docetaxel in Metastatic Hormone Resistant Prostate Cancer | Phase 3 | Completed | 1494 | Research Site | 2008-01 – 2011-07 |
| [NCT06925737](https://clinicaltrials.gov/study/NCT06925737) | A Clinical Study of Ifinatamab Deruxtecan (I-DXd) in People With Metastatic Prostate Cancer (MK-2400-001) | Phase 3 | Recruiting | 1440 | Chonnam National University Hwasun Hospital ( Site 0794) · The Catholic University of Korea St. Mary s Hospital ( Site 0795) · Asan Medical Center ( Site 0791) 외 3곳 | 2025-05-13 – 2031-01-06 |
| [NCT03740165](https://clinicaltrials.gov/study/NCT03740165) | Study of Chemotherapy With Pembrolizumab (MK-3475) Followed by Maintenance With Olaparib (MK-7339) for the First-Line Treatment of Women With BRCA Non… | Phase 3 | Completed | 1367 | Seoul National University Bundang Hospital ( Site 2404) · Seoul National University Hospital ( Site 2403) · Severance Hospital Yonsei University Health System ( Site 2400) 외 2곳 | 2018-12-18 – 2026-06-16 |
| [NCT00805194](https://clinicaltrials.gov/study/NCT00805194) | LUME-Lung 1: BIBF 1120 Plus Docetaxel as Compared to Placebo Plus Docetaxel in 2nd Line Non Small Cell Lung Cancer | Phase 3 | Completed | 1314 | Gachon University Gil Medical Center · VHS Medical Center · The Catholic University of Korea, Seoul St.Mary's Hospital | 2008-12-03 – 2017-11-13 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 198건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-docetaxel-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201001267 | 탁셀로주(도세탁셀삼수화물) | 황색~황갈색을 나타내는 투명한 유상의 본액이 들어있는 바이알과 맑고 투명… | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201001267/EE) | 유효 |
| 200907781 | 탁소젠주사 (도세탁셀삼수화물) | 황색～황갈색을 나타내는 투명한 유상액의 본액이 들어있는 바이알과 맑고 투… | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200907781/EE) | 유효 |
| 201004765 | 뉴탁셀에이주(도세탁셀삼수화물)(수출용) | 황색~황갈색을 나타내는 투명한 유상색의 본액이 들어있는 바이알과 맑고 투… | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201004765/EE) | 유효 |
| 201502916 | 베로탁셀1-바이알주(수출용) | 무색투명한 바이알에 든 황색 내지 황갈색을 띤 맑은 유상액 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502916/EE) | 유효 |
| 201110777 | 디탁셀1-바이알주(도세탁셀삼수화물) | 무색투명한 바이알에 든 미황색 - 황갈색을 띤 맑은 유상의 주사제 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201110777/EE) | 유효 |

위 표는 허가 13건 중 5건입니다.

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (탁산 계열) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항을 참조하세요 (일반적으로 CBC, 간기능 확인) |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-docetaxel-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Docetaxel의 자료에는 허가 13건이 있고, 그중 13건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M246487]도세탁셀삼수화물 | 6 |
| 주성분 (MFDS 원문) | [M249007]도세탁셀무수물 | 5 |
| 주성분 (MFDS 원문) | [M259927]도세탁셀수화물 | 1 |
| 주성분 (MFDS 원문) | [M256208]도세탁셀무수화물 | 1 |
| 업체 | (주)삼양바이오팜 | 3 |
| 업체 | (주)종근당 | 2 |
| 업체 | 동아에스티(주) | 2 |
| 업체 | 제일약품(주) | 1 |
| 업체 | 일동제약(주) | 1 |
| 업체 | 그 밖에 4종 | 4 |
| 제형 구성 | 단일제 | 13 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 13건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-docetaxel-1 -->

## 안전성 고려사항

- **약물 상호작용**: 데이터가 확인된 상호작용은 총 100건입니다. 주요 항목은 다음과 같습니다.
  - 중대(Major): Clarithromycin
  - 중등도(Moderate): Aprepitant, Metronidazole, Cimetidine, Eliglustat, Miconazole, Rolapitant, Rosuvastatin, Simvastatin, Tinidazole, Troglitazone
  - 경미(Minor): Dexamethasone, Levofloxacin, Prednisolone, Prednisone

그 외 경고·금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
- 유잉 육종을 직접 다룬 완료된 2상 연구(NCT00073983 등)가 있어 근거 수준은 L2입니다. 그러나 대부분 병용요법이며 규모가 작고 3상 근거가 없어, docetaxel 자체의 기여도는 불확실합니다.

**진행하려면 필요한 것:**
- 허가 문서에서 경고·금기·적응증 정보 확보 (현재 허가 적응증 텍스트가 링크로만 제공됨)
- 작용 기전(MOA) 데이터 보완
- docetaxel 단독 또는 병용에서의 기여도를 구분할 수 있는 비교 연구
- 소아·청소년 대상 안전성 및 용량 검증
- 임상 도입 시 골수억제 모니터링 등 안전장치 마련

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 13건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

