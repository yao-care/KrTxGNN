---
layout: default
title: Carboplatin
parent: 모델 예측만 (L5)
nav_order: 184
evidence_level: L5
indication_count: 9
monitor_inn: "Carboplatin"
predicted_indications: ["rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "adult germ cell tumor", "cervical mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "endometrial mucinous adenocarcinoma", "villoglandular endometrial endometrioid adenocarcinoma", "endometrial mixed adenocarcinoma", "extrahepatic bile duct mucinous adenocarcinoma"]
last_modified_at: 2026-11-24
description: "Carboplatin: 예측 신규 적응증 직장 점액성 선암 (근거 수준 L5). 기존 적응증: 1. 진행성 상피성 난소암 1) 1차 요법 2) 다른 요법 실패 후 2차 요법 2. 소세포폐암"
---

# Carboplatin
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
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

## Carboplatin: 기존 허가 적응증(허가 문서 참조)에서 직장 점액성 선암으로
{: .text-alpha }

## 한 문장 요약

Carboplatin은 백금계 항암화학요법제로, 한국에서 5건의 허가증이 등록되어 있습니다. 다만 이번에 정리한 데이터에는 허가 적응증의 본문이 없고 허가 문서 링크만 있습니다.
TxGNN 모델은 **직장 점액성 선암(rectum mucinous adenocarcinoma)**에 효과가 있을 수 있다고 예측하며 점수는 0.9928로 높습니다. 그러나 이 질환을 직접 다룬 **임상시험은 0건, 문헌도 0건**이어서 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 진행성 상피성 난소암 1) 1차 요법 2) 다른 요법 실패 후 2차 요법 2. 소세포폐암 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201568/EE)) |
| 예측 신규 적응증 | 직장 점액성 선암 |
| TxGNN 예측 점수 | 0.9928 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 5건 / 전체 5건) |
| 허가증 수 | 5건 (유효 5건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Carboplatin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “카보플라틴은 DNA에 결합하여 DNA 가교를 형성하는 백금 기반 약물이다. 이러한 가교는 DNA 복제 및 전사를 억제하고 세포 사멸로 이어지는 세포독성 과정을 유발한다.” 영어 원문: "Carboplatin is a platinum-based drug that binds to DNA and forms DNA cross-links. These crosslinks inhibit DNA replication and transcription and trigger cytotoxic processes that lead to cell death." ([DailyMed: Kyxata (carboplatin) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f91c48da-68d1-4aa7-89b8-d84a3e8b629b), 버전 2026-11-09; 확인일 2026-11-19). 일반적으로 알려진 바에 따르면 Carboplatin은 백금계 약물로, DNA에 결합해 가교를 형성하고 빠르게 증식하는 암세포의 분열을 억제합니다. 이론상 선암 세포에도 작용할 수 있습니다.

그러나 이 예측을 뒷받침하는 것은 TxGNN의 높은 예측 점수뿐입니다. 직장 점액성 선암에서 Carboplatin을 평가한 시험이나 문헌은 확인되지 않았습니다. 점액성 조직형은 일반적으로 항암제 감수성이 낮다고 알려져 있어, 기전만으로 효과를 단정하기 어렵습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-carboplatin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Carboplatin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Seoul National University Bundang Hospital · Seoul National Uni Hospital · Yonsei University Severance Hospital 외 3곳 | 2011-11-08 – 2024-11-28 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Seoul National University Bundang Hospital · Seoul National University Hospital · Severance Hospital 외 2곳 | 2008-04 – 2014-07 |
| [NCT00021255](https://clinicaltrials.gov/study/NCT00021255) | Combination Chemotherapy With or Without Trastuzumab in Treating Women With Breast Cancer | Phase 3 | Completed | 3222 | Sanofi-Aventis Administrative Office | 2001-04 – 2014-12 |
| [NCT02477826](https://clinicaltrials.gov/study/NCT02477826) | An Investigational Immuno-therapy Trial of Nivolumab, or Nivolumab Plus Ipilimumab, or Nivolumab Plus Platinum-doublet Chemotherapy, Compared to Plati… | Phase 3 | Completed | 2747 | Local Institution - 0136 · Local Institution - 0249 · Local Institution - 0133 외 2곳 | 2015-08-05 – 2024-10-25 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | National Cancer Center ( Site 1800) · Seoul National University Bundang Hospital ( Site 1801) · Kyungpook National University Chilgok Hospital ( Site 1805) 외 5곳 | 2025-06-30 – 2034-12-29 |
| [NCT03737643](https://clinicaltrials.gov/study/NCT03737643) | Durvalumab Treatment in Combination With Chemotherapy and Bevacizumab, Followed by Maintenance Durvalumab, Bevacizumab and Olaparib Treatment in Advan… | Phase 3 | Active Not Recruiting | 1407 | Research Site | 2019-01-04 – 2026-12-23 |
| [NCT03740165](https://clinicaltrials.gov/study/NCT03740165) | Study of Chemotherapy With Pembrolizumab (MK-3475) Followed by Maintenance With Olaparib (MK-7339) for the First-Line Treatment of Women With BRCA Non… | Phase 3 | Completed | 1367 | Seoul National University Bundang Hospital ( Site 2404) · Seoul National University Hospital ( Site 2403) · Severance Hospital Yonsei University Health System ( Site 2400) 외 2곳 | 2018-12-18 – 2026-06-16 |
| [NCT01450761](https://clinicaltrials.gov/study/NCT01450761) | Trial in Extensive-Disease Small Cell Lung Cancer (ED-SCLC) Subjects Comparing Ipilimumab Plus Etoposide and Platinum Therapy to Etoposide and Platinu… | Phase 3 | Completed | 1351 | Local Institution | 2011-12-13 – 2017-05-17 |
| [NCT03038100](https://clinicaltrials.gov/study/NCT03038100) | A Study of Atezolizumab Versus Placebo in Combination With Paclitaxel, Carboplatin, and Bevacizumab in Participants With Newly-Diagnosed Stage III or… | Phase 3 | Completed | 1301 | National Cancer Center · Seoul National University Hospital · Asan Medical Center 외 1곳 | 2017-03-08 – 2022-08-12 |
| [NCT01285609](https://clinicaltrials.gov/study/NCT01285609) | Phase 3 Trial in Squamous Non Small Cell Lung Cancer Subjects Comparing Ipilimumab Versus Placebo in Addition to Paclitaxel and Carboplatin | Phase 3 | Completed | 1289 | Local Institution | 2011-01-16 – 2017-08-22 |
| [NCT05555732](https://clinicaltrials.gov/study/NCT05555732) | Datopotamab Deruxtecan (Dato-DXd) and Pembrolizumab With or Without Platinum Chemotherapy in 1L Non-Small Cell Lung Cancer (TROPION-Lung07) | Phase 3 | Active Not Recruiting | 1233 | Chungbuk National University Hospital · Kyungpook National University Chilgok Hospital · Samsung Medical Center 외 6곳 | 2023-01-11 – 2031-05-11 |
| [NCT02807636](https://clinicaltrials.gov/study/NCT02807636) | Study of Atezolizumab as Monotherapy and in Combination With Platinum-Based Chemotherapy in Participants With Untreated Locally Advanced or Metastatic… | Phase 3 | Completed | 1213 | Kyungpook National University Medical Center · Gachon University Gil Medical Center · Seoul National University Hospital 외 1곳 | 2016-06-30 – 2024-02-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 200건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-carboplatin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199201568 | 카보티놀주사(카르보플라틴) | 무색 투명한 용액이 든 갈색의 바이알 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201568/EE) | 유효 |
| 200004907 | 카보틴주(카르보플라틴)(수출용) | 무색 투명한 용액이 든 갈색의 바이알 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200004907/EE) | 유효 |
| 200905067 | 칸플라틴주(카르보플라틴)(수출용) | 무색투명한 용액이 든 갈색의 바이알 | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200905067/EE) | 유효 |
| 199101108 | 네오플라틴주(카르보플라틴) | 무색 투명한 용액의 갈색바이알 주사액 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199101108/EE) | 유효 |
| 200210228 | 화이자카보플라틴주10mg/ml | 무색투명한 바이알에 충전된 무색투명한 주사액 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200210228/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (백금계) |
| 골수억제 위험 | 일반적으로 높은 편이며 혈소판감소와 호중구감소가 대표적입니다. 이번 데이터에는 독성 정보가 없습니다. |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 혈구 검사(CBC), 신장 기능, 간 기능 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-carboplatin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Carboplatin의 자료에는 허가 5건이 있고, 그중 5건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M087020]카르보플라틴 | 4 |
| 주성분 (MFDS 원문) | [M084987]카보플라틴 | 1 |
| 업체 | 한국유나이티드제약(주) | 1 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | 한국코러스(주) | 1 |
| 업체 | (주)보령 | 1 |
| 업체 | 한국화이자제약(주) | 1 |
| 제형 구성 | 단일제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 5건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-carboplatin-1 -->

## 안전성 고려사항

허가사항의 경고와 금기 정보는 이번 데이터에 포함되어 있지 않아 허가사항을 직접 확인해야 합니다.

**약물 상호작용**: 총 100건이 조회되었으며, 이 중 확인된 20건은 다음과 같습니다.
- **중등도**
  - 프로톤펌프억제제: rabeprazole, omeprazole, dexlansoprazole, esomeprazole, lansoprazole, pantoprazole
  - 항생제: kanamycin, neomycin, streptomycin, vancomycin, metronidazole, tinidazole
  - 스타틴: rosuvastatin, simvastatin
- **경미**: levofloxacin
- **등급 미확인**: calcitriol, glimepiride, mesalazine, doxycycline, clotrimazole

## 결론 및 다음 단계

**결정: Hold**

**사유:**
직장 점액성 선암에 대한 예측 점수는 높지만, 이를 직접 뒷받침하는 임상시험이나 문헌이 없어 근거 수준이 L5(모델 예측만 있음)입니다. 작용 기전, 허가 적응증 본문, 안전성 정보도 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 허가 문서(MFDS 첨부문서)에서 적응증, 경고, 금기 정보 확보
- DrugBank 등에서 작용 기전 데이터 확보
- 직장 및 대장 점액성 선암에서 Carboplatin 효능을 직접 평가한 시험이나 문헌 탐색
- 같은 데이터에서 Carboplatin의 다른 예측 적응증(성인 생식세포종양, 자궁내막 혼합 선암 등)은 임상시험이 더 많으므로 별도 평가 권장

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Kyxata (carboplatin) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f91c48da-68d1-4aa7-89b8-d84a3e8b629b) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 5건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

