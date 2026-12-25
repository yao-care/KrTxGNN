---
layout: default
title: Cetuximab
parent: 모델 예측만 (L5)
nav_order: 203
evidence_level: L5
indication_count: 10
monitor_inn: "Cetuximab"
predicted_indications: ["ductal or ductular proliferation", "bronchial adenomas/carcinoids childhood", "non-seminomatous lesion", "chondroid hamartoma", "tumor of testis and paratestis", "odontogenic cyst", "thyroglossal duct cyst", "epiglottis neoplasm", "cystic neoplasm", "pre-malignant neoplasm"]
last_modified_at: 2026-11-24
description: "Cetuximab: 예측 신규 적응증 관 또는 세관 증식 (근거 수준 L5). 기존 적응증: 1. RAS 정상형(wild-type)인 전이성 직결장암 환자 - Irinotecan 기반의…"
---

# Cetuximab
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

## Cetuximab: 대장직장암·두경부암 치료(약리학 자료상 임상 용도)에서 관 또는 세관 증식으로
{: .text-alpha }

## 한 문장 요약

Cetuximab은 항EGFR(상피성장인자수용체) 단클론항체로, 약리학 자료상 EGFR 발현 전이성 대장직장암과 두경부 편평세포암 치료에 쓰입니다. TxGNN 모델은 **관 또는 세관 증식(ductal or ductular proliferation)**에 효과가 있을 수 있다고 예측하지만, 직접 연구한 임상시험은 **0건**입니다. 검색된 **20편의 문헌**도 대부분 췌장관선암 관련 연구여서 이 예측을 직접 뒷받침하지 못합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. RAS 정상형(wild-type)인 전이성 직결장암 환자 - Irinotecan 기반의 항암화학요법과의 병용요법 - FOLFOX와 병용하는 일차요법 - Irinotecan에 내약성이 없으며, Oxaliplatin과 Irinotecan을 포함한 요법에 실패한 환자에의 단독요법 2… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200901952/EE)) |
| 예측 신규 적응증 | 관 또는 세관 증식 |
| TxGNN 예측 점수 | 0.9995 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Cetuximab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “표피성장인자수용체(EGFR, HER1, c-ErbB-1)는 EGFR, HER2, HER3 및 HER4를 포함하는 제I형 수용체 티로신 키나제 아과(subfamily)에 속하는 막관통 당단백질이다. EGFR은 피부 및 모낭을 포함한 많은 정상 상피 조직에서 항시적으로 발현된다. […] 세툭시맙은 정상 세포 및 종양 세포 모두의 EGFR에 특이적으로 결합하며, 표피성장인자(EGF) 및 형질전환성장인자-알파와 같은 기타 리간드의 결합을 경쟁적으로 억제한다.” 영어 원문: "The epidermal growth factor receptor (EGFR, HER1, c-ErbB-1) is a transmembrane glycoprotein that is a member of a subfamily of type I receptor tyrosine kinases including EGFR, HER2, HER3, and HER4. The EGFR is constitutively expressed in many normal epithelial tissues, including the skin and hair follicle. […] Cetuximab binds specifically to the EGFR on both normal and tumor cells, and competitively inhibits the binding of epidermal growth factor (EGF) and other ligands, such as transforming growth factor-alpha." ([DailyMed: Erbitux (cetuximab) prescribing information, ImClone LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bc6397e-4bd8-4d37-a007-a327e4da34d9), 버전 2026-04-16; 확인일 2026-11-19). 약리학 자료에 따르면 Cetuximab은 EGFR(유전자명 EGFR)에 결합하는 단클론항체입니다. EGFR 신호가 과도하게 활성화된 종양에서 이를 차단해 증식을 억제하는 것이 기본 원리입니다.

예측된 "관 또는 세관 증식"은 특정 질환이 아니라 조직학적으로 모호한 용어입니다. 검색된 문헌은 주로 췌장관선암(PDAC)에서 EGFR과 KRAS 신호를 다룹니다. 그러나 KRAS 변이가 있는 췌장 종양은 Cetuximab에 내성을 보일 것으로 예상되므로, 기전상 연결은 추측에 가깝습니다. 현재로서는 모델 예측 외에 이를 확인해 줄 근거가 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

