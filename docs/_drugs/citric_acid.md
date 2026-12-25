---
layout: default
title: Citric Acid
parent: 모델 예측만 (L5)
nav_order: 217
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "citric acid"
predicted_indications: ["stomach disease", "pharyngitis", "acute laryngopharyngitis", "postgastrectomy syndrome", "nasal cavity disease", "papillary conjunctivitis", "blepharoconjunctivitis", "rhinitis"]
description: "Citric Acid: 예측 신규 적응증 위 질환 (stomach disease) (근거 수준 L5). 기존 적응증: 저장혈액의 응고방지"
---

# Citric Acid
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

## Citric Acid: 위 질환 (stomach disease)
{: .text-alpha }

## 한 문장 요약

Citric acid(구연산)는 산성화제·항응고 보조제 등으로 쓰이는 단일 성분 제제입니다. TxGNN 모델은 **위 질환(stomach disease)**에 효과가 있을 수 있다고 예측하지만, 구연산을 위 질환의 치료제로 검증한 연구는 없어 근거 수준은 **L5**(모델 예측만 있음)입니다. 이 예측을 직접 지지하는 임상시험은 0건입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 저장혈액의 응고방지 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200001923/EE)) |
| 예측 신규 적응증 | 위 질환 (stomach disease) |
| TxGNN 예측 점수 | 0.9974 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 sodium picosulfate, magnesium oxide, and anhydrous citric acid(Citric Acid 함유 복합제) 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “산화마그네슘과 시트르산은 용액 중에서 반응하여 구연산마그네슘을 생성하며, 이는 위장관 내에 수분이 보유되도록 하는 삼투성 제제이다.” 영어 원문: "Magnesium oxide and citric acid react to create magnesium citrate in solution, which is an osmotic agent that causes water to be retained within the gastrointestinal tract." ([DailyMed: Clenpiq (sodium picosulfate, magnesium oxide, and anhydrous citric acid) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e95fff66-4ec0-4001-a727-33e66a5ec7d5), 버전 2026-04-15; 확인일 2026-11-19). 구연산은 산성화제로 알려져 있으며, 검색된 문헌 중 가장 관련 있는 것은 구연산을 시험식으로 사용해 위 내 pH를 낮추고 ¹³C-요소 호기검사(Helicobacter pylori 검출)의 정확도를 높이려는 연구입니다(PMID 31505905, 30970440). 이는 진단 보조 용도이며, 위 질환 자체에 대한 치료 효과를 보여주는 것은 아닙니다.

그 외 문헌(소화성 궤양 식이, H. pylori 대사, 위암의 cuproptosis, 동물의 코발라민 결핍 등)은 구연산을 부수적으로 언급하거나 주제가 다릅니다. 따라서 높은 예측 점수에도 불구하고 기전상 타당성은 뒷받침되지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

