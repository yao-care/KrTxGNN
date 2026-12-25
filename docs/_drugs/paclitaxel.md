---
layout: default
title: Paclitaxel
parent: 모델 예측만 (L5)
nav_order: 573
evidence_level: L5
indication_count: 2
monitor_inn: "Paclitaxel"
predicted_indications: ["parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
last_modified_at: 2026-11-24
description: "Paclitaxel: 예측 신규 적응증 부수막 배아성 횡문근육종 (parameningeal embryonal rhabdomyosarcoma) (근거 수준 L5). 기존 적응증: 1. 난소암 1) 다른 화학요법제와 병용하여 1차 요법제로 사용 2) 표준 요법에 실패한 전이성 난소암의…"
---

# Paclitaxel
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Paclitaxel: 미세소관 안정화 항종양제 → 부수막 배아성 횡문근육종 (parameningeal embryonal rhabdomyosarcoma)
{: .text-alpha }

## 한 문장 요약

Paclitaxel은 미세소관을 안정화하는 항종양제로, 국내에서 단일 성분 제품으로 허가되어 있습니다.
TxGNN 모델은 **부수막 배아성 횡문근육종(parameningeal embryonal rhabdomyosarcoma)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험과 문헌은 **0건**으로 모델 예측 외의 근거가 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 난소암 1) 다른 화학요법제와 병용하여 1차 요법제로 사용 2) 표준 요법에 실패한 전이성 난소암의 치료에 2차 요법제로 사용 2. 유방암 1) 표준요법에 실패한 전이성 유방암의 치료에 2차 요법제로 사용 2) 결절 양성 유방암의 보조치료:표준 독소루비신 함유 병용 화학요법후… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200308579/EE)) |
| 예측 신규 적응증 | 부수막 배아성 횡문근육종 (parameningeal embryonal rhabdomyosarcoma) |
| TxGNN 예측 점수 | 0.9973 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 14건 / 전체 16건) |
| 허가증 수 | 16건 (유효 14건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Paclitaxel 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “주사용 현탁액용 파클리탁셀 단백질 결합 입자(알부민 결합)는 미세소관 억제제로서, 튜불린 이량체로부터 미세소관의 조립을 촉진하고 탈중합을 방지함으로써 미세소관을 안정화시킨다. 이러한 안정성은 필수적인 간기 및 유사분열 세포 기능에 필수적인 미세소관 망의 정상적인 동적 재구성을 억제한다.” 영어 원문: "Paclitaxel protein-bound particles for injectable suspension (albumin-bound) is a microtubule inhibitor that promotes the assembly of microtubules from tubulin dimers and stabilizes microtubules by preventing depolymerization. This stability results in the inhibition of the normal dynamic reorganization of the microtubule network that is essential for vital interphase and mitotic cellular functions." ([DailyMed: Paclitaxel Protein-Bound Particles For Injectable Suspension (Albumin-Bound) (paclitaxel) prescribing information, NorthStar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e9d5093-fbfc-470a-8520-811c46a8870c), 버전 2025-09-17; 확인일 2026-11-19). Paclitaxel은 일반적으로 미세소관을 안정화하여 세포분열을 억제하는 항종양제로 알려져 있어, 빠르게 분열하는 종양세포에 이론적으로 작용할 수 있습니다.

다만 횡문근육종의 표준 치료는 vincristine, actinomycin D, cyclophosphamide 기반의 병용 화학요법이며, paclitaxel은 확립된 역할이 없습니다. 항유사분열 기전에 근거한 연결고리는 현재로서는 이론적 추정에 그칩니다.

<!-- review:begin kr-lt-20261225-paclitaxel-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Paclitaxel을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01093300](https://clinicaltrials.gov/study/NCT01093300) | Comparison of the Efficacy of Paclitaxel-releasing Balloon Catheter System Versus the Everolimus-Eluting Stent System for Treatment of In-Stent Resten… | Phase 4 | Unknown | 264 | Seoul National University Hospital | – |
| [NCT03401827](https://clinicaltrials.gov/study/NCT03401827) | The Effect of Gemcitabine Plus Nab-paclitaxel as Secondary Chemotherapy in Advanced Pancreatic Cancer | Phase 4 | Unknown | 40 | Seoul National University Hospital | 2018-03-01 – 2019-01-01 |
| [NCT02477826](https://clinicaltrials.gov/study/NCT02477826) | An Investigational Immuno-therapy Trial of Nivolumab, or Nivolumab Plus Ipilimumab, or Nivolumab Plus Platinum-doublet Chemotherapy, Compared to Plati… | Phase 3 | Completed | 2747 | Local Institution - 0136 · Local Institution - 0249 · Local Institution - 0133 외 2곳 | 2015-08-05 – 2024-10-25 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | National Cancer Center ( Site 1800) · Seoul National University Bundang Hospital ( Site 1801) · Kyungpook National University Chilgok Hospital ( Site 1805) 외 5곳 | 2025-06-30 – 2034-12-29 |
| [NCT03737643](https://clinicaltrials.gov/study/NCT03737643) | Durvalumab Treatment in Combination With Chemotherapy and Bevacizumab, Followed by Maintenance Durvalumab, Bevacizumab and Olaparib Treatment in Advan… | Phase 3 | Active Not Recruiting | 1407 | Research Site | 2019-01-04 – 2026-12-23 |
| [NCT03740165](https://clinicaltrials.gov/study/NCT03740165) | Study of Chemotherapy With Pembrolizumab (MK-3475) Followed by Maintenance With Olaparib (MK-7339) for the First-Line Treatment of Women With BRCA Non… | Phase 3 | Completed | 1367 | Seoul National University Bundang Hospital ( Site 2404) · Seoul National University Hospital ( Site 2403) · Severance Hospital Yonsei University Health System ( Site 2400) 외 2곳 | 2018-12-18 – 2026-06-16 |
| [NCT06312176](https://clinicaltrials.gov/study/NCT06312176) | A Study of Sacituzumab Tirumotecan (MK-2870) as a Single Agent and in Combination With Pembrolizumab (MK-3475) Versus Treatment of Physician's Choice… | Phase 3 | Active Not Recruiting | 1320 | Seoul National University Hospital-Internal Medicine ( Site 2353) · Severance Hospital, Yonsei University Health System-Medical oncology ( Site 2350) · Asan Medical Center-Department of Oncology ( Site 2352) 외 1곳 | 2024-04-14 – 2032-06-11 |
| [NCT01285609](https://clinicaltrials.gov/study/NCT01285609) | Phase 3 Trial in Squamous Non Small Cell Lung Cancer Subjects Comparing Ipilimumab Versus Placebo in Addition to Paclitaxel and Carboplatin | Phase 3 | Completed | 1289 | Local Institution | 2011-01-16 – 2017-08-22 |
| [NCT03036488](https://clinicaltrials.gov/study/NCT03036488) | Study of Pembrolizumab (MK-3475) Plus Chemotherapy vs Placebo Plus Chemotherapy as Neoadjuvant Therapy and Pembrolizumab vs Placebo as Adjuvant Therap… | Phase 3 | Completed | 1174 | Seoul National University Hospital ( Site 2101) · Severance Hospital Yonsei University Health System ( Site 2100) · Asan Medical Center ( Site 2102) 외 1곳 | 2017-03-07 – 2025-10-14 |
| [NCT02993731](https://clinicaltrials.gov/study/NCT02993731) | A Study of Napabucasin Plus Nab-Paclitaxel With Gemcitabine in Adult Patients With Metastatic Pancreatic Adenocarcinoma | Phase 3 | Completed | 1134 | Seoul national University Bundang Hospital · Chonnam National University Hwasun Hospital · Seoul National University Hospital 외 5곳 | 2016-12 – 2020-03 |
| [NCT01120184](https://clinicaltrials.gov/study/NCT01120184) | A Study of Trastuzumab Emtansine (T-DM1) Plus Pertuzumab/Pertuzumab Placebo Versus Trastuzumab [Herceptin] Plus a Taxane in Participants With Metastat… | Phase 3 | Completed | 1095 | Seoul National University Bundang Hospital; Hematology Medical Oncology · Seoul National Uni Hospital; Dept. of Internal Medicine/Hematology/Oncology · Samsung Medical Centre; Division of Hematology/Oncology 외 2곳 | 2010-07-31 – 2016-09-16 |
| [NCT01493505](https://clinicaltrials.gov/study/NCT01493505) | TRINOVA-3: A Study of AMG 386 or AMG 386 Placebo in Combination With Paclitaxel and Carboplatin to Treat Ovarian Cancer | Phase 3 | Terminated | 1015 | Research Site | 2012-01 – 2016-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 200건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-paclitaxel-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199604958 | 탁솔주(파클리탁셀) | 무색의 바이알에 들어있는 무색 또는 미황색의 점성이 있는 맑은 주사액 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199604958/EE) | 유효 |
| 199801795 | 한신파클리탁셀주(수출용) | 무색-담황색의 투명한 점성주사액 | (주)한국신약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199801795/EE) | 유효 |
| 199803971 | 제넥솔주(파클리탁셀) | 이 약은 무색 바이알내에 무색-담황색의 투명한 점성액이 들어있는 주사제이… | (주)삼양바이오팜 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199803971/EE) | 유효 |
| 199901631 | 유니탁셀주(파클리탁셀)(수출명:NeotaxlInj.)(수출용) | 등명한 무색-미황색의 점성이 있는 용액이 든 갈색 바이알 주사제 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199901631/EE) | 유효 |
| 200103889 | 제넥솔피엠주(파클리탁셀) | 이 약은 무색투명한 바이알내에 백색~미황색의 가루 또는 다공질의 가벼운… | (주)삼양바이오팜 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200103889/EE) | 유효 |

위 표는 허가 16건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-paclitaxel-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Paclitaxel의 자료에는 허가 16건이 있고, 그중 14건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M088462]파클리탁셀 | 14 |
| 업체 | (주)삼양바이오팜 | 3 |
| 업체 | 대화제약(주) | 2 |
| 업체 | 제이더블유중외제약(주) | 1 |
| 업체 | (유)한국비엠에스제약 | 1 |
| 업체 | (주)한국신약 | 1 |
| 업체 | 그 밖에 6종 | 6 |
| 제형 구성 | 단일제 | 14 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 14건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-paclitaxel-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 주요 항목은 다음과 같습니다.
  - 중등도: Aprepitant, Cimetidine, Clarithromycin, Clotrimazole, Dexamethasone, Eliglustat, Metronidazole, Miconazole, Rolapitant, Rosuvastatin, Simvastatin, Tinidazole, Troglitazone
  - 경미: Ascorbic acid, Levofloxacin
  - 등급 미상: Glimepiride, Doxycycline, Morphine, Metformin, Omeprazole

허가사항의 경고 및 금기는 이번 자료에서 확인되지 않았으므로 허가사항(첨부문서)을 참조하세요.

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (탁산 계열) |
| 골수억제 위험 | 고 (탁산 계열의 일반적 특성, 호중구감소 등) |
| 구토 유발성 등급 | 저~중등도 |
| 모니터링 항목 | CBC(분획 포함), 간기능, 말초신경 증상 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

허가사항의 경고 및 주의사항을 함께 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 이 질환을 직접 다룬 임상시험이나 문헌이 없고, 표준 치료에서 paclitaxel의 역할도 확립되어 있지 않습니다.

**진행하려면 필요한 것:**
- 횡문근육종에 대한 paclitaxel의 전임상 및 임상 연구 근거 확보
- 작용 기전(MOA) 데이터 보완
- 허가사항의 경고·금기 정보 확인
- 소아 및 해당 질환 환자군에 대한 안전성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Paclitaxel Protein-Bound Particles For Injectable Suspension (Albumin-Bound) (paclitaxel) prescribing information, NorthStar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e9d5093-fbfc-470a-8520-811c46a8870c) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 14건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

