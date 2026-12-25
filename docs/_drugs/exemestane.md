---
layout: default
title: Exemestane
parent: 모델 예측만 (L5)
nav_order: 335
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Exemestane: 예측 신규 적응증 항트롬빈 결핍증 2형 (antithrombin deficiency type 2) (근거 수준 L5). 기존 적응증: 항에스트로겐 치료에도 질병이 진전된 자연적 또는 인공적으로 폐경이 된 여성의 진행성 유방암…"
monitor_inn: "EXEMESTANE"
predicted_indications: ["antithrombin deficiency type 2", "amenorrhea (disease)", "factor 5 excess with spontaneous thrombosis", "heparin cofactor 2 deficiency", "thrombophilia", "migraine disorder", "migraine with brainstem aura"]
---

# Exemestane
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Exemestane: 유방암 치료제에서 항트롬빈 결핍증 2형으로 (예측)
{: .text-alpha }

## 한 문장 요약

Exemestane은 스테로이드성 비가역적 아로마타제 억제제로, 한국에서 허가된 단일제 성분입니다. TxGNN 모델은 **항트롬빈 결핍증 2형(antithrombin deficiency type 2)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 임상시험과 문헌은 **한 건도 없으며** 모델 예측만 존재합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 항에스트로겐 치료에도 질병이 진전된 자연적 또는 인공적으로 폐경이 된 여성의 진행성 유방암. 에스트로겐수용체 음성을 보이는 환자에 대해서는 유효성이 입증되지 않았다. 에스트로겐 수용체 양성인 폐경기 이후 여성의 조기 유방암의 보조 치료. 총 5년간의 보조 호르몬 치료기간중… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201801867/EE)) |
| 예측 신규 적응증 | 항트롬빈 결핍증 2형 (antithrombin deficiency type 2) |
| TxGNN 예측 점수 | 0.9983 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Exemestane 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “유방암 세포의 성장은 에스트로겐 의존적일 수 있다. 아로마타제는 폐경 전 및 폐경 후 여성 모두에서 안드로겐을 에스트로겐으로 전환하는 주요 효소이다. […] 엑스메스탄은 비가역적인 스테로이드성 아로마타제 불활성화제로, 천연 기질인 안드로스텐디온과 구조적으로 유사하다.” 영어 원문: "Breast cancer cell growth may be estrogen-dependent. Aromatase is the principal enzyme that converts androgens to estrogens both in pre- and postmenopausal women. […] Exemestane is an irreversible, steroidal aromatase inactivator, structurally related to the natural substrate androstenedione." ([DailyMed: Aromasin (exemestane) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cf066b7a-032a-416c-8d40-15ba581423e3), 버전 2025-12-24; 확인일 2026-11-19). 다만 일반적으로 알려진 바에 따르면 Exemestane은 에스트로겐 합성 효소인 아로마타제를 비가역적으로 억제하여 체내 에스트로겐 수치를 낮추는 약물입니다.

항트롬빈 결핍증 2형은 SERPINC1 유전자 결함으로 항트롬빈 단백질의 기능이 떨어지는 유전성 질환입니다. 에스트로겐 조절이 응고 인자에 전반적인 영향을 줄 수는 있으나, 유전적 항트롬빈 결함을 치료할 기전적 근거로 보기는 어렵습니다. 따라서 **뚜렷한 기전적 연결고리는 확인되지 않았으며**, 높은 점수(0.9983)는 계산상의 예측일 뿐입니다.

같은 방식으로 혈전 관련 질환(제5인자 과잉, 헤파린 보조인자 2 결핍, 혈전성향증)에서도 높은 점수가 나왔으나, 이 점수는 TxGNN 모델(딥러닝)이 산출한 것으로 관련 질환 간에 모델이 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아니므로 독립적인 신호로 해석하기 어렵습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

