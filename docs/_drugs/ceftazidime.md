---
layout: default
title: Ceftazidime
parent: 모델 예측만 (L5)
nav_order: 196
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "CEFTAZIDIME"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "epiglottitis", "blood group incompatibility", "Peptostreptococcus infectious disease"]
description: "Ceftazidime: 예측 신규 적응증 고아밀라제혈증 (hyperamylasemia) (근거 수준 L5). 기존 적응증: ○ 유효균종 메치실린감수성 황색포도구균, 메치실린감수성 표피포도구균, 소구균, 스트렙토콕쿠스…"
---

# Ceftazidime
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **6** 건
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

## Ceftazidime: 고아밀라제혈증 (hyperamylasemia)
{: .text-alpha }

## 한 문장 요약

Ceftazidime은 세균 세포벽 합성을 억제하는 세팔로스포린계 주사 항생제입니다.
TxGNN 모델은 **고아밀라제혈증(hyperamylasemia)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 임상시험과 문헌은 **각각 0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 유효균종 메치실린감수성 황색포도구균, 메치실린감수성 표피포도구균, 소구균, 스트렙토콕쿠스 피오게네스(그룹 A- 베타 용혈성), 스트렙토콕쿠스 아갈락티에(그룹B), 스트렙토콕쿠스 비리단스, 연쇄구균(장내구균 제외), 폐렴 연쇄구균, 슈도모나스(녹농균 등), 클레브시엘라(폐렴간균… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201202147/EE)) |
| 예측 신규 적응증 | 고아밀라제혈증 (hyperamylasemia) |
| TxGNN 예측 점수 | 0.9951 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 14건 / 전체 18건) |
| 허가증 수 | 18건 (유효 14건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ceftazidime 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “세프타지딤은 세균 세포벽 합성을 억제함으로써 작용하는 살균제이다. 세프타지딤은 그람음성 및 그람양성 세균의 일부 베타-락타마제(페니실리나제 및 세팔로스포리나제 모두)가 존재하는 상황에서도 활성을 가진다.” 영어 원문: "Ceftazidime is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Ceftazidime has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: ceftazidime prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=112c5457-8d71-49f5-b531-9761d7d38c93), 버전 2026-08-03; 확인일 2026-11-19). 알려진 정보에 따르면 ceftazidime은 세균 세포벽 합성을 억제하는 세팔로스포린계 항생제입니다.

고아밀라제혈증은 감염 질환이 아니라 혈중 아밀라제 수치가 올라간 검사 소견입니다. 항균 작용으로 이를 치료할 수 있다는 기전적 연결고리는 확인되지 않았습니다. 높은 예측 점수는 모델 내부의 연관성에서 나온 것으로, 임상적·문헌적 뒷받침이 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-ceftazidime-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ceftazidime을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01808092](https://clinicaltrials.gov/study/NCT01808092) | A Study Comparing Ceftazidime-Avibactam Versus Meropenem in Hospitalized Adults With Nosocomial Pneumonia | Phase 3 | Completed | 969 | Research Site | 2013-04 – 2016-01 |
| [NCT01599806](https://clinicaltrials.gov/study/NCT01599806) | Ceftazidime-Avibactam Compared With Doripenem Followed by Oral Therapy for Hospitalized Adults With Complicated UTIs (Urinary Tract Infections) | Phase 3 | Completed | 641 | Research Site | 2012-10 – 2014-08 |
| [NCT01595438](https://clinicaltrials.gov/study/NCT01595438) | Ceftazidime-Avibactam Compared With Doripenem Followed by Oral Therapy for Hospitalized Adults With Complicated UTIs (Urinary Tract Infections) | Phase 3 | Completed | 598 | Research Site | 2012-10 – 2014-08 |
| [NCT01726023](https://clinicaltrials.gov/study/NCT01726023) | Compare Ceftazidime-Avibactam + Metronidazole vs Meropenem for Hospitalized Adults With Complicated Intra-Abd Infections | Phase 3 | Completed | 486 | Research Site | 2013-01 – 2015-03 |
| [NCT01644643](https://clinicaltrials.gov/study/NCT01644643) | Ceftazidime-Avibactam for the Treatment of Infections Due to Ceftazidime Resistant Pathogens | Phase 3 | Completed | 345 | Research Site | 2013-01 – 2014-09 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ceftazidime-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201202147 | 딤제프주2그램(수출용) | 백색 또는 유백색의 가루가 든 주사제 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201202147/EE) | 유효 |

위 표는 허가 18건 중 1건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-ceftazidime-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ceftazidime의 자료에는 허가 18건이 있고, 그중 14건이 유효하며 4건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222861]세프타지딤수화물 | 8 |
| 주성분 (MFDS 원문) | [M245860]세프타지딤수화물·건조탄산나트륨\|[M222861]세프타지딤수화물 | 4 |
| 주성분 (MFDS 원문) | [M020304]세프타지딤 | 1 |
| 주성분 (MFDS 원문) | [M256365]세프타지딤수화물*건조탄산나트륨(수출용1)\|[M256366]세프타지딤수화물.건조탄산나트륨(수출용2)\|[M222861]세프타지딤수화물 | 1 |
| 업체 | (주)보령 | 3 |
| 업체 | 영진약품(주) | 2 |
| 업체 | (주)종근당 | 1 |
| 업체 | 신풍제약(주) | 1 |
| 업체 | 삼천당제약(주) | 1 |
| 업체 | 그 밖에 6종 | 6 |
| 제형 구성 | 단일제 | 9 |
| 제형 구성 | 복합제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 14건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ceftazidime-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 주요 항목은 다음과 같습니다.
  - 중등도: Amphotericin B(및 콜레스테릴 설페이트·지질 복합체·리포좀 제형), Kanamycin, Neomycin, Streptomycin, Picosulfuric acid
  - 등급 미상: Calcitriol, Pantoprazole, Doxycycline, Morphine, Metformin, Omeprazole, Sucralfate, Lansoprazole, Vancomycin, Atropine, Lactulose, Triamcinolone

허가사항의 경고 및 금기 정보는 허가 문서를 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
고아밀라제혈증에 대해 직접 연구한 임상시험이나 문헌이 없고, 항생제인 ceftazidime과 이 검사 소견 사이에 타당한 기전도 확인되지 않습니다. 예측 점수만으로는 진행 근거가 부족합니다.

**진행하려면 필요한 것:**
- 고아밀라제혈증과 ceftazidime의 연관성을 직접 다룬 임상 또는 전임상 연구
- 상세한 작용 기전(MOA) 데이터
- 허가사항의 경고·금기 정보 확보 (한국 허가 문서 PDF 확인)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: ceftazidime prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=112c5457-8d71-49f5-b531-9761d7d38c93) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 14건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

