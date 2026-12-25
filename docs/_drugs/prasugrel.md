---
layout: default
title: Prasugrel
parent: 모델 예측만 (L5)
nav_order: 622
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Prasugrel: 예측 신규 적응증 폐고혈압 (Pulmonary Hypertension) (근거 수준 L5). 기존 적응증: 관상동맥중재술(percutaneous coronary intervention PCI)을 실시하였거나 실시할…"
monitor_inn: "Prasugrel"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura", "kyphoscoliotic heart disease", "rheumatoid arthritis", "homozygous familial hypercholesterolemia", "hypoalphalipoproteinemia", "brachydactyly-syndactyly syndrome", "leprosy"]
---

# Prasugrel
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

## Prasugrel: 허가 적응증에서 폐고혈압으로
{: .text-alpha }

## 한 문장 요약

Prasugrel은 한국에서 에피언트정(5mg, 10mg)으로 허가·시판 중인 P2Y12 억제 항혈소판제입니다. TxGNN 모델은 **폐고혈압(Pulmonary Hypertension)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 뒷받침하는 임상시험은 **0건**이고 관련 문헌 **2편**은 모두 간접적인 관찰 연구입니다. 따라서 현재는 모델 예측 수준의 근거만 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 관상동맥중재술(percutaneous coronary intervention PCI)을 실시하였거나 실시할 다음의 급성관상동맥증후군 환자에서 스텐트 혈전증을 포함한 혈전성 심혈관 사건(심혈관 질환으로 인한 사망, 치명적이지 않은심근경색 또는 치명적이지 않은 뇌졸중)의 발생율 감소 -… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201004754/EE)) |
| 예측 신규 적응증 | 폐고혈압 (Pulmonary Hypertension) |
| TxGNN 예측 점수 | 0.9988 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Prasugrel 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “프라수그렐은 활성 대사체가 혈소판의 P2Y 12 계열 ADP 수용체에 비가역적으로 결합함으로써 혈소판 활성화 및 응집을 억제하는 억제제이다.” 영어 원문: "Prasugrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets." ([DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e), 버전 2022-09-07; 확인일 2026-11-19). 알려진 정보에 따르면 Prasugrel은 P2Y12 수용체 길항제로 혈소판 응집을 억제하는 항혈소판제입니다.

혈소판 활성화와 폐혈관 내 국소 혈전 형성은 폐혈관 리모델링에 기여할 수 있어, 기전상 그럴듯한 연관성은 있습니다. 다만 이는 입증되지 않은 가설입니다. TxGNN 점수는 매우 높지만 이를 뒷받침하는 임상시험은 없습니다.

참고로 같은 모델이 예측한 다른 후보 중 **편두통**(2순위, 점수 0.9988)은 근거가 더 많습니다. 아래 "결론 및 다음 단계"에서 함께 다룹니다.

## 임상시험 근거

