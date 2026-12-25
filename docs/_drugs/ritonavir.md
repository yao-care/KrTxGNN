---
layout: default
title: Ritonavir
parent: 모델 예측만 (L5)
nav_order: 660
evidence_level: L5
indication_count: 3
monitor_inn: "RITONAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Ritonavir: 예측 신규 적응증 고양이 후천성 면역결핍 증후군 (근거 수준 L5). 기존 적응증: HIV-1 감염 환자 치료를 위한 프로테아제 억제제와의 병용요법"
---

# Ritonavir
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

## Ritonavir: HIV 감염에서 고양이 후천성 면역결핍 증후군으로
{: .text-alpha }

## 한 문장 요약

Ritonavir는 HIV-1 단백분해효소 억제제로 알려진 약물이며, 한국에는 단일 성분 제제로 허가되어 있습니다. TxGNN 모델은 **고양이 후천성 면역결핍 증후군(feline acquired immunodeficiency syndrome)**에 효과가 있을 수 있다고 예측하지만, 이 질환에 대한 임상시험과 문헌은 **0건**입니다. 이 예측은 모델 예측 수준(L5)에 머무르며, 수의학 적응증이라 인체 약물 재창출 범위 밖입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | HIV-1 감염 환자 치료를 위한 프로테아제 억제제와의 병용요법 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201106064/EE)) |
| 예측 신규 적응증 | 고양이 후천성 면역결핍 증후군 |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 3건) |
| 허가증 수 | 3건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ritonavir 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “리토나비르는 항레트로바이러스제이다. […] 리토나비르는 HIV-1 프로테아제의 펩티드 모방 억제제이다. HIV 프로테아제가 억제되면 이 효소가 Gag-Pol 다단백질 전구체를 처리할 수 없게 되어 감염성이 없는 미성숙 HIV 입자가 생성된다.” 영어 원문: "Ritonavir is an antiretroviral drug. […] Ritonavir is a peptidomimetic inhibitor of the HIV-1 protease. Inhibition of HIV protease renders the enzyme incapable of processing the Gag-Pol polyprotein precursor which leads to production of non-infectious immature HIV particles." ([DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3), 버전 2026-07-23; 확인일 2026-11-19). 다만 일반적으로 ritonavir는 HIV-1 단백분해효소 억제제로 알려져 있으며, 고양이 면역결핍 바이러스(FIV)도 구조적으로 관련된 단백분해효소를 가지고 있어 기전상 연관성을 생각해 볼 수 있습니다.

그러나 FIV 단백분해효소는 HIV-1과 기질 특이성 및 억제제 감수성이 다르며, HIV 단백분해효소 억제제에 대한 FIV의 감수성 저하가 보고된 바 있습니다. 0.9992의 TxGNN 점수는 모델 예측일 뿐 실제 연구로 뒷받침되지 않습니다. 또한 이 질환은 동물(수의학) 적응증입니다.

참고로 같은 점수대에서 다음 후보도 예측되었습니다.
- **시미안 면역결핍 바이러스 감염(SIV)**: 마카크 원숭이 전임상 연구와 시험관 감수성 연구 문헌이 있으나, SIV는 HIV의 동물 모델이어서 새로운 인체 적응증이라기보다 연구 도구로서의 가치가 큽니다. (예: PMID 12709355는 SIV가 ritonavir 등 단백분해효소 억제제에 의해 억제됨을 보고했습니다.)
- **운동실조 보행·언어 소실·피질 백질 감소를 동반한 신경발달장애**: 단백분해효소 억제와의 기전적 연관성이 확인되지 않아 모델 산물일 가능성이 높습니다.

