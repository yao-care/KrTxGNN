---
layout: default
title: Naproxen
parent: 모델 예측만 (L5)
nav_order: 538
drugbank_id: DB00788
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Naproxen: 예측 신규 적응증 단지증-합지증 증후군 (brachydactyly-syndactyly syndrome) (근거 수준 L5). 기존 적응증: 류마티양 관절염, 골관절염(퇴행성 관절질환), 강직성 척추염, 건염, 급성통풍, 월경곤란증, 활액낭염, 골격근장애…"
monitor_inn: "NAPROXEN"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome"]
---

# Naproxen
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

## Naproxen: 염증·통증 질환에서 단지증-합지증 증후군으로
{: .text-alpha }

## 한 문장 요약

Naproxen은 류마티양 관절염, 골관절염, 강직성 척추염, 급성통풍, 월경곤란증, 편두통, 수술 후 통증 등에 사용되는 비스테로이드 소염진통제입니다.
TxGNN 모델은 **단지증-합지증 증후군(brachydactyly-syndactyly syndrome)**에 효과가 있을 수 있다고 예측하지만, 현재 이 예측을 지지하는 **임상시험은 0건**, **문헌도 0편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 류마티양 관절염, 골관절염(퇴행성 관절질환), 강직성 척추염, 건염, 급성통풍, 월경곤란증, 활액낭염, 골격근장애, 수술 후 동통, 편두통, 발치 후 동통 |
| 예측 신규 적응증 | 단지증-합지증 증후군 (brachydactyly-syndactyly syndrome) |
| TxGNN 예측 점수 | 0.9935 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Naproxen 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “나프록센은 진통, 항염증 및 해열 작용을 가진다. NAPRELAN의 작용기전은 다른 NSAID와 마찬가지로 완전히 밝혀지지 않았으나, 사이클로옥시게나제(COX-1 및 COX-2)의 억제가 관여한다.” 영어 원문: "Naproxen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of NAPRELAN, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Naprelan (naproxen sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b8a51c9a-488e-4377-a041-436f6a2f8893), 버전 2026-01-08; 확인일 2026-11-19). 일반적으로 naproxen은 COX-1/COX-2를 비선택적으로 억제하는 소염진통제로, 염증과 통증을 줄이는 데 사용됩니다.

단지증-합지증 증후군은 발생 단계의 유전적 원인으로 생기는 선천성 사지 기형입니다. 소염·진통 작용만으로는 이러한 발생학적 결함을 교정할 가능성이 낮으며, 기존 적응증과 신규 적응증 사이에서 뚜렷한 기전적 연관성은 확인되지 않습니다.

높은 TxGNN 점수(0.9935)는 TxGNN 모델(딥러닝)이 산출한 값으로, 관련 질환 간에 모델이 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아니며, 임상시험이나 문헌으로 뒷받침되지 않습니다.

참고로 TxGNN이 예측한 다른 후보(순위 2~4)도 모두 희귀 선천성 발생 질환으로, 마찬가지로 근거가 없습니다.

<!-- review:begin kr-lic-20261105-naproxen-1 -->

> **검토 정정 (2026-11-05)**: 원래 문장: “20건의 허가증이 모두 유효하며(단일제 20건, 복합제 0건), 주요 허가 5건은 다음과 같습니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-naproxen-1 -->

| 순위 | 예측 질환 | TxGNN 점수 | 근거 수준 |
|------|----------|-----------|---------|
| 2 | 콜로보마성 소안구증-근위지단 이형성 증후군 | 0.9922 | L5 |
| 3 | 말단중간부 이형성증, Hunter-Thompson형 | 0.9917 | L5 |
| 4 | 단지증-법랑질형성부전 증후군 | 0.9906 | L5 |

