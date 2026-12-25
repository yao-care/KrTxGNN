---
layout: default
title: Cabozantinib
parent: 모델 예측만 (L5)
nav_order: 168
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Cabozantinib: 예측 신규 적응증 지방육종 (Liposarcoma) (근거 수준 L5). 기존 적응증: 1) 신장세포암의 치료 (1) 이전에 VEGF(Vascular endothelial growth…"
monitor_inn: "Cabozantinib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "angiolipoma"]
---

# Cabozantinib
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

## Cabozantinib: 신세포암에서 지방육종(Liposarcoma)으로
{: .text-alpha }

## 한 문장 요약

Cabozantinib은 VEGFR2, MET, AXL 등을 억제하는 경구 키나제 억제제로, 한국에서는 신세포암 치료 적응증으로 허가·시판되고 있습니다.
TxGNN 모델은 **지방육종(Liposarcoma)**에 효과가 있을 수 있다고 예측하며, 현재 **1건의 임상시험**(연부조직육종 혼합 대상, 병용요법)과 **1편의 문헌**(1상)이 이 방향을 제한적으로 지지합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1) 신장세포암의 치료 (1) 이전에 VEGF(Vascular endothelial growth factor) 표적요법으로 치료 받은 적이 있는 진행성 신장세 포암 환자에서의 단독요법 (2) 진행성 신장세포암 환자에서의 1차 치료로서 니볼루맙과의 병용요법 2) 간세포암의 치료 :… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201707241/EE)) |
| 예측 신규 적응증 | 지방육종 (Liposarcoma) |
| TxGNN 예측 점수 | 0.9983 |
| 근거 수준 | L5 (완료된 RCT 없음, 지방육종 특이 자료 희소) |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Cabozantinib 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “시험관 내 생화학적 및/또는 세포 분석에서 카보잔티닙은 MET, VEGFR-1, -2 및 -3, AXL, RET, ROS1, TYRO3, MER, KIT, TRKB, FLT-3 및 TIE-2의 티로신 키나제 활성을 억제하는 것으로 나타났다. 이들 수용체 티로신 키나제는 정상적인 세포 기능뿐만 아니라 종양 발생, 전이, 종양 혈관신생, 약물 내성 및 종양 미세환경 유지와 같은 병리학적 과정에도 관여한다.” 영어 원문: "In vitro biochemical and/or cellular assays have shown that cabozantinib inhibits the tyrosine kinase activity of MET, VEGFR-1, -2 and -3, AXL, RET, ROS1, TYRO3, MER, KIT, TRKB, FLT-3, and TIE-2. These receptor tyrosine kinases are involved in both normal cellular function and pathologic processes such as oncogenesis, metastasis, tumor angiogenesis, drug resistance, and maintenance of the tumor microenvironment." ([DailyMed: Cabometyx (cabozantinib) prescribing information, Exelixis, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3850cce2-6137-42e5-a792-d318c4a4b3b5), 버전 2025-10-19; 확인일 2026-11-19). 이번 평가에서 정리된 분석에 따르면 Cabozantinib은 VEGFR2, MET, AXL을 억제합니다. 이 경로들은 혈관신생과 종양 진행에 관여하며, 연부조직육종에서도 역할이 있는 것으로 알려져 있습니다.

신세포암은 혈관신생 의존성이 높은 종양이어서 VEGFR 억제가 효과를 보입니다. 연부조직육종도 혈관신생과 수용체 티로신 키나제 신호가 종양 진행에 기여하므로, 기전상 적용 가능성은 있습니다.

