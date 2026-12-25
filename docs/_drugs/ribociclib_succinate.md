---
layout: default
title: Ribociclib Succinate
parent: 모델 예측만 (L5)
nav_order: 816
evidence_level: L5
indication_count: 4
drugbank_id: DB11730
monitor_inn: "Ribociclib"
predicted_indications: ["myeloid leukemia", "thrombocytopenia", "marcothrombocytopenia with mitral valve insufficiency", "hereditary thrombocytopenia with normal platelets"]
last_modified_at: 2026-12-19
description: "Ribociclib Succinate: 예측 신규 적응증 골수성 백혈병 (myeloid leukemia) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Ribociclib Succinate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Ribociclib Succinate: 골수성 백혈병 (myeloid leukemia)
{: .text-alpha }

## 한 문장 요약

Ribociclib Succinate는 세포주기 진행을 조절하는 CDK4/6를 억제하는 계열의 약물입니다.
TxGNN 모델은 **골수성 백혈병(myeloid leukemia)**에 효과가 있을 수 있다고 예측하지만, 현재 이 질환을 직접 다룬 임상시험은 없고 관련 전임상 문헌 1편만 확인됩니다.
따라서 이 예측은 모델 수준의 가설 단계로 보아야 합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201907575/EE) |
| 예측 신규 적응증 | 골수성 백혈병 (myeloid leukemia) |
| TxGNN 예측 점수 | 0.9935 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ribociclib Succinate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “리보시클립은 사이클린 의존성 키나아제(CDK) 4 및 6의 억제제이다. 이들 키나아제는 D-사이클린과 결합하면 활성화되며, 세포 주기 진행 및 세포 증식으로 이어지는 신호전달 경로의 하위에 위치한다.” 영어 원문: "Ribociclib is an inhibitor of cyclin-dependent kinase (CDK) 4 and 6. These kinases are activated upon binding to D-cyclins and are downstream of signaling pathways which lead to cell cycle progression and cellular proliferation." ([DailyMed: Kisqali (ribociclib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aaeaef94-f3f5-4367-8ea2-b181d7be2da8), 버전 2026-07-01; 확인일 2026-12-19). 다만 Ribociclib은 CDK4/6 억제제로 알려져 있으며, CDK4/6는 RB 단백질 인산화를 통해 G1기에서 S기로의 세포주기 진행을 조절합니다.

골수성 백혈병 세포는 증식을 위해 CDK4/6 신호에 의존하는 경우가 있어 기전상 가능성은 있습니다. 급성 골수성 백혈병(AML) 세포에서 CDK4/6 억제제가 약물 배출 수송체(ABCB1, ABCG2)와 관련된 약동학적 내성을 표적으로 삼을 수 있다는 전임상 연구가 있어, 다른 약제와의 병용 가능성이 제기됩니다.

그러나 이는 세포 수준의 전임상 결과이며 임상적 유효성을 입증하지 않습니다. TxGNN 점수 역시 계산 기반 예측일 뿐 임상 근거가 아닙니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [32560251](https://pubmed.ncbi.nlm.nih.gov/32560251/) | 2020 | 전임상/시험관 연구 | Cancers | AML 세포에서 CDK4/6 억제제가 ABCB1·ABCG2 수송체와 약물 대사 효소에 의한 약동학적 내성을 표적으로 삼을 가능성 제시 |

골수성 백혈병을 직접 다룬 임상시험은 현재 등록되어 있지 않습니다. 위 문헌 외 함께 검색된 다른 문헌 1편(외음부 선암 증례 보고)은 골수성 백혈병과 관련이 없어 제외했습니다.

<!-- review:begin kr-lt-20261225-ribociclib_succinate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ribociclib Succinate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05203172](https://clinicaltrials.gov/study/NCT05203172) | The FLOTILLA Study: Providing Continued Access to The Study Medicines Encorafenib and Binimetinib for Participants in Prior Clinical Trials | Phase 4 | Recruiting | 210 | Seoul National University Hospital · Severance Hospital, Yonsei University Health System · Samsung Medical Center | 2022-07-05 – 2032-06-30 |
| [NCT05161195](https://clinicaltrials.gov/study/NCT05161195) | Roll-over Study to Allow Continued Access to Ribociclib | Phase 4 | Active Not Recruiting | 134 | Novartis Investigative Site | 2022-07-07 – 2030-08-14 |
| [NCT03701334](https://clinicaltrials.gov/study/NCT03701334) | A Trial to Evaluate Efficacy and Safety of Ribociclib With Endocrine Therapy as Adjuvant Treatment in Patients With HR+/HER2- Early Breast Cancer | Phase 3 | Active Not Recruiting | 5101 | Novartis Investigative Site | 2018-12-07 – 2030-05-29 |
| [NCT05827081](https://clinicaltrials.gov/study/NCT05827081) | Phase IIIb Study of Ribociclib + ET in Early Breast Cancer | Phase 3 | Active Not Recruiting | 1466 | Novartis Investigative Site | 2024-02-28 – 2030-09-20 |
| [NCT07492641](https://clinicaltrials.gov/study/NCT07492641) | BGB-43395 Plus Letrozole Versus CDK4/6i Plus Letrozole for Patients With Advanced or Metastatic HR+/HER2- Breast Cancer Who Have Not Received Prior Tr… | Phase 3 | Recruiting | 1200 | Inje University Haeundae Paik Hospital · Dong A University Hospital · Chungbuk National University Hospital 외 22곳 | 2026-05-22 – 2035-01 |
| [NCT06757634](https://clinicaltrials.gov/study/NCT06757634) | Phase 3 Study of Gedatolisib as First-Line Treatment for Patients With HR-Positive, HER2-Negative Advanced Breast Cancer (VIKTORIA-2) | Phase 3 | Recruiting | 1180 | National Cancer Center - Breast Cancer · Gachon University Gil Medical Center - Oncology · CHA Bundang Medical Center - Oncology 외 10곳 | 2025-07-24 – 2033-07-30 |
| [NCT06065748](https://clinicaltrials.gov/study/NCT06065748) | A Study to Evaluate Efficacy and Safety of Giredestrant Compared With Fulvestrant (Plus a CDK4/6 Inhibitor), in Participants With ER-Positive, HER2-Ne… | Phase 3 | Active Not Recruiting | 1050 | Kyungpook National University Chilgok Hospital · Seoul National University Bundang Hospital · Korea University Anam Hospital 외 7곳 | 2023-12-11 – 2029-02-12 |
| [NCT06760637](https://clinicaltrials.gov/study/NCT06760637) | Study of PF-07220060 With Letrozole in Adults With HR-positive HER2-negative Breast Cancer Who Have Not Received Anticancer Treatment for Advanced/Met… | Phase 3 | Active Not Recruiting | 1037 | CHA Bundang Medical Center, CHA University · Gachon University Gil Medical Center · National Cancer Center 외 11곳 | 2025-01-06 – 2037-12-29 |
| [NCT07085767](https://clinicaltrials.gov/study/NCT07085767) | Palazestrant in Combination With Ribociclib for the First-line Treatment of ER+/HER2- Advanced Breast Cancer | Phase 3 | Recruiting | 1000 | Clinical Trial Site · Clinical Trial Site 1 · Clinical Trial Site 2 | 2025-11-03 – 2032-01 |
| [NCT04862663](https://clinicaltrials.gov/study/NCT04862663) | Capivasertib + CDK4/6i + Fulvestrant for Advanced/Metastatic HR+/HER2- Breast Cancer (CAPItello-292) | Phase 3 | Active Not Recruiting | 893 | Research Site | 2021-05-10 – 2029-08-14 |
| [NCT07174336](https://clinicaltrials.gov/study/NCT07174336) | A Study of Tersolisib (LY4064809/STX-478) With Other Anti-Cancer Treatments in Participants With Advanced Breast Cancer With a Genetic Change (PIK3CA) | Phase 3 | Recruiting | 800 | Soon Chun Hyang University Cheonan Hospital · Kyungpook National University Chilgok Hospital · Gangnam Severance Hospital, Yonsei University Health System 외 7곳 | 2025-12-22 – 2033-05 |
| [NCT06380751](https://clinicaltrials.gov/study/NCT06380751) | Saruparib (AZD5305) Plus Camizestrant or Plus Endocrine Therapy, Compared With CDK4/6 Inhibitor Plus Endocrine Therapy or Plus Camizestrant in HR-Posi… | Phase 3 | Recruiting | 788 | Research Site | 2024-08-01 – 2031-12-30 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 31건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ribociclib_succinate-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201907575 | 키스칼리정200밀리그램(리보시클립숙신산염) | 밝은 회보라색의 원형 필름코팅정 | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201907575/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (CDK4/6 억제제) |
| 골수억제 위험 | 중등도 이상 가능 (문헌상 호중구감소증, 혈소판감소증 등 혈액학적 이상반응 보고) |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | CBC(분류 포함), 간기능 |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-ribociclib_succinate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ribociclib Succinate의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M270078]리보시클립숙신산염 | 1 |
| 업체 | 한국노바티스(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ribociclib_succinate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
골수성 백혈병을 직접 연구한 임상시험이 없고, 근거는 AML 세포에 대한 전임상 문헌 1편이 전부입니다. 해당 질환을 직접 다룬 임상 연구가 없어 근거 수준은 L5이며, 높은 TxGNN 점수만으로 진행을 권고하기는 어렵습니다.

**진행하려면 필요한 것:**
- 약물 작용 기전(MOA) 데이터 보완
- 허가사항(경고·금기) 확인 및 안전성 검토. 골수억제 이상반응이 있어 백혈병 환자에서의 위험 평가가 필요함
- 골수성 백혈병 세포주 및 동물 모델에서의 추가 전임상 검증
- 병용요법(예: 약물 배출 수송체 관련 전략)에 대한 초기 임상시험 설계 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Kisqali (ribociclib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aaeaef94-f3f5-4367-8ea2-b181d7be2da8) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

