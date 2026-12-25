---
layout: default
title: Eculizumab
parent: 모델 예측만 (L5)
nav_order: 298
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Eculizumab: 예측 신규 적응증 주기성 조혈 (cyclic hematopoiesis) (근거 수준 L5). 기존 적응증: 1) 발작성 야간 혈색소뇨증(PNH : Paroxysmal Nocturnal Hemoglobinuria)…"
monitor_inn: "Eculizumab"
predicted_indications: ["cyclic hematopoiesis", "autosomal recessive severe congenital neutropenia due to JAGN1 deficiency", "X-linked severe congenital neutropenia", "congenital neutropenia-myelofibrosis-nephromegaly syndrome", "adult idiopathic neutropenia", "autosomal recessive severe congenital neutropenia due to CXCR2 deficiency", "primary immunodeficiency syndrome due to p14 deficiency", "autosomal recessive severe congenital neutropenia due to CSF3R deficiency", "severe congenital neutropenia", "primary release disorder of platelets"]
---

# Eculizumab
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

## Eculizumab: 발작성 야간 혈색소뇨증 등 보체 매개 질환에서 주기성 조혈(cyclic hematopoiesis)로
{: .text-alpha }

## 한 문장 요약

Eculizumab은 보체 C5를 표적으로 하는 단클론항체로, 한국에서 솔리리스주와 에피스클리주로 허가되어 시판 중입니다. 다만 허가 적응증의 구체적인 내용은 이번 보고서에 편성된 데이터에 포함되어 있지 않습니다.
TxGNN 모델은 **주기성 조혈(cyclic hematopoiesis, 주기성 호중구감소증)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 지지하는 **임상시험은 0건, 문헌도 0편**입니다. 따라서 이 예측은 모델 예측 수준(L5)에 머뭅니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1) 발작성 야간 혈색소뇨증(PNH : Paroxysmal Nocturnal Hemoglobinuria) 용혈을 감소시키기 위한 발작성 야간 혈색소뇨증(PNH : Paroxysmal Nocturnal Hemoglobinuria) 환자의 치료. 수혈 이력과 관계없이, 높은 질병 활성을… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201000790/EE)) |
| 예측 신규 적응증 | 주기성 조혈 (cyclic hematopoiesis) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Eculizumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “SOLIRIS의 유효성분인 에쿨리주맙은 보체 단백질 C5에 높은 친화도로 특이적으로 결합하는 단클론항체로서, 이를 통해 C5가 C5a 및 C5b로 절단되는 것을 억제하고 말단 보체 복합체 C5b-9의 생성을 방지한다. SOLIRIS는 PNH 환자에서 말단 보체 매개 혈관 내 용혈을, aHUS 환자에서 보체 매개 혈전미세혈관병증(TMA)을 억제한다.” 영어 원문: "Eculizumab, the active ingredient in SOLIRIS, is a monoclonal antibody that specifically binds to the complement protein C5 with high affinity, thereby inhibiting its cleavage to C5a and C5b and preventing the generation of the terminal complement complex C5b-9. SOLIRIS inhibits terminal complement-mediated intravascular hemolysis in PNH patients and complement-mediated thrombotic microangiopathy (TMA) in patients with aHUS." ([DailyMed: Soliris (eculizumab) prescribing information, Alexion Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ebcd67fa-b4d1-4a22-b33d-ee8bf6b9c722), 버전 2026-07-08; 확인일 2026-11-19). 알려진 정보에 따르면 eculizumab은 보체 C5를 억제하여 말단 보체 경로를 차단하는 항체 의약품입니다. 이 기전은 보체 과활성화가 병태의 핵심인 질환에서 효과를 기대할 수 있습니다.

그러나 주기성 호중구감소증은 주로 *ELANE* 변이로 발생하며, 보체 매개 질환이 아닙니다. 따라서 C5 억제를 적용할 근거가 뚜렷하지 않습니다. 높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영할 수 있을 뿐, 생물학적 근거는 아니며 기전상의 연결고리가 확인된 것도 아닙니다.

같은 상위 예측 목록(상위 10위)의 다른 질환도 대부분 선천성 호중구감소증 계열입니다. 이들 역시 보체와의 연관성을 뒷받침하는 자료가 없습니다.

