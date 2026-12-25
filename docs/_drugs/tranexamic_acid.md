---
layout: default
title: Tranexamic Acid
parent: 모델 예측만 (L5)
nav_order: 752
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Tranexamic Acid: 예측 신규 적응증 무월경 (Amenorrhea) (근거 수준 L5). 기존 적응증: 기미"
monitor_inn: "TRANEXAMIC ACID"
predicted_indications: ["amenorrhea (disease)"]
---

# Tranexamic Acid
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## Tranexamic Acid: 기미에서 무월경으로
{: .text-alpha }

## 한 문장 요약

Tranexamic acid(트라넥삼산)는 항섬유소용해제로, 한국에서는 기미 치료제 등으로 허가되어 시판되고 있습니다.
TxGNN 모델은 **무월경(Amenorrhea)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험은 0건**이고 **문헌은 2편**(모두 종설)에 그칩니다.
다만 이 예측은 약물의 기전과 맞지 않아, 실제 치료 효과라기보다 월경 관련 질환과의 연관성이 반영된 결과로 보입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 기미 |
| 예측 신규 적응증 | 무월경 (Amenorrhea) |
| TxGNN 예측 점수 | 0.9919 |
| 근거 수준 | L5 (모델 예측 위주, 직접적인 임상 연구 없음) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 트라넥삼산은 플라스미노겐 활성화와 플라스민에 의한 피브린 분해를 억제하는 항섬유소용해제입니다. 이 작용으로 월경과다나 비정상 자궁출혈에서 출혈량을 줄입니다.

그러나 무월경은 월경이 없는 상태이며, 주로 호르몬, 해부학적 이상, 시상하부-뇌하수체-난소 축의 문제로 생깁니다. 항섬유소용해제는 이러한 원인을 해결하지 못하므로 무월경 치료제로 보기 어렵습니다.

