---
layout: default
title: Fluticasone
parent: 모델 예측만 (L5)
nav_order: 362
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Fluticasone: 예측 신규 적응증 편두통 (migraine disorder) (근거 수준 L5). 기존 적응증: 1. 기관지 천식 1) 성인 : 다음 경우에 있어서의 천식의 예방적 치료 (1) 경증 천식(PEF 80%…"
monitor_inn: "fluticasone"
predicted_indications: ["migraine disorder", "Prinzmetal angina", "migraine with brainstem aura"]
---

# Fluticasone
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

## Fluticasone: 허가 적응증 정보 미확인 상태에서 편두통으로
{: .text-alpha }

## 한 문장 요약

Fluticasone은 흡입제 및 비강 분무제로 한국에서 시판 중인 글루코코르티코이드 계열 약물입니다. 허가 적응증 본문은 이 보고서에 사용된 데이터에 포함되어 있지 않습니다.
TxGNN 모델은 **편두통(migraine disorder)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험은 0건**이고 연결된 문헌 **1편**도 효능이 아닌 이상반응을 다룬 리뷰입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 기관지 천식 1) 성인 : 다음 경우에 있어서의 천식의 예방적 치료 (1) 경증 천식(PEF 80% 초과) 일상생활 속에서 간헐적으로 기관지확장제 투여가 필요한 환자 (2) 중등도 천식(PEF 60∼80%) 정기적인 천식치료를 필요로 하는 경우 현행 예방적 치료나 기관지확장제… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200307778/EE)) |
| 예측 신규 적응증 | 편두통 (migraine disorder) |
| TxGNN 예측 점수 | 0.9920 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 14건 / 전체 14건) |
| 허가증 수 | 14건 (유효 14건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Fluticasone 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “플루티카손프로피오네이트는 항염증 활성을 가진 합성 삼불화 코르티코스테로이드이다. 플루티카손프로피오네이트는 시험관 내에서 인간 글루코코르티코이드 수용체에 대해 덱사메타손의 18배, 베클로메타손디프로피오네이트의 활성 대사체인 베클로메타손-17-모노프로피오네이트(BMP)의 거의 2배, 부데소니드의 3배 이상에 해당하는 결합 친화도를 나타내는 것으로 확인되었다.” 영어 원문: "Fluticasone propionate is a synthetic trifluorinated corticosteroid with anti-inflammatory activity. Fluticasone propionate has been shown in vitro to exhibit a binding affinity for the human glucocorticoid receptor that is 18 times that of dexamethasone, almost twice that of beclomethasone-17-monopropionate (BMP), the active metabolite of beclomethasone dipropionate, and over 3 times that of budesonide." ([DailyMed: Xhance (fluticasone propionate) prescribing information, Paratek Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44fcea33-8cfa-3a5c-e063-6394a90aafb2), 버전 2026-10-23; 확인일 2026-11-19). 알려진 정보에 따르면 fluticasone은 흡입 또는 비강 투여하는 국소 글루코코르티코이드로, 항염증 작용을 나타냅니다. 한국에서는 단일제(fluticasone propionate, fluticasone furoate)와 복합제 계열 제품으로 허가되어 있습니다.

편두통에는 신경인성 염증이 관여하는 것으로 알려져 있어, 항염증 약물이 이론적으로 연결될 수는 있습니다. 그러나 이는 추측 수준이며, 이 보고서의 데이터에서 직접 뒷받침되지 않습니다.

게다가 흡입제나 비강 분무제는 전신 노출이 낮아 중추신경계 효과를 기대하기 어렵습니다. 유일하게 연결된 문헌(PMID 18681087)도 비강 코르티코스테로이드 사용 중 발생한 신경정신계 이상반응을 분석한 것으로, 치료 효과의 근거가 아닙니다.

참고로 TxGNN 상위 예측에는 **변이형 협심증**(0.9919)과 **뇌간 조짐 편두통**(0.9909)도 있으나, 둘 다 임상시험과 문헌이 없는 계산 예측입니다. 뇌간 조짐 편두통의 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 상위 질환인 편두통과 관련된 질환 사이에서 모델이 학습한 유사성을 반영했을 가능성이 있을 뿐 생물학적 근거는 아닙니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [18681087](https://pubmed.ncbi.nlm.nih.gov/18681087/) | 2008 | Review | Annals of Allergy, Asthma & Immunology | WHO 국제 약물감시 프로그램 자료에서 비강 코르티코스테로이드 사용 중 신경정신계 이상반응 사례가 집중적으로 보고됨. 효능이 아닌 안전성 관련 문헌 |

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

<!-- review:begin kr-lt-20261225-fluticasone-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Fluticasone을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01475721](https://clinicaltrials.gov/study/NCT01475721) | SAS115359: A 6-month Study to Assess the Safety and Benefit of Inhaled Fluticasone Propionate/Salmeterol Combination Compared With Inhaled Fluticasone… | Phase 4 | Completed | 11751 | GSK Investigational Site | 2011-11-18 – 2015-06-23 |
| [NCT01462344](https://clinicaltrials.gov/study/NCT01462344) | 6-month Safety and Benefit Study of ADVAIR in Children 4-11 Years Old | Phase 4 | Completed | 6250 | GSK Investigational Site | 2011-11-17 – 2015-11-03 |
| [NCT06372496](https://clinicaltrials.gov/study/NCT06372496) | Pragmatic Open - Label Randomized Clinical Trial of FF/UMEC/VI vs Non-ellipta Usual Care ICS-LABA for Adult Participants With Uncontrolled Asthma | Phase 4 | Active Not Recruiting | 1358 | GSK Investigational Site | 2024-04-16 – 2027-06-14 |
| [NCT00864812](https://clinicaltrials.gov/study/NCT00864812) | Clinical Outcomes of Tiotropium Plus Fluticasone Propionate/Salmeterol Compared With Tiotropium for Chronic Obstructive Pulmonary Disease (COPD) in Ko… | Phase 4 | Completed | 509 | Soonchunhyang University Bucheon Hospital · Inje university Pusan Paik hospital · Chonbuk national university hospital 외 29곳 | 2009-03 – 2010-03 |
| [NCT00480649](https://clinicaltrials.gov/study/NCT00480649) | Successful Control and Clinical Effectiveness Of SERETIDE(Salmeterol/Fluticasone Propionate) Study In Asthma.(SUCCESS) | Phase 4 | Completed | 424 | GSK Investigational Site | 2004-01 – 2005-09 |
| [NCT00712335](https://clinicaltrials.gov/study/NCT00712335) | The Effects of Montelukast on Smokers With Asthma | Phase 4 | Completed | 105 | Asthma and Allergy Center, Inje University Sanggye Paik Hospital | 2007-02 – 2011-05 |
| [NCT01313676](https://clinicaltrials.gov/study/NCT01313676) | Study to Evaluate the Effect of Fluticasone Furoate/Vilanterol on Survival in Subjects With Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 16568 | GSK Investigational Site | 2011-01-25 – 2015-07-15 |
| [NCT02164513](https://clinicaltrials.gov/study/NCT02164513) | A Study Comparing the Efficacy, Safety and Tolerability of Fixed Dose Combination (FDC) of FF/UMEC/VI With the FDC of FF/VI and UMEC/VI; Administered… | Phase 3 | Completed | 10355 | GSK Investigational Site | 2014-06-30 – 2017-07-17 |
| [NCT02924688](https://clinicaltrials.gov/study/NCT02924688) | A Phase III Parallel Group Study, Comparing the Efficacy, Safety and Tolerability of the Fixed Dose Combination (FDC) of Fluticasone Furoate+Umeclidin… | Phase 3 | Completed | 2436 | GSK Investigational Site | 2016-10-13 – 2019-02-22 |
| [NCT02554786](https://clinicaltrials.gov/study/NCT02554786) | A Multicenter Randomized 52 Week Treatment Double-blind, Triple Dummy Parallel Group Study to Assess the Efficacy and Safety of QMF149 Compared to Mom… | Phase 3 | Completed | 2216 | Novartis Investigative Site | 2015-12-29 – 2019-06-28 |
| [NCT02105974](https://clinicaltrials.gov/study/NCT02105974) | Study Evaluating the Efficacy and Safety of Fluticasone Furoate/Vilanterol Inhalation Powder (FF/VI) Compared With Vilanterol Inhalation Powder (VI) i… | Phase 3 | Completed | 1621 | GSK Investigational Site | 2014-04-07 – 2015-07-08 |
| [NCT02301975](https://clinicaltrials.gov/study/NCT02301975) | An Efficacy and Safety Study of Fluticasone Furoate/Vilanterol 100/25 Microgram (mcg) Inhalation Powder, Fluticasone Propionate/Salmeterol 250/50 mcg… | Phase 3 | Completed | 1526 | GSK Investigational Site | 2015-03-01 – 2016-11-25 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 22건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-fluticasone-1 -->

## 한국 시판 정보

허가 적응증 본문은 확인되지 않아 제품명, 제형 및 제조사를 기재합니다. (주요 5건)

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200307778 | 후릭소타이드주니어에보할러50마이크로그램(플루티카손프로피오네이트(미분화)) | 흰색-미백색의 현탁액이 흡입량 조절밸브가 달린 금속통에 든 흡입 에어로솔… | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200307778/EE) | 유효 |
| 199604660 | 후릭소타이드디스커스100마이크로그램(플루티카손프로피오네이트(미분화)) | 흰색 또는 유백색의 분말이 담겨져 있고, 남아있는 복용량의 수를 나타내는… | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199604660/EE) | 유효 |
| 201606837 | 아뉴이티100엘립타(플루티카손푸로에이트(미분화)) | 흰색가루가 충진된 블리스터가 규칙적으로 분포되어 있는 1개의 스트립이 플… | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201606837/EE) | 유효 |
| 200805432 | 아바미스나잘스프레이(미분화플루티카손푸로에이트) | 흰색의 균질한 현탁액이 연한 파랑색의 레바와 뚜껑마개가 장착된 유리병에… | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200805432/EE) | 유효 |
| 201309960 | 플루티폼흡입제250μg/10μg | 흡입량 조절밸브가 달린 알루미늄 용기 속에 흰색 내지 미백색의 현탁액이… | 한국먼디파마(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201309960/EE) | 유효 |

위 표는 허가 14건 중 5건입니다.

<!-- licenses:end -->

이 외에 트렐리지엘립타, 렐바엘립타, 플루티폼 등의 허가도 있습니다. 허가 건수와 상태는 빠른 개요와 위 표에 있습니다.

<!-- review:begin kr-lic-20261124b-fluticasone-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “이 외에 트렐리지엘립타, 렐바엘립타, 플루티폼 등을 포함해 총 13건의 유효 허가가 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않아, 건수를 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-12-01 수정: 고정된 허가 건수·상태 문구를 삭제했습니다. 최신 현황은 빠른 개요와 표를 참조하십시오. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-fluticasone-1 -->

<!-- review:begin kr-lf-20261225-fluticasone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Fluticasone의 자료에는 허가 14건이 있고, 그중 14건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M243509]플루티카손프로피오네이트(미분화)\|[M258126]포르모테롤푸마르산염수화물(미분화) | 3 |
| 주성분 (MFDS 원문) | [M259864]유메클리디늄브롬화물(미분화)\|[M259812]플루티카손푸로에이트(미분화)\|[M259813]빌란테롤트리페나테이트(미분화) | 2 |
| 주성분 (MFDS 원문) | [M241930]플루티카손프로피오네이트(미분화) | 2 |
| 주성분 (MFDS 원문) | [M259812]플루티카손푸로에이트(미분화) | 2 |
| 주성분 (MFDS 원문) | [M259812]플루티카손푸로에이트(미분화)\|[M259813]빌란테롤트리페나테이트(미분화) | 2 |
| 주성분 (MFDS 원문) | [M243509]플루티카손프로피오네이트(미분화) | 1 |
| 주성분 (MFDS 원문) | 그 밖에 2종 | 2 |
| 업체 | (주)글락소스미스클라인 | 10 |
| 업체 | 한국먼디파마(유) | 3 |
| 업체 | 부광약품(주) | 1 |
| 제형 구성 | 복합제 | 8 |
| 제형 구성 | 단일제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 14건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-fluticasone-1 -->

## 안전성 고려사항

- **약물 상호작용**: 데이터에 총 474건의 상호작용이 있습니다. 주요 항목은 다음과 같습니다.
  - **Clarithromycin**: Major
  - **Aprepitant**: Moderate
  - **Insulin human (흡입, 속효성)**: Moderate
  - 그 외 prednisone, triamcinolone 등 다수는 등급 미확인(Unknown)입니다.

경고 및 금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 높지만 임상시험이 없고, 유일한 문헌은 효능이 아닌 이상반응을 다룹니다. 기전적 근거도 추측 수준이며 흡입·비강 투여의 낮은 전신 노출은 중추신경계 효과의 타당성을 떨어뜨립니다.

**진행하려면 필요한 것:**
- MFDS 허가사항 문서에서 적응증, 경고, 금기 확인 (안전성 검토의 선행 조건)
- DrugBank 등에서 상세한 작용 기전(MOA) 데이터 확보
- 편두통에 대한 전임상 또는 관찰 연구 등 직접 근거 탐색
- 편두통 치료에 적합한 투여 경로와 전신 노출 수준 검토 (현재 투여 경로 호환성 평가 미완료)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Xhance (fluticasone propionate) prescribing information, Paratek Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44fcea33-8cfa-3a5c-e063-6394a90aafb2) |
| 2026-12-01 | 허가 건수: “이 외에 트렐리지엘립타, 렐바엘립타, 플루티폼 등을 포함해 총 13건의 유효 허가가 있…” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 (2026-12-01 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 14건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