아래 문헌은 모두 췌장관선암 등 관련 질환을 다루며, "관 또는 세관 증식" 자체를 연구한 문헌은 없습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [35300246](https://pubmed.ncbi.nlm.nih.gov/35300246/) | 2022 | 2상 RCT | Clin Transl Radiat Oncol | 국소 진행성 췌장암에서 Cetuximab+젬시타빈+방사선 병합요법(PARC)의 장기 결과 |
| [22571859](https://pubmed.ncbi.nlm.nih.gov/22571859/) | 2012 | 임상시험 | Ann Oncol | 췌장선암 수술 전 Cetuximab+젬시타빈+IMRT 병합 평가 |
| [21552097](https://pubmed.ncbi.nlm.nih.gov/21552097/) | 2012 | 2상 | Am J Clin Oncol | 진행성 췌장암에서 젬시타빈·옥살리플라틴·Cetuximab 병합의 임상 활성 평가 |
| [26862857](https://pubmed.ncbi.nlm.nih.gov/26862857/) | 2016 | 임상시험 탐색 분석 | Oncotarget | 국소 진행성 췌장암(PERU 시험)에서 miR-21 발현과 임상 결과의 관계 |
| [23992319](https://pubmed.ncbi.nlm.nih.gov/23992319/) | 2014 | 리뷰 | Curr Med Chem | 췌장암의 표적치료(단클론항체, 소분자 억제제) 개관 |
| [32699558](https://pubmed.ncbi.nlm.nih.gov/32699558/) | 2020 | 리뷰 | Ther Adv Med Oncol | 전이성 췌장관선암의 정밀의학 적용 |
| [36383067](https://pubmed.ncbi.nlm.nih.gov/36383067/) | 2022 | 리뷰 | Mol Oncol | 비공유결합 KRAS G12D 억제제 개발 |
| [27797376](https://pubmed.ncbi.nlm.nih.gov/27797376/) | 2017 | 전임상 | Oncogene | 췌장관선암에서 인테그린 β1 매개 우회 신호가 Cetuximab 내성을 유발 |
| [30921351](https://pubmed.ncbi.nlm.nih.gov/30921351/) | 2019 | 전임상 | PLoS One | 췌장암 세포주에서 메소텔린·TGF-α가 EGFR 억제제 감수성을 예측 |
| [31025257](https://pubmed.ncbi.nlm.nih.gov/31025257/) | 2019 | 전임상 | Cell Oncol | ERBB 억제제 다코미티닙이 췌장관선암 세포의 증식과 침윤을 억제 |

<!-- review:begin kr-lt-20261225-cetuximab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Cetuximab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05203172](https://clinicaltrials.gov/study/NCT05203172) | The FLOTILLA Study: Providing Continued Access to The Study Medicines Encorafenib and Binimetinib for Participants in Prior Clinical Trials | Phase 4 | Recruiting | 210 | Seoul National University Hospital · Severance Hospital, Yonsei University Health System · Samsung Medical Center | 2022-07-05 – 2032-06-30 |
| [NCT00148798](https://clinicaltrials.gov/study/NCT00148798) | Study of Cisplatin/Vinorelbine +/- Cetuximab as First-line Treatment of Advanced Non Small Cell Lung Cancer (FLEX) | Phase 3 | Completed | 1861 | Research Site | 2004-10 – 2012-05 |
| [NCT00154102](https://clinicaltrials.gov/study/NCT00154102) | Cetuximab Combined With Irinotecan in First-line Therapy for Metastatic Colorectal Cancer (CRYSTAL) | Phase 3 | Completed | 1221 | Research Site | 2004-05 – 2011-03 |
| [NCT01001377](https://clinicaltrials.gov/study/NCT01001377) | ASPECCT: A Study of Panitumumab Efficacy and Safety Compared to Cetuximab in Patients With KRAS Wild-Type Metastatic Colorectal Cancer | Phase 3 | Completed | 1010 | Research Site | 2010-02-02 – 2017-03-07 |
| [NCT06662786](https://clinicaltrials.gov/study/NCT06662786) | A Study of Amivantamab and mFOLFOX6 or FOLFIRI Versus Cetuximab and mFOLFOX6 or FOLFIRI as First-line Treatment in Participants With KRAS/NRAS and BRA… | Phase 3 | Recruiting | 1000 | Kyungpook National University Chilgok Hospital · Seoul National University Hospital · Severance Hospital Yonsei University Health System 외 3곳 | 2024-10-18 – 2032-01-20 |
| [NCT02741570](https://clinicaltrials.gov/study/NCT02741570) | Study of Nivolumab in Combination With Ipilimumab Compared to the Standard of Care (Extreme Regimen) as First Line Treatment in Patients With Recurren… | Phase 3 | Completed | 947 | Local Institution - 0096 · Local Institution - 0110 · Local Institution - 0095 | 2016-10-05 – 2022-09-22 |
| [NCT00678535](https://clinicaltrials.gov/study/NCT00678535) | Erbitux in Combination With Xeloda and Cisplatin in Advanced Esophago-gastric Cancer | Phase 3 | Completed | 904 | Research site | 2008-06 – 2013-02 |
| [NCT04607421](https://clinicaltrials.gov/study/NCT04607421) | A Study of Encorafenib Plus Cetuximab With or Without Chemotherapy in People With Previously Untreated Metastatic Colorectal Cancer | Phase 3 | Active Not Recruiting | 841 | National Cancer Center · Dong-A University Hospital · Kyungpook National University Chilgok Hospital 외 6곳 | 2020-12-21 – 2027-07-29 |
| [NCT02551159](https://clinicaltrials.gov/study/NCT02551159) | Phase III Open Label Study of MEDI 4736 With/Without Tremelimumab Versus Standard of Care (SOC) in Recurrent/Metastatic Head and Neck Cancer | Phase 3 | Completed | 823 | Research Site | 2015-10-15 – 2021-05-21 |
| [NCT02928224](https://clinicaltrials.gov/study/NCT02928224) | Study of Encorafenib + Cetuximab Plus or Minus Binimetinib vs. Irinotecan/Cetuximab or Infusional 5-Fluorouracil (5-FU)/Folinic Acid (FA)/Irinotecan (… | Phase 3 | Completed | 702 | Seoul National University Bundang Hospital · Ajou University Hospital · Hallym University Sacred Heart Hospital 외 10곳 | 2016-10-13 – 2022-11-10 |
| [NCT06750094](https://clinicaltrials.gov/study/NCT06750094) | A Study of Amivantamab and FOLFIRI Versus Cetuximab/Bevacizumab and FOLFIRI in Participants With KRAS/NRAS and BRAF Wild-type Colorectal Cancer Who Ha… | Phase 3 | Recruiting | 700 | Kyungpook National University Chilgok Hospital · Korea University Anam Hospital · Seoul National University Hospital 외 4곳 | 2024-12-12 – 2029-04-13 |
| [NCT04892173](https://clinicaltrials.gov/study/NCT04892173) | JNJ-90301900 (NBTXR3) Activated by Radiotherapy With or Without Cetuximab in LA-HNSCC | Phase 3 | Recruiting | 500 | Severance Hospital Yonsei University Health System · Asan Medical Center · The Catholic University of Korea Seoul St Mary s Hospital 외 1곳 | 2021-12-10 – 2028-06-30 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 70건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-cetuximab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200901952 | 얼비툭스주 5mg/mL (세툭시맙) | 무색투명한 액이 무색투명한 바이알에 든 주사제이다. | 머크(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200901952/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (항EGFR 단클론항체) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-cetuximab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cetuximab의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M102300]세툭시맙 | 1 |
| 업체 | 머크(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cetuximab-1 -->

## 안전성 고려사항

허가증 경고·금기 정보는 확보되지 않았습니다. 이 부분은 허가사항을 참조하세요.

**약물 상호작용**: 19건이 확인되었습니다.
- **주의 등급(Major)**: 아미노레불린산, 탈리도마이드
- **보통 등급(Moderate)**:
  - 프로톤펌프억제제: 라베프라졸, 오메프라졸, 덱스란소프라졸, 에소메프라졸, 란소프라졸, 판토프라졸
  - 항암제: 카페시타빈, 카보플라틴, 시스플라틴, 옥살리플라틴, 플루오로우라실, 이델라리십, 오마세탁신
  - 광감작 관련 약물: 메톡살렌, 국소 아미노레불린산, 국소 메틸아미노레불리네이트, 베르테포르핀

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 예측된 질환은 조직학적으로 모호한 용어입니다.
- 이 질환을 직접 연구한 임상시험과 문헌이 없어 근거가 모델 예측에 한정됩니다(L5).
- 췌장관선암에서는 KRAS 변이에 따른 내성 가능성도 있어 기전 근거도 약합니다.

**진행하려면 필요한 것:**
- 예측 질환의 구체적 정의, 즉 어떤 실제 질환(예: 췌장관선암, 담관 병변)에 해당하는지 명확화
- 해당 질환에서 EGFR 의존성과 KRAS 상태를 확인하는 전임상·바이오마커 데이터
- 한국 허가증의 적응증 본문, 경고·금기 정보(식약처 허가사항 원문 확보)
- 작용 기전(MOA) 데이터 보완
- 같은 점수대의 다른 예측(예: 낭성 신생물, 전암성 신생물)에 관련 시험과 문헌이 더 많은지 별도 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Erbitux (cetuximab) prescribing information, ImClone LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bc6397e-4bd8-4d37-a007-a327e4da34d9) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