다만 지방육종에 특이적인 자료는 매우 적습니다. 유일한 2상 시험은 여러 연부조직육종을 함께 다루고 면역관문억제제와 병용하므로, Cabozantinib 단독 효과를 분리해서 판단하기 어렵습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT05836571](https://clinicaltrials.gov/study/NCT05836571) | Phase 2 | 진행 중 (모집 종료) | 66 | 진행성 연부조직육종에서 ipilimumab+nivolumab 단독과 Cabozantinib 병용을 비교하는 무작위 시험입니다. 지방육종은 일부 하위군일 가능성이 높고 결과는 아직 보고되지 않았습니다. |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [41770651](https://pubmed.ncbi.nlm.nih.gov/41770651/) | 2026 | Phase 1 시험 | American Journal of Clinical Oncology | 사지 연부조직육종에서 수술 전 Cabozantinib과 방사선 병용의 안전성을 평가했습니다. 병용 시 누공·천공 위험에 대한 우려가 배경이며, Cabozantinib은 여러 연부조직육종 아형에서 활성을 보이는 것으로 소개됩니다. |

<!-- review:begin kr-lt-20261225-cabozantinib-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Cabozantinib을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01896479](https://clinicaltrials.gov/study/NCT01896479) | A Study of Two Different Doses of Cabozantinib (XL184) in Progressive, Metastatic Medullary Thyroid Cancer | Phase 4 | Active Not Recruiting | 247 | Goyang · Seoul | 2015-02-25 – 2035-01-31 |
| [NCT03768063](https://clinicaltrials.gov/study/NCT03768063) | A Study in Patients Previously Enrolled in a Genentech and/or F. Hoffmann-La Roche Ltd Sponsored Atezolizumab Study | Phase 3 | Active Not Recruiting | 1000 | Seoul National University Hospital · Severance Hospital · Asan Medical Center, Uni Ulsan Collegemedicine 외 2곳 | 2019-02-28 – 2028-07-05 |
| [NCT07227402](https://clinicaltrials.gov/study/NCT07227402) | A Clinical Study of Belzutifan and Zanzalintinib in People With Recurrent Kidney Cancer Following Adjuvant Therapy (MK-6482-033) | Phase 3 | Recruiting | 904 | Chonnam National University Hwasun Hospital ( Site 2505) · Seoul National University Bundang Hospital ( Site 2504) · Chungnam National University Hospital ( Site 2506) 외 3곳 | 2025-11-26 – 2033-03-21 |
| [NCT03937219](https://clinicaltrials.gov/study/NCT03937219) | Study of Cabozantinib in Combination With Nivolumab and Ipilimumab in Patients With Previously Untreated Advanced or Metastatic Renal Cell Carcinoma | Phase 3 | Active Not Recruiting | 855 | Exelixis Clinical Site #147 · Exelixis Clinical Site #143 · Exelixis Clinical Site #151 외 1곳 | 2019-06-25 – 2027-01-31 |
| [NCT03755791](https://clinicaltrials.gov/study/NCT03755791) | Study of Cabozantinib in Combination With Atezolizumab Versus Sorafenib in Participants With Advanced Hepatocellular Carcinoma (HCC) Who Have Not Rece… | Phase 3 | Active Not Recruiting | 837 | Exelixis Clinical Site #157 · Exelixis Clinical Site #127 · Exelixis Clinical Site #77 외 8곳 | 2018-06-10 – 2026-07-31 |
| [NCT04586231](https://clinicaltrials.gov/study/NCT04586231) | A Study of Belzutifan (MK-6482) in Combination With Lenvatinib Versus Cabozantinib for Treatment of Renal Cell Carcinoma (MK-6482-011) | Phase 3 | Active Not Recruiting | 747 | Chonnam National University Hwasun Hospital-Oncology ( Site 4203) · Asan Medical Center ( Site 4200) · Samsung Medical Center ( Site 4201) | 2021-02-25 – 2027-02-11 |
| [NCT07011719](https://clinicaltrials.gov/study/NCT07011719) | Study of Casdatifan and Cabozantinib Versus Placebo and Cabozantinib in Patients With Advanced Clear Cell Renal Cell Carcinoma | Phase 3 | Recruiting | 720 | Research Site | 2025-09-08 – 2030-12 |
| [NCT01908426](https://clinicaltrials.gov/study/NCT01908426) | Study of Cabozantinib (XL184) vs Placebo in Subjects With Hepatocellular Carcinoma Who Have Received Prior Sorafenib | Phase 3 | Completed | 707 | Goyang · Busan · Seongnam 외 2곳 | 2013-09-26 – 2021-01-12 |
| [NCT01865747](https://clinicaltrials.gov/study/NCT01865747) | A Study of Cabozantinib (XL184) vs Everolimus in Subjects With Metastatic Renal Cell Carcinoma | Phase 3 | Completed | 658 | Seoul | 2013-06 – 2021-01-15 |
| [NCT04446117](https://clinicaltrials.gov/study/NCT04446117) | Study of Cabozantinib in Combination With Atezolizumab Versus Second NHT in Subjects With mCRPC | Phase 3 | Active Not Recruiting | 575 | Exelixis Clinical Site #20 · Exelixis Clinical Site #49 · Exelixis Clinical Site #60 외 10곳 | 2020-10-19 – 2026-10-16 |
| [NCT04338269](https://clinicaltrials.gov/study/NCT04338269) | A Study of Atezolizumab in Combination With Cabozantinib Compared to Cabozantinib Alone in Participants With Advanced Renal Cell Carcinoma After Immun… | Phase 3 | Terminated | 522 | Chungnam National University Hospital · CHA Bundang Medical Center · Seoul National University Bundang Hospital 외 6곳 | 2020-07-28 – 2025-03-24 |
| [NCT07405164](https://clinicaltrials.gov/study/NCT07405164) | Extension Study for Participants in Studies That Include Belzutifan (MK-6482-043/LITESPARK-043) | Phase 3 | Recruiting | 450 | Samsung Medical Center ( Site 2902) · Severance Hospital, Yonsei University Health System ( Site 2901) · Chungnam National University Hospital ( Site 2903) 외 2곳 | 2026-03-23 – 2034-04-22 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 23건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-cabozantinib-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201707241 | 카보메틱스정40밀리그램(카보잔티닙) | 노란색의 삼각형 필름코팅정제 | 입센코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201707241/EE) | 유효 |
| 201707240 | 카보메틱스정60밀리그램(카보잔티닙) | 노란색의 타원형 필름코팅정제 | 입센코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201707240/EE) | 유효 |
| 201707242 | 카보메틱스정20밀리그램(카보잔티닙) | 노란색의 원형 필름코팅정제 | 입센코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201707242/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (다중 티로신 키나제 억제제: VEGFR2, MET, AXL) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 고혈압, 수족증후군, 설사, 출혈 (병용요법 시 용량 관리 포함) |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-cabozantinib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cabozantinib의 자료에는 허가 3건이 있고, 그중 3건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M266850]카보잔티닙(S)-말산염 | 3 |
| 업체 | 입센코리아(주) | 3 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cabozantinib-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 확인되었으며, 주요 등급(Major)은 다음과 같습니다.
  - Acetylsalicylic acid
  - Cisapride
  - Clarithromycin
  - Dolasetron
  - Granisetron
  - Levofloxacin

  Loperamide, Aprepitant, Dexamethasone, Bisacodyl 등은 중등도(Moderate)입니다.
- **방사선 병용 시 주의**: 방사선 치료와 병용할 때 누공 또는 천공 위험이 우려되어 별도의 안전성 평가가 필요합니다.

경고·금기 항목은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 매우 높지만, 지방육종에 특이적인 근거는 혼합 연부조직육종 대상의 병용요법 2상(결과 미보고) 1건과 1상 문헌 1편뿐입니다. 이 자료로는 Cabozantinib 단독의 지방육종 효과를 판단할 수 없어, 현 단계에서는 연구 과제 수준으로 보는 것이 적절합니다.

**진행하려면 필요한 것:**
- 허가 적응증 문구와 경고·금기 정보 확보 (허가증 PDF 파싱)
- DrugBank 기반 상세 작용 기전 데이터 보완
- NCT05836571의 지방육종 하위군 결과 확인
- 지방육종 단독 또는 Cabozantinib 단일요법 임상 자료 확보
- 주요 상호작용 약물 병용 및 방사선 병용 시 안전성 모니터링 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Cabometyx (cabozantinib) prescribing information, Exelixis, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3850cce2-6137-42e5-a792-d318c4a4b3b5) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

