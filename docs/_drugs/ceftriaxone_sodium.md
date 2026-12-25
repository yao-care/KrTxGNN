---
layout: default
title: Ceftriaxone Sodium
parent: 모델 예측만 (L5)
nav_order: 217
evidence_level: L5
indication_count: 5
drugbank_id: DB01212
monitor_inn: "Ceftriaxone"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "chronic otitis media"]
last_modified_at: 2026-12-19
description: "Ceftriaxone Sodium: 예측 신규 적응증 고아밀라제혈증 (hyperamylasemia) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Ceftriaxone Sodium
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

## Ceftriaxone Sodium: 고아밀라제혈증 (hyperamylasemia)
{: .text-alpha }

## 한 문장 요약

Ceftriaxone Sodium은 3세대 세팔로스포린계 항생제입니다. TxGNN 모델은 **고아밀라제혈증(hyperamylasemia)**에 효과가 있을 수 있다고 예측하지만(예측 점수 0.9939), 이 질환을 직접 연구한 임상시험은 없고 문헌도 간접적인 수준에 그칩니다. 따라서 근거 수준은 L5로, 모델 예측에 머무르는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200612555/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600292/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198701382/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201088/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201089/EE);  |
| 예측 신규 적응증 | 고아밀라제혈증 (hyperamylasemia) |
| TxGNN 예측 점수 | 0.9939 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ceftriaxone Sodium 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “세프트리악손은 항균제이다. […] 세프트리악손은 세균 세포벽 합성을 억제함으로써 작용하는 살균제이다. 세프트리악손은 그람음성균 및 그람양성균의 일부 베타-락타마아제, 즉 페니실리나아제와 세팔로스포리나아제 모두의 존재 하에서도 활성을 가진다.” 영어 원문: "Ceftriaxone is an antibacterial drug. […] Ceftriaxone is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Ceftriaxone has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467), 버전 2022-01-13; 확인일 2026-12-19). 알려진 정보에 따르면 Ceftriaxone은 세균 감염 치료에 쓰이는 베타락탐계 항생제입니다.

고아밀라제혈증은 췌장 또는 침샘에서 유래하는 아밀라제 수치 상승이라는 검사실 소견이며, 항생제가 표적으로 삼을 감염성 질환이 아닙니다. 분명한 기전적 연결고리는 확인되지 않습니다.

