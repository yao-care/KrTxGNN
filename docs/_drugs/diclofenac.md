---
layout: default
title: Diclofenac
parent: 모델 예측만 (L5)
nav_order: 276
drugbank_id: DB00586
evidence_level: L5
indication_count: 10
monitor_inn: "Diclofenac"
predicted_indications: ["hypotrichosis simplex of the scalp", "acromesomelic dysplasia, Hunter-Thompson type", "pseudoachondroplasia", "brachyolmia", "brachyolmia-amelogenesis imperfecta syndrome", "congenital hypotrichosis milia", "myosclerosis", "diffuse alopecia areata", "juvenile idiopathic arthritis", "WHIM syndrome"]
last_modified_at: 2026-11-24
description: "Diclofenac: 예측 신규 적응증 두피 단순 저모발증 (근거 수준 L5). 기존 적응증: 치은염, 구내염, 인두염 등 구강인두의 염증, 치과 보존치료 또는 발치 후 염증 완화 (그 밖에 골관절염, 힘줄염…"
---

# Diclofenac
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

## Diclofenac: 구강인두 염증·관절 통증에서 두피 단순 저모발증으로
{: .text-alpha }

## 한 문장 요약

Diclofenac은 비스테로이드성 소염진통제(NSAID)로, 한국에서 구강인두 염증, 골관절염, 근육통 등의 통증·염증 완화에 허가되어 있습니다.
TxGNN 모델은 **두피 단순 저모발증(hypotrichosis simplex of the scalp)**에 효과가 있을 수 있다고 예측했습니다. 그러나 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**이어서 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 치은염, 구내염, 인두염 등 구강인두의 염증, 치과 보존치료 또는 발치 후 염증 완화 (그 밖에 골관절염, 힘줄염, 근육통 등) |
| 예측 신규 적응증 | 두피 단순 저모발증 |
| TxGNN 예측 점수 | 0.9969 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 18건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 데이터에는 상세한 작용 기전 정보가 비어 있습니다. 알려진 정보에 따르면 Diclofenac은 COX-1/COX-2를 억제해 프로스타글란딘 매개 염증과 통증을 줄이는 약입니다. 한국 허가 적응증도 이 항염·진통 작용에 기반합니다.

