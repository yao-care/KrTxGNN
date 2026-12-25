---
layout: default
title: Calcitriol
parent: 모델 예측만 (L5)
nav_order: 171
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-25
description: "Calcitriol: 예측 신규 적응증 비타민 D 결핍 (obsolete vitamin D deficiency, 폐기된 질환 용어) (근거 수준 L5)."
monitor_inn: "CALCITRIOL"
predicted_indications: ["obsolete vitamin D deficiency", "renal tubular acidosis", "acromesomelic dysplasia, Campailla Martinelli type", "craniofacial conodysplasia", "hereditary hypophosphatemic rickets"]
---

# Calcitriol
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Calcitriol: 활성형 비타민 D에서 비타민 D 결핍(폐기된 질환 용어)으로
{: .text-alpha }

## 한 문장 요약

Calcitriol은 활성형 비타민 D로, 한국에서 연질캡슐, 장용정, 주사제 등 여러 제형으로 허가되어 시판 중입니다.
TxGNN 모델은 **비타민 D 결핍(obsolete vitamin D deficiency)**에 효과가 있을 수 있다고 예측하지만, 이 방향을 지지하는 **임상시험은 0건, 문헌도 0편**이어서 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 예측 신규 적응증 | 비타민 D 결핍 (obsolete vitamin D deficiency, 폐기된 질환 용어) |
| TxGNN 예측 점수 | 0.9996 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Calcitriol 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “칼시트리올의 내인성 합성 및 이화작용과 이러한 과정에 영향을 미치는 생리적 조절 기전은 칼시트리올의 혈청 농도를 조절하는 데 결정적인 역할을 한다. 생리적 1일 생성량은 일반적으로 0.5~1.0 mcg이며, 골 합성이 증가하는 시기(예: 성장기 또는 임신)에는 다소 더 높다.” 영어 원문: "Endogenous synthesis and catabolism of calcitriol, as well as physiological control mechanisms affecting these processes, play a critical role regulating the serum level of calcitriol. Physiological daily production is normally 0.5 to 1.0 mcg and is somewhat higher during periods of increased bone synthesis (eg, growth or pregnancy)." ([DailyMed: calcitriol prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=45f78bbe-4bbc-404d-a061-ead3db50908e), 버전 2026-10-15; 확인일 2026-11-19). 알려진 정보에 따르면 calcitriol은 비타민 D의 활성 형태이므로, 비타민 D 결핍이라는 질환과 기전상 연결될 가능성은 있습니다.

다만 이 예측에는 한계가 큽니다.
- 예측된 질환명이 **폐기된(obsolete) 용어**로 분류되어 있습니다.
- 영양성 비타민 D 결핍의 표준 치료는 calcitriol이 아니라 cholecalciferol이나 ergocalciferol입니다.
- 높은 점수는 TxGNN 모델(딥러닝)이 산출한 값으로, 관련 질환 사이에서 모델이 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아니며, 실제 임상 근거가 뒷받침하지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-calcitriol-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Calcitriol을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01673204](https://clinicaltrials.gov/study/NCT01673204) | Clinical Trial Technology Development for the Validation of Surrogate Prognostic Markers in Patients With Diabetic Nephropathy | Phase 4 | Unknown | 276 | Seoul National University Hospital · Seoul National University Boramae Medical Center | 2012-10 |
| [NCT01512862](https://clinicaltrials.gov/study/NCT01512862) | Anti-proteinuric Effect of Calcitriol in Non-diabetic Kidney Disease Patients | Phase 4 | Unknown | 240 | Seoul National University Bundang Hospital · Seoul National University Hospital · SMG-SNU Boramae Medical Center | 2012-01 – 2013-12 |
| [NCT01765010](https://clinicaltrials.gov/study/NCT01765010) | The Effect of Inactive and Active Vitamin D on Serum Sclerostin/dickkopf1 Levels | Phase 4 | Unknown | 88 | Seoul National University Medical School | 2013-01 – 2013-03 |
| [NCT01748396](https://clinicaltrials.gov/study/NCT01748396) | Effect of Phosphate Binders on FGF-23 With Concurrent Calcitriol | Phase 4 | Completed | 30 | Seoul National University Hospital | 2012-07 – 2013-01 |
| [NCT01237028](https://clinicaltrials.gov/study/NCT01237028) | Additive Renoprotective Effects of Oral Calcitriol in IgA Nephropathy Patients Taking Renin-Angiotensin System Blockers | N/A | Completed | 168 | National Health Insurance Corporation Ilsan Hospital · Kwandong University Myongji Hospital · Wongkwang University Sanbon Medical Center 외 4곳 | 2011-03 – 2016-08 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-calcitriol-1 -->

## 한국 시판 정보

확인된 허가증은 대부분 수출용 연질캡슐입니다(허가 건수와 상태는 빠른 개요 참조). 내수용 중심의 주요 허가는 아래와 같습니다. 허가 적응증은 허가사항 문서 링크로만 확인되어 본문 요약이 불가능하므로, 각 허가번호의 허가사항을 직접 참조해야 합니다.

<!-- review:begin kr-lic-20261125c-calcitriol-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “허가증은 총 20건이며 대부분 수출용 연질캡슐입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-calcitriol-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199602290 | 칼시오연질캡슐0.25마이크로그램(칼시트리올) | 노란 흰색의 투명한 유상내용물이 들어 있는 연한 노란 주황색의 연질캡슐제… | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199602290/EE) | 유효 |
| 199500386 | 칼시본연질캡슐(칼시트리올) | 무색 또는 투명한 유상 내용물이 든 유백색의 타원형 연질캡슐 | (주)한국피엠지제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199500386/EE) | 유효 |
| 200000363 | 맥스마빌장용정 | 백색의 원형 장용필름코팅정 | (주)유유제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200000363/EE) | 유효 |
| 199400239 | 본키주1마이크로그람(칼시트리올) | 무색 내지 미황색의 투명한 액이 충진된 갈색 앰플 주사제 | (주)유유제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199400239/EE) | 유효 |
| 201105752 | 네오본주1마이크로그램(칼시트리올) | 무색 내지 미황색의 투명한 액이 충진된 갈색 앰플 주사제 | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201105752/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-calcitriol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Calcitriol의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M082905]칼시트리올 | 17 |
| 주성분 (MFDS 원문) | [M082905]칼시트리올\|[M222873]알렌드론산나트륨수화물 | 1 |
| 주성분 (MFDS 원문) | [M285965]칼시트리올(수출용)\|[M082905]칼시트리올 | 1 |
| 업체 | (주)유유제약 | 2 |
| 업체 | (주)테라젠이텍스 | 1 |
| 업체 | 영풍제약(주) | 1 |
| 업체 | (주)휴온스 | 1 |
| 업체 | (주)한국파마 | 1 |
| 업체 | 그 밖에 13종 | 13 |
| 제형 구성 | 단일제 | 17 |
| 제형 구성 | 복합제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-calcitriol-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 이번 데이터에 포함되지 않았으므로 허가사항을 참조하세요.

