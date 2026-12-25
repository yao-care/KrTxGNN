---
layout: default
title: Lurbinectedin
parent: 모델 예측만 (L5)
nav_order: 487
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Lurbinectedin: 예측 신규 적응증 다발성 내분비 종양 (multiple endocrine neoplasia) (근거 수준 L5). 기존 적응증: 1) 1차 백금기반 화학요법에 실패한 전이성 소세포폐암 이 약의 효능효과는 반응율과 반응기간에 근거했으며…"
monitor_inn: "Lurbinectedin"
predicted_indications: ["multiple endocrine neoplasia", "HIV infectious disease", "rheumatoid arthritis", "amyotrophic lateral sclerosis", "cytomegalovirus infection", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "infectious bovine rhinotracheitis", "malignant catarrh", "Mills syndrome"]
---

# Lurbinectedin
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **10** 건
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

## Lurbinectedin: 소세포폐암에서 다발성 내분비 종양으로
{: .text-alpha }

## 한 문장 요약

Lurbinectedin은 항종양 목적으로 사용되는 약물로, 한국 허가 자료의 제품은 단일 성분 주사제 젭젤카주(주식회사 보령)입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **다발성 내분비 종양(multiple endocrine neoplasia)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 지지하는 **임상시험과 문헌은 각각 0건**입니다.

<!-- review:begin kr-lic-20261201s-lurbinectedin-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Lurbinectedin은 한국에서 젭젤카주(주식회사 보령)로 허가된 단일 성분 주사제로, 항종양 목적으로 사용되는 약물입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-lurbinectedin-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1) 1차 백금기반 화학요법에 실패한 전이성 소세포폐암 이 약의 효능효과는 반응율과 반응기간에 근거했으며 생존기간을 입증한 자료는 없다. 2) 아테졸리주맙, 카보플라틴 및 에토포시드로 구성된 1차 유도치료 후 질병이 진행되지 않은 확장병기 소세포폐암 성인 환자의 유지치료로서… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203642/EE)) |
| 예측 신규 적응증 | 다발성 내분비 종양 (multiple endocrine neoplasia) |
| TxGNN 예측 점수 | 0.9944 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Lurbinectedin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Lurbinectedin은 DNA의 부구(minor groove)에 있는 구아닌 잔기에 결합하여 부가물을 형성하고, 그 결과 DNA 나선이 주구(major groove) 쪽으로 휘어지게 하는 알킬화 약물이다. 부가물 형성은 일부 전사 인자를 포함한 DNA 결합 단백질의 후속 활성 및 DNA 복구 경로에 영향을 미칠 수 있는 일련의 연쇄 반응을 유발하여, 세포 주기의 교란 및 궁극적인 세포 사멸을 초래한다.” 영어 원문: "Lurbinectedin is an alkylating drug that binds guanine residues in the minor groove of DNA, forming adducts and resulting in a bending of the DNA helix towards the major groove. Adduct formation triggers a cascade of events that can affect the subsequent activity of DNA binding proteins, including some transcription factors, and DNA repair pathways, resulting in perturbation of the cell cycle and eventual cell death." ([DailyMed: Zepzelca (lurbinectedin) prescribing information, Jazz Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=632bb50c-3bcb-4c85-9056-fc33410550ae), 버전 2026-09-30; 확인일 2026-11-19). 일반적으로 알려진 정보에 따르면, Lurbinectedin은 DNA minor groove에 결합하여 발암성 전사를 억제하는 항종양제이며, 재발성 소세포폐암(신경내분비 악성종양)에 승인된 약물입니다. 이 설명은 제공된 데이터가 아니라 일반 지식에 근거한 것입니다.

신경내분비 종양이라는 공통점 때문에 다발성 내분비 종양(MEN)과의 이론적 연관성은 생각해 볼 수 있습니다. 그러나 MEN은 MEN1, RET 등 유전자 변이에 의한 유전성 종양 증후군이며, 이번 예측 점수는 TxGNN 모델(딥러닝)이 산출한 것으로 관련 질환 간에 모델이 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아니며, 임상적·문헌적 뒷받침도 없습니다.

참고로 TxGNN 상위 예측에는 HIV 감염, 류마티스 관절염, 근위축성 측삭경화증, 거대세포바이러스 감염 등 기전적 근거가 약한 질환과 수의학 질환이 다수 포함되어 있습니다. 이 점수는 TxGNN 모델(딥러닝)이 산출한 것으로 관련 질환 간에 모델이 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아니므로, 해석에 주의가 필요합니다.

