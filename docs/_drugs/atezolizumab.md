---
layout: default
title: Atezolizumab
parent: 모델 예측만 (L5)
nav_order: 95
evidence_level: L5
indication_count: 6
monitor_inn: "Atezolizumab"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
last_modified_at: 2026-11-24
description: "Atezolizumab: 예측 신규 적응증 자궁인대 선암 (근거 수준 L5). 기존 적응증: 초기 병기 비소세포폐암 PD-L1 발현 비율이 종양세포(TC)의 50% 이상인 병기 II-IIIA…"
---

# Atezolizumab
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

## Atezolizumab: 항종양 면역치료제에서 자궁인대 선암(Uterine Ligament Adenocarcinoma)으로
{: .text-alpha }

## 한 문장 요약

Atezolizumab은 PD-L1을 표적으로 하는 항체 의약품으로, 한국 허가 자료의 제품명은 티쎈트릭주입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). TxGNN 모델은 **자궁인대 선암(uterine ligament adenocarcinoma)**에 효과가 있을 수 있다고 예측하며 점수는 매우 높습니다(0.9993). 그러나 이 질환을 직접 다룬 **임상시험은 0건, 문헌도 0건**이어서 현재는 모델 예측 단계입니다.

<!-- review:begin kr-lic-20261201s-atezolizumab-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Atezolizumab은 PD-L1을 표적으로 하는 항체 의약품으로, 한국에는 티쎈트릭주라는 제품으로 허가되어 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-atezolizumab-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 초기 병기 비소세포폐암 PD-L1 발현 비율이 종양세포(TC)의 50% 이상인 병기 II-IIIA 비소세포폐암 환자에 대해 절제 및 백금 기 반 화학요법 후에 수술 후 보조요법(adjuvant) 전이성 비소세포폐암 1. 백금 기반 화학요법제 치료 중 또는 치료 이후에 질병이 진행된… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201700266/EE)) |
| 예측 신규 적응증 | 자궁인대 선암 |
| TxGNN 예측 점수 | 0.9993 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Atezolizumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “PD L1은 종양 세포 및/또는 종양 침윤 면역세포에서 발현될 수 있으며, 종양 미세환경에서 항종양 면역반응의 억제에 기여할 수 있다. PD L1이 T세포 및 항원제시세포에 존재하는 PD 1 및 B7.1 수용체에 결합하면 세포독성 T세포 활성, T세포 증식 및 사이토카인 생성이 억제된다. […] 아테졸리주맙은 PD L1에 결합하여 PD 1 및 B7.1 수용체 모두와의 상호작용을 차단하는 단클론항체이다.” 영어 원문: "PD L1 may be expressed on tumor cells and/or tumor infiltrating immune cells and can contribute to the inhibition of the anti-tumor immune response in the tumor microenvironment. Binding of PD L1 to the PD 1 and B7.1 receptors found on T cells and antigen presenting cells suppresses cytotoxic T-cell activity, T-cell proliferation and cytokine production. […] Atezolizumab is a monoclonal antibody that binds to PD L1 and blocks its interactions with both PD 1 and B7.1 receptors." ([DailyMed: Tecentriq (atezolizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa682c9-a312-4932-9831-f286908660ee), 버전 2026-10-13; 확인일 2026-11-19). 알려진 정보에 따르면 Atezolizumab은 PD-L1을 차단하는 항체입니다. PD-1/PD-L1 경로에 의한 T세포 억제를 풀어 항종양 면역 반응을 되살리는 방식으로 작용할 수 있습니다.

자궁인대 선암에 이 기전이 적용될 가능성은 있습니다. 부인과 선암에서 PD-L1 차단이 항종양 T세포 활성을 회복시킬 수 있다는 가설이 근거입니다. 다만 이 질환은 희귀한 부위 특이적 질환이어서, 다른 부인과 암에서 얻은 결과를 적용하는 것은 추정에 불과하며 검증되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-atezolizumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Atezolizumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04059887](https://clinicaltrials.gov/study/NCT04059887) | Evaluation of Blood TMB for the Efficacy of Atezolizumab [BUDDY] | Phase 4 | Completed | 100 | Chonnam National University Hwasun Hospital | 2019-12-18 – 2022-06-30 |
| [NCT03498716](https://clinicaltrials.gov/study/NCT03498716) | A Study Comparing Atezolizumab (Anti PD-L1 Antibody) In Combination With Adjuvant Anthracycline/Taxane-Based Chemotherapy Versus Chemotherapy Alone In… | Phase 3 | Terminated | 2199 | Chungbuk National University Hospital · Soon Chun Hyang University Cheonan Hospital · National Cancer Center 외 14곳 | 2018-08-02 – 2023-08-14 |
| [NCT03038100](https://clinicaltrials.gov/study/NCT03038100) | A Study of Atezolizumab Versus Placebo in Combination With Paclitaxel, Carboplatin, and Bevacizumab in Participants With Newly-Diagnosed Stage III or… | Phase 3 | Completed | 1301 | National Cancer Center · Seoul National University Hospital · Asan Medical Center 외 1곳 | 2017-03-08 – 2022-08-12 |
| [NCT02486718](https://clinicaltrials.gov/study/NCT02486718) | Study to Assess Safety and Efficacy of Atezolizumab (MPDL3280A) Compared to Best Supportive Care Following Chemotherapy in Patients With Lung Cancer [… | Phase 3 | Completed | 1280 | Chonnam National University Hwasun Hospital · The Catholic University of Korea St. Vincent's Hospital | 2015-10-31 – 2026-08-26 |
| [NCT02008227](https://clinicaltrials.gov/study/NCT02008227) | A Study of Atezolizumab Compared With Docetaxel in Participants With Locally Advanced or Metastatic Non-Small Cell Lung Cancer Who Have Failed Platinu… | Phase 3 | Completed | 1225 | National Cancer Center; Medical Oncology · Seoul National University Bundang Hospital; Hematology Medical Oncology · Seoul National Uni Hospital; Internal Medicine 외 3곳 | 2014-03-11 – 2019-01-09 |
| [NCT06921785](https://clinicaltrials.gov/study/NCT06921785) | Phase III Study of Rilvegostomig in Combination With Bevacizumab With or Without Tremelimumab as First-line Treatment of Hepatocellular Carcinoma | Phase 3 | Recruiting | 1220 | Research Site | 2025-05-06 – 2030-09-30 |
| [NCT02807636](https://clinicaltrials.gov/study/NCT02807636) | Study of Atezolizumab as Monotherapy and in Combination With Platinum-Based Chemotherapy in Participants With Untreated Locally Advanced or Metastatic… | Phase 3 | Completed | 1213 | Kyungpook National University Medical Center · Gachon University Gil Medical Center · Seoul National University Hospital 외 1곳 | 2016-06-30 – 2024-02-12 |
| [NCT04873362](https://clinicaltrials.gov/study/NCT04873362) | A Study Evaluating the Efficacy and Safety of Adjuvant Atezolizumab or Placebo and Trastuzumab Emtansine for Participants With HER2-Positive Breast Ca… | Phase 3 | Active Not Recruiting | 1188 | Kyungpook National University Medical Center · National Cancer Center · Seoul National University Bundang Hospital 외 7곳 | 2021-05-04 – 2034-10-02 |
| [NCT03178552](https://clinicaltrials.gov/study/NCT03178552) | A Study to Evaluate the Efficacy and Safety of Multiple Targeted Therapies as Treatments for Participants With Non-Small Cell Lung Cancer (NSCLC) | Phase 2/3 | Active Not Recruiting | 1000 | National Cancer Center · Chonnam National University Hwasun Hospital · Seoul National University Hospital 외 2곳 | 2017-09-22 – 2027-06-30 |
| [NCT03768063](https://clinicaltrials.gov/study/NCT03768063) | A Study in Patients Previously Enrolled in a Genentech and/or F. Hoffmann-La Roche Ltd Sponsored Atezolizumab Study | Phase 3 | Active Not Recruiting | 1000 | Seoul National University Hospital · Severance Hospital · Asan Medical Center, Uni Ulsan Collegemedicine 외 2곳 | 2019-02-28 – 2028-07-05 |
| [NCT02302807](https://clinicaltrials.gov/study/NCT02302807) | A Study of Atezolizumab Compared With Chemotherapy in Participants With Locally Advanced or Metastatic Urothelial Bladder Cancer [IMvigor211] | Phase 3 | Completed | 931 | Seoul National University Hospital · Asan Medical Center - Oncology · Samsung Medical Center | 2015-01-13 – 2018-11-08 |
| [NCT02420821](https://clinicaltrials.gov/study/NCT02420821) | A Study of Atezolizumab in Combination With Bevacizumab Versus Sunitinib in Participants With Untreated Advanced Renal Cell Carcinoma (RCC) | Phase 3 | Completed | 915 | Chungnam National University Hospital · National Cancer Center · Seoul National University Bundang Hospital 외 4곳 | 2015-05-20 – 2021-12-13 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 137건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-atezolizumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201700266 | 티쎈트릭주(아테졸리주맙) | 무색 내지 연한 노랑 액체가 충전된 바이알 주사제 | (주)한국로슈 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201700266/EE) | 유효 |

<!-- licenses:end -->

제조사는 (주)한국로슈이며 단일 성분 제품입니다. 허가 상태는 빠른 개요와 위 표에 있습니다.

<!-- review:begin kr-lic-20261201s-atezolizumab-2 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “허가 상태는 유효로 기록되어 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-atezolizumab-2 -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 면역치료(PD-L1 억제 항체). 기존 세포독성 화학요법 약물이 아님 |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-atezolizumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Atezolizumab의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M264491]아테졸리주맙 | 1 |
| 업체 | (주)한국로슈 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-atezolizumab-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 이번에 수집된 자료에 없으므로 허가사항을 참조하세요.

**약물 상호작용**: 총 75건이 확인되었으며, 주요 항목은 다음과 같습니다.
- **Major(주요)**: Adalimumab, Baricitinib, BCG 생균 백신(Tice 균주)
- **Moderate(중등도)**:
  - 코르티코스테로이드(Hydrocortisone, Prednisone, Dexamethasone, Methylprednisolone 등)
  - Roflumilast
  - Azathioprine
  - Alemtuzumab
  - Anakinra
  - 일부 백신(파상풍 톡소이드, 탄저 백신 등)

면역억제제나 백신과 병용할 때는 별도 검토가 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
자궁인대 선암을 직접 다룬 임상시험과 문헌이 없어 근거가 모델 예측(L5)에 그칩니다. 안전성 및 허가 적응증 정보도 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 허가 문서(PDF)에서 적응증, 경고, 금기 정보 확보
- DrugBank 등에서 작용 기전(MOA) 데이터 보완
- 자궁인대 선암에 대한 임상시험 및 문헌 추가 검색
- 인접 질환 자료의 참고. 같은 데이터에서 자궁경부 관련 예측(endocervical carcinoma)에는 Atezolizumab 임상시험 2건(Phase 2 병용 시험 1건, Phase 1 시험 1건)이 있습니다. 이는 이 질환의 직접 근거가 아니라 연구 가설을 세울 때의 참고 자료입니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Tecentriq (atezolizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa682c9-a312-4932-9831-f286908660ee) |
| 2026-12-01 | „허가되어 있음“ → 허가 자료의 제품명 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | „허가 상태는 유효“ → 빠른 개요와 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

