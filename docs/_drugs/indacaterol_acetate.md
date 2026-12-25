---
layout: default
title: Indacaterol Acetate
parent: 모델 예측만 (L5)
nav_order: 507
evidence_level: L5
indication_count: 10
drugbank_id: DB05039
monitor_inn: "Indacaterol"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
last_modified_at: 2026-12-19
description: "Indacaterol Acetate: 예측 신규 적응증 신성 항이뇨호르몬 부적절 분비 증후군 (nephrogenic syndrome of inappropriate antidiuresis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Indacaterol Acetate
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

## Indacaterol Acetate: 신성 항이뇨호르몬 부적절 분비 증후군 (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## 한 문장 요약

Indacaterol Acetate는 흡입형 초장시간 작용 β2 아드레날린 작용제(LABA)로, 기관지 확장 목적으로 사용되는 약물입니다.
TxGNN 모델은 **신성 항이뇨호르몬 부적절 분비 증후군(nephrogenic syndrome of inappropriate antidiuresis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험과 문헌은 **0건**입니다. 따라서 이 예측은 모델 예측 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202009234/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202009237/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201005170/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202009235/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202009238/EE);  |
| 예측 신규 적응증 | 신성 항이뇨호르몬 부적절 분비 증후군 (nephrogenic syndrome of inappropriate antidiuresis) |
| TxGNN 예측 점수 | 0.9954 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 8건 / 전체 8건) |
| 허가증 수 | 8건 (유효 8건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Indacaterol Acetate의 작용 기전(비공식 번역): “베타-2 아드레날린 수용체 작용제”. 영어 원문: "Beta-2 adrenergic receptor agonist" ([ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842), CC BY-SA 3.0; 확인일 2026-12-19). 알려진 정보에 따르면 Indacaterol은 β2 아드레날린 수용체에 작용하여 세포 내 cAMP를 높이고 기관지 평활근을 이완시키는 약물입니다.

신성 항이뇨호르몬 부적절 분비 증후군(NSIAD)은 바소프레신 V2 수용체(AVPR2)의 활성화 변이로 발생합니다. 이 수용체도 Gs 단백질과 연결되어 cAMP를 통해 신호를 전달합니다. β2 작용제도 cAMP를 높이므로, 기전상 연결고리가 있다면 치료 효과가 아니라 cAMP 신호의 가산적 증가이거나 도움이 되지 않는 방향일 가능성이 큽니다. 이 질환에서 이 약의 유익한 효과를 뒷받침하는 기전적 근거는 확인되지 않았습니다.

<!-- review:begin kr-lt-20261225-indacaterol_acetate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Indacaterol Acetate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02566031](https://clinicaltrials.gov/study/NCT02566031) | A Randomized, Multicenter, Open-label, Parallel-group, 12-week Study to Assess the Efficacy and Safety of Switching From Tiotropium to QVA149 (Indacat… | Phase 4 | Completed | 379 | Novartis Investigative Site | 2013-03-23 – 2018-06-04 |
| [NCT02554786](https://clinicaltrials.gov/study/NCT02554786) | A Multicenter Randomized 52 Week Treatment Double-blind, Triple Dummy Parallel Group Study to Assess the Efficacy and Safety of QMF149 Compared to Mom… | Phase 3 | Completed | 2216 | Novartis Investigative Site | 2015-12-29 – 2019-06-28 |
| [NCT00463567](https://clinicaltrials.gov/study/NCT00463567) | 26 Week Efficacy, Safety and Tolerability Study of Indacaterol in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 2/3 | Completed | 2059 | Novartis Investigator Site · Novartis | 2007-04 – 2008-08 |
| [NCT00393458](https://clinicaltrials.gov/study/NCT00393458) | Efficacy, Safety, and Tolerability of Once Daily Indacaterol in Chronic Obstructive Pulmonary Disease (COPD) Using Formoterol Twice Daily as Active Co… | Phase 3 | Completed | 1732 | Novartis Investigator Site · Novartis | 2006-10 – 2008-07 |
| [NCT01315249](https://clinicaltrials.gov/study/NCT01315249) | QVA149 Versus Fluticasone/Salmeterol in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 523 | Novartis Investigative Site | 2011-03 – 2012-03 |
| [NCT00794157](https://clinicaltrials.gov/study/NCT00794157) | Confirmatory Study of Indacaterol in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 347 | Novartis Investigator Site · Novartis Investigative Site | 2008-11 – 2009-10 |
| [NCT01778062](https://clinicaltrials.gov/study/NCT01778062) | Indacaterol EfectIveness In COPD Patients With Tuberculosis History | Phase 3 | Completed | 136 | Novartis Investigative Site | 2013-02 – 2014-09 |
| [NCT01609478](https://clinicaltrials.gov/study/NCT01609478) | Efficacy, Safety and Pharmacokinetics of Indacaterol Acetate in Patients With Persistent Asthma | Phase 2 | Completed | 335 | Novartis Investigative Site | 2012-08 – 2013-07 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 8건이 확인되었고 그중 8건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-indacaterol_acetate-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201005169 | 온브리즈흡입용캡슐150마이크로그램(인다카테롤말레산염) | 흰색의 가루가 든 노란색을 띠는 투명한 흡입용 캡슐(흡입기인 브리즈헬러… | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201005169/EE) | 유효 |
| 201005170 | 온브리즈흡입용캡슐300마이크로그램(인다카테롤말레산염) | 흰색의 가루가 든 노란색을 띠는 투명한 흡입용 캡슐 (흡입기인 브리즈헬러… | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201005170/EE) | 유효 |

위 표는 허가 8건 중 2건입니다.

<!-- licenses:end -->

위 표에는 단일 성분 허가만 기재했습니다. 이 외에 복합제 허가 6건이 있으며, 복합제 허가는 단일 성분 약물의 허가 현황을 설명하는 근거로 사용하지 않았습니다.

<!-- review:begin kr-lf-20261225-indacaterol_acetate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Indacaterol Acetate의 자료에는 허가 8건이 있고, 그중 8건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M070188]모메타손푸로에이트\|[M265151]인다카테롤아세트산염 | 3 |
| 주성분 (MFDS 원문) | [M259646]글리코피로니움브롬화물\|[M070188]모메타손푸로에이트\|[M265151]인다카테롤아세트산염 | 2 |
| 주성분 (MFDS 원문) | [M250690]인다카테롤말레산염 | 2 |
| 주성분 (MFDS 원문) | [M259646]글리코피로니움브롬화물\|[M250690]인다카테롤말레산염 | 1 |
| 업체 | 한국노바티스(주) | 8 |
| 제형 구성 | 복합제 | 6 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 8건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-indacaterol_acetate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
NSIAD를 직접 다룬 임상시험이나 문헌이 없고, 기전상으로도 V2 수용체와 β2 수용체가 모두 cAMP 신호를 높이므로 유익한 효과를 기대하기 어렵습니다. 모델 점수만으로는 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- NSIAD에 대한 전임상 또는 기전 연구 (cAMP 신호 상호작용이 증상을 악화시키지 않는지 확인)
- 허가사항의 경고 및 금기 정보 확보
- 작용 기전(MOA) 상세 데이터 확보

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 8건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 8건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