<!-- review:begin kr-lt-20261225-lurbinectedin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Lurbinectedin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05153239](https://clinicaltrials.gov/study/NCT05153239) | Clinical Trial of Lurbinectedin as Single-agent or in Combination With Irinotecan Versus Topotecan or Irinotecan in Patients With Relapsed Small-cell… | Phase 3 | Completed | 705 | Chungbuk National University Hospital · CHA Bundang Medical Center, CHA University · The Catholic University of Korea, St.Vincents Hospital 외 6곳 | 2022-07-22 – 2026-04-10 |
| [NCT06801834](https://clinicaltrials.gov/study/NCT06801834) | Study of Sacituzumab Govitecan Versus Standard of Care in Participants With Previously Treated Extensive Stage Small Cell Lung Cancer | Phase 3 | Recruiting | 695 | Samsung Changwon Hospital · Chonnam National University Hwasun Hospital · Korea University Anam Hospital 외 9곳 | 2025-04-04 – 2029-10 |
| [NCT05091567](https://clinicaltrials.gov/study/NCT05091567) | A Phase III, Open-Label Study of Maintenance Lurbinectedin in Combination With Atezolizumab Compared With Atezolizumab in Participants With Extensive-… | Phase 3 | Active Not Recruiting | 660 | Chungbuk National University Hospital · Chilgok Kyungpook National University Medical Center · Samsung Changwon Hospital 외 5곳 | 2021-11-18 – 2028-02-28 |
| [NCT07625644](https://clinicaltrials.gov/study/NCT07625644) | BL-M14D1 Plus Atezolizumab vs Standard of Care in First-Line Extensive-Stage Small Cell Lung Cancer (BrenDeLL-Lung01) | Phase 3 | Recruiting | 550 | National Cancer Center · Cha University Bundang Medical Center · Chonnam National University Hwasun Hospital 외 4곳 | 2026-08-04 – 2031-06 |
| [NCT06203210](https://clinicaltrials.gov/study/NCT06203210) | A Study of Ifinatamab Deruxtecan Versus Treatment of Physician's Choice in Subjects With Relapsed Small Cell Lung Cancer | Phase 3 | Recruiting | 540 | Chungbuk National University Hospital · Kyungpook National University Chilgok Hospital · Seoul National University Bundang Hospital 외 6곳 | 2024-05-21 – 2029-12-01 |
| [NCT05740566](https://clinicaltrials.gov/study/NCT05740566) | Study Comparing Tarlatamab With Standard of Care Chemotherapy in Relapsed Small Cell Lung Cancer | Phase 3 | Active Not Recruiting | 509 | Chungbuk National University Hospital · National Cancer Center · Gachon University Gil Hospital 외 7곳 | 2023-05-31 – 2028-11-30 |
| [NCT07155174](https://clinicaltrials.gov/study/NCT07155174) | A Study to Evaluate the Optimal Dose, Adverse Events and Change in Disease Activity of Intravenous ABBV-706 in Combination With Atezolizumab Versus St… | Phase 2 | Recruiting | 180 | National Cancer Center /ID# 277434 · Chungbuk National University Hospital /ID# 277429 · Seoul National University Hospital /ID# 277271 외 3곳 | 2025-11-25 – 2031-09 |
| [NCT07640932](https://clinicaltrials.gov/study/NCT07640932) | Lurbinectedin Plus Paclitaxel Versus Paclitaxel in Patients With Previously Treated Small Cell Lung Cancer | Phase 2 | Recruiting | 69 | Yonsei University Health System, Severance Hospital | 2026-11 – 2029-02 |
| [NCT07121478](https://clinicaltrials.gov/study/NCT07121478) | Patients With High-grade Pancreatic Neuroendocrine Tumors | Phase 2 | Enrolling By Invitation | 46 | National Cancer Center | 2025-09-23 – 2029-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 9건이 확인되었고 그중 9건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-lurbinectedin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202203642 | 젭젤카주(러비넥테딘) | 흰색 내지 거의 흰색 가루가 무색투명한 유리 바이알에 들어있는 쓸 때 녹… | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203642/EE) | 유효 |

<!-- licenses:end -->

제조사는 (주)보령입니다.

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 계열 항종양제 (DNA 결합, 전사 억제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 (예측 근거 자료에서 골수억제와 간독성 우려가 언급됨) |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 (일반적으로 CBC, 간기능 모니터링 고려) |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-lurbinectedin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Lurbinectedin의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M283057]러비넥테딘 | 1 |
| 업체 | (주)보령 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-lurbinectedin-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 이번 보고서에 수집되지 않았습니다. 안전성 정보는 허가사항을 참조하세요.

**약물 상호작용**: 약물 상호작용 조회에서 총 100건이 확인되었으며, 일부 주요(Major) 항목은 다음과 같습니다.
- **Major**: Aprepitant, Dexamethasone, Clarithromycin, Cobicistat, Deferiprone, Samarium (153Sm) lexidronam, Lumacaftor
- **Moderate**: Cimetidine, Naltrexone, Clotrimazole, Glycerol phenylbutyrate, Metreleptin, Troglitazone, Deferasirox, Palifermin, Strontium chloride Sr-89, Ticagrelor, Ivacaftor, Mercaptopurine
- **Minor**: Levofloxacin

항구토제로 흔히 쓰이는 Aprepitant와 Dexamethasone이 Major 상호작용으로 확인되므로, 병용 시 주의가 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
다발성 내분비 종양에 대한 임상시험과 문헌이 없고 TxGNN 모델 예측만 있어 근거 수준이 L5입니다. 작용 기전과 허가 안전성 정보도 확보되지 않아 진행을 판단하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항 문서(첨부문서)에서 경고, 금기, 허가 적응증 확인
- DrugBank 등에서 상세 작용 기전(MOA) 데이터 확보
- MEN(MEN1, RET 관련 신경내분비 종양)에 대한 전임상 또는 임상 근거 탐색
- 세포독성 약물로서의 골수억제·간독성 위험 대비 이익 평가
- 주요 병용약물(Aprepitant, Dexamethasone 등)과의 상호작용 관리 계획

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Zepzelca (lurbinectedin) prescribing information, Jazz Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=632bb50c-3bcb-4c85-9056-fc33410550ae) |
| 2026-12-01 | „허가된 단일 성분 주사제“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 9건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