- **지식 그래프 기반 금기 질환(허가 문구가 아닌 모델 데이터)**: 신장 질환, 신장석회증, 신장결석, SLC26A1 변이에 의한 신장결석 감수성, 급성 요산 신병증, 고칼슘혈증, 고인산혈증, 인 대사 질환, 사르코이드증, 비타민 과다증, 요관 축농증, 폐쇄성 동맥경화증
- **약물 상호작용**: 총 100건이 확인되었으며, 일부만 아래에 정리했습니다.
  - **Major**: Cholecalciferol, Calcifediol, Burosumab
  - **Moderate**: Fosphenytoin, Carbamazepine, 바르비탈계(Amobarbital, Butalbital, Butabarbital), 티아지드계 이뇨제(Hydrochlorothiazide, Chlorothiazide, Chlorthalidone 등), 담즙산 결합제(Cholestyramine, Colesevelam, Colestipol), Digoxin, Digitoxin, Aluminum hydroxide, Calcipotriol(외용)

## 결론 및 다음 단계

**결정: Hold**

**사유:**
임상시험과 문헌이 전혀 없는 L5 수준의 모델 예측이며, 질환 용어가 폐기된 용어인 데다 표준 치료도 다른 비타민 D 제제입니다. 현 시점에서 재창출을 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기)의 확보: 식약처 허가사항 PDF 다운로드 및 분석이 선행되어야 하며, 이것이 없으면 안전성 선별을 진행할 수 없습니다.
- 상세한 작용 기전(MOA) 데이터: DrugBank 조회로 보완
- 현행 질환 분류 기준에 맞는 적응증 재정의와 calcitriol의 임상적 필요성(cholecalciferol 등 대비) 검토

**참고:** 이번 데이터에 포함된 다른 예측 중 **유전성 저인산혈증 구루병**(TxGNN 점수 0.9928)은 근거가 가장 충실합니다. calcitriol 단독요법의 Early Phase 1 시험(NCT03748966, 16명, 완료)과 고용량·저용량 활성 비타민 D 병용 Phase 4 시험(NCT03820518, 100명, 상태 불명)이 있고, 근거 수준은 L2, 권장 결정은 Proceed with Guardrails입니다. 우선 검토할 후보로는 비타민 D 결핍보다 이 적응증이 더 적합합니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: calcitriol prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=45f78bbe-4bbc-404d-a061-ead3db50908e) |
| 2026-11-25 | 허가 건수: “허가증은 총 20건이며 대부분 수출용 연질캡슐입니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

