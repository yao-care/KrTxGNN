---
layout: default
title: Piperacillin Sodium
parent: 모델 예측만 (L5)
nav_order: 748
evidence_level: L5
indication_count: 8
drugbank_id: DB00319
monitor_inn: "Piperacillin"
predicted_indications: ["rheumatoid arthritis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "sclerosing cholangitis", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies", "diabetic nephropathy", "WHIM syndrome"]
last_modified_at: 2026-12-19
description: "Piperacillin Sodium: 예측 신규 적응증 류마티스 관절염 (rheumatoid arthritis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Piperacillin Sodium
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## Piperacillin Sodium: 류마티스 관절염 (rheumatoid arthritis)
{: .text-alpha }

## 한 문장 요약

Piperacillin Sodium은 베타락탐계 항생제로, 세균 세포벽 합성을 억제하는 주사제입니다.
TxGNN 모델은 **류마티스 관절염(rheumatoid arthritis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험은 없고 검색된 문헌 15편도 모두 환자 배경으로 류마티스 관절염이 언급된 증례 보고 등이어서 **모델 예측 수준(L5)**에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201106174/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200303362/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200303361/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200605372/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199900535/EE);  |
| 예측 신규 적응증 | 류마티스 관절염 (rheumatoid arthritis) |
| TxGNN 예측 점수 | 0.9994 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 9건 / 전체 14건) |
| 허가증 수 | 14건 (유효 9건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Piperacillin Sodium의 작용 기전(비공식 번역): “세균 페니실린 결합 단백질 억제제”. 영어 원문: "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL1200820 (piperacillin sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200820), CC BY-SA 3.0; 확인일 2026-12-19). 일반적으로 piperacillin은 베타락탐계 항생제로 세균 세포벽 합성을 억제하며, 류마티스 관절염과 관련된 면역조절이나 항염증 작용은 알려져 있지 않습니다.

검색된 문헌은 면역억제 상태의 환자에서 발생한 감염, 메토트렉세이트 독성 등 류마티스 관절염 환자의 합병증 사례가 대부분입니다. piperacillin이 류마티스 관절염의 치료 표적으로 연구된 것이 아니므로, 높은 예측 점수는 모델 출력일 뿐 기전상 근거로 확인되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

류마티스 관절염에 대한 piperacillin의 효능을 직접 평가한 문헌은 없습니다. 아래는 검색된 문헌 중 일부이며, 모두 간접적인 내용입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [33987340](https://pubmed.ncbi.nlm.nih.gov/33987340/) | 2021 | 코호트 | Annals of translational medicine | 항생제 연관 약인성 간손상의 빈도와 임상 특성 평가 |
| [40119266](https://pubmed.ncbi.nlm.nih.gov/40119266/) | 2025 | 증례/고찰 | BMC infectious diseases | 약제 내성 Edwardsiella tarda에 의한 패혈성 쇼크 증례 |
| [41268563](https://pubmed.ncbi.nlm.nih.gov/41268563/) | 2025 | 증례 보고 | Frontiers in immunology | 류마티스 관절염으로 면역억제 중인 환자의 대장균 유발 비정형 단독 |
| [37599303](https://pubmed.ncbi.nlm.nih.gov/37599303/) | 2023 | 증례 보고 | Orthopadie | 류마티스 관절염 환자의 인공 무릎관절 H. influenzae 감염 |
| [22605835](https://pubmed.ncbi.nlm.nih.gov/22605835/) | 2012 | 증례 보고 | BMJ case reports | 에타너셉트 치료 중 화농성 심낭염 합병, 경험적 piperacillin-tazobactam 사용 |
| [41257433](https://pubmed.ncbi.nlm.nih.gov/41257433/) | 2026 | 예측 모델 연구 | British journal of clinical pharmacology | ampicillin/sulbactam 또는 piperacillin/tazobactam 투여 환자의 호산구증가증 예측 모델 개발 |
| [34178513](https://pubmed.ncbi.nlm.nih.gov/34178513/) | 2021 | 증례 보고 | Cureus | 저용량 메토트렉세이트로 인한 범혈구감소증 |
| [38343452](https://pubmed.ncbi.nlm.nih.gov/38343452/) | 2024 | 증례 보고 | Proceedings (Baylor) | 저용량 메토트렉세이트 독성과 류코보린 구조 치료 |

<!-- review:begin kr-lt-20261225-piperacillin_sodium-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Piperacillin Sodium을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02166476](https://clinicaltrials.gov/study/NCT02166476) | Efficacy/Safety of Meropenem-Vaborbactam Compared to Piperacillin-Tazobactam in Adults With cUTI and AP | Phase 3 | Completed | 550 | Gyeonggi-do | 2014-11-20 – 2016-04-28 |
| [NCT02817347](https://clinicaltrials.gov/study/NCT02817347) | A Clinical Trial of YH1177 in Patients With Otitis Media and Otorrhea | Phase 1/2 | Terminated | 135 | Chonnam National Universitiy Hospital | 2016-06 – 2017-04-13 |
| [NCT06977347](https://clinicaltrials.gov/study/NCT06977347) | Appropriateness of Antibiotic Combination Therapy for Severe Community-acquired Pneumonia in South Korea | N/A | Not Yet Recruiting | 100 | Hanyang University Seoul Hospital | 2025-06-15 – 2027-02-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-piperacillin_sodium-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199400281 | 콤비신주 | 백색 내지 미황색의 덩어리 또는 분말이 든 동결건조바이알제 | 삼성제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199400281/EE) | 유효 |
| 200300218 | 콤비신주3그램 | 백색 내지 미황색의 덩어리 또는 분말이 든 동결건조 바이알제 | 삼성제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200300218/EE) | 유효 |
| 200303361 | 펜믹스피페라실린주1그램(피페라실린나트륨) | 백색 결정성 분말이 든 무색 투명한 바이알(수출용)백색의 동결건조 주사제 | (주)펜믹스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200303361/EE) | 유효 |
| 200303362 | 펜믹스피페라실린주2그램(피페라실린나트륨) | 백색 결정성 분말이 든 무색 투명한 바이알(수출용)백색의 동결건조 주사제 | (주)펜믹스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200303362/EE) | 유효 |

위 표는 허가 14건 중 4건입니다.

<!-- licenses:end -->

유효한 단일 성분 허가는 4건이며, 복합제 허가는 별도로 있으나 단일 성분 약물의 허가 현황으로 해석하지 않습니다. 취하된 허가는 5건입니다.

<!-- review:begin kr-lf-20261225-piperacillin_sodium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Piperacillin Sodium의 자료에는 허가 14건이 있고, 그중 9건이 유효하며 5건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M020192]피페라실린나트륨 | 4 |
| 주성분 (MFDS 원문) | [M020307]설박탐나트륨\|[M020192]피페라실린나트륨 | 4 |
| 주성분 (MFDS 원문) | [M257132]설박탐나트륨\|[M020192]피페라실린나트륨 | 1 |
| 업체 | (주)동구바이오제약 | 3 |
| 업체 | 삼성제약(주) | 3 |
| 업체 | (주)펜믹스 | 2 |
| 업체 | 일성아이에스(주) | 1 |
| 제형 구성 | 복합제 | 5 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 9건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-piperacillin_sodium-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
류마티스 관절염을 직접 다룬 임상시험이나 문헌이 없고, 항생제인 piperacillin과 이 질환 사이에 확인된 기전적 연결고리도 없습니다. 근거는 TxGNN 예측 점수뿐이므로 L5 단계에서 보류를 권고합니다.

**진행하려면 필요한 것:**
- 작용 기전(MOA) 데이터 확보 및 류마티스 관절염과의 기전적 연관성 검토
- 류마티스 관절염에 대한 전임상 또는 임상 연구 근거
- 허가사항(경고, 금기) 확보 및 안전성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1200820 (piperacillin sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200820) |
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1200820 (piperacillin sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200820) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 9건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

