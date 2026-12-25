---
layout: default
title: Metronidazole
parent: 모델 예측만 (L5)
nav_order: 513
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Metronidazole: 예측 신규 적응증 폐포자충증 (Pneumocystosis) (근거 수준 L5). 기존 적응증: 1. 유효균종 : 질트리콤나스, 이질아메바, 혐기성균 2. 적응증 : 1) 트리코모나스 증 : 트리코모나스…"
monitor_inn: "Metronidazole"
predicted_indications: ["pneumocystosis", "punctate epithelial keratoconjunctivitis", "ulcerative proctosigmoiditis", "nocardiosis", "postmenopausal atrophic vaginitis", "papillary conjunctivitis", "myiasis", "cap polyposis", "ulceration of vulva"]
---

# Metronidazole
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

## Metronidazole: 혐기성 세균·원충 감염에서 폐포자충증(Pneumocystosis)으로
{: .text-alpha }

## 한 문장 요약

Metronidazole은 혐기성 세균과 원충 감염 치료에 널리 쓰이는 니트로이미다졸계 항미생물제입니다. TxGNN 모델은 **폐포자충증(Pneumocystosis)**에 효과가 있을 수 있다고 예측했지만, 이를 직접 뒷받침하는 **임상시험은 0건**입니다. 검색된 **문헌 10편**도 대부분 일반 총설이나 증례이고, 폐포자충증에 대한 metronidazole의 효능을 보여주는 것은 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 유효균종 : 질트리콤나스, 이질아메바, 혐기성균 2. 적응증 : 1) 트리코모나스 증 : 트리코모나스 전립선 정관염, 요도염, 질염, 자궁내막염, 자궁경관염, 자궁경부미란 및 지알디아증, 빈센트씨 완상구립염 2) 아메바증 : 급성장아메바, 아메바성 간종양, 급성 아메바성이질 3)… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402170/EE)) |
| 예측 신규 적응증 | 폐포자충증 (Pneumocystosis) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 17건 / 전체 20건) |
| 허가증 수 | 20건 (유효 17건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Metronidazole 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “니트로이미다졸계 약물인 메트로니다졸은 혐기성 환경에서 대부분의 편성 혐기성균에 대해 항균 효과를 나타낸다. 메트로니다졸은 수동 확산에 의해 미생물 내로 들어가 감수성 혐기성 세균의 세포질에서 활성화되면 환원되는데, 이 과정에는 페레독신과 같은 세포 내 전자 전달 공여체와 메트로니다졸의 니트로기로의 전자 전달이 포함되며, 그 결과 수명이 짧은 니트로소 자유 라디칼이 형성된다.” 영어 원문: "Metronidazole, a nitroimidazole, exerts antibacterial effects in an anaerobic environment against most obligate anaerobes. Once metronidazole enters the organism by passive diffusion and activated in the cytoplasm of susceptible anaerobic bacteria, it is reduced; this process includes intra-cellular electron transport donors such as ferredoxin and transfer of an electron to the nitro group of the metronidazole leading to formation of a short-lived nitroso free radical." ([DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255), 버전 2026-11-02; 확인일 2026-11-19). 일반적으로 metronidazole은 혐기성 세균과 원충 내부에서 니트로기가 환원되어 활성화되고, 이 활성 대사체가 DNA를 손상시키는 방식으로 작용합니다.

이 기전은 폐포자충증에는 맞지 않습니다. Pneumocystis는 진균이어서 metronidazole이 의존하는 니트로환원효소 활성화 경로가 없습니다. 표준 치료제는 trimethoprim-sulfamethoxazole입니다. 따라서 0.9999라는 높은 예측 점수는 TxGNN 모델(딥러닝)이 산출한 값이며, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다. 기전상 타당성은 낮다고 판단합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [1545596](https://pubmed.ncbi.nlm.nih.gov/1545596/) | 1992 | Review | Mayo Clin Proc | 항기생충제 전반 총설. Metronidazole의 폐포자충증 효능 근거 없음 |
| [7355683](https://pubmed.ncbi.nlm.nih.gov/7355683/) | 1980 | Review | Am Fam Physician | Metronidazole은 아메바증·트리코모나스증에, 폐포자충 폐렴에는 TMP-SMX를 권고 |
| [1782741](https://pubmed.ncbi.nlm.nih.gov/1782741/) | 1991 | Review | Clin Pharmacokinet | 항원충 치료의 약동학적 근거 총설. 직접적 근거 없음 |
| [2996829](https://pubmed.ncbi.nlm.nih.gov/2996829/) | 1985 | Review | Clin Pharm | AIDS 감염 합병증 치료 총설. 폐포자충 폐렴이 가장 흔한 합병증으로 다뤄짐 |
| [26518395](https://pubmed.ncbi.nlm.nih.gov/26518395/) | 2015 | Review | Top Antivir Med | HIV 관련 기회감염의 현황 개괄. Metronidazole 효능 언급 없음 |
| [6771863](https://pubmed.ncbi.nlm.nih.gov/6771863/) | 1980 | Review | Rev Infect Dis | 항균제 예방 투여 임상시험 비평. 폐포자충증과 무관 |
| [6282154](https://pubmed.ncbi.nlm.nih.gov/6282154/) | 1982 | 증례보고 | Am Rev Respir Dis | 건강한 성인의 폐포자충·CMV 폐렴. 이전에 설사로 metronidazole을 복용했을 뿐 치료 효과와 무관 |
| [2338506](https://pubmed.ncbi.nlm.nih.gov/2338506/) | 1990 | 증례보고 | Kansenshogaku Zasshi | AIDS 환자 2례. 아메바성 이질에 metronidazole을 썼고, 폐포자충 폐렴은 별개 합병증 |
| [16496064](https://pubmed.ncbi.nlm.nih.gov/16496064/) | 2005 | 증례보고 | J Formos Med Assoc | AIDS 환자의 CMV·아메바성 대장염에 의한 천공. 폐포자충증 근거 아님 |
| [42178576](https://pubmed.ncbi.nlm.nih.gov/42178576/) | 2026 | 증례보고 | J Med Case Rep | 사코이드증에서 첫 증상으로 나타난 소뇌 농양. 폐포자충증 근거 아님 |

<!-- review:begin kr-lt-20261225-metronidazole-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Metronidazole을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01792700](https://clinicaltrials.gov/study/NCT01792700) | Long-term Follow up Helicobacter Pylori Reinfection Rate After Second-Line Treatment: Bismuth-Containing Quadruple Therapy Versus Moxifloxacin-Based T… | Phase 4 | Completed | 648 | Seoul National University Bundang Hospital | 2003-01 – 2010-12 |
| [NCT01922765](https://clinicaltrials.gov/study/NCT01922765) | Concomitant Therapy of H. Pylori | Phase 4 | Unknown | 540 | Yeouido St. Mary's Hospital | 2013-08 – 2014-02 |
| [NCT03130452](https://clinicaltrials.gov/study/NCT03130452) | Helicobacter Pylori Eradication Study | Phase 4 | Completed | 423 | Inje University Busan Paik hosipital | 2016-12-17 – 2019-05-31 |
| [NCT01887249](https://clinicaltrials.gov/study/NCT01887249) | 15-day Sequential Therapy for Helicobacter Pylori Infection in Korea | Phase 4 | Completed | 287 | Seoul National University Bundang Hospital | 2010-05 – 2013-07 |
| [NCT00841854](https://clinicaltrials.gov/study/NCT00841854) | Comparison of 7-day and 14-day Bismuth Based Quadruple Therapy for Secondary Helicobacter Pylori Eradication | Phase 4 | Completed | 199 | Asan Medical Center | 2008-06 – 2010-11 |
| [NCT01445678](https://clinicaltrials.gov/study/NCT01445678) | Study Comparing the Safety and Efficacy of Intravenous CXA-201 and Intravenous Meropenem in Complicated Intraabdominal Infections | Phase 3 | Completed | 494 | Wŏnju · Incheon · Suwon 외 1곳 | 2011-12-23 – 2013-10-15 |
| [NCT01726023](https://clinicaltrials.gov/study/NCT01726023) | Compare Ceftazidime-Avibactam + Metronidazole vs Meropenem for Hospitalized Adults With Complicated Intra-Abd Infections | Phase 3 | Completed | 486 | Research Site | 2013-01 – 2015-03 |
| [NCT00453349](https://clinicaltrials.gov/study/NCT00453349) | A Trial Comparing Moxifloxacin Versus Levofloxacin Plus Metronidazole In Uncomplicated Pelvic Inflammatory Disease | Phase 3 | Completed | 460 | Seoul | 2007-01 – 2008-05 |
| [NCT00769171](https://clinicaltrials.gov/study/NCT00769171) | Dragon Study (the Safety and Efficacy for Treatment of Patients With Complicated Intra Abdominal Infections) | Phase 3 | Completed | 364 | Uijeongbu-si · Incheon · Seoul | 2005-10 – 2007-01 |
| [NCT01644643](https://clinicaltrials.gov/study/NCT01644643) | Ceftazidime-Avibactam for the Treatment of Infections Due to Ceftazidime Resistant Pathogens | Phase 3 | Completed | 345 | Research Site | 2013-01 – 2014-09 |
| [NCT00425113](https://clinicaltrials.gov/study/NCT00425113) | Metronidazole for Pulmonary Tuberculosis (South Korea) | Phase 2 | Completed | 35 | National Masan Tuberculosis Hospital · Yonsei University College of Medicine | 2006-12 – 2013-02 |
| [NCT02373280](https://clinicaltrials.gov/study/NCT02373280) | The Efficacy of the 7 Days Tailored Therapy as the 1st Eradication of H. Pylori Infection | N/A | Recruiting | 600 | Seoul National University Bundang Hospital | 2014-08 – 2027-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 16건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-metronidazole-1 -->

## 한국 시판 정보

한국 허가 자료의 제품 중 다수는 수출용입니다(허가 건수와 상태는 빠른 개요와 아래 표 참조). 허가 적응증 본문은 허가사항 PDF 링크로만 제공되어 요약하지 못했습니다. 주요 5건은 다음과 같습니다.

<!-- review:begin kr-lic-20261201s-metronidazole-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “한국에는 17건의 유효 허가가 있으며, 이 중 다수는 수출용입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-metronidazole-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 196500004 | 후라시닐정(메트로니다졸) | 흰색의 원형정제 | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196500004/EE) | 유효 |
| 199500289 | 메트리날주(메트로니다졸제제) | 무색-미황색의 투명한 액을 무색투명한 유리 또는 플라스틱 용기에 충진한… | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199500289/EE) | 유효 |
| 199900910 | 후라니졸주(메트로니다졸) | 무색투명한 유리용기 또는 폴리프로필렌 용기에 든 무색내지 미황색의 투명한… | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199900910/EE) | 유효 |
| 198400094 | 트리젤주(메트로니다졸) | 무색 투명한 유리용기 또는 폴리프로필렌 용기에 든 무색 내지 미황색의 투… | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400094/EE) | 유효 |
| 199902024 | 메로겔(메트로니다졸) | 무색 또는 담황색의 투명한 질용 겔제 | (주)비씨월드제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199902024/EE) | 유효 |

위 표는 허가 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-metronidazole-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Metronidazole의 자료에는 허가 20건이 있고, 그중 17건이 유효하며 3건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040170]메트로니다졸 | 16 |
| 주성분 (MFDS 원문) | [M020072]스피라마이신\|[M040170]메트로니다졸 | 1 |
| 업체 | 초당약품공업(주) | 2 |
| 업체 | 한국코러스(주) | 2 |
| 업체 | 알파제약(주) | 1 |
| 업체 | 신풍제약(주) | 1 |
| 업체 | (주)동구바이오제약 | 1 |
| 업체 | 그 밖에 10종 | 10 |
| 제형 구성 | 단일제 | 16 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 17건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-metronidazole-1 -->

## 안전성 고려사항

허가사항 기반의 경고·금기 정보는 이번 데이터에 포함되지 않았으므로 허가사항을 참조하세요. 참고용 정보는 다음과 같습니다.

- **지식 그래프 기반 금기 관련 질환** (허가 문구가 아니라 TxGNN 지식 그래프의 약물-질환 연결 정보): 간부전·간질환, 간질, 신장질환, 혈액질환(호중구감소증, 무과립구증, 백혈구감소증, 혈액응고질환), 말초신경병증·말초신경계 질환, 뇌질환, 시신경 질환, 울혈성 심부전, 당뇨병·당뇨병성 케톤산증, 통풍, 담낭질환, 물질 남용·의존, 피부염, 비감염성 수막염 등
- **약물 상호작용**: 조회된 100건 중 상위 20건을 확인했습니다.
  - **Major**: Ethanol (알코올)
  - **Moderate**: Paclitaxel, Adalimumab, Trastuzumab emtansine, Ethinylestradiol, Estradiol, Butalbital, Amiodarone, Celecoxib, Amobarbital, Loperamide
  - 나머지는 Minor 등급입니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
폐포자충증에 대한 근거는 모델 예측뿐입니다. 임상시험이 없고 문헌도 효능을 보여주지 못합니다. 또한 Pneumocystis는 진균이어서 metronidazole의 작용 기전이 적용되지 않으며, 표준 치료제(TMP-SMX)가 이미 확립되어 있습니다.

**진행하려면 필요한 것:**
- 작용 기전 데이터 확보와 Pneumocystis에 대한 in vitro 활성 등 전임상 근거
- 허가사항 PDF 파싱을 통한 경고·금기·적응증 본문 확인 (현재 안전성 심사 불가)
- 이 데이터셋의 다른 예측 중 재검토 가치가 있는 후보: **모세포(cap) 폴립증**은 증례 보고와 항염증 기전 가설이 있어 가장 생물학적으로 그럴듯하며, 근거 수준은 L4(Research Question)입니다. 다만 희귀질환이고 대조 시험 자료는 없습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255) |
| 2026-12-01 | „17건의 유효 허가“ → 다수가 수출용 + 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 17건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

