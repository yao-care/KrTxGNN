---
layout: default
title: Epirubicin Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 374
evidence_level: L5
indication_count: 7
drugbank_id: DB00445
monitor_inn: "Epirubicin"
predicted_indications: ["primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "small cell lung carcinoma", "pulmonary blastoma", "lung mixed small cell and squamous cell carcinoma", "myeloid leukemia", "upper aerodigestive tract neoplasm"]
last_modified_at: 2026-12-19
description: "Epirubicin Hydrochloride: 예측 신규 적응증 원발성 폐 림프종 (primary pulmonary lymphoma) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Epirubicin Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Epirubicin Hydrochloride: 원발성 폐 림프종 (primary pulmonary lymphoma)
{: .text-alpha }

## 한 문장 요약

Epirubicin 염산염은 DNA 삽입과 토포이소머라제 II 억제 작용을 하는 안트라사이클린계 세포독성 항암제입니다.
TxGNN 모델은 **원발성 폐 림프종(primary pulmonary lymphoma)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험은 없고 일반 림프종 문헌과 증례 보고만 있어 근거는 매우 제한적입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200948/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199901635/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199901634/EE) |
| 예측 신규 적응증 | 원발성 폐 림프종 (primary pulmonary lymphoma) |
| TxGNN 예측 점수 | 0.9971 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Epirubicin Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “에피루비신은 안트라사이클린계 세포독성제이다. 안트라사이클린이 진핵세포 내 여러 생화학적 및 생물학적 기능을 방해할 수 있다는 것은 알려져 있으나, 에피루비신의 세포독성 및/또는 항증식 특성의 정확한 기전은 완전히 규명되지 않았다.” 영어 원문: "Epirubicin is an anthracycline cytotoxic agent. Although it is known that anthracyclines can interfere with a number of biochemical and biological functions within eukaryotic cells, the precise mechanisms of epirubicin's cytotoxic and/or antiproliferative properties have not been completely elucidated." ([DailyMed: Ellence (epirubicin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a03c798-a652-4895-b29c-3b521a89ba42), 버전 2026-07-24; 확인일 2026-12-19). 다만 epirubicin은 일반적으로 안트라사이클린계 약물로 분류되며, DNA 손상을 일으켜 빠르게 증식하는 종양 세포를 억제하는 것으로 알려져 있습니다.

안트라사이클린은 CHOP 유사 요법 등 림프종 치료 요법의 구성 성분으로 쓰입니다. 이 점이 폐에 발생하는 림프종에도 기전상 적용될 수 있다는 근거가 됩니다. 그러나 이는 간접적인 연결에 불과합니다.

이번에 수집된 문헌은 대부분 미만성 거대 B세포 림프종(DLBCL)이나 호지킨 림프종 같은 일반 림프종 연구, 또는 증례 보고입니다. 원발성 폐 림프종 자체를 epirubicin으로 연구한 시험은 확인되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [7686469](https://pubmed.ncbi.nlm.nih.gov/7686469/) | 1993 | Review | Drugs | Epirubicin의 약력학·약동학과 항암화학요법에서의 치료적 사용을 정리한 리뷰. 유방암, 비소세포폐암 등에서 doxorubicin과 동등한 반응률을 보고 |
| [10526668](https://pubmed.ncbi.nlm.nih.gov/10526668/) | 1999 | Cohort | Cancer J Sci Am | 진행성 호지킨병에서 VEBEP 요법과 병변부위 방사선치료 병용의 효능·독성을 평가한 예비 연구 |
| [39192408](https://pubmed.ncbi.nlm.nih.gov/39192408/) | 2024 | Cohort | Zhongguo Shi Yan Xue Ye Xue Za Zhi | 리툭시맙 시대의 원발성 결외 DLBCL 단일기관 후향 분석 |
| [40728626](https://pubmed.ncbi.nlm.nih.gov/40728626/) | 2025 | Cohort | Ann Hematol | 저위험 IPI DLBCL 환자에서 Pola-R-CHP 1차 요법의 효능과 안전성 후향 분석 |
| [1866500](https://pubmed.ncbi.nlm.nih.gov/1866500/) | 1991 | Case report | Rev Invest Clin | 폐를 침범한 원발성 비호지킨 림프종 1례 보고 |
| [36237246](https://pubmed.ncbi.nlm.nih.gov/36237246/) | 2022 | Case report | Transl Cancer Res | 흉막 원발성 MALT 림프종의 오진 증례 및 문헌 고찰 |

<!-- review:begin kr-lt-20261225-epirubicin_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Epirubicin Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Seoul National University Bundang Hospital · Seoul National Uni Hospital · Yonsei University Severance Hospital 외 3곳 | 2011-11-08 – 2024-11-28 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Seoul National University Bundang Hospital · Seoul National University Hospital · Severance Hospital 외 2곳 | 2008-04 – 2014-07 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | National Cancer Center ( Site 1800) · Seoul National University Bundang Hospital ( Site 1801) · Kyungpook National University Chilgok Hospital ( Site 1805) 외 5곳 | 2025-06-30 – 2034-12-29 |
| [NCT03498716](https://clinicaltrials.gov/study/NCT03498716) | A Study Comparing Atezolizumab (Anti PD-L1 Antibody) In Combination With Adjuvant Anthracycline/Taxane-Based Chemotherapy Versus Chemotherapy Alone In… | Phase 3 | Terminated | 2199 | Chungbuk National University Hospital · Soon Chun Hyang University Cheonan Hospital · National Cancer Center 외 14곳 | 2018-08-02 – 2023-08-14 |
| [NCT06112379](https://clinicaltrials.gov/study/NCT06112379) | A Phase III Randomised Study to Evaluate Dato-DXd and Durvalumab for Neoadjuvant/Adjuvant Treatment of Triple-Negative or Hormone Receptor-low/HER2-ne… | Phase 3 | Active Not Recruiting | 1902 | Research Site | 2023-11-14 – 2032-09-23 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | National Cancer Center; Medical Oncology · Ajou Uni Hospital; Medical Oncology · Seoul National Uni Hospital; Dept. of Internal Medicine/Hematology/Oncology 외 2곳 | 2014-01-31 – 2021-06-04 |
| [NCT03725059](https://clinicaltrials.gov/study/NCT03725059) | Study of Pembrolizumab (MK-3475) Versus Placebo in Combination With Neoadjuvant Chemotherapy & Adjuvant Endocrine Therapy in the Treatment of Early-St… | Phase 3 | Active Not Recruiting | 1240 | National Cancer Center ( Site 2204) · Seoul National University Hospital ( Site 2200) · Severance Hospital Yonsei University Health System ( Site 2201) 외 2곳 | 2018-12-27 – 2031-01-24 |
| [NCT03036488](https://clinicaltrials.gov/study/NCT03036488) | Study of Pembrolizumab (MK-3475) Plus Chemotherapy vs Placebo Plus Chemotherapy as Neoadjuvant Therapy and Pembrolizumab vs Placebo as Adjuvant Therap… | Phase 3 | Completed | 1174 | Seoul National University Hospital ( Site 2101) · Severance Hospital Yonsei University Health System ( Site 2100) · Asan Medical Center ( Site 2102) 외 1곳 | 2017-03-07 – 2025-10-14 |
| [NCT00963729](https://clinicaltrials.gov/study/NCT00963729) | Chemotherapy or Letrozole Before Surgery in Treating Postmenopausal Women With Breast Cancer That Can Be Removed By Surgery | Phase 3 | Completed | 756 | Asan Medical Center - University of Ulsan College of Medicine | 2008-09 – 2011-03 |
| [NCT00950300](https://clinicaltrials.gov/study/NCT00950300) | A Study to Compare Subcutaneous (SC) Versus Intravenous (IV) Administration of Herceptin (Trastuzumab) in Women With Human Epidermal Growth Factor Rec… | Phase 3 | Completed | 596 | Gachon Medical School Gil Medical Center; Medical Oncology · Samsung Medical Centre; Division of Hematology/Oncology · Korea University Anam Hospital; Oncology Haemotology 외 1곳 | 2009-10-16 – 2017-01-24 |
| [NCT06797635](https://clinicaltrials.gov/study/NCT06797635) | Study of Patritumab Deruxtecan Plus Pembrolizumab With Other Anticancer Agents in Participants With High-Risk Early-Stage Triple-Negative or Hormone R… | Phase 2 | Recruiting | 372 | Seoul National University Hospital ( Site 2400) · Severance Hospital, Yonsei University Health System ( Site 2402) · Asan Medical Center ( Site 2401) | 2025-03-20 – 2031-03-16 |
| [NCT00743964](https://clinicaltrials.gov/study/NCT00743964) | Phase II Study of Epirubicin, Cisplatin and Capecitabine (ECX) Versus Cisplatin and Capecitabine (CX) for Advanced Gastric Cancer (AGC) | Phase 2 | Completed | 91 | Samsung Medical Center | 2008-04 – 2009-10 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 14건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-epirubicin_hydrochloride-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199901634 | 에피진주10밀리그램(에피루비신염산염)(수출명:Neoquabin for Inj. 10mg)(수출용) | 적색의 동결건조 분말이 충진된 무색 바이알 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199901634/EE) | 유효 |
| 199901635 | 에피진주50밀리그램(에피루비신염산염)(수출명:Neoquabin for Inj. 50mg)(수출용) | 적색의 동결건조 분말이 충진된 무색 바이알 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199901635/EE) | 유효 |
| 200200948 | 보령에피루비신염산염주 | 적색의 액이 들어있는 무색투명한 바이알 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200948/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (안트라사이클린 계열) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 혈구 검사(CBC), 간·신기능, 심기능 (안트라사이클린 심독성 관련 문헌 근거) |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-epirubicin_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Epirubicin Hydrochloride의 자료에는 허가 3건이 있고, 그중 3건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222876]에피루비신염산염 | 3 |
| 업체 | 한국유나이티드제약(주) | 2 |
| 업체 | (주)보령 | 1 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-epirubicin_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

다만 수집된 문헌에서는 안트라사이클린 계열의 누적 용량 의존적 심독성과 치료 관련 2차 백혈병 위험이 보고되어 있어, 사용 시 이를 고려해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
원발성 폐 림프종을 직접 다룬 임상시험이나 epirubicin 연구가 없고, 근거가 일반 림프종 문헌과 증례 보고에 한정됩니다. 높은 TxGNN 점수만으로 진행을 정당화하기는 어렵습니다.

**진행하려면 필요한 것:**
- 원발성 폐 림프종(특히 MALT 림프종, 결외 DLBCL)에서 epirubicin 포함 요법을 평가한 연구 확인
- 현재 표준 요법(리툭시맙 병용 요법 등) 대비 epirubicin의 추가 가치 평가
- 허가사항(경고, 금기)과 작용 기전 데이터 확보
- 안트라사이클린 심독성에 대한 위험-이익 평가 및 심기능 모니터링 계획

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ellence (epirubicin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a03c798-a652-4895-b29c-3b521a89ba42) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