검토된 문헌 중 관련 가능성이 있는 것은 내시경 유두괄약근절개술 후 Ceftriaxone 예방 투여 연구 1편뿐입니다. 이는 시술 후 감염 등을 예방하는 간접적 효과일 뿐, 고아밀라제혈증 자체의 치료가 아닙니다. 또한 Ceftriaxone은 담즙 슬러지와 가성담석증을 일으킬 수 있고 이로 인해 췌장 효소가 상승할 수 있어, 오히려 악화시킬 가능성도 배제할 수 없습니다. 높은 모델 점수는 임상 근거로 뒷받침되지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [10458061](https://pubmed.ncbi.nlm.nih.gov/10458061/) | 1999 | 임상 연구 (설계 미확인) | Bratislavske lekarske listy | 내시경 유두괄약근절개술 후 30명에게 Ceftriaxone 1 g을 예방 투여하고 비투여 30명과 비교. 담즙 균은 대부분 Ceftriaxone에 감수성 |
| [7522351](https://pubmed.ncbi.nlm.nih.gov/7522351/) | 1994 | 코호트 | Southern Medical Journal | 두개내 출혈 환자 38명에서 췌장염 없이 아밀라제·리파제 상승 관찰. Ceftriaxone과 무관 |
| [36263834](https://pubmed.ncbi.nlm.nih.gov/36263834/) | 2023 | 증례 보고 | Revista Espanola de Enfermedades Digestivas | 상부 위장관 출혈을 동반한 Weil 증후군 증례. Ceftriaxone의 효능 근거로는 부족 |

<!-- review:begin kr-lt-20261225-ceftriaxone_sodium-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ceftriaxone Sodium을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05199324](https://clinicaltrials.gov/study/NCT05199324) | Early Oral Switch for Uncomplicated Gram-negative Bacteraemia | Phase 4 | Completed | 720 | Seoul National University Bandang Hospital · Samsung Medical Center | 2022-06-03 – 2026-07-23 |
| [NCT01265173](https://clinicaltrials.gov/study/NCT01265173) | Comparison of Efficacy of Cefotaxime, Ceftriaxone, and Ciprofloxacin for the Treatment of SBP in Patients With LC | Phase 4 | Completed | 261 | Korea University Ansan Hospital · Korea University Anam Hospital | 2007-04 – 2018-06 |
| [NCT01371838](https://clinicaltrials.gov/study/NCT01371838) | A Study to Evaluate the Efficacy and Safety of Intravenous Ceftaroline Versus Intravenous Ceftriaxone in the Treatment of Adult Hospitalised Patients… | Phase 3 | Completed | 848 | Research Site | 2011-12 – 2013-05 |
| [NCT00769171](https://clinicaltrials.gov/study/NCT00769171) | Dragon Study (the Safety and Efficacy for Treatment of Patients With Complicated Intra Abdominal Infections) | Phase 3 | Completed | 364 | Uijeongbu-si · Incheon · Seoul | 2005-10 – 2007-01 |
| [NCT02098486](https://clinicaltrials.gov/study/NCT02098486) | Comparisons of Intravenous Ceftriaxone With Intravenous Moxifloxacin in ERCP | Phase 2 | Completed | 86 | Sungkyunkwan University Kangbuk Samsung Hospital | 2014-03 – 2015-09 |
| [NCT00797108](https://clinicaltrials.gov/study/NCT00797108) | A Study Of Intravenous Sulopenem And Oral PF-03709270 In Community Acquired Pneumonia That Requires Hospitalization | Phase 2 | Completed | 35 | Asan Medical Center, Division of Infectious Diseases | 2009-01 – 2009-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 6건이 확인되었고 그중 6건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ceftriaxone_sodium-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198701382 | 트리악손주사500밀리그램,1그램(세프트리악손나트륨수화물) | Type l (Vial) : 흰색 또는 연한 노란색의 가루가 충진된 무색… | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198701382/EE) | 유효 |
| 199201088 | 보령세프트리악손주1그램(세프트리악손나트륨수화물) | 흰색～엷은 황색의 가루가 충진된 무색 바이알 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201088/EE) | 유효 |
| 199201089 | 보령세프트리악손주0.5그램(세프트리악손나트륨수화물) | 흰색～엷은 황색의 가루가 충진된 무색 바이알 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201089/EE) | 유효 |
| 199201589 | 한국유나이티드세프트리악손주1그램(수출명:CEFINforinjection1g,TECIFINforinjection1g,KupcefinforInj.1… | 흰색~엷은 황색의 결정성 가루가 충전된 무색투명한 바이알 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201589/EE) | 유효 |
| 199201617 | 한국유나이티드세프트리악손주500밀리그램(수출명:CEFINforinjection500mg,TECIFINforinjection500mg) | 흰색 ~ 엷은 황색의 결정성 가루가 충전된 바이알 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199201617/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

이 표는 일부만 제시한 것이며, 허가증은 최소 20건입니다.

<!-- review:begin kr-lf-20261225-ceftriaxone_sodium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ceftriaxone Sodium의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222862]세프트리악손나트륨수화물 | 18 |
| 주성분 (MFDS 원문) | [M020225]세프트리악손나트륨 | 2 |
| 업체 | 에이치케이이노엔(주) | 3 |
| 업체 | (주)보령 | 2 |
| 업체 | 한국유나이티드제약(주) | 2 |
| 업체 | 영진약품(주) | 2 |
| 업체 | 경동제약(주) | 2 |
| 업체 | 그 밖에 8종 | 9 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ceftriaxone_sodium-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
고아밀라제혈증을 직접 다룬 임상시험이나 문헌이 없고 기전적 근거도 부족합니다. 또한 Ceftriaxone이 담즙 슬러지를 유발해 췌장 효소를 상승시킬 수 있어 오히려 해로울 가능성이 있습니다.

**진행하려면 필요한 것:**
- 고아밀라제혈증에서 Ceftriaxone의 효과를 직접 평가한 임상 또는 전임상 근거
- 상세한 작용 기전(MOA) 데이터 확보
- 허가사항(첨부문서)의 경고·금기 정보 확인 및 안전성 검토
- 담도계 이상 및 췌장 효소 상승 위험에 대한 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 6건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