<!-- review:begin kr-lt-20261225-eculizumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Eculizumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02946463](https://clinicaltrials.gov/study/NCT02946463) | ALXN1210 (Ravulizumab) Versus Eculizumab in Complement Inhibitor Treatment-Naïve Adult Participants With Paroxysmal Nocturnal Hemoglobinuria (PNH) | Phase 3 | Completed | 272 | Research Site | 2016-12-12 – 2023-02-28 |
| [NCT04434092](https://clinicaltrials.gov/study/NCT04434092) | A Study Evaluating the Efficacy and Safety of Crovalimab Versus Eculizumab in Participants With Paroxysmal Nocturnal Hemoglobinuria (PNH) Not Previous… | Phase 3 | Active Not Recruiting | 210 | Seoul National University Hospital · Severance Hospital, Yonsei University Health System · Asan Medical Center 외 1곳 | 2020-10-08 – 2027-04-18 |
| [NCT03056040](https://clinicaltrials.gov/study/NCT03056040) | ALXN1210 Versus Eculizumab in Adult Participants With Paroxysmal Nocturnal Hemoglobinuria (PNH) Currently Treated With Eculizumab | Phase 3 | Completed | 202 | Research Site | 2017-05-17 – 2022-02-21 |
| [NCT05133531](https://clinicaltrials.gov/study/NCT05133531) | A Study to Evaluate How Safe Pozelimab + Cemdisiran Combination Therapy is and How Well it Works in Adult Patients With Paroxysmal Nocturnal Hemoglobi… | Phase 3 | Completed | 202 | St. Vincent Hospital · Ajou University Medical Center · Gachon University Gil Medical Center 외 6곳 | 2022-08-01 – 2026-10-29 |
| [NCT04432584](https://clinicaltrials.gov/study/NCT04432584) | A Study Evaluating the Safety, Pharmacokinetics, and Efficacy of Crovalimab Versus Eculizumab in Participants With Paroxysmal Nocturnal Hemoglobinuria… | Phase 3 | Active Not Recruiting | 190 | Seoul National University Hospital · Severance Hospital · Samsung Medical Center 외 1곳 | 2020-09-30 – 2027-04-18 |
| [NCT01892345](https://clinicaltrials.gov/study/NCT01892345) | A Randomized Controlled Trial of Eculizumab in AQP4 Antibody-positive Participants With NMO (PREVENT Study) | Phase 3 | Terminated | 143 | National Cancer Center · Korea University Anam Hospital · Seoul University National Hospital 외 2곳 | 2014-04-11 – 2018-07-17 |
| [NCT01997229](https://clinicaltrials.gov/study/NCT01997229) | Safety and Efficacy of Eculizumab in Refractory Generalized Myasthenia Gravis (REGAIN Study) | Phase 3 | Completed | 125 | Severance Hospital, Yonsei University Health System · Samsung Medical Center · Korea University Anam Hospital 외 1곳 | 2013-12 – 2016-06 |
| [NCT02003144](https://clinicaltrials.gov/study/NCT02003144) | An Open Label Extension Trial of Eculizumab in Relapsing NMO Patients | Phase 3 | Completed | 119 | National Cancer Center · Seoul University National Hospital · Samsung Medical Center 외 2곳 | 2015-01-12 – 2021-07-12 |
| [NCT02301624](https://clinicaltrials.gov/study/NCT02301624) | Extension Study of ECU-MG-301 to Evaluate Safety and Efficacy of Eculizumab in Refractory Generalized Myasthenia Gravis | Phase 3 | Completed | 117 | Seoul | 2014-11-12 – 2019-01-15 |
| [NCT04558918](https://clinicaltrials.gov/study/NCT04558918) | Study of Efficacy and Safety of Twice Daily Oral LNP023 in Adult PNH Patients With Residual Anemia Despite Anti-C5 Antibody Treatment | Phase 3 | Completed | 97 | Novartis Investigative Site | 2021-01-25 – 2023-03-06 |
| [NCT04058158](https://clinicaltrials.gov/study/NCT04058158) | A Study to Compare SB12 (Proposed Eculizumab Biosimilar) to Soliris in Subjects With Paroxysmal Nocturnal Haemoglobinuria | Phase 3 | Completed | 50 | Samsung Medical Center · Seoul National University Hospital | 2019-08-07 – 2021-10-21 |
| [NCT04155424](https://clinicaltrials.gov/study/NCT04155424) | A Study of the Safety and Activity of Eculizumab in Pediatric Participants With Relapsing Neuromyelitis Optica Spectrum Disorder | Phase 2/3 | Terminated | 5 | Clinical Trial Site | 2020-01-14 – 2023-07-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 12건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-eculizumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201000790 | 솔리리스주 (에쿨리주맙) | 무색투명한 액이 무색투명한 바이알에 든 주사제 | 한국아스트라제네카(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201000790/EE) | 유효 |
| 202400147 | 에피스클리주(에쿨리주맙) | 무색투명한 액이 무색투명한 바이알에 든 주사제 | 삼성바이오에피스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202400147/EE) | 유효 |

<!-- licenses:end -->

- 솔리리스주는 한국아스트라제네카, 에피스클리주는 삼성바이오에피스가 제조·판매합니다.

<!-- review:begin kr-lf-20261225-eculizumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Eculizumab의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M248875]에쿨리주맙 | 2 |
| 업체 | 한국아스트라제네카(주) | 1 |
| 업체 | 삼성바이오에피스(주) | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-eculizumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 4건이 확인되었으며 모두 경미(Minor) 수준입니다. 상대 약물은 사람 면역글로불린 G(정맥, 피하, 근육, 정맥·피하 병용 제제)입니다.
- **감염 위험(검토 의견)**: eculizumab은 수막구균 등 협막 세균 감염 위험을 높이는 것으로 알려져 있습니다. 호중구감소증 환자에게 사용하면 중대한 안전성 문제가 될 수 있습니다. 면역결핍 질환(p14 결핍 등)에서도 같은 우려가 있습니다.

주요 경고와 금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측된 신규 적응증에 대한 임상시험과 직접 관련 문헌이 없고, 근거 수준은 L5(모델 예측만 있음)입니다. 또한 질환 기전이 보체와 무관해 보이며 감염 위험이 커질 수 있어, 현 시점에서는 재창출을 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증) 확인: 식약처 첨부문서 내용의 수집·분석
- 작용 기전(MOA) 데이터 보강
- 주기성 호중구감소증에서 보체 C5 억제의 기전적 연관성을 보여주는 전임상 또는 문헌 근거
- 호중구감소 환자에서의 감염 위험 평가와 안전성 모니터링 계획
- 예측 순위 1위 외 다른 후보 질환에 대해서도 직접 근거 탐색

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Soliris (eculizumab) prescribing information, Alexion Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ebcd67fa-b4d1-4a22-b33d-ee8bf6b9c722) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

