---
layout: default
title: Ethanol
parent: 모델 예측만 (L5)
nav_order: 323
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-25
description: "Ethanol: 예측 신규 적응증 편두통 (Migraine Disorder) (근거 수준 L5). 기존 적응증: 수술 시 수술자 및 보건위생종사자의 손 소독"
monitor_inn: "ETHANOL"
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
---

# Ethanol
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Ethanol: 수술 시 손 소독에서 편두통으로
{: .text-alpha }

## 한 문장 요약

Ethanol은 원래 수술자 및 보건위생종사자의 손 소독에 사용되는 외용 소독제입니다.
TxGNN 모델은 **편두통(Migraine Disorder)**에 효과가 있을 수 있다고 예측하지만, 현재 관련 **임상시험은 0건**이며 수집된 문헌도 치료 효과가 아닌 **편두통 유발 요인**이나 유전자 연관성을 다룬 연구가 대부분입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 수술 시 수술자 및 보건위생종사자의 손 소독 |
| 예측 신규 적응증 | 편두통 (Migraine Disorder) |
| TxGNN 예측 점수 | 0.9929 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 3건) |
| 허가증 수 | 3건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 알려진 정보에 따르면 Ethanol은 외용 소독제로 허가되어 있으며(이 자료의 국내 허가 품목은 다른 성분과의 복합 제제), 손 소독 외에 치료 목적의 전신 사용 근거는 확인되지 않았습니다.

<!-- review:begin kr-lic-20261125b-ethanol-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “알려진 정보에 따르면 Ethanol은 외용 소독제로 허가된 단일 성분 제품이며, 손 소독 외에 치료 목적의 전신 사용 근거는 확인되지 않았습니다.” 식품의약품안전처 의약품안전나라(nedrug) 현행 허가 목록(2026-11-25 데이터) 기준으로 수정했습니다: 이 자료에 수록된 국내 허가 품목은 모두 다른 성분과의 복합 제제여서 단일 성분 제품이라는 표기가 맞지 않습니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125b-ethanol-1 -->

오히려 문헌은 반대 방향을 가리킵니다. Ethanol은 편두통의 알려진 유발 요인입니다. 전임상 연구(PMID 37101198)에서는 대사산물인 acetaldehyde가 Schwann 세포의 CGRP 수용체와 TRPA1을 통해 마우스의 안와 주위 기계적 이질통을 일으켰습니다. 또한 ATP 민감성 칼륨 채널 개방이 수막 통각수용체를 활성화한다는 연구(PMID 40785517)도 있습니다.

TxGNN 모델(딥러닝)의 높은 점수(0.9929)는 치료 효과보다는 모델이 관련 질환 간에 학습한 유사성을 반영했을 가능성이 높으며, 생물학적 근거를 의미하지 않습니다. 따라서 기전상 치료 적용 가능성을 뒷받침하는 근거는 현재 없습니다.

두 번째 예측인 **전조가 있는 뇌간형 편두통(Migraine with Brainstem Aura, 0.9914)**은 상위 개념인 편두통에서 점수가 이어진 것으로 보이며, 이 아형에 특화된 근거는 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