항트롬빈 결핍증 2형에 대한 관련 문헌은 없습니다. 참고로 2순위 예측 질환인 무월경(amenorrhea)에 대해 검색된 문헌은 다음과 같으며, 모두 유방암 환자의 난소 기능 억제·회복에 관한 간접 근거입니다(제목 기반 검토로 연구 유형은 잠정적입니다).

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [23108951](https://pubmed.ncbi.nlm.nih.gov/23108951/) | 2013 | Cohort | Ann Oncol | 항암화학요법 유발 무월경 유방암 환자가 타목시펜에서 exemestane으로 전환한 후 난소 기능 회복 빈도와 예측인자 |
| [26178334](https://pubmed.ncbi.nlm.nih.gov/26178334/) | 2015 | Review | Oncology (Williston Park) | 폐경 전 호르몬수용체 양성 조기 유방암에서 난소 억제의 역할 |
| [26951320](https://pubmed.ncbi.nlm.nih.gov/26951320/) | 2016 | Review | J Clin Oncol | 유방암 난소 억제 시 에스트라디올 모니터링의 필요성 |
| [31379370](https://pubmed.ncbi.nlm.nih.gov/31379370/) | 2019 | Review | Recenti Prog Med | 폐경 전 유방암 치료에서 LHRH 유사체의 현재 역할 |
| [28118723](https://pubmed.ncbi.nlm.nih.gov/28118723/) | 2016 | Review | Klin Onkol | 폐경 후 유방암 아로마타제 억제제 치료와 부작용 관리 |

무월경은 Exemestane의 약리 효과 및 이상반응 맥락에 가깝고, 에스트로겐을 낮추는 약이 무월경을 치료한다고 보기는 어렵습니다.

<!-- review:begin kr-lt-20261225-exemestane-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Exemestane을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05514054](https://clinicaltrials.gov/study/NCT05514054) | A Study of Imlunestrant Versus Standard Endocrine Therapy in Participants With Early Breast Cancer | Phase 3 | Active Not Recruiting | 8000 | Dongnam Institute of Radiological and Medical Sciences · Soon Chun Hyang University Cheonan Hospital · Chungbuk National University Hospital 외 18곳 | 2022-10-04 – 2032-03 |
| [NCT05952557](https://clinicaltrials.gov/study/NCT05952557) | An Adjuvant Endocrine-based Therapy Study of Camizestrant (AZD9833) in ER+/HER2- Early Breast Cancer (CAMBRIA-2) | Phase 3 | Active Not Recruiting | 5511 | Research Site | 2023-10-05 – 2037-05-06 |
| [NCT01272037](https://clinicaltrials.gov/study/NCT01272037) | Tamoxifen Citrate, Letrozole, Anastrozole, or Exemestane With or Without Chemotherapy in Treating Patients With Invasive RxPONDER Breast Cancer | Phase 3 | Active Not Recruiting | 5018 | National Cancer Center-Korea · Seoul National University Bundang Hospital · Asan Medical Center | 2011-02-28 – 2027-01-08 |
| [NCT06492616](https://clinicaltrials.gov/study/NCT06492616) | A Study of Elacestrant Versus Standard Endocrine Therapy in Women and Men With ER+,HER2-, Early Breast Cancer With High Risk of Recurrence | Phase 3 | Active Not Recruiting | 4556 | Chungbuk National University Hospital · CHA Bundang Medical Center, CHA University · Gachon University Gil Medical Center 외 13곳 | 2024-09-27 – 2032-10 |
| [NCT05774951](https://clinicaltrials.gov/study/NCT05774951) | A Study of Camizestrant in ER+/HER2- Early Breast Cancer After at Least 2 Years of Standard Adjuvant Endocrine Therapy | Phase 3 | Recruiting | 4300 | Research Site | 2023-03-31 – 2036-05-29 |
| [NCT05827081](https://clinicaltrials.gov/study/NCT05827081) | Phase IIIb Study of Ribociclib + ET in Early Breast Cancer | Phase 3 | Active Not Recruiting | 1466 | Novartis Investigative Site | 2024-02-28 – 2030-09-20 |
| [NCT04975308](https://clinicaltrials.gov/study/NCT04975308) | A Study of Imlunestrant, Investigator's Choice of Endocrine Therapy, and Imlunestrant Plus Abemaciclib in Participants With ER+, HER2- Advanced Breast… | Phase 3 | Active Not Recruiting | 874 | Soon Chun Hyang University Cheonan Hospital · Gachon University Gil Medical Center · Ajou University Hospital 외 9곳 | 2021-10-04 – 2027-08 |
| [NCT07174336](https://clinicaltrials.gov/study/NCT07174336) | A Study of Tersolisib (LY4064809/STX-478) With Other Anti-Cancer Treatments in Participants With Advanced Breast Cancer With a Genetic Change (PIK3CA) | Phase 3 | Recruiting | 800 | Soon Chun Hyang University Cheonan Hospital · Kyungpook National University Chilgok Hospital · Gangnam Severance Hospital, Yonsei University Health System 외 7곳 | 2025-12-22 – 2033-05 |
| [NCT06380751](https://clinicaltrials.gov/study/NCT06380751) | Saruparib (AZD5305) Plus Camizestrant or Plus Endocrine Therapy, Compared With CDK4/6 Inhibitor Plus Endocrine Therapy or Plus Camizestrant in HR-Posi… | Phase 3 | Recruiting | 788 | Research Site | 2024-08-01 – 2031-12-30 |
| [NCT00863655](https://clinicaltrials.gov/study/NCT00863655) | Everolimus in Combination With Exemestane in the Treatment of Postmenopausal Women With Estrogen Receptor Positive Locally Advanced or Metastatic Brea… | Phase 3 | Completed | 724 | Novartis Investigative Site | 2009-06-03 – 2014-12-04 |
| [NCT06016738](https://clinicaltrials.gov/study/NCT06016738) | OP-1250 (Palazestrant) vs. Standard of Care for the Treatment of ER+/HER2- Advanced Breast Cancer | Phase 3 | Active Not Recruiting | 510 | Clinical Trial Site | 2023-11-16 – 2028-02-29 |
| [NCT07062965](https://clinicaltrials.gov/study/NCT07062965) | A Study to Learn About the Study Medicine Called PF-07248144 in Combination With Fulvestrant in People With HR-positive, HER2-negative Advanced or Met… | Phase 3 | Recruiting | 400 | National Cancer Center · Seoul National University Bundang Hospital · Gangnam Severance Hospital, Yonsei University Health System 외 8곳 | 2025-08-05 – 2030-11-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 25건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-exemestane-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201801867 | 종근당엑스메스탄정25밀리그램(수출용) | 흰색 내지 미회백색인 원형의 당의정 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201801867/EE) | 유효 |
| 200808091 | 아로마신정25mg(엑스메스탄) | 회백색의 양면이 볼록한 원형 당의정 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200808091/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 호르몬 요법 (아로마타제 억제제). 기존 세포독성 화학요법제는 아님 |
| 골수억제 위험 | 낮음 (일반적인 세포독성 약물에 비해) |
| 구토 유발성 등급 | 저 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-exemestane-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Exemestane의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M089836]엑스메스탄 | 2 |
| 업체 | (주)종근당 | 1 |
| 업체 | 한국화이자제약(주) | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-exemestane-1 -->

## 안전성 고려사항

- **약물 상호작용**: 데이터 조회 결과 총 100건이 확인되었습니다. 이 중 등급이 확인된 주요 항목은 다음과 같습니다.
  - Dexamethasone (중등도)
  - Troglitazone (중등도)
  - 그 외 Pantoprazole, Morphine, Metformin, Omeprazole, Simvastatin, Ondansetron, Acetylsalicylic acid 등은 등급 미확인

경고 및 금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요. 참고로 아로마타제 억제제는 기능적 난소를 가진 여성에게 금기로 알려져 있고(문헌 근거), 극심한 에스트로겐 억제는 편두통 등 두통을 악화시킬 수 있습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
항트롬빈 결핍증 2형 예측은 점수만 높을 뿐 임상시험과 문헌이 없고 기전적 연결도 확인되지 않아 L5 수준입니다. 차순위 예측(무월경, 혈전성향증, 편두통 등)도 직접 근거가 없거나 간접 근거에 그쳐 현재로서는 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가증 원문에서 허가 적응증, 경고, 금기 확보 (현재 안전성 검토를 막는 핵심 공백)
- DrugBank 등에서 상세 작용 기전(MOA) 확보
- 항트롬빈 결핍증 및 혈전 관련 질환에 대한 전임상·기전 연구 또는 문헌의 별도 검색
- 순위가 높은 예측들이 서로 상관된 묶음인지 검증하고, 임상적으로 의미 있는 후보를 재선별

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Aromasin (exemestane) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cf066b7a-032a-416c-8d40-15ba581423e3) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

