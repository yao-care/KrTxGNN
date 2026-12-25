---
layout: default
title: Tetracycline Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 907
evidence_level: L5
indication_count: 4
drugbank_id: DB00759
monitor_inn: "Tetracycline"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "chronic ethmoidal sinusitis", "chronic rhinosinusitis", "paranasal sinus neoplasm (disease)"]
last_modified_at: 2026-12-19
description: "Tetracycline Hydrochloride: 예측 신규 적응증 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Tetracycline Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Tetracycline Hydrochloride: 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## 한 문장 요약

Tetracycline Hydrochloride는 테트라사이클린계 항생제로, 국내에서 단일 성분 캡슐제로 시판되고 있습니다.
TxGNN 모델은 **점상 상피성 각결막염(punctate epithelial keratoconjunctivitis)**에 효과가 있을 수 있다고 예측합니다.
다만 현재 이 예측을 지지하는 임상시험은 없고, 클라미디아 결막염 이후 발생한 점상 각막염을 다룬 **증례 보고 1편**만 있어 근거는 매우 제한적입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196000001/EE) |
| 예측 신규 적응증 | 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis) |
| TxGNN 예측 점수 | 0.9958 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Tetracycline Hydrochloride의 작용 기전(비공식 번역): “세균 70S 리보솜 억제제”. 영어 원문: "Bacterial 70S ribosome inhibitor" ([ChEMBL CHEMBL1440 (tetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1440), CC BY-SA 3.0; 확인일 2026-12-19). 알려진 정보에 따르면 Tetracycline은 테트라사이클린계 항생제로, 클라미디아(*Chlamydia trachomatis*)를 포함한 여러 병원체에 항균 활성이 있고, 항염증 및 MMP(기질 금속단백분해효소) 억제 특성도 보고되어 있습니다. 이러한 특성이 각막 상피의 염증을 줄일 가능성은 있으나, 이는 가설 수준입니다.

검색된 문헌은 클라미디아 여포성 결막염이 해소된 뒤 지속된 점상 상피성 각막염 2례를 보고한 것입니다. 이 환자들은 초기에 경구 테트라사이클린 또는 독시사이클린으로 치료받았지만, 이후 각막 병변이 재발했습니다. 따라서 이 문헌은 치료 효과를 입증하기보다 특정 원인(클라미디아)과 관련된 간접적 연관성을 보여 줄 뿐입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [1424659](https://pubmed.ncbi.nlm.nih.gov/1424659/) | 1992 | 증례 보고 | Cornea | 클라미디아 여포성 결막염 치료(경구 테트라사이클린 또는 독시사이클린) 후 여포는 해소되었으나, 양안에 점상 상피성 각막염이 재발한 2례 |

<!-- review:begin kr-lt-20261225-tetracycline_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Tetracycline Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01792700](https://clinicaltrials.gov/study/NCT01792700) | Long-term Follow up Helicobacter Pylori Reinfection Rate After Second-Line Treatment: Bismuth-Containing Quadruple Therapy Versus Moxifloxacin-Based T… | Phase 4 | Completed | 648 | Seoul National University Bundang Hospital | 2003-01 – 2010-12 |
| [NCT00841854](https://clinicaltrials.gov/study/NCT00841854) | Comparison of 7-day and 14-day Bismuth Based Quadruple Therapy for Secondary Helicobacter Pylori Eradication | Phase 4 | Completed | 199 | Asan Medical Center | 2008-06 – 2010-11 |
| [NCT02159976](https://clinicaltrials.gov/study/NCT02159976) | Compare Sequential and Quadruple Therapy for the Eradication of Helicobacter Pylori in Korea | N/A | Completed | 390 | Seoul National University Bundang Hospital | 2014-07 – 2016-04 |
| [NCT02359331](https://clinicaltrials.gov/study/NCT02359331) | The Efficacy of the 7 Days Tailored Therapy as 2nd Rescue Therapy for Eradication of H. Pylori Infection | N/A | Terminated | 370 | Seoul National University Bundang Hospital | 2014-08 – 2022-12-01 |
| [NCT04066257](https://clinicaltrials.gov/study/NCT04066257) | Evaluate the PK of Multiple Oral Doses of Tegoprazan, Metronidazole, Tetracycline and Bismuth in Healthy Volunteers | Phase 1 | Completed | 32 | Chonbuk National University Hospital | 2019-01-17 – 2019-04-25 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-tetracycline_hydrochloride-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 196000001 | 테라싸이클린캅셀250밀리그람(염산테트라싸이클린) | 황색의 결정 또는 결정성 가루가 들어 있는 상부는 갈색, 하부는 담회색의… | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196000001/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-tetracycline_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Tetracycline Hydrochloride의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223235]테트라사이클린염산염 | 1 |
| 업체 | (주)종근당 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-tetracycline_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
점상 상피성 각결막염을 직접 연구한 임상시험이 없고, 문헌도 2례의 오래된 증례 보고뿐입니다. TxGNN 점수(0.9958)는 컴퓨터 예측일 뿐이므로 근거 수준은 L5이며, 현 단계에서 진행을 권하기 어렵습니다.

**진행하려면 필요한 것:**
- 점상 상피성 각결막염에서 테트라사이클린의 효과를 직접 평가한 임상 연구 또는 전임상 연구
- 작용 기전(MOA) 데이터 확보
- 허가사항(경고, 금기, 약물 상호작용)을 확인하여 안전성 검토
- 안과 적응증에 적합한 투여 경로(전신 또는 국소) 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1440 (tetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1440) |
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1440 (tetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1440) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

