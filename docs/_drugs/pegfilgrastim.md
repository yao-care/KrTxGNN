---
layout: default
title: Pegfilgrastim
parent: 모델 예측만 (L5)
nav_order: 582
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Pegfilgrastim: 예측 신규 적응증 중증 비증식성 당뇨망막병증 (severe nonproliferative diabetic retinopathy) (근거 수준 L5). 기존 적응증: 악성 종양에 대한 세포독성 화학요법을 투여 받는 환자의 발열성 호중구감소증의 발생과 호중구감소증의 기간…"
monitor_inn: "PEGFILGRASTIM"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy"]
---

# Pegfilgrastim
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

## Pegfilgrastim: 허가 적응증 확인 필요에서 중증 비증식성 당뇨망막병증으로
{: .text-alpha }

## 한 문장 요약

Pegfilgrastim은 장기 지속형 G-CSF(과립구 집락자극인자) 제제로 한국에서 시판 중이지만, 허가 적응증 본문은 이번에 정리된 데이터에서 확인되지 않았습니다.
TxGNN 모델은 **중증 비증식성 당뇨망막병증(severe nonproliferative diabetic retinopathy)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험과 문헌은 0건**으로 모델 예측만 존재하는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 악성 종양에 대한 세포독성 화학요법을 투여 받는 환자의 발열성 호중구감소증의 발생과 호중구감소증의 기간 감소 (만성 골수성 백혈병과 골수이형성증후군은 제외함) ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202400068/EE)) |
| 예측 신규 적응증 | 중증 비증식성 당뇨망막병증 (severe nonproliferative diabetic retinopathy) |
| TxGNN 예측 점수 | 0.9989 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Pegfilgrastim 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “페그필그라스팀 제품은 특정 세포 표면 수용체에 결합하여 조혈세포에 작용하는 집락자극인자로서, 이를 통해 증식, 분화, 분화 결정(commitment) 및 최종 세포의 기능적 활성화를 자극한다.” 영어 원문: "Pegfilgrastim products are colony-stimulating factor that acts on hematopoietic cells by binding to specific cell surface receptors, thereby stimulating proliferation, differentiation, commitment, and end cell functional activation." ([DailyMed: Armlupeg (pegfilgrastim-unne) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c48fe1a7-63d7-4dce-bb53-a913cb0ade83), 버전 2026-10-29; 확인일 2026-11-19). 알려진 정보에 따르면 Pegfilgrastim은 호중구 생성을 촉진하는 장기 지속형 G-CSF이며, 조혈 전구세포와 내피 전구세포를 동원하는 것으로 알려져 있습니다.

이 특성에서 망막 혈관 회복과의 연관성을 가설로 세울 수 있습니다. 그러나 이번 데이터에서는 이를 뒷받침하는 근거가 없습니다. 반대로 G-CSF가 유발하는 염증과 신생혈관 형성이 망막 병변을 악화시킬 수도 있어 효과의 방향 자체가 불확실합니다. 따라서 이 연관성은 추측 단계이며 전임상 및 기전 연구를 통한 검증이 필요합니다.

참고로 상위 범주인 **당뇨망막병증(diabetic retinopathy)**도 점수 0.9973로 함께 예측되었습니다. 두 예측은 포괄 관계이므로 독립된 근거로 볼 수 없습니다.