현재 폐고혈압과 관련된 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [21241206](https://pubmed.ncbi.nlm.nih.gov/21241206/) | 2011 | 코호트 | Curr Med Res Opin | 경피적 관상동맥 중재술을 받은 급성 관상동맥 증후군 환자에서 clopidogrel 사용·순응도·지속성 관련 요인 분석. 폐고혈압과는 직접 관련 없음 |
| [34713782](https://pubmed.ncbi.nlm.nih.gov/34713782/) | 2021 | 코호트 | Kardiologiia | COVID-19 이전 동반질환 약물치료가 사망 위험에 미치는 영향을 분석한 레지스트리 연구. 폐고혈압과는 직접 관련 없음 |

<!-- review:begin kr-lt-20261225-prasugrel-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Prasugrel을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02193971](https://clinicaltrials.gov/study/NCT02193971) | Harmonizing Optimal Strategy for Treatment of Coronary Artery Diseases Trial - Comparison of REDUCTION of PrasugrEl Dose & POLYmer TECHnology in ACS P… | Phase 4 | Completed | 3429 | Seoul National University Hospital | 2014-07 – 2024-01 |
| [NCT04734353](https://clinicaltrials.gov/study/NCT04734353) | Prasugrel 5 mg vs. Ticagrelor 60 mg in CHIP (E5TION) | Phase 4 | Unknown | 492 | Gyeongsang National University Changwon Hospital · Gyeongsang National University Hospita · Pusan National University Yangsan Hospital 외 5곳 | 2020-01-15 – 2022-06-15 |
| [NCT05359224](https://clinicaltrials.gov/study/NCT05359224) | Low Dose Prasugrel vs Clopidogrel for Stenting or Flow Diverter for Unruptured Aneurysm | Phase 4 | Unknown | 406 | Yongin Severance hospital, Yonsei university college of medicine | 2022-06-13 – 2025-08 |
| [NCT01951001](https://clinicaltrials.gov/study/NCT01951001) | Fixed-dose vs. Phenotype-based PrAsugrel Dose to MATCH Therapeutic Zone in Asians With Acute Coronary Syndrome | Phase 4 | Completed | 255 | Gyeonsang National University Hospital | 2013-07 – 2018-10 |
| [NCT03581409](https://clinicaltrials.gov/study/NCT03581409) | Comparison of Two Different Antiplatelet Preparations for an Unruptured Intracranial Aneurysm | Phase 4 | Completed | 198 | Seoul National Univeristy Bundang Hospital | 2018-10-24 – 2021-01-22 |
| [NCT02487732](https://clinicaltrials.gov/study/NCT02487732) | Comparison of Ticagrelor vs. Prasugrel on Inflammation, Arterial Stiffness, Endothelial Function, and Circulating Endothelial Progenitor Cells in Diab… | Phase 4 | Completed | 60 | Korea University Anam Hospital | 2015-07 – 2017-01 |
| [NCT00699998](https://clinicaltrials.gov/study/NCT00699998) | A Comparison of Prasugrel and Clopidogrel in Acute Coronary Syndrome Subjects | Phase 3 | Completed | 9326 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2008-06 – 2012-04 |
| [NCT01830543](https://clinicaltrials.gov/study/NCT01830543) | A Study Exploring Two Strategies of Rivaroxaban (JNJ39039039; BAY-59-7939) and One of Oral Vitamin K Antagonist in Patients With Atrial Fibrillation W… | Phase 3 | Completed | 2124 | Busan · Daejeon · Gyeonggi-do 외 6곳 | 2013-05-10 – 2016-07-28 |
| [NCT02866175](https://clinicaltrials.gov/study/NCT02866175) | Edoxaban Treatment Versus Vitamin K Antagonist in Patients With Atrial Fibrillation Undergoing Percutaneous Coronary Intervention | Phase 3 | Completed | 1506 | Pusan National University Hospital · Daegu Catholic University Hospital · Chonnam National University Hospital 외 13곳 | 2017-02-24 – 2019-06-06 |
| [NCT00830960](https://clinicaltrials.gov/study/NCT00830960) | A Comparison of Antiplatelet Therapies in Asian Subjects With Acute Coronary Syndrome | Phase 3 | Completed | 720 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2009-02 – 2010-06 |
| [NCT02944123](https://clinicaltrials.gov/study/NCT02944123) | Half Dose of Prasugrel and Ticagrelor in Acute Coronary Syndrome (HOPE-TAILOR) | Phase 3 | Completed | 120 | Dong-A University Hospital | 2016-09 – 2020-06 |
| [NCT01609647](https://clinicaltrials.gov/study/NCT01609647) | Reloading Prasugrel or Clopidogrel on High Platelet Reactivity Before Percutaneous Coronary Intervention | Phase 3 | Completed | 76 | DongA University Hospital | 2012-09 – 2014-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 19건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-prasugrel-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201004754 | 에피언트정10밀리그램(프라수그렐염산염) | 미황색의 육각형 모양 필름 코팅 정제 | 한국다이이찌산쿄(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201004754/EE) | 유효 |
| 201004753 | 에피언트정5밀리그램(프라수그렐염산염) | 황색의 육각형 모양 필름 코팅 정제 | 한국다이이찌산쿄(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201004753/EE) | 유효 |

<!-- licenses:end -->

두 제품 모두 한국다이이찌산쿄(주) 제조입니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261124c-prasugrel-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “두 제품 모두 한국다이이찌산쿄(주) 제조의 단일제이며 유효한 허가 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-prasugrel-1 -->

<!-- review:begin kr-lf-20261225-prasugrel-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Prasugrel의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M250510]프라수그렐염산염 | 2 |
| 업체 | 한국다이이찌산쿄(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-prasugrel-1 -->

## 안전성 고려사항

- **지식그래프 기반 금기 관련 질환** (허가사항 문구가 아닌 TxGNN 지식그래프 정보): 간부전, 저혈압, 혈액응고 질환, 뇌졸중, 뇌혈관 질환, 뇌경색, 혈소판감소성 자반증, 두개내 출혈, 일과성 허혈 발작, 척추기저동맥 부전 등
- **약물 상호작용** (총 100건 조회, 주요 항목):
  - 중대(Major): Deferasirox, Ibritumomab tiuxetan
  - 중등도(Moderate): Acetylsalicylic acid(아스피린), Morphine, Opium, Fenfluramine, Dexfenfluramine, Sibutramine
  - 경미(Minor): 양성자펌프억제제(Omeprazole, Esomeprazole, Pantoprazole 등), H2 차단제(Famotidine, Ranitidine 등), Bupropion

경고 및 금기의 정식 내용은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
폐고혈압 예측은 모델 점수에만 의존하며(L5), 임상시험이 없고 문헌도 간접적입니다. 또한 출혈 위험이 있는 항혈소판제이고 허가사항의 경고·금기 정보가 확보되지 않아 안전성 검토를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보 및 파싱 (현재 진행을 막는 핵심 공백)
- 작용 기전(MOA) 데이터 보충
- 폐고혈압에서 혈소판 P2Y12 억제의 효과를 보는 전임상 또는 탐색적 임상 근거
- 우선순위 재검토: 편두통(L3, 연구 질문 단계)과 전조가 있는 편두통은 레트로스펙티브 연구와 소규모 오픈라벨 연구(ticagrelor)가 있어 폐고혈압보다 근거가 앞섭니다. 다만 직접적인 prasugrel 무작위 시험 근거는 제한적이며, 관련 시험(NCT07629635)은 PFO 치료를 평가하는 진행 중 3상 시험(참여자 32명)으로 prasugrel 자체를 검증하는 것은 아닙니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e) |
| 2026-11-24 | 단일·복합 표기: “두 제품 모두 한국다이이찌산쿄(주) 제조의 단일제이며 유효한 허가 상태입…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

