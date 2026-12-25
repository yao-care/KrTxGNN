---
layout: default
title: Dupilumab
parent: 모델 예측만 (L5)
nav_order: 294
evidence_level: L5
indication_count: 9
monitor_inn: "DUPILUMAB"
predicted_indications: ["bronchitis", "acne keloid", "exanthem (disease)", "neonatal dermatomyositis", "acrodermatitis chronica atrophicans", "amyopathic dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "hydroa vacciniforme, familial", "severe nonproliferative diabetic retinopathy"]
last_modified_at: 2026-11-24
description: "Dupilumab: 예측 신규 적응증 기관지염 (bronchitis) (근거 수준 L5). 기존 적응증: 1. 아토피 피부염 성인(18세 이상), 청소년(12-17세) 및 소아(2-11세)에서 국소치료제로 적절히…"
---

# Dupilumab
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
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

## Dupilumab: 항IL-4Rα 단클론항체 → 기관지염 (bronchitis)
{: .text-alpha }

## 한 문장 요약

Dupilumab은 IL-4 수용체 알파(IL-4Rα)를 차단하는 단클론항체입니다.
TxGNN 모델은 **기관지염(bronchitis)**에 효과가 있을 수 있다고 예측하지만, 이 질환 자체를 직접 연구한 임상시험이나 문헌은 확인되지 않았습니다. 현재 관련 질환(만성 비용종 없는 부비동염, 천식, COPD)을 다룬 **1건의 임상시험**과 **11편의 문헌**이 간접적으로 참고됩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 아토피 피부염 성인(18세 이상), 청소년(12-17세) 및 소아(2-11세)에서 국소치료제로 적절히 조절되지 않거나 이들 치료제 가 권장되지 않는 중등도에서 중증 아토피 피부염의 치료 2. 천식 성인(18세 이상) 및 청소년(12-17세)에서 기존 치료에 적절하게 조절되지 않는… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202202110/EE)) |
| 예측 신규 적응증 | 기관지염 (bronchitis) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 4건) |
| 허가증 수 | 4건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 다만 Dupilumab은 IL-4Rα를 차단하여 IL-4/IL-13 신호를 억제하는 약물로 알려져 있으며, 이는 2형 기도 염증(호산구 증가, 점액 과분비, 기도 재형성)과 관련이 있습니다.