<!-- review:begin kr-lt-20261225-pegfilgrastim-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Pegfilgrastim을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03036488](https://clinicaltrials.gov/study/NCT03036488) | Study of Pembrolizumab (MK-3475) Plus Chemotherapy vs Placebo Plus Chemotherapy as Neoadjuvant Therapy and Pembrolizumab vs Placebo as Adjuvant Therap… | Phase 3 | Completed | 1174 | Seoul National University Hospital ( Site 2101) · Severance Hospital Yonsei University Health System ( Site 2100) · Asan Medical Center ( Site 2102) 외 1곳 | 2017-03-07 – 2025-10-14 |
| [NCT05870748](https://clinicaltrials.gov/study/NCT05870748) | REFRaME-O1: A Study to Investigate the Efficacy and Safety of Luveltamab Tazevibulin Versus Investigator's Choice (IC) Chemotherapy in Women With Ovar… | Phase 2/3 | Terminated | 600 | Seoul National University Bundang Hospital · Ajou University Hospital · Keimyung University Dongsan Hospital 외 4곳 | 2023-07-12 – 2025-08-26 |
| [NCT02643420](https://clinicaltrials.gov/study/NCT02643420) | SPI-2012 vs Pegfilgrastim in the Management of Neutropenia in Participants With Breast Cancer With Docetaxel and Cyclophosphamide (ADVANCE) | Phase 3 | Completed | 406 | Cha Bundang Medical Center · Severance Hospital | 2016-01-19 – 2018-10-31 |
| [NCT03197935](https://clinicaltrials.gov/study/NCT03197935) | A Study to Investigate Atezolizumab and Chemotherapy Compared With Placebo and Chemotherapy in the Neoadjuvant Setting in Participants With Early Stag… | Phase 3 | Completed | 333 | National Cancer Center · Seoul National University Hospital · Severance Hospital, Yonsei University Health System 외 1곳 | 2017-07-24 – 2022-09-28 |
| [NCT02953340](https://clinicaltrials.gov/study/NCT02953340) | SPI-2012 vs Pegfilgrastim in Management of Neutropenia in Breast Cancer Participants With Docetaxel and Cyclophosphamide | Phase 3 | Completed | 237 | Samsung Medical Center · Wonju Severance Christian Hospital · National Cancer Center 외 5곳 | 2017-05-10 – 2019-05-06 |
| [NCT01328938](https://clinicaltrials.gov/study/NCT01328938) | GCPGC in Chemotherapy-induced Neutropenia | Phase 2/3 | Completed | 177 | Chungbuk National University Hospital · National Cancer Center · Gachon University Gil Hospital 외 12곳 | 2010-10 – 2013-05 |
| [NCT06690775](https://clinicaltrials.gov/study/NCT06690775) | CATALINA-2: A Clinical Study of TORL-1-23 in Platinum-resistant Ovarian Cancer. | Phase 2 | Active Not Recruiting | 230 | Samsung Medical Center · Seoul National University Hospital · National Cancer Center 외 4곳 | 2024-11-20 – 2027-12 |
| [NCT03575520](https://clinicaltrials.gov/study/NCT03575520) | Safety and Efficacy of Pegteograstim in Korean Breast Cancer Patients | Phase 2 | Completed | 63 | Division of Medical Oncology, Severance Breast Cancer Clinic, Yonsei Cancer Center, Severance Hospital, Yonsei University Health System | 2016-06-07 – 2017-03-15 |
| [NCT06616987](https://clinicaltrials.gov/study/NCT06616987) | Prevention of Sacituzumab Govitecan-related Neutropenia in Patients With Metastatic Triple Negative Breast Cancer | Phase 2 | Recruiting | 40 | Samsung Medical Center | 2025-07-03 – 2027-12-31 |
| [NCT02685111](https://clinicaltrials.gov/study/NCT02685111) | Intermittent G-CSF in Patients With Breast Cancer Receiving Adjuvant Docetaxel, Doxorubicin, and Cyclophosphamide (TAC) | Phase 2 | Terminated | 22 | Asan Medical Center | 2016-02 – 2017-12 |
| [NCT07525869](https://clinicaltrials.gov/study/NCT07525869) | An Open-label Prospective Study to Evaluate the Efficacy and Safety of Pegfilgrastim in Triple-Negative Breast Cancer Patients Receiving AC Regimen Fo… | N/A | Recruiting | 40 | Severance Hospital, Yonsei University Health System · Gangnam Severance Hospital, Yonsei University Health System | 2025-10-28 – 2026-10-27 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 11건이 확인되었고 그중 11건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-pegfilgrastim-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202400068 | 싸이쎄그프리필드시린지주6mg/0.6mL(페그필그라스팀) | 무색 ~ 옅은 노란색의 투명한 용액이 무색투명한 프리필드시린지에 든 주사… | 싸이젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202400068/EE) | 유효 |
| 201203772 | 뉴라스타프리필드시린지주(페그필그라스팀) | 무색의 용액이 충진된 주사침이 달린 투명한 유리프리필드시린지 주사제 | 한국쿄와기린(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201203772/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-pegfilgrastim-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pegfilgrastim의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M254483]페그필그라스팀 | 2 |
| 업체 | 싸이젠코리아(주) | 1 |
| 업체 | 한국쿄와기린(주) | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pegfilgrastim-1 -->

## 안전성 고려사항

- **약물 상호작용**: 상호작용 조회 결과 총 100건이 확인되었으며, 이 중 일부 상세 항목은 모두 중등도(Moderate)입니다. 주요 항목은 다음과 같습니다.
  - 항암제 및 세포독성 약물: Paclitaxel, Mercaptopurine, Azacitidine, Arsenic trioxide, Altretamine, Trimetrexate, Abemaciclib
  - 면역·항체 치료제: Alemtuzumab, Aldesleukin, Belantamab mafodotin, Asparaginase
  - 방사성 의약품: Iobenguane (I-131), Tositumomab (I-131), Ibritumomab tiuxetan, Fludeoxyglucose (18F)
  - 기타: Pegvaliase, Levamisole, Acalabrutinib, Avapritinib

주요 경고와 금기는 이번 데이터에서 확인되지 않았으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 매우 높지만 임상시험과 문헌 근거가 전혀 없는 L5 단계입니다. 작용 기전 데이터와 허가 경고·금기 정보도 확보되지 않았고, G-CSF가 망막 병변을 악화시킬 가능성도 배제할 수 없어 현 시점에서 진행하기는 어렵습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항 문서에서 적응증, 경고, 금기 정보 확보
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 당뇨망막병증 모델에서 G-CSF의 효과와 병적 신생혈관 형성 위험을 평가하는 전임상·기전 연구
- 관련 임상시험 및 문헌 재검색
- 투여 경로 적합성 평가 (이번 데이터에서는 미확인)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Armlupeg (pegfilgrastim-unne) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c48fe1a7-63d7-4dce-bb53-a913cb0ade83) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 11건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

