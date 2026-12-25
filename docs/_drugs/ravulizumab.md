---
layout: default
title: Ravulizumab
parent: 모델 예측만 (L5)
nav_order: 646
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Ravulizumab: 예측 신규 적응증 G6PC3 결핍에 의한 상염색체 열성 중증 선천성 호중구감소증 (autosomal recessive severe congen… (근거 수준 L5). 기존 적응증: 허가 적응증 본문은 링크로만 제공되어 구체적인 질환명을 확인할 수 없습니다"
monitor_inn: "Ravulizumab"
predicted_indications: ["autosomal recessive severe congenital neutropenia due to G6PC3 deficiency", "cyclic hematopoiesis", "primary hyperoxaluria", "severe congenital neutropenia", "autosomal recessive severe congenital neutropenia due to CXCR2 deficiency", "primary immunodeficiency syndrome due to p14 deficiency", "pseudo-von Willebrand disease", "X-linked severe congenital neutropenia", "primary release disorder of platelets", "megaloblastic anemia (disease)"]
---

# Ravulizumab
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

## Ravulizumab: G6PC3 결핍에 의한 상염색체 열성 중증 선천성 호중구감소증 후보
{: .text-alpha }

## 한 문장 요약

Ravulizumab은 장기 지속형 C5 보체 억제제로, 한국 허가 자료의 제품명은 울토미리스주입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **G6PC3 결핍에 의한 상염색체 열성 중증 선천성 호중구감소증**에 효과가 있을 수 있다고 예측하지만, 이를 지지하는 **임상시험은 0건**, **문헌도 0편**입니다.
따라서 이 예측은 모델 점수에만 근거한 가설 단계입니다.

<!-- review:begin kr-lic-20261201s-ravulizumab-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Ravulizumab은 장기 지속형 C5 보체 억제제로, 한국에서 울토미리스주라는 이름으로 허가되어 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-ravulizumab-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 허가 적응증 본문은 링크로만 제공되어 구체적인 질환명을 확인할 수 없습니다. |
| 예측 신규 적응증 | G6PC3 결핍에 의한 상염색체 열성 중증 선천성 호중구감소증 (autosomal recessive severe congenital neutropenia due to G6PC3 deficiency) |
| TxGNN 예측 점수 | 0.9996 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 2건) |
| 허가증 수 | 2건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ravulizumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “라불리주맙-cwvz는 보체 단백질 C5에 높은 친화도로 특이적으로 결합하여 C5가 C5a(전염증성 아나필라톡신) 및 C5b(막공격복합체[MAC 또는 C5b-9]의 개시 소단위)로 절단되는 것을 억제함으로써 MAC 형성을 방지하는 말단 보체 억제제이다. ULTOMIRIS는 PNH 환자에서 말단 보체 매개 혈관내 용혈을, aHUS 환자에서 보체 매개 혈전성 미세혈관병증(TMA)을 억제한다.” 영어 원문: "Ravulizumab-cwvz is a terminal complement inhibitor that specifically binds to the complement protein C5 with high affinity, thereby inhibiting its cleavage to C5a (the proinflammatory anaphylatoxin) and C5b (the initiating subunit of the membrane attack complex [MAC or C5b-9]) thus preventing MAC formation. ULTOMIRIS inhibits terminal complement-mediated intravascular hemolysis in patients with PNH and complement-mediated thrombotic microangiopathy (TMA) in patients with aHUS." ([DailyMed: Ultomiris (ravulizumab) prescribing information, Alexion Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a9a590d9-0217-43c7-908d-e62a71279791), 버전 2026-10-29; 확인일 2026-11-19). 알려진 정보에 따르면 Ravulizumab은 C5 보체를 억제하는 장기 지속형 약물로, 보체 매개 질환에서 말단 보체 경로를 차단합니다.

반면 G6PC3 결핍은 호중구의 포도당 대사 장애와 소포체 스트레스에 의한 세포사멸이 원인입니다. 보체 C5 억제와의 병태생리학적 연결고리는 확립되어 있지 않습니다. 높은 TxGNN 점수(0.9996)는 TxGNN 모델(딥러닝)이 산출한 값으로, 생물학적 근거가 아니라 모델이 관련 질환 간에 학습한 유사성을 반영할 수 있으며, 이를 뒷받침하는 임상시험이나 문헌이 없습니다.

참고로 같은 모델이 예측한 상위 10개 질환(중증 선천성 호중구감소증, 주기성 조혈, 원발성 고옥살산뇨증, 가성 폰빌레브란트병, 거대적아구성 빈혈 등) 모두 근거 수준이 L5이며 결정은 Hold입니다. 기전적으로 보체 억제와 연결되는 질환은 확인되지 않았습니다. 특히 p14 결핍 원발성 면역결핍의 경우, 보체 억제가 수막구균 감염 위험을 더 높일 수 있습니다.

