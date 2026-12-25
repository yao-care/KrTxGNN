---
layout: default
title: Pseudoephedrine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 792
evidence_level: L5
indication_count: 2
drugbank_id: DB00852
monitor_inn: "Pseudoephedrine"
predicted_indications: ["nasal cavity disease", "allergic urticaria"]
last_modified_at: 2026-12-19
description: "Pseudoephedrine Hydrochloride: 예측 신규 적응증 비강 질환 (nasal cavity disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Pseudoephedrine Hydrochloride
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

## Pseudoephedrine Hydrochloride: 비강 질환 (nasal cavity disease)
{: .text-alpha }

## 한 문장 요약

Pseudoephedrine Hydrochloride는 알파 아드레날린 수용체에 작용하는 교감신경 작용제로, 국내에서는 주로 다른 성분과의 복합제 형태로 유통되고 있습니다.
TxGNN 모델은 **비강 질환(nasal cavity disease)**에 효과가 있을 수 있다고 예측하지만, 이 예측을 직접 검증한 임상시험은 없고 **7편의 문헌**(대부분 동물 모델 및 리뷰)만 관련되어 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200707390/EE); 이 약은 감기의 여러 증상(콧물, 코막힘, 재채기, 인후통, 오한, 발열, 두통, 관절통, 근육통)의 완화에 사용합니다.; 이 약은 코감기, 알레르기 및 혈관운동성 코염에 의한 재채기, 콧물, 코막힘, 눈물의 완화에 사용합니다.; 이 약은 눈의 가려움, 눈물, 콧물, 코 또는 인후(목구멍)의가려움, 재채기, 코막힘 및 부비동 울혈의 일시적 완화에 사용합니다.; https://nedrug.mfds.go.kr/pbp/cmn/pdf |
| 예측 신규 적응증 | 비강 질환 (nasal cavity disease) |
| TxGNN 예측 점수 | 0.9975 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Pseudoephedrine Hydrochloride의 작용 기전(비공식 번역): “노르에피네프린 수송체 유리제”. 영어 원문: "Norepinephrine transporter releasing agent" ([ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483), CC BY-SA 3.0; 확인일 2026-12-19). 다만 일반적으로 알려진 약리학적 지식에 따르면, Pseudoephedrine은 노르에피네프린 방출을 통한 간접 작용과 일부 직접 작용을 가진 교감신경 작용제입니다.

비강 점막의 정맥 용량 혈관에 있는 알파 아드레날린 수용체가 활성화되면 혈관이 수축하고, 점막 혈류량이 줄어 코막힘이 완화됩니다. 이는 비강 질환이라는 예측과 기전상 일치합니다.

