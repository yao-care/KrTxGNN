---
layout: default
title: Selpercatinib
parent: 모델 예측만 (L5)
nav_order: 688
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-25
description: "Selpercatinib: 예측 신규 적응증 폐동맥 고혈압 (Pulmonary Hypertension) (근거 수준 L5). 기존 적응증: 1. 국소 진행성 또는 전이성 RET(REarranged during Transfection) 융합-양성…"
monitor_inn: "SELPERCATINIB"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura"]
---

# Selpercatinib
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Selpercatinib: 허가 적응증 정보 미확인에서 폐동맥 고혈압으로
{: .text-alpha }

## 한 문장 요약

Selpercatinib은 선택적 RET 키나아제 억제제로, 한국에서 레테브모캡슐(40mg, 80mg)로 시판 중입니다. 다만 이번 보고서에 사용된 데이터에는 허가 적응증 본문이 담겨 있지 않습니다.
TxGNN 모델은 **폐동맥 고혈압(Pulmonary Hypertension)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 지지하는 **임상시험은 0건**이며 관련 문헌 3편도 폐동맥 고혈압 치료와는 무관합니다. 실질적으로 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 국소 진행성 또는 전이성 RET(REarranged during Transfection) 융합-양성 비소세포폐암 이 약은 RET 유전자 융합이 있는 국소 진행성 또는 전이성 비소세포폐암(NSCLC) 성인 환자의 치료에 사용된 다. 2. 전신요법을 요하는 진행성 또는 전이성… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202201000/EE)) |
| 예측 신규 적응증 | 폐동맥 고혈압 (Pulmonary Hypertension) |
| TxGNN 예측 점수 | 0.9918 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 4건) |
| 허가증 수 | 4건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Selpercatinib 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “셀퍼카티닙은 키나제 억제제이다. 셀퍼카티닙은 0.92 nM에서 67.8 nM 범위의 IC 50 값으로 야생형 RET 및 여러 돌연변이 RET 아이소폼과 VEGFR1 및 VEGFR3를 억제하였다. 다른 효소 분석에서 셀퍼카티닙은 임상적으로 도달 가능한 수준이지만 더 높은 농도에서 FGFR 1, 2 및 3도 억제하였다.” 영어 원문: "Selpercatinib is a kinase inhibitor. Selpercatinib inhibited wild-type RET and multiple mutated RET isoforms as well as VEGFR1 and VEGFR3 with IC 50 values ranging from 0.92 nM to 67.8 nM. In other enzyme assays, selpercatinib also inhibited FGFR 1, 2, and 3 at higher concentrations that were still clinically achievable." ([DailyMed: Retevmo (selpercatinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7fa848ba-a59c-4144-9f52-64d090f4d828), 버전 2026-09-11; 확인일 2026-11-19). 알려진 정보에 따르면 Selpercatinib은 선택적 RET 키나아제 억제제이며, RET 융합 양성 폐암이나 수질성 갑상선암 같은 RET 변이 종양에 사용됩니다. 이번 데이터에서 확인되는 문헌도 이 영역에 집중되어 있습니다.

RET 억제와 폐혈관 리모델링 사이의 직접적인 기전적 연결고리는 이번 데이터에서 확인되지 않습니다. 폐동맥 평활근 세포의 증식 신호와 관련된 키나아제 경로를 가정해 볼 수는 있으나, 이는 추측일 뿐 근거로 뒷받침되지 않습니다.

또한 Selpercatinib은 이상반응으로 전신 고혈압을 일으키는 것으로 알려져 있습니다. 이는 폐동맥 고혈압과 다른 현상이며 치료 목적 사용을 지지하지 않습니다. 높은 TxGNN 점수(0.9918)는 TxGNN 모델(딥러닝)이 산출한 값이며, 관련 질환 간에 모델이 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

아래 문헌은 폐동맥 고혈압에 대한 직접 근거가 아니라 Selpercatinib 일반 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [39372206](https://pubmed.ncbi.nlm.nih.gov/39372206/) | 2024 | 코호트 (실사용 약물감시) | Frontiers in Pharmacology | Pralsetinib과 Selpercatinib의 이상반응 프로파일 비교 |
| [34178121](https://pubmed.ncbi.nlm.nih.gov/34178121/) | 2021 | 후향적 코호트 | Therapeutic Advances in Medical Oncology | 접근 프로그램으로 치료받은 RET 융합 양성 비소세포폐암 환자의 실사용 분석 |
| [41918669](https://pubmed.ncbi.nlm.nih.gov/41918669/) | 2026 | 증례 보고 | Cureus | RET M918T 변이 MEN 2B 동반 전이성 수질성 갑상선암의 장기 관리와 표적치료 |

<!-- review:begin kr-lt-20261225-selpercatinib-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Selpercatinib을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04211337](https://clinicaltrials.gov/study/NCT04211337) | A Study of Selpercatinib (LY3527723) in Participants With RET-Mutant Medullary Thyroid Cancer | Phase 3 | Active Not Recruiting | 291 | Chungbuk National University Hospital · National Cancer Center · Seoul National University Bundang Hospital 외 3곳 | 2020-02-11 – 2027-11 |
| [NCT04194944](https://clinicaltrials.gov/study/NCT04194944) | A Study of Selpercatinib (LY3527723) in Participants With Advanced or Metastatic RET Fusion-Positive Non-Small Cell Lung Cancer | Phase 3 | Active Not Recruiting | 261 | National Cancer Center · Seoul National University Bundang Hospital · Gachon University Gil Medical Center 외 6곳 | 2020-02-17 – 2030-06 |
| [NCT04819100](https://clinicaltrials.gov/study/NCT04819100) | A Study of Selpercatinib After Surgery or Radiation in Participants With Non-Small Cell Lung Cancer (NSCLC) | Phase 3 | Active Not Recruiting | 152 | Chonnam National University Hwasun Hospital · National Cancer Center · Seoul National University Bundang Hospital 외 7곳 | 2021-12-20 – 2028-05 |
| [NCT03944772](https://clinicaltrials.gov/study/NCT03944772) | Phase 2 Platform Study in Patients With Advanced Non-Small Lung Cancer Who Progressed on First-Line Osimertinib Therapy (ORCHARD) | Phase 2 | Active Not Recruiting | 247 | Research Site | 2019-06-25 – 2025-05-06 |
| [NCT03899792](https://clinicaltrials.gov/study/NCT03899792) | A Study of Oral LOXO-292 (Selpercatinib) in Pediatric Participants With Advanced Solid or Primary Central Nervous System (CNS) Tumors | Phase 1/2 | Active Not Recruiting | 36 | Seoul National University Hospital | 2019-06-13 – 2029-05 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-selpercatinib-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202201000 | 레테브모캡슐40밀리그램(셀퍼카티닙) | 흰색 내지 거의 흰색 내지 연노란색의 가루를 포함한 “Lilly”, “3… | 한국릴리(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202201000/EE) | 유효 |
| 202200999 | 레테브모캡슐80밀리그램(셀퍼카티닙) | 흰색 내지 거의 흰색 내지 연노란색의 가루를 포함한 “Lilly”, “2… | 한국릴리(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202200999/EE) | 유효 |

위 표는 허가 4건 중 2건입니다.

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (RET 키나아제 억제제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-selpercatinib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Selpercatinib의 자료에는 허가 4건이 있고, 그중 4건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M282097]셀퍼카티닙 | 2 |
| 주성분 (MFDS 원문) | 셀퍼카티닙 | 2 |
| 업체 | 한국릴리(유) | 4 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 4건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-selpercatinib-1 -->

## 안전성 고려사항

- **약물 상호작용**: 상호작용 조회 결과 총 100건이 확인되었으며, 이 중 일부를 소개합니다.
  - **Major 등급**: Famotidine, Ranitidine, Cimetidine, Rabeprazole, Omeprazole, Dexlansoprazole(위산 억제제), Aprepitant, Dexamethasone, Clarithromycin, Magnesium oxide
  - **Moderate 등급**: Hydrocortisone, Triamcinolone, Betamethasone, Budesonide, Pioglitazone, Saxagliptin, Loperamide, Bisacodyl, Polyethylene glycol

위산 억제제와의 병용이 여러 건 Major로 분류되어 있으므로, 병용 시 주의가 필요합니다. 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
폐동맥 고혈압에 대한 임상시험과 직접 관련 문헌이 없고, 근거는 TxGNN 예측 점수뿐(L5)입니다. RET 억제와 폐혈관 질환 사이의 기전적 연결도 확인되지 않았으며, 이상반응으로서 전신 고혈압이 알려져 있어 신중해야 합니다.

**진행하려면 필요한 것:**
- 허가 문서에서 기존 적응증, 경고, 금기 확인
- 상세한 작용 기전(MOA) 데이터 확보
- RET 신호와 폐혈관 리모델링의 연관성을 보여주는 전임상 근거
- 폐동맥 고혈압 관련 임상시험 또는 관찰 연구 근거
- 혈압 상승 이상반응에 대한 안전성 평가

**참고 (다른 예측 적응증):** 편두통(Migraine Disorder, 0.9917)과 뇌간 전조 편두통(Migraine with Brainstem Aura, 0.9905)도 임상시험과 문헌이 모두 없는 L5 단계이며, Hold로 평가되었습니다. 특히 뇌간 전조 편두통은 상위 편두통 노드와의 근접성이 점수에 반영되었을 가능성이 있습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Retevmo (selpercatinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7fa848ba-a59c-4144-9f52-64d090f4d828) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 4건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