<!-- review:begin kr-lt-20261225-ravulizumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ravulizumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06291376](https://clinicaltrials.gov/study/NCT06291376) | Study of Ravulizumab in Immunoglobulin A Nephropathy (IgAN) | Phase 3 | Active Not Recruiting | 584 | Research Site | 2024-03-29 – 2030-07-18 |
| [NCT05746559](https://clinicaltrials.gov/study/NCT05746559) | ARTEMIS: Ravulizumab to Protect Patients With CKD From CSA-AKI and MAKE | Phase 3 | Terminated | 555 | Research Site | 2023-04-06 – 2026-05-07 |
| [NCT06830798](https://clinicaltrials.gov/study/NCT06830798) | Double-blind, Randomized, Placebo-controlled, Multicenter Study to Evaluate the Efficacy and Safety of Ravulizumab Administered Intravenously in Adult… | Phase 3 | Terminated | 279 | Research Site | 2025-05-19 – 2026-10-30 |
| [NCT02946463](https://clinicaltrials.gov/study/NCT02946463) | ALXN1210 (Ravulizumab) Versus Eculizumab in Complement Inhibitor Treatment-Naïve Adult Participants With Paroxysmal Nocturnal Hemoglobinuria (PNH) | Phase 3 | Completed | 272 | Research Site | 2016-12-12 – 2023-02-28 |
| [NCT03056040](https://clinicaltrials.gov/study/NCT03056040) | ALXN1210 Versus Eculizumab in Adult Participants With Paroxysmal Nocturnal Hemoglobinuria (PNH) Currently Treated With Eculizumab | Phase 3 | Completed | 202 | Research Site | 2017-05-17 – 2022-02-21 |
| [NCT05133531](https://clinicaltrials.gov/study/NCT05133531) | A Study to Evaluate How Safe Pozelimab + Cemdisiran Combination Therapy is and How Well it Works in Adult Patients With Paroxysmal Nocturnal Hemoglobi… | Phase 3 | Completed | 202 | St. Vincent Hospital · Ajou University Medical Center · Gachon University Gil Medical Center 외 6곳 | 2022-08-01 – 2026-10-29 |
| [NCT03920293](https://clinicaltrials.gov/study/NCT03920293) | Safety and Efficacy Study of Ravulizumab in Adults With Generalized Myasthenia Gravis | Phase 3 | Completed | 175 | Research Site | 2019-03-12 – 2023-05-25 |
| [NCT04543591](https://clinicaltrials.gov/study/NCT04543591) | Ravulizumab in Thrombotic Microangiopathy After Hematopoietic Stem Cell Transplant | Phase 3 | Completed | 148 | Research Site | 2020-12-10 – 2026-03-20 |
| [NCT04558918](https://clinicaltrials.gov/study/NCT04558918) | Study of Efficacy and Safety of Twice Daily Oral LNP023 in Adult PNH Patients With Residual Anemia Despite Anti-C5 Antibody Treatment | Phase 3 | Completed | 97 | Novartis Investigative Site | 2021-01-25 – 2023-03-06 |
| [NCT02949128](https://clinicaltrials.gov/study/NCT02949128) | Study of ALXN1210 in Complement Inhibitor Treatment-Naïve Adult and Adolescent Participants With Atypical Hemolytic Uremic Syndrome (aHUS) | Phase 3 | Completed | 58 | Clinical Trial Site | 2017-01-11 – 2023-01-24 |
| [NCT04201262](https://clinicaltrials.gov/study/NCT04201262) | An Efficacy and Safety Study of Ravulizumab in Adult Participants With NMOSD | Phase 3 | Completed | 58 | Research Site | 2019-12-09 – 2024-10-31 |
| [NCT04557735](https://clinicaltrials.gov/study/NCT04557735) | Study of Ravulizumab in Pediatric Participants With HSCT-TMA | Phase 3 | Completed | 41 | Research Site | 2020-12-07 – 2025-05-27 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 19건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ravulizumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202204679 | 울토미리스주100mg/mL(라불리주맙) | 무색에서 노란빛을 띠는 반투명 액이 무색 투명한 유리 바이알에 든 주사제 | 한국아스트라제네카(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202204679/EE) | 유효 |

위 표는 허가 2건 중 1건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-ravulizumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ravulizumab의 자료에는 허가 2건이 있고, 그중 1건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M278743]라불리주맙 | 1 |
| 업체 | 한국아스트라제네카(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ravulizumab-1 -->

## 안전성 고려사항

- **금기(지식 그래프 기반)**: 수막구균 감염(meningococcal infection)이 지식 그래프상 금기 질환으로 연결되어 있습니다. 이는 허가 문서의 문구가 아니라 모델 지식 그래프 정보이므로, 허가사항에서 확인이 필요합니다.
- **약물 상호작용**: 총 4건이 확인되었으며 모두 경미한(Minor) 수준입니다. 대상은 사람 면역글로불린 G의 정맥, 피하, 근육, 정맥·피하 병용 제형입니다.

그 외 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
G6PC3 결핍 호중구감소증에 대한 예측은 모델 점수(0.9996)에만 의존하며, 임상시험과 문헌이 전혀 없습니다. 기전적 연결고리도 없고, 보체 억제에 따른 감염 위험(특히 수막구균)이 있어 현 단계에서 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 적응증)의 확보 및 분석. 현재는 링크로만 제공되어 안전성 선별을 진행할 수 없습니다.
- 약물 작용 기전(MOA) 데이터 보완
- G6PC3 결핍과 보체 활성화의 연관성을 보여주는 전임상 또는 기전 연구
- 예측 질환별 임상시험·문헌 검색 보강 (현재 0건)
- 투여 경로 적합성 평가 (현재 미확인)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ultomiris (ravulizumab) prescribing information, Alexion Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a9a590d9-0217-43c7-908d-e62a71279791) |
| 2026-12-01 | „허가되어 시판 중“ → 허가 자료의 제품명 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