<!-- review:begin kr-lt-20261225-naproxen-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Naproxen을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02355236](https://clinicaltrials.gov/study/NCT02355236) | Gastro-protective Effect and Pain Relief Effect of Naxozol Compared to Celecoxib in Patients With Osteoarthritis | Phase 4 | Unknown | 106 | Hallym University Medical Center · Inje University Ilsan Paik Hospital · Seoul National University Bundang Hospital 외 7곳 | 2015-02 – 2015-12 |
| [NCT00652808](https://clinicaltrials.gov/study/NCT00652808) | Double-Blind, Double Dummy, Randomized Comparison Study to Evaluate the Efficacy and Safety of Valdecoxib 10 mg Once Daily and Naproxen 500 mg Twice D… | Phase 3 | Completed | 265 | Pfizer Investigational Site | 2004-05 – 2004-09 |
| [NCT02307305](https://clinicaltrials.gov/study/NCT02307305) | Does Duloxetine Reduce Chronic Pain After Total Knee Arthroplasty? | Phase 2 | Unknown | 168 | Department of Orthopaedic Surgery, Hanyang University, College of Medicine | 2014-08 – 2016-12 |
| [NCT01154790](https://clinicaltrials.gov/study/NCT01154790) | Phase I Study on Multiple Oral Dosing of CG100649 | Phase 1 | Completed | 120 | Asan Medical Center | 2010-06 – 2011-01 |
| [NCT04490434](https://clinicaltrials.gov/study/NCT04490434) | Drug-drug Interaction Between DWP14012 and Three Different Kinds of NSAIDs | Phase 1 | Unknown | 110 | Seoul National University Hospital | 2020-06-19 – 2020-11-30 |
| [NCT05181124](https://clinicaltrials.gov/study/NCT05181124) | Compare Pharmacokinetics and Safety of JP-1366 Between Korean and Caucasian | Phase 1 | Completed | 88 | Cha University Bundang Medical Center | 2021-03-05 – 2021-03-23 |
| [NCT07277712](https://clinicaltrials.gov/study/NCT07277712) | A Study to Evaluate the Pharmacokinetics and Food-effect of IN-M00002 Tablet in Healthy Adult Volunteers | Phase 1 | Not Yet Recruiting | 74 | Jeonbuk National University Hospital | 2025-12-27 – 2026-09-30 |
| [NCT05237297](https://clinicaltrials.gov/study/NCT05237297) | Study to Evaluate Pharmacokinetic Drug Interactions and Safety of Naproxen, Aceclofenac, Celecoxib and Ilaprazole | Phase 1 | Completed | 72 | Severance Hospital | 2022-02-17 – 2022-07-27 |
| [NCT04639804](https://clinicaltrials.gov/study/NCT04639804) | Pharmacokinetic Interaction Between Tegoprazan and NSAIDs After Multiple Oral Dosing in Healthy Male Volunteers | Phase 1 | Completed | 60 | Chonbuk National University Hospital | 2020-06-06 – 2020-07-29 |
| [NCT06435442](https://clinicaltrials.gov/study/NCT06435442) | PK,PD and DDI of Epaminurad and Naproxen in Healthy Volunteers | Phase 1 | Completed | 57 | Seoul National University Hospital | 2024-06-03 – 2025-12-30 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 10건이 확인되었고 그중 10건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-naproxen-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202401438 | 훼밀리나프록센연질캡슐 | 무색 내지 연한 주황색의 투명한 내용물을 함유한 주황색의 투명한 타원형… | 주식회사 노바엠헬스케어 | — | 취하 |
| 200901148 | 엔에이피정(나프록센나트륨) | 연한 파란색의 타원형 필름코팅정 | 한솔신약(주) | — | 유효 |
| 201501592 | 낙센연질캡슐(나프록센) | 미황색 내지 연분홍색의 투명한 내용물을 함유하는 분홍색 투명의 타원형 연… | (주)종근당 | — | 유효 |
| 197500016 | 낙센정(나프록센) | 미황색(연노랑의) 장방형 정제 | (주)종근당 | — | 유효 |
| 202106248 | 노바프록센정(나프록센나트륨) | 연한 파란색의 타원형 필름코팅정 | 주식회사 노바엠헬스케어 | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-naproxen-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Naproxen의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M050116]나프록센 | 13 |
| 주성분 (MFDS 원문) | [M070724]나프록센나트륨 | 4 |
| 주성분 (MFDS 원문) | [M259375]에스오메프라졸마그네슘이수화물\|[M050116]나프록센 | 1 |
| 주성분 (MFDS 원문) | [M092321]에스오메프라졸마그네슘삼수화물\|[M050116]나프록센 | 1 |
| 업체 | (주)종근당 | 4 |
| 업체 | 한솔신약(주) | 2 |
| 업체 | 한국코러스(주) | 1 |
| 업체 | 이연제약(주) | 1 |
| 업체 | (주)한국피엠지제약 | 1 |
| 업체 | 그 밖에 10종 | 10 |
| 제형 구성 | 단일제 | 17 |
| 제형 구성 | 복합제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-naproxen-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 이 중 확인된 주요 항목은 모두 중등도(Moderate)입니다.
  - 위산억제제: famotidine, ranitidine, cimetidine, rabeprazole, dexlansoprazole
  - 코르티코스테로이드: hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide
  - 항염증제·소염제: acetylsalicylic acid(아스피린), mesalazine, balsalazide
  - 당뇨병 치료제: metformin, chlorpropamide
  - 기타: aprepitant, potassium citrate, potassium bicarbonate, picosulfuric acid, polyethylene glycol(전해질 포함)
- **지식 그래프상 금기 관련 질환** (허가사항이 아닌 TxGNN 지식 그래프 기준): 고혈압, 간부전·간질환, 신장질환, 울혈성 심부전, 관상동맥질환, 심근경색, 뇌졸중·뇌혈관질환, 당뇨병, 간질, 골다공증, 혈액응고질환, 빈혈, 비만 등. 허가 라벨 기준의 금기와는 다를 수 있으므로 허가사항 확인이 필요합니다.

허가사항의 경고 및 금기 정보는 이번 데이터에 포함되지 않았으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 높지만 임상시험과 문헌이 전혀 없는 모델 예측(L5)에 불과합니다. 또한 소염진통제인 naproxen이 선천성 발생 이상을 개선할 기전적 근거도 확인되지 않아, 현 단계에서는 진행을 보류하는 것이 타당합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보 및 안전성 검토
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 해당 희귀 질환과 naproxen 사이의 기전적 연결을 설명하는 전임상 또는 기전 연구
- 관련 임상시험 및 문헌 근거 탐색 (현재 0건)
- 대상 질환에 대한 투여 경로 적합성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-05 | 삭제: “20건의 허가증이 모두 유효하며(단일제 20건, 복합제 0건), 주요 허가 5건은 다음과 같습니다” | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Naprelan (naproxen sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b8a51c9a-488e-4377-a041-436f6a2f8893) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 10건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