구연산을 위 질환의 치료제로 직접 검토한 문헌은 없습니다. 아래는 관련성이 상대적으로 높은 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [31505905](https://pubmed.ncbi.nlm.nih.gov/31505905/) | 2019 | 임상 연구(진단 정확도) | Gut and Liver | 아시아 인구에서 구연산 시험식이 ¹³C-요소 호기검사 정확도를 높이는지 논의 |
| [30970440](https://pubmed.ncbi.nlm.nih.gov/30970440/) | 2019 | 임상 연구 | Gut and Liver | 위축성 위염 빈발 지역에서 H. pylori 제균 후 호기검사 정확도에 대한 구연산의 영향 평가 |
| [15854177](https://pubmed.ncbi.nlm.nih.gov/15854177/) | 2005 | 기전 연구 | Aliment Pharmacol Ther | 유기산(구연산, 말산, 아스코르브산)이 위 내 요소분해효소 활성에 미치는 영향 |
| [2072799](https://pubmed.ncbi.nlm.nih.gov/2072799/) | 1991 | Review | Med Clin North Am | 소화성 궤양 환자에게 제한식이가 필요하지 않다는 식이·영양 고찰 |
| [35900644](https://pubmed.ncbi.nlm.nih.gov/35900644/) | 2022 | 관찰 연구 | Metabolomics | 한국인에서 위암 발병 전 혈중 L-카르니틴·구연산 수치가 높게 관찰됨 |
| [9889978](https://pubmed.ncbi.nlm.nih.gov/9889978/) | 1998 | Review | Adv Microb Physiol | H. pylori의 생리와 대사 |

<!-- review:begin kr-lt-20261225-citric_acid-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Citric Acid을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02359942](https://clinicaltrials.gov/study/NCT02359942) | The Diagnostic Validity of the Urea Breath Test | N/A | Completed | 1200 | Seoul National University Hospital | 2015-03-01 – 2018-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-citric_acid-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200001923 | 씨.티.지.액 | 무색투명한 액이 든 무색의 바이알 주사제 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200001923/EE) | 유효 |
| 201708092 | 비케이솔씨액(시트르산수화물) | 무색의 투명한 액 | (주)퍼슨 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201708092/EE) | 유효 |
| 201206101 | 트롬엑스액 | 무색투명한 액이 든 갈색의 앰플주사제 | 아주약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206101/EE) | 유효 |
| 200108434 | 크린카트씨(무수구연산) | 무색 무취의 결정성 분말로 폴리프로필렌 용기에 담겨있다 | 밴티브코리아주식회사 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200108434/EE) | 유효 |
| 201110121 | 휴온스에이씨디액 | 무색투명한 액이 든 무색의 바이알 주사제 | (주)휴온스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201110121/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

허가에는 헤파토스시럽, 알코덱스액, 리소톤과립 등 다른 유효성분이 함께 표시된 복합제도 있습니다. 허가 건수와 상태는 빠른 개요와 위 표에 있습니다. 위 표는 주요 5건만 나열했습니다.

<!-- review:begin kr-lic-20261124b-citric_acid-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “허가는 총 9건이며 모두 유효한 단일 성분 제제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 이 약의 허가에는 다른 유효성분이 함께 들어 있는 복합제도 있으며, 허가 건수는 자료와 맞지 않아 빠른 개요와 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-citric_acid-1 -->

<!-- review:begin kr-lf-20261225-citric_acid-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Citric Acid의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223090]시트르산수화물\|[M241790]베타인염산염\|[M103077]L-아르기닌\|[M050571]베타인 | 8 |
| 주성분 (MFDS 원문) | [M223090]시트르산수화물 | 4 |
| 주성분 (MFDS 원문) | [M222565]시트르산나트륨수화물\|[M044300]포도당일수화물\|[M096666]시트르산 | 3 |
| 주성분 (MFDS 원문) | [M223090]시트르산수화물\|[M247036]시트르산칼륨수화물 | 2 |
| 주성분 (MFDS 원문) | [M201934]포도당수화물\|[M222565]시트르산나트륨수화물\|[M096666]시트르산 | 1 |
| 주성분 (MFDS 원문) | [M040033]무수구연산 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 1종 | 1 |
| 업체 | (주)휴온스메디텍 | 3 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | (주)퍼슨 | 1 |
| 업체 | 아주약품(주) | 1 |
| 업체 | 밴티브코리아주식회사 | 1 |
| 업체 | 그 밖에 13종 | 13 |
| 제형 구성 | 복합제 | 15 |
| 제형 구성 | 단일제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-citric_acid-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 15건이 확인되었습니다.
  - Major: 수산화알루미늄(Aluminum hydroxide)
  - Moderate: 퀴놀론계 항생제 — cinoxacin, ciprofloxacin, enoxacin, gatifloxacin, gemifloxacin, levofloxacin, lomefloxacin, moxifloxacin, nalidixic acid, norfloxacin, ofloxacin, trovafloxacin, grepafloxacin, sparfloxacin

허가사항의 경고·금기 정보는 이번 데이터에 포함되어 있지 않으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 예측 점수(0.9974)는 높지만, 구연산을 위 질환의 치료제로 검증한 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 관련 문헌은 호기검사 보조 등 진단 용도이거나 주제가 다릅니다.

**진행하려면 필요한 것:**
- 구연산의 위 질환 치료 효과를 직접 평가하는 임상시험 또는 전임상 연구
- 작용 기전(MOA) 데이터 확보
- 허가사항(첨부문서)의 경고·금기 정보 확인
- 수산화알루미늄 및 퀴놀론계 항생제와의 상호작용 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Clenpiq (sodium picosulfate, magnesium oxide, and anhydrous citric acid) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e95fff66-4ec0-4001-a727-33e66a5ec7d5) |
| 2026-11-24 | 단일제·복합제 구분: “허가는 총 9건이며 모두 유효한 단일 성분 제제입니다.” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