다만 이 연결은 약리학적 지식과 검색된 문헌(개, 고양이 등 동물 모델 연구, 경구·국소 비충혈 제거 효과 비교 연구, 비알레르기성 비염 리뷰)에 근거합니다. 비강 질환 자체를 직접 대상으로 한 임상시험이나 연구는 확인되지 않았으므로, 근거 수준은 L5로 판정합니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [11345158](https://pubmed.ncbi.nlm.nih.gov/11345158/) | 2001 | 비교 약리 연구 | Am J Rhinol | 페닐프로판올아민과 d-슈도에페드린의 경구·국소 비충혈 제거 효과를 음향 비강통기도 검사로 비교 |
| [22794679](https://pubmed.ncbi.nlm.nih.gov/22794679/) | 2012 | Review | Allergy Asthma Proc | 비알레르기성 비염의 분류(염증성·비염증성)와 코막힘, 콧물 등 증상 정리 |
| [19769798](https://pubmed.ncbi.nlm.nih.gov/19769798/) | 2009 | 동물 모델 | Am J Rhinol Allergy | 고양이 코막힘 모델에서 로라타딘과 몬텔루카스트 병용 효과 평가, d-슈도에페드린 대조 사용 |
| [24492651](https://pubmed.ncbi.nlm.nih.gov/24492651/) | 2014 | 동물 약리 연구 | J Pharmacol Exp Ther | 선택적 α2c 아드레날린 작용제의 코막힘 동물 모델 효과 |
| [12387934](https://pubmed.ncbi.nlm.nih.gov/12387934/) | 2002 | 동물 모델 | J Pharmacol Toxicol Methods | 비충혈 제거제 기전 연구를 위한 개 만성 코막힘 모델의 약리학적 특성 분석 |
| [12962193](https://pubmed.ncbi.nlm.nih.gov/12962193/) | 2003 | 동물 모델 | Am J Rhinol | 돼지풀 감작 개의 알레르기성 코막힘 모델 |
| [11895194](https://pubmed.ncbi.nlm.nih.gov/11895194/) | 2002 | 동물 모델 | Am J Rhinol | 음향 비강통기도 검사를 이용한 개 코막힘 모델 개발 |

<!-- review:begin kr-lt-20261225-pseudoephedrine_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Pseudoephedrine Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01509209](https://clinicaltrials.gov/study/NCT01509209) | Efficacy/Safety of Pseudoephedrine Plus Levocetirizine Versus Placebo in Patients With Vasomotor Rhinitis | Phase 3 | Completed | 137 | ear, nose and throat, Boramae Hospital | 2011-05 – 2013-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-pseudoephedrine_hydrochloride-1 -->

## 한국 시판 정보

국내 허가증은 모두 복합제입니다. 아래 표는 복합제 허가 정보이며, 단일 성분 제품의 허가 현황을 나타내지 않습니다. 전체 목록이 아닌 일부(20건 중 대표 5건)입니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197600174 | 액티피드시럽 | 무색 내지 연한노란색의 시럽제 | 삼일제약(주) | — | 유효 |
| 198801643 | 코푸레스정(수출용)(수출명:안티그립정,FLUFED, 시노피드정) | 백색의 장방형 정제 | 대화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198801643/EE) | 유효 |
| 200500605 | 슈카민정 | 백색의 원형정제 | (주)바이넥스 | — | 유효 |
| 200707382 | 리노에스티나서방캡슐 | 이 약은 백색 내지 회백색의 구형과립이 들어있는 상하부 적색의 경질캡슐제… | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200707382/EE) | 유효 |
| 200707386 | 리노스틴서방캡슐 | 흰색 내지 밝은회색의 구형과립이 들어있는 상하부 적색의 경질캡슐 | 신일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200707386/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-pseudoephedrine_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pseudoephedrine Hydrochloride의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M085337]에바스틴\|[M203364]슈도에페드린염산염 | 10 |
| 주성분 (MFDS 원문) | [M250460]트리프롤리딘염산염수화물\|[M203364]슈도에페드린염산염 | 4 |
| 주성분 (MFDS 원문) | [M203364]슈도에페드린염산염\|[M243192]트리프롤리딘염산염 | 2 |
| 주성분 (MFDS 원문) | [M040353]아세트아미노펜\|[M203364]슈도에페드린염산염\|[M223183]카페인무수물 | 1 |
| 주성분 (MFDS 원문) | [M203364]슈도에페드린염산염\|[M223211]클로르페니라민말레산염 | 1 |
| 주성분 (MFDS 원문) | [M040353]아세트아미노펜\|[M203364]슈도에페드린염산염\|[M223211]클로르페니라민말레산염 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 1종 | 1 |
| 업체 | (주)메디카코리아 | 1 |
| 업체 | (주)바이넥스 | 1 |
| 업체 | 삼일제약(주) | 1 |
| 업체 | 일동제약(주) | 1 |
| 업체 | 풍림무약(주) | 1 |
| 업체 | 그 밖에 15종 | 15 |
| 제형 구성 | 복합제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pseudoephedrine_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
비강 질환이라는 예측은 알파 아드레날린 작용에 의한 비충혈 제거라는 약리 지식과 부합하지만, 이 질환을 직접 연구한 임상시험이나 문헌이 없어 근거 수준이 L5입니다. 또한 허가사항의 경고·금기 정보를 확보하지 못해 안전성 검토를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(경고, 금기, 상호작용) 확보 및 분석
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 비강 질환 환자를 대상으로 한 임상시험 또는 관찰 연구 근거 수집
- 단일 성분 제제의 국내 허가 및 시판 현황 별도 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