<!-- review:begin kr-lt-20261225-ritonavir-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ritonavir을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04960202](https://clinicaltrials.gov/study/NCT04960202) | EPIC-HR: Study of Oral PF-07321332/Ritonavir Compared With Placebo in Nonhospitalized High Risk Adults With COVID-19 | Phase 2/3 | Completed | 2091 | Kyungpook National University Chilgok Hospital · Incheon Medical Center · Chonnam National University Bitgoeul Hospital 외 1곳 | 2021-07-16 – 2022-04-25 |
| [NCT05011513](https://clinicaltrials.gov/study/NCT05011513) | Evaluation of Protease Inhibition for COVID-19 in Standard-Risk Patients (EPIC-SR). | Phase 2/3 | Terminated | 1440 | Chonnam National University Bitgoeul Hospital · Boramae Medical Center · SMG-SNU Boramae Medical Center | 2021-08-25 – 2022-07-25 |
| [NCT05150691](https://clinicaltrials.gov/study/NCT05150691) | A Phase 1/2a Study of DB-1303/BNT323 in Advanced/Metastatic Solid Tumors | Phase 1/2 | Recruiting | 796 | Seoul National University Bundang Hospital · Samsung Medical Center · National Cancer Center 외 2곳 | 2022-01-31 – 2027-10 |
| [NCT04307693](https://clinicaltrials.gov/study/NCT04307693) | Comparison of Lopinavir/Ritonavir or Hydroxychloroquine in Patients With Mild Coronavirus Disease (COVID-19) | Phase 2 | Terminated | 65 | Asan Medical Center, University of Ulsan College of Medicine | 2020-03-11 – 2020-04-30 |
| [NCT01749150](https://clinicaltrials.gov/study/NCT01749150) | A Study of Ritonavir-Boosted Danoprevir in Combination With Pegasys (Peginterferon Alfa-2a) and Copegus (Ribavirin) in Patients of Asian Origin With C… | Phase 2 | Completed | 61 | Busan · Seoul | 2013-04 – 2015-02 |
| [NCT03383692](https://clinicaltrials.gov/study/NCT03383692) | Study of DS-8201a for Participants With Advanced Solid Malignant Tumors | Phase 1 | Completed | 40 | Seoul National University Hospital · Samsung Medical Center | 2018-01-12 – 2023-09-11 |
| [NCT01368783](https://clinicaltrials.gov/study/NCT01368783) | Two Clinical Trials to Evaluate Pharmacokinetics of Unboosted and Boosted Atazanavir Used Alone or Co-administered With Tenofovir DF in Healthy Korean… | Phase 1 | Unknown | 32 | Asan Medical Center | 2011-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 7건이 확인되었고 그중 7건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ritonavir-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201106064 | 노비르정(리토나비르) | 흰색의 장방형 필름코팅정 | 한국애브비(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201106064/EE) | 유효 |

위 표는 허가 3건 중 1건입니다.

<!-- licenses:end -->

허가 정보에는 단일 성분 제제(노비르정, 한국애브비) 외에 리토나비르 복합제(팍스로비드정, 칼레트라정)도 있습니다. 허가 건수와 상태는 빠른 개요와 위 표에 있습니다.

<!-- review:begin kr-lic-20261124-ritonavir-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “허가 정보는 단일 성분 제제 1건(한국애브비)이며, 시판 여부(취소 상태)는 확인되지 않았습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 이 약의 허가에는 단일제 노비르정 외에 복합제 팍스로비드정(니르마트렐비르, 리토나비르)과 칼레트라정이 있고, 허가 상태(취소/취하 여부)도 자료에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124-ritonavir-1 -->

<!-- review:begin kr-lf-20261225-ritonavir-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ritonavir의 자료에는 허가 3건이 있고, 그중 2건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M259362]리토나비르 | 1 |
| 주성분 (MFDS 원문) | [M281904]니르마트렐비르\|[M259362]리토나비르 | 1 |
| 업체 | 한국애브비(주) | 1 |
| 업체 | 한국화이자제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ritonavir-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 이번에 수집된 자료에 없으므로 허가사항을 참조하세요.

**지식그래프에 기록된 금기 관계** (허가 문서가 아닌 TxGNN 지식그래프 기반):
- 심장·전도계: QT 연장 증후군, 가족성 QT 연장 증후군, torsades de pointes, 급성 심정지, 심장 전도 질환, 방실 차단, 심근 허혈, 관상동맥 질환, 심근병증
- 간·담도·췌장: 췌장염, 간 질환, 간경변, 담낭 질환, 고빌리루빈혈증, 길버트 증후군, 만성 B형 간염
- 대사: 고혈당, 당뇨병, 당뇨병성 케톤산증, 고중성지방혈증, 고지혈증, 통풍, 칼륨 결핍
- 기타: 혈우병

**약물 상호작용** (DDInter 기준, 총 100건 중 일부):
- 주요(Major): Loperamide, Triamcinolone, Budesonide
- 중등도(Moderate): Acarbose, Hydrocortisone, Metformin, Alosetron, Bupropion, Aprepitant, Dexamethasone, Clarithromycin, Metronidazole 등

## 결론 및 다음 단계

**결정: Hold**

**사유:**
고양이 후천성 면역결핍 증후군에 대한 임상시험과 문헌이 전혀 없고 점수는 모델 예측에 불과합니다. 또한 수의학 적응증이어서 인체 약물 재창출 범위를 벗어나며, FIV 단백분해효소의 감수성 차이도 우려됩니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증) 확보: 식약처(MFDS) 허가 PDF를 내려받아 분석
- 작용 기전(MOA) 데이터 보충: DrugBank 조회
- FIV 단백분해효소에 대한 ritonavir의 시험관/동물 효능 자료
- 인체 재창출이 목적이라면 인체 질환 중심의 후보 재선정 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3) |
| 2026-11-24 | 허가 구성: “단일 성분 제제 1건, 시판 여부 미확인” → 단일제(노비르정)와 복합제(팍스로비드정, 칼레트라정) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 7건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

