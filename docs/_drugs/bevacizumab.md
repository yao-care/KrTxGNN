---
layout: default
title: Bevacizumab
parent: 모델 예측만 (L5)
nav_order: 144
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Bevacizumab: 예측 신규 적응증 후두개 종양 (Epiglottis Neoplasm) (근거 수준 L5). 기존 적응증: 1) 전이성 직결장암 - 플루오로피리미딘계 약물을 기본으로 하는 화학요법과 병용하여 전이성 직결장암 치료…"
monitor_inn: "Bevacizumab"
predicted_indications: ["epiglottis neoplasm", "benign neoplasm of tongue", "tumor of testis and paratestis", "benign neoplasm of hypopharynx", "benign neoplasm of floor of mouth", "cervical neuroblastoma", "cystic neoplasm", "nasal cavity inverting papilloma", "mesenchymoma", "schwannoma of jugular foramen"]
---

# Bevacizumab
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

## Bevacizumab: 기존 항암 적응증에서 후두개 종양(Epiglottis Neoplasm)으로
{: .text-alpha }

## 한 문장 요약

Bevacizumab은 VEGF-A를 억제하는 단클론항체로, 한국에서 항암 치료제로 허가·시판되고 있습니다.
TxGNN 모델은 **후두개 종양(Epiglottis Neoplasm)**에 효과가 있을 수 있다고 예측하지만, 이번에 수집된 데이터에는 이 적응증을 직접 지지하는 **임상시험이 0건, 문헌도 0건**입니다. 현재는 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1) 전이성 직결장암 - 플루오로피리미딘계 약물을 기본으로 하는 화학요법과 병용하여 전이성 직결장암 치료. 1차 요법에서 이 약 이 포함된 항암 요법을 투여한 후 진행된 전이성 직결장암 환자에게 2차 요법제로 이 약을 투여하고자 할 경 우는 플루오로피리미딘-이리노테칸 또는… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203696/EE)) |
| 예측 신규 적응증 | 후두개 종양 (Epiglottis Neoplasm) |
| TxGNN 예측 점수 | 0.9990 (전체 순위 2,682위) |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 5건) |
| 허가증 수 | 5건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 다만 Bevacizumab은 VEGF-A를 억제하는 항체로 알려져 있습니다. 혈관신생에 의존하는 종양에서는 이 기전이 작용할 가능성이 있습니다.