반면 두피 단순 저모증은 염증성 질환이 아니라 유전성 모발 성장 장애입니다(CDSN, APCDD1, RPL21 등의 변이). COX 억제가 이 질환의 원인 경로를 다룬다고 볼 근거는 찾지 못했습니다. 높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 것일 수 있으며, 생물학적 근거는 아닙니다. 기전적·임상적 뒷받침은 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-diclofenac-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Diclofenac을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00141102](https://clinicaltrials.gov/study/NCT00141102) | Study Of Celecoxib Or Diclofenac And Omeprazole For Gastrointestinal (GI) Safety In High GI Risk Patients With Arthritis | Phase 4 | Completed | 4484 | Pfizer Investigational Site | 2005-10 – 2009-05 |
| [NCT00650598](https://clinicaltrials.gov/study/NCT00650598) | A Multicentre, Double-Blind, Double-Dummy, Randomised Study of the Analgesic Efficacy and Safety of Valdecoxib Compared to Diclofenac Sodium in Patien… | Phase 4 | Completed | 328 | Pfizer Investigational Site | 2004-03 – 2004-08 |
| [NCT01761071](https://clinicaltrials.gov/study/NCT01761071) | Time Serial Analysis on Preemptive Analgesia of Preoperative Topical Diclofenac and Ketorolac in Photorefractive Keratectomy(PRK) | Phase 3 | Completed | 94 | Departement of Ophthalmology, Yonsei University College of Medicine | 2012-01 – 2012-12 |
| [NCT01717599](https://clinicaltrials.gov/study/NCT01717599) | Intramuscular Diclofenac in the Prevention of Post-ERCP Pancreatitis | N/A | Completed | 343 | Division of Gastroenterology, Department of Internal Medicine, Yonsei Institute of Gastroenterology, Yonsei University College of Medicine | 2012-08-29 – 2013-08-28 |
| [NCT01876615](https://clinicaltrials.gov/study/NCT01876615) | Pharmacokinetic Drug Interaction Between YH4808 and Diclofenac | Phase 1 | Completed | 49 | Chungnam National University Hospital | 2013-07 – 2013-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-diclofenac-1 -->

## 한국 시판 정보

아래는 확인된 허가 중 주요 5건입니다. 전체 허가증은 최소 20건이며 목록은 일부일 수 있습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202008458 | 조아구강청액(디클로페낙) | 레몬과 민트향이 나는 맑거나 약간 유백광의 빨간 주황색 액제 | 조아제약(주) | — | 유효 |
| 202101212 | 아프모겐큐인후스프레이(디클로페낙) | 일정량씩 분무되는 갈색 투명한 유리 용기에 든 맑거나 약간 유백광의 빨간… | 코오롱제약(주) | — | 유효 |
| 201802608 | 코디톱쿨플라스타(디클로페낙나트륨) | 엷은 노란색의 점착성 물질을 린트포에 도포하여 고체면에 피복체를 덮은 첩… | 코오롱제약(주) | — | 유효 |
| 201905649 | 맨담디클로엔플라스타(디클로페낙나트륨) | 엷은 노란색의 점착성 물질을 린트포에 도포하여 고체면에 피복체를 덮은 첩… | 진양제약(주) | — | 유효 |
| 202401785 | 류마스탑파워플라스타(디클로페낙나트륨) | 이 약은 무색 내지 엷은 노란색의 특이한 향이 있는 점착성 물질을 지지체… | (주)삼양바이오팜 | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-diclofenac-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Diclofenac의 자료에는 허가 20건이 있고, 그중 18건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M050288]디클로페낙나트륨 | 15 |
| 주성분 (MFDS 원문) | [M083248]디클로페낙 | 3 |
| 업체 | 코오롱제약(주) | 2 |
| 업체 | (주)한국파마 | 2 |
| 업체 | 조아제약(주) | 1 |
| 업체 | 한국코러스(주) | 1 |
| 업체 | 삼진제약(주) | 1 |
| 업체 | 그 밖에 11종 | 11 |
| 제형 구성 | 단일제 | 18 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 18건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-diclofenac-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번에 조회된 상호작용 100건 중 일부(20건)가 확인되었습니다.
  - 중등도: 코르티코스테로이드(hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide), 아세틸살리실산, mesalazine, balsalazide, metformin 및 설포닐우레아계 당뇨병약(acetohexamide, chlorpropamide, glimepiride, glipizide), aprepitant, exenatide, fenfluramine, dexfenfluramine
  - 경미: famotidine, ranitidine, cimetidine

주요 경고와 금기 정보는 이번 데이터에서 확보되지 않았습니다. 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
두피 단순 저모발증은 유전성 모발 질환으로 COX 억제와의 기전적 연관성이 확인되지 않으며, 지지하는 임상시험과 문헌이 전혀 없는 L5 단계의 모델 예측입니다. 현 시점에서는 개발 근거가 부족합니다.

**진행하려면 필요한 것:**
- 해당 질환과 COX 경로(프로스타글란딘)의 연관성을 보여주는 전임상·기전 연구
- 두피 저모발증에서 Diclofenac의 효과를 직접 평가한 임상 또는 문헌 근거
- 식약처 허가사항의 경고·금기 정보 확보와 상세 작용 기전 데이터 보완
- 참고: 이번 예측 후보 가운데 문헌이 확인된 것은 소아 특발성 관절염(JIA)뿐입니다. 다만 이는 이미 NSAID가 쓰이는 질환이어서 신규 재창출로 보기 어렵습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 18건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