따라서 2형 염증이 주도하는 기도 질환, 예를 들어 만성 기관지염 표현형의 2형 COPD나 호산구성 플라스틱 기관지염에는 기전상 적용 가능성이 있습니다. 그러나 "기관지염"이라는 명칭은 범위가 넓고, 현재 근거는 2형 염증 하위군에만 해당합니다. 감염성 또는 급성 기관지염에 대한 근거는 없습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT04362501](https://clinicaltrials.gov/study/NCT04362501) | Phase 2 | 완료 | 33 | 비용종 없는 만성 부비동염에서 Dupilumab 효능을 평가한 무작위 이중맹검 위약대조 시험. 기관지염이 아닌 관련 2형 상기도 질환이므로 간접 근거에 그침 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [34597534](https://pubmed.ncbi.nlm.nih.gov/34597534/) | 2022 | RCT (장기 연장) | Lancet Respir Med | 중등도~중증 천식에서 Dupilumab의 장기 안전성 및 효능 평가 (TRAVERSE) |
| [30273510](https://pubmed.ncbi.nlm.nih.gov/30273510/) | 2019 | 메타분석 | J Asthma | 조절되지 않는 천식에서 Dupilumab의 안전성과 효능을 RCT 메타분석으로 평가 |
| [39904363](https://pubmed.ncbi.nlm.nih.gov/39904363/) | 2025 | 체계적 문헌고찰 | Tuberc Respir Dis | COPD 악화 예방을 위한 약물 치료 종합 검토 |
| [42617837](https://pubmed.ncbi.nlm.nih.gov/42617837/) | 2026 | 비교 분석 | Chest | 호산구성 COPD에서 Mepolizumab과 Dupilumab의 악화 감소 효과에 유의한 차이 없음 |
| [42839285](https://pubmed.ncbi.nlm.nih.gov/42839285/) | 2026 | 실제 임상 코호트 | Respir Res | 독일 다기관 분석으로 COPD에서 Dupilumab의 실제 임상 효과 평가 |
| [42511891](https://pubmed.ncbi.nlm.nih.gov/42511891/) | 2026 | 실제 임상 증례군 | Biomedicines | 만성 기관지염 표현형이 두드러진 2형 COPD 12명에서 Dupilumab 사용 경험 |
| [42773542](https://pubmed.ncbi.nlm.nih.gov/42773542/) | 2026 | 리뷰 | Eur J Clin Invest | COPD 관리의 염증 경로 기반 표적 치료 최신 동향 |
| [38488768](https://pubmed.ncbi.nlm.nih.gov/38488768/) | 2024 | 리뷰 | Pediatr Pulmonol | 호산구성 소아 플라스틱 기관지염의 새로운 치료법 |
| [41672525](https://pubmed.ncbi.nlm.nih.gov/41672525/) | 2026 | 증례 보고 | Intern Med | 호산구성 세기관지염 2례에서 생물학적 제제(Dupilumab 포함) 치료 성공 |
| [30196731](https://pubmed.ncbi.nlm.nih.gov/30196731/) | 2018 | 리뷰 | Expert Opin Pharmacother | 흡연 유발 기도 질환을 동반한 천식 관리의 어려움 |

<!-- review:begin kr-lt-20261225-dupilumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Dupilumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05097287](https://clinicaltrials.gov/study/NCT05097287) | Study Assessing the Long-term Effect of Dupilumab on Prevention of Lung Function Decline in Adult Patients With Uncontrolled Moderate to Severe Asthma | Phase 4 | Active Not Recruiting | 1339 | Investigational Site Number : 4100007 · Investigational Site Number : 4100008 · Investigational Site Number : 4100006 외 7곳 | 2021-12-16 – 2029-06-08 |
| [NCT07053423](https://clinicaltrials.gov/study/NCT07053423) | A Study to Investigate Airway Inflammation With Dupilumab Subcutaneously in Participants Aged ≥40 to ≤85 Years With Chronic Obstructive Pulmonary Dise… | Phase 4 | Recruiting | 218 | Investigational Site Number : 4100005 · Investigational Site Number : 4100007 · Investigational Site Number : 4100001 외 3곳 | 2025-09-22 – 2029-02-02 |
| [NCT01949311](https://clinicaltrials.gov/study/NCT01949311) | Open-label Study of Dupilumab in Patients With Atopic Dermatitis | Phase 3 | Completed | 2733 | Regeneron Study Site · Regeneron Study Site 1 · Regeneron Study Site 2 외 6곳 | 2013-10-10 – 2022-06-27 |
| [NCT02134028](https://clinicaltrials.gov/study/NCT02134028) | Long-Term Safety Evaluation of Dupilumab in Patients With Asthma (LIBERTY ASTHMA TRAVERSE) | Phase 3 | Completed | 2282 | Investigational Site Number 410002 · Investigational Site Number 410003 · Investigational Site Number 410013 외 9곳 | 2014-08-05 – 2019-10-11 |
| [NCT02414854](https://clinicaltrials.gov/study/NCT02414854) | Evaluation of Dupilumab in Patients With Persistent Asthma (Liberty Asthma Quest) | Phase 3 | Completed | 1902 | Investigational Site Number 410002 · Investigational Site Number 410015 · Investigational Site Number 410003 외 12곳 | 2015-04-27 – 2017-11-23 |
| [NCT03930732](https://clinicaltrials.gov/study/NCT03930732) | Pivotal Study to Assess the Efficacy, Safety and Tolerability of Dupilumab in Patients With Moderate-to-severe COPD With Type 2 Inflammation | Phase 3 | Completed | 939 | Investigational Site Number :4100003 · Investigational Site Number :4100004 · Investigational Site Number :4100008 외 3곳 | 2019-04-15 – 2023-05-02 |
| [NCT05601882](https://clinicaltrials.gov/study/NCT05601882) | A Study to Evaluate Adverse Events and Change in Disease Activity Comparing Oral Upadacitinib to Subcutaneous Dupilumab in Adolescent and Adult Partic… | Phase 3 | Completed | 920 | Pusan National University Hospital /ID# 249852 · Kyungpook National University Hospital /ID# 249855 · Korea University Ansan Hospital /ID# 249814 외 5곳 | 2022-11-28 – 2024-08-08 |
| [NCT03720470](https://clinicaltrials.gov/study/NCT03720470) | Study Evaluating Efficacy and Safety of PF-04965842 and Dupilumab in Adult Subjects With Moderate to Severe Atopic Dermatitis on Background Topical Th… | Phase 3 | Completed | 838 | Korea University Ansan Hospital · Soon Chun Hyang University Bucheon Hospital · Chungnam National University Hospital CNUH 외 4곳 | 2018-10-29 – 2020-03-06 |
| [NCT02260986](https://clinicaltrials.gov/study/NCT02260986) | Study to Assess the Efficacy and Long-term Safety of Dupilumab (REGN668/SAR231893) in Adult Participants With Moderate-to-Severe Atopic Dermatitis | Phase 3 | Completed | 740 | Bucheon-si · Suwon · Seoul 외 2곳 | 2014-09 – 2016-10 |
| [NCT04345367](https://clinicaltrials.gov/study/NCT04345367) | Study of Abrocitinib Compared With Dupilumab in Adults With Moderate to Severe Atopic Dermatitis on Background Topical Therapy | Phase 3 | Completed | 727 | Korea University Ansan Hospital · Chonnam National University Hospital · The Catholic University of Korea, Incheon St. Mary's Hospital 외 2곳 | 2020-06-11 – 2021-07-13 |
| [NCT02277769](https://clinicaltrials.gov/study/NCT02277769) | Study of Dupilumab (REGN668/SAR231893) Monotherapy Administered to Adult Patients With Moderate-to-Severe Atopic Dermatitis | Phase 3 | Completed | 708 | Busan · Gyeonggi-do · Incheon 외 1곳 | 2014-11-30 – 2016-01-31 |
| [NCT06461897](https://clinicaltrials.gov/study/NCT06461897) | A Study to Assess Adverse Events and Change in Disease Activity Comparing Oral Upadacitinib to Subcutaneous Dupilumab in Children From 2 to Less Than… | Phase 3 | Active Not Recruiting | 699 | Korea University Ansan Hospital /ID# 264169 · Soon Chun Hyang University Hospital Bucheon /ID# 264171 · Seoul National University Hospital /ID# 264176 외 3곳 | 2024-08-19 – 2029-11 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 21건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-dupilumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202202110 | 듀피젠트프리필드펜300밀리그램(두필루맙, 유전자재조합) | 투명 내지 약간 유백광의 무색 내지 미황색의 액이 든 주사침이 부착된 무… | (주)사노피-아벤티스코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202202110/EE) | 유효 |
| 202003302 | 듀피젠트프리필드주200밀리그램(두필루맙,유전자재조합) | 투명 내지 약간 유백광의 무색 내지 미황색의 액이 안전덮개가 있는 주사침… | (주)사노피-아벤티스코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202003302/EE) | 유효 |
| 202202109 | 듀피젠트프리필드펜200밀리그램(두필루맙, 유전자재조합) | 투명 내지 약간 유백광의 무색 내지 미황색의 액이 든 주사침이 부착된 무… | (주)사노피-아벤티스코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202202109/EE) | 유효 |
| 201801406 | 듀피젠트프리필드주300밀리그램(두필루맙,유전자재조합) | 투명 내지 약간 유백광의 무색 내지 미황색의 액이 안전덮개가 있는 주사침… | (주)사노피-아벤티스코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201801406/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-dupilumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Dupilumab의 자료에는 허가 4건이 있고, 그중 4건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M264406]두필루맙 | 4 |
| 업체 | (주)사노피-아벤티스코리아 | 4 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 4건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-dupilumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 수집된 데이터에서 53건의 상호작용이 확인되었습니다. 주요(Major) 등급은 Adalimumab, Baricitinib, Certolizumab pegol, Cladribine 등이며, 중등도(Moderate) 등급은 Warfarin, Roflumilast, Cyclosporine, Azathioprine, Denosumab 등입니다. 아연 제제(아세트산아연, 글루콘산아연, 황산아연, 염화아연)는 경미한(Minor) 등급입니다.

경고 및 금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
기관지염 자체를 직접 연구한 임상시험이나 문헌이 없고, 현재 근거는 천식, COPD, 상기도 질환 등 관련 질환에 한정되어 근거 수준은 L5입니다. 근거는 2형 염증 하위군에만 해당하며, 감염성 또는 급성 기관지염에는 적용할 수 없습니다.

**진행하려면 필요한 것:**
- 2형 염증 표현형(호산구 증가 등)을 가진 만성 기관지염 환자를 직접 대상으로 한 임상 근거
- 대상 환자군(기관지염의 하위 유형)의 명확한 정의
- 허가사항의 경고·금기 정보 확보 및 안전성 검토
- 작용 기전 데이터의 보완

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 4건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