후두개 종양은 두경부 종양에 속합니다. 두경부 종양은 혈관신생 의존성이 있다고 알려져 있어, 기전상 적용 가능성은 있습니다. 그러나 이번 데이터에는 후두개 종양에 대한 임상시험이나 문헌이 없습니다. 높은 예측 점수는 모델 예측일 뿐, 실제 효과를 입증하는 것은 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-bevacizumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Bevacizumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05203172](https://clinicaltrials.gov/study/NCT05203172) | The FLOTILLA Study: Providing Continued Access to The Study Medicines Encorafenib and Binimetinib for Participants in Prior Clinical Trials | Phase 4 | Recruiting | 210 | Seoul National University Hospital · Severance Hospital, Yonsei University Health System · Samsung Medical Center | 2022-07-05 – 2032-06-30 |
| [NCT01588184](https://clinicaltrials.gov/study/NCT01588184) | An Extension Study to Provide Continued Bevacizumab Therapy to Participants With Solid Tumors Who Were Previously Enrolled in a Roche/Genentech Sponso… | Phase 4 | Completed | 95 | National Cancer Center; Medical Oncology · Severance Hospital; Internal Medicine · Asan Medical Center, Uni Ulsan Collegemedicine; Dept.Internal Medicine / Divisionhematology/Oncology | 2012-07-13 – 2019-09-27 |
| [NCT03892434](https://clinicaltrials.gov/study/NCT03892434) | Bevacizumab Versus DEX Implant Followed by Bevacizumab in ME Secondary to BRVO | Phase 4 | Unknown | 40 | Yeungnam university hospital | 2019-03-18 – 2020-06-18 |
| [NCT01504724](https://clinicaltrials.gov/study/NCT01504724) | Effect of the Adjunctive IVB Before PRP | Phase 4 | Completed | 30 | Dong Ho Park | 2011-08 – 2013-08 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Seoul National University Bundang Hospital · Seoul National University Hospital · Severance Hospital 외 2곳 | 2008-04 – 2014-07 |
| [NCT00528567](https://clinicaltrials.gov/study/NCT00528567) | BEATRICE Study: A Study of Bevacizumab (Avastin) Adjuvant Therapy in Triple Negative Breast Cancer | Phase 3 | Completed | 2591 | Kyunggi-do · Seoul | 2007-12 – 2014-06 |
| [NCT00069095](https://clinicaltrials.gov/study/NCT00069095) | A Study of Capecitabine (Xeloda) and Bevacizumab as a First-line Therapy in Patients With Metastatic Colorectal Cancer | Phase 3 | Completed | 2035 | Seoul | 2003-07 – 2009-04 |
| [NCT00262847](https://clinicaltrials.gov/study/NCT00262847) | Carboplatin and Paclitaxel With or Without Bevacizumab in Treating Patients With Stage III or Stage IV Ovarian Epithelial, Primary Peritoneal, or Fall… | Phase 3 | Completed | 1873 | Samsung Medical Center · Seoul National University Hospital · Yongdong Severence Hospital 외 4곳 | 2005-09 – 2015-04 |
| [NCT07213804](https://clinicaltrials.gov/study/NCT07213804) | A Three-Part Phase 3 Study of Sofetabart Mipitecan in Participants With Platinum-Resistant (Part A) and Platinum-Sensitive (Parts B and C) Ovarian Can… | Phase 3 | Recruiting | 1630 | Keimyung University Dongsan Hospital · National Cancer Center · Seoul National University Bundang Hospital 외 5곳 | 2025-10-22 – 2031-08 |
| [NCT03737643](https://clinicaltrials.gov/study/NCT03737643) | Durvalumab Treatment in Combination With Chemotherapy and Bevacizumab, Followed by Maintenance Durvalumab, Bevacizumab and Olaparib Treatment in Advan… | Phase 3 | Active Not Recruiting | 1407 | Research Site | 2019-01-04 – 2026-12-23 |
| [NCT03740165](https://clinicaltrials.gov/study/NCT03740165) | Study of Chemotherapy With Pembrolizumab (MK-3475) Followed by Maintenance With Olaparib (MK-7339) for the First-Line Treatment of Women With BRCA Non… | Phase 3 | Completed | 1367 | Seoul National University Bundang Hospital ( Site 2404) · Seoul National University Hospital ( Site 2403) · Severance Hospital Yonsei University Health System ( Site 2400) 외 2곳 | 2018-12-18 – 2026-06-16 |
| [NCT03038100](https://clinicaltrials.gov/study/NCT03038100) | A Study of Atezolizumab Versus Placebo in Combination With Paclitaxel, Carboplatin, and Bevacizumab in Participants With Newly-Diagnosed Stage III or… | Phase 3 | Completed | 1301 | National Cancer Center · Seoul National University Hospital · Asan Medical Center 외 1곳 | 2017-03-08 – 2022-08-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 178건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-bevacizumab-1 -->

## 한국 시판 정보

허가증에는 적응증 원문이 아닌 PDF 링크만 있어, 아래 표의 적응증 항목은 원문 링크로 대체했습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202203696 | 베그젤마주(베바시주맙)(단클론항체,유전자재조합) | 무색에서 옅은 갈색이고 투명에서 유백광색인 용액이 무색투명한 바이알에 든… | (주)셀트리온 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203696/EE) | 유효 |
| 202200294 | 아림시스주(베바시주맙) | 투명하고 무색 또는 연한 갈색액이 든 무색 투명한 바이알 | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202200294/EE) | 유효 |
| 202102237 | 온베브지주(베바시주맙) | 투명하고 무색 또는 연한 갈색액이 든 무색 투명한 바이알 | 삼성바이오에피스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202102237/EE) | 유효 |
| 200710438 | 아바스틴주(베바시주맙) | 투명하고 무색 또는 연한 갈색액이 든 바이알 | (주)한국로슈 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200710438/EE) | 유효 |

위 표는 허가 5건 중 4건입니다.

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (항 VEGF 단클론항체). 기존 세포독성 화학요법제와는 다릅니다. |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요. |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요. |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요. |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요. |

<!-- review:begin kr-lf-20261225-bevacizumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Bevacizumab의 자료에는 허가 5건이 있고, 그중 4건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M102193]베바시주맙 | 4 |
| 업체 | (주)셀트리온 | 1 |
| 업체 | 알보젠코리아(주) | 1 |
| 업체 | 삼성바이오에피스(주) | 1 |
| 업체 | (주)한국로슈 | 1 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 4건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-bevacizumab-1 -->

## 안전성 고려사항

**약물 상호작용**: 총 22건이 확인되었고, 이 중 상세 내역이 있는 20건은 다음과 같습니다.
- **Major (5건)**: Deferiprone, Samarium (153Sm) lexidronam, Panitumumab, Sunitinib, Thalidomide
- **Moderate (15건)**: Palifermin, Strontium chloride Sr-89, 비스포스포네이트 계열(Alendronic acid, Risedronic acid, Etidronic acid, Ibandronate, Pamidronic acid, Tiludronic acid), Filgrastim, Pegfilgrastim, Sargramostim, Idelalisib, Radium Ra 223 dichloride, Romosozumab, Sodium phosphate monobasic (P32)

주요 경고와 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
후두개 종양에 대한 임상시험과 문헌이 모두 없어 근거가 모델 예측뿐(L5)입니다. 기전상 가능성은 있지만 이를 뒷받침할 데이터가 없어 지금은 진행을 보류합니다.

**진행하려면 필요한 것:**
- 후두개 종양 또는 후두·두경부 종양에서 Bevacizumab의 효능을 다룬 임상시험과 문헌 확보
- 허가증 원문에서 기존 적응증, 경고, 금기 확인
- 상세한 작용 기전 데이터 확보
- 참고: 같은 예측 목록의 "낭성 종양(cystic neoplasm)"은 난소 종양 관련 Phase 3 시험과 체계적 문헌고찰이 있어 근거가 더 풍부합니다(L3). 다만 이 적응증도 질환 범주 매핑이 불명확하므로 별도 검토가 필요합니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 4건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