따라서 연결 고리는 간접적입니다. 높은 예측 점수는 월경 질환과의 연관성을 반영했을 가능성이 큽니다. 실제 임상적 활용은 항응고제 복용 환자나 출혈성 질환 환자의 월경 출혈 감소이며, 이는 무월경 치료와 방향이 반대입니다. 다만 혈액암 환자의 월경 예방·억제 전략을 다룬 문헌이 있어, 이 맥락에서 연관성이 생겼을 수 있습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [21701432](https://pubmed.ncbi.nlm.nih.gov/21701432/) | 2011 | Review | Menopause | 비정상 자궁출혈의 약물치료는 대체로 효과적이고 내약성이 좋으며, 원인과 출혈량, 피임 필요성, 폐경 전후 상태에 따라 선택 |
| [39043214](https://pubmed.ncbi.nlm.nih.gov/39043214/) | 2024 | Review | J Oncol Pharm Pract | 폐경 전 혈액암 환자의 월경 예방·억제 관리를 체계적으로 정리, 치료제 간 비교 데이터는 부족 |

<!-- review:begin kr-lt-20261225-tranexamic_acid-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Tranexamic Acid을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03109652](https://clinicaltrials.gov/study/NCT03109652) | Serial Use of Intravenous and Oral Tranexamic Acid in Primary Total Knee Arthroplasty Patients | Phase 4 | Unknown | 144 | Seoul National University Boramae Medical Center | 2017-07-10 – 2019-02 |
| [NCT01067638](https://clinicaltrials.gov/study/NCT01067638) | The Effect of Tranexamic Acid on Postoperative Blood Loss and Coagulation in Patients With Preoperative Anemia Undergoing Off-Pump Coronary Artery Byp… | Phase 4 | Completed | 90 | Yonsei Univ. | 2009-11 – 2010-09 |
| [NCT04042688](https://clinicaltrials.gov/study/NCT04042688) | Intra-articular Administration of 3.0g Tranexamic Acid Has no Effect on Reducing Intra-articular Hemarthrosis and Postoperative Pain After Primary Ant… | Phase 4 | Unknown | 47 | Korea University Guro Hospital | 2017-07-01 – 2019-08-30 |
| [NCT01713101](https://clinicaltrials.gov/study/NCT01713101) | Tranexamic Acid for Upper Gastrointestinal Bleeding | Phase 3 | Unknown | 414 | Seoul National University Bundang Hospital | 2012-10 – 2015-08 |
| [NCT02587845](https://clinicaltrials.gov/study/NCT02587845) | Use of Transexamic Acid in Hip Replacement | Phase 3 | Unknown | 150 | Samsung Medical Center | 2015-10 – 2016-12 |
| [NCT01167764](https://clinicaltrials.gov/study/NCT01167764) | Effect of Tranexamic Acid on Prevention of Recurrence of Hemoptysis | Phase 3 | Withdrawn | 0 | Seoul National University Bundang Hospital · Seoul National University Hospital · Seoul Metropolitan Government Seoul National University Boramae Medical Center | 2011-07 – 2013-12 |
| [NCT03697681](https://clinicaltrials.gov/study/NCT03697681) | Protective Effect of Tranexamic Acid on Shedding of the Endothelial Glycocalyx in Patients Undergoing Spinal Fusion Surgery | N/A | Completed | 128 | Department of Anesthesiology and Pain Medicine, Anesthesia and Pain Research Institute, Yonsei University College of Medicine | 2018-10-16 – 2020-08-12 |
| [NCT07686705](https://clinicaltrials.gov/study/NCT07686705) | Intravenous Versus Intra-articular Tranexamic Acid for Visual Clarity During Arthroscopic Rotator Cuff Repair | N/A | Completed | 115 | Konkuk University Medical Center | 2023-05-18 – 2024-08-26 |
| [NCT05956769](https://clinicaltrials.gov/study/NCT05956769) | Goal-directed vs Preemptive Tranexamic Acid Administration in Total Hip Arthroplasty | N/A | Unknown | 84 | Konkuk University Medical Center · Soi Lee | 2024-02-01 – 2024-12-31 |
| [NCT06091891](https://clinicaltrials.gov/study/NCT06091891) | Tranexamic Acid in Pediatric Scoliosis Surgery | N/A | Unknown | 84 | Seoul national university hospital | 2023-10-16 – 2025-09-01 |
| [NCT02146456](https://clinicaltrials.gov/study/NCT02146456) | Rotational Thromboelastography Study in Tranexamic Acid and Colloid Infusion | N/A | Completed | 60 | Seoul National University Bundang Hospital | 2014-05 – 2015-05 |
| [NCT02180321](https://clinicaltrials.gov/study/NCT02180321) | Effect of Tranexamic Acid Based on Pharmacokinetics in Pediatric Patients Undergoing Craniosynostosis Surgery: Randomized Controlled Trial | N/A | Completed | 50 | Department of Anesthesiology and Pain Medicine, Severance Hospital, Yonsei University College of Medicine | 2013-06 – 2016-03 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 13건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-tranexamic_acid-1 -->

## 한국 시판 정보

허가 적응증 텍스트가 대부분 허가증 문서 링크로만 제공되어, 적응증이 직접 확인되는 허가는 아래와 같습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200906073 | 트랜미정 | 흰색의 원형필름코팅정 | (주)아이월드제약 | — | 유효 |
| 201603141 | 트란시노2정 | 흰색 혹은 연한 적백색을 띠는 원형의 필름코팅정 | (주)보령 | — | 유효 |
| 198900057 | 신풍트라넥삼산주사500밀리그램 | 무색 투명한 액이든 무색 투명 앰플주사제이다. | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900057/EE) | 유효 |
| 198500369 | 트렌자민주250밀리그람(트라넥삼산) | 무색의 맑은 액을 함유하는 앰플제. | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500369/EE) | 유효 |
| 202600108 | 도라넥스캡슐(트라넥삼산) | 흰색 분말이 든 상부 주황색, 하부 미황색의 경질캡슐 | 제이더블유신약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600108/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-tranexamic_acid-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Tranexamic Acid의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M051614]트라넥삼산 | 15 |
| 주성분 (MFDS 원문) | [M082938]트라넥사민산 | 2 |
| 주성분 (MFDS 원문) | [M204304]피리독신염산염\|[M243439]판토텐산칼슘\|[M051614]트라넥삼산\|[M204437]L-시스테인\|[M258994]아스코르브산 | 1 |
| 주성분 (MFDS 원문) | [M204304]피리독신염산염\|[M051614]트라넥삼산\|[M204437]L-시스테인\|[M205350]판토텐산칼슘 타입S\|[M258994]아스코르브산 | 1 |
| 주성분 (MFDS 원문) | [M051614]트라넥삼산\|[M082938]트라넥사민산 | 1 |
| 업체 | 한국유니온제약(주) | 2 |
| 업체 | 대한뉴팜(주) | 2 |
| 업체 | 신풍제약(주) | 1 |
| 업체 | (주)제일제약 | 1 |
| 업체 | 제이더블유신약(주) | 1 |
| 업체 | 그 밖에 13종 | 13 |
| 제형 구성 | 단일제 | 17 |
| 제형 구성 | 복합제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-tranexamic_acid-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 35건이 확인되었으며, 주요 항목은 다음과 같습니다.
  - Major 등급: 에스트로겐·프로게스틴 계열(Ethinylestradiol, Estradiol, Conjugated estrogens, Norethisterone, Drospirenone, Etonogestrel, Diethylstilbestrol 등), Anti-inhibitor coagulant complex, Factor IX Complex (Human), Carfilzomib
  - Moderate 등급: Alteplase, Anistreplase
- **지식그래프 기반 금기 가능 질환** (허가사항이 아닌 모델 지식그래프 기준): 혈전정맥염, 뇌졸중·뇌혈관 질환, 관상동맥질환, 고혈압, 당뇨병, 고지혈증, 포르피린증, 간질환, 담낭질환, 편두통, 자궁내막암, 여성 유방암 등

허가사항의 경고 및 금기 내용은 이번 자료에 포함되지 않았으므로 허가사항을 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
트라넥삼산은 출혈을 줄이는 약물이어서 무월경 치료와 기전상 맞지 않고, 직접 지지하는 임상시험이나 연구도 없습니다. 높은 예측 점수는 월경 질환과의 연관성을 반영한 것으로 보이며, 에스트로겐·프로게스틴 계열과의 Major 상호작용 및 혈전 관련 위험도 고려해야 합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확인: 안전성 선별을 위한 필수 자료
- 상세한 작용 기전(MOA) 데이터 확보
- 무월경 대신 월경과다·월경 억제 등 기전에 맞는 적응증으로 재정의 여부 검토
- 해당 적응증에 대한 임상시험 또는 근거 문헌 확보

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