수집된 문헌 중 Ethanol 자체를 편두통 치료제로 평가한 연구는 없습니다. 관련성이 높은 문헌만 정리했습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [36373782](https://pubmed.ncbi.nlm.nih.gov/36373782/) | 2022 | Review | Headache | 알코올과 편두통의 복합적 관계를 고찰 |
| [37101198](https://pubmed.ncbi.nlm.nih.gov/37101198/) | 2023 | 전임상(동물) | J Biomed Sci | Acetaldehyde가 CGRP 수용체와 TRPA1을 통해 마우스에서 Ethanol 유발 이질통을 매개하며, 편두통 유발 기전과 관련 |
| [40785517](https://pubmed.ncbi.nlm.nih.gov/40785517/) | 2025 | 전임상(기전) | Cephalalgia | ATP 민감성 칼륨 채널 개방이 수막 통각수용체를 활성화 |
| [19486361](https://pubmed.ncbi.nlm.nih.gov/19486361/) | 2010 | 유전자 연관성 연구 | Headache | 알코올 탈수소효소(ADH2) 유전자형과 편두통 위험 연관성 조사 |
| [35063053](https://pubmed.ncbi.nlm.nih.gov/35063053/) | 2022 | 코호트 | Aerosp Med Hum Perform | 군 조종사의 편두통 병력과 결과 분석 |
| [29299688](https://pubmed.ncbi.nlm.nih.gov/29299688/) | 2018 | 유전자 연관성 연구 | J Neural Transm | GABA 수용체 유전자 다형성과 편두통 위험 |

그 외 수집된 문헌(sumatriptan 약동학, carisbamate 임상시험, pizotifen 경피 제형, menthol 외용 RCT, palmitoylethanolamide 연구 등)은 다른 약물·화합물에 관한 것이어서 Ethanol의 근거로 인정되지 않습니다. 특히 PMID 30177906은 이름에 'ethanol'이 들어 있을 뿐 다른 화합물입니다.

<!-- review:begin kr-lt-20261225-ethanol-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ethanol을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04255589](https://clinicaltrials.gov/study/NCT04255589) | A Clinical Trial to Evaluate the Efficacy and Safety of CKD-495 | Phase 3 | Completed | 242 | Chonnam National University Hospital · Kyoungpook National University Hospital · Busan National University Hospital 외 14곳 | 2020-01-06 – 2021-05-20 |
| [NCT00689715](https://clinicaltrials.gov/study/NCT00689715) | Long Term Outcomes After EUS-guided Ablation for Cystic Tumors of the Pancreas | Phase 2/3 | Unknown | 50 | Asan Medical Center, University of Ulsan College of Medicine | 2006-06 – 2016-08 |
| [NCT00357474](https://clinicaltrials.gov/study/NCT00357474) | Comparison Study of Transarterial Chemoembolization and Percutaneous Ethanol Injection for Multiple, Small HCCs | Phase 3 | Completed | 22 | Seoul NUH | 2005-10 – 2012-02 |
| [NCT03437785](https://clinicaltrials.gov/study/NCT03437785) | Clinical Trial to Evaluate the Efficacy and Safety of CKD-495 Tablet | Phase 2 | Completed | 250 | Chonnam National University Hospital · Keimyung University Dongsan Medical Center · Kyungpook National University Hospital 외 13곳 | 2018-01-16 – 2018-10-12 |
| [NCT04017988](https://clinicaltrials.gov/study/NCT04017988) | Efficacy and Safety of Ethanol Extracts of Porphyra Tenera(PTE10) on Promotion of Immunity | N/A | Unknown | 120 | Clinical Trial Center for Functional Foods Chonbuk National University Hospital | 2019-06-13 – 2020-04-30 |
| [NCT01778400](https://clinicaltrials.gov/study/NCT01778400) | RFA (Radiofrequency Ablation) Versus EA (Ethanol Ablation) for Predominantly Cystic Thyroid Nodules | N/A | Unknown | 50 | Asan Medical Center | 2013-02 – 2014-01 |
| [NCT02213419](https://clinicaltrials.gov/study/NCT02213419) | Endoscopic Ultrasonography-guided Double Ethanol Lavage for Pancreatic Cysts: a Prospective Cohort Study | Phase 1 | Unknown | 40 | Samsung Medical Cencer | 2014-10 – 2016-08 |
| [NCT00357422](https://clinicaltrials.gov/study/NCT00357422) | Comparison Study of Operation and PEIT for Small, Solitary Hepatocellular Carcinoma (HCC) | N/A | Completed | 36 | Seoul NUH | 2005-10 – 2011-07 |
| [NCT01902238](https://clinicaltrials.gov/study/NCT01902238) | EUS-guided Ethanol-lipiodol Ablation of Pancreatic Neuroendocrine Tumor: a Prospective Study | N/A | Unknown | 34 | Asan Medical Center | 2013-07 – 2017-08 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 9건이 확인되었고 그중 9건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ethanol-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200410130 | 애바가드외용액 | 백색의 반투명 내지 불투명한 로션제 | 한국쓰리엠(주) | — | 유효 |

위 표는 허가 3건 중 1건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-ethanol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ethanol의 자료에는 허가 3건이 있고, 그중 3건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M089677]에탄올\|[M243030]글루콘산클로르헥시딘액 | 1 |
| 주성분 (MFDS 원문) | [M223220]클로르헥시딘글루콘산염 액\|[M089677]에탄올 | 1 |
| 주성분 (MFDS 원문) | 에탄올/클로르헥시딘글루콘산염 액 | 1 |
| 업체 | 한국쓰리엠(주) | 1 |
| 업체 | 큐앤큐팜(주) | 1 |
| 업체 | 구미제약(주) | 1 |
| 제형 구성 | 복합제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ethanol-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 확인되었습니다. 대부분 중등도(Moderate)이며, 주요 항목은 다음과 같습니다.
  - **Major**: Eluxadoline
  - **Moderate**: 당뇨병 치료제 계열(Acarbose, Albiglutide, Acetohexamide, Alogliptin, Canagliflozin, Chlorpropamide, Dapagliflozin, Dulaglutide, Empagliflozin 등), 항콜린제(Atropine, Clidinium, Dicyclomine), Acetylsalicylic acid, Bupropion, Dronabinol
  - **Minor**: Doxycycline, Cimetidine

주요 경고와 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 매우 높지만 임상시험이 없고, 문헌은 Ethanol을 편두통 치료제가 아닌 유발 요인으로 다루고 있어 근거 수준이 L5에 머뭅니다. 허가된 용도도 손 소독용 외용제여서 편두통 치료를 위한 약리학적 근거가 없습니다.

**진행하려면 필요한 것:**
- Ethanol이 편두통을 완화한다는 직접적인 전임상 또는 임상 근거
- 작용 기전(MOA) 데이터 확보
- 허가사항(MFDS 첨부문서)의 경고 및 금기 정보 확인
- 외용 소독제 제형과 편두통 치료에 필요한 투여 경로 간의 적합성 검토
- 편두통 유발 가능성을 고려한 안전성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-25 | 허가 정보: “알려진 정보에 따르면 Ethanol은 외용 소독제로 허가된 단일 성분 제…” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 9건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

