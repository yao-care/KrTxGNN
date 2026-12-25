---
layout: default
title: Varenicline
parent: 모델 예측만 (L5)
nav_order: 779
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Varenicline: 예측 신규 적응증 편두통 (Migraine Disorder) (근거 수준 L5). 기존 적응증: 금연치료의 보조요법"
monitor_inn: "varenicline"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "congenital hypotrichosis milia", "hypotrichosis simplex of the scalp", "diffuse alopecia areata", "alopecia", "open-angle glaucoma", "primary hereditary glaucoma", "headache disorder", "pulmonary hypertension"]
---

# Varenicline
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

## Varenicline: 금연 치료제에서 편두통으로 (예측 단계)
{: .text-alpha }

## 한 문장 요약

Varenicline은 니코틴 수용체에 작용하는 약물로, 한국에서 금연 보조 치료에 사용되는 것으로 알려져 있습니다(허가 적응증 원문은 이번 데이터에 텍스트로 포함되어 있지 않습니다).
TxGNN 모델은 **편두통(migraine disorder)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 지지하는 **임상시험은 0건**이며 관련 문헌 1건도 심정지 증례 보고로 효능 근거가 아닌 안전성 신호입니다.
따라서 현재는 모델 예측만 있는 단계(L5)입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 금연치료의 보조요법 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202301090/EE)) |
| 예측 신규 적응증 | 편두통 (Migraine Disorder) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 4건) |
| 허가증 수 | 4건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Varenicline 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Varenicline은 α4β2 신경세포 니코틴성 아세틸콜린 수용체에 높은 친화도와 선택성으로 결합한다. 금연에 대한 CHANTIX의 효능은 니코틴 수용체의 α4β2 아형에서의 varenicline 활성에 기인하는 것으로 여겨지며, varenicline은 이 수용체에 결합하여 작용제 활성을 나타내는 동시에 니코틴이 이 수용체에 결합하는 것을 막는다.” 영어 원문: "Varenicline binds with high affinity and selectivity at α4β2 neuronal nicotinic acetylcholine receptors. The efficacy of CHANTIX in smoking cessation is believed to be the result of varenicline's activity at α4β2 sub-type of the nicotinic receptor where its binding produces agonist activity, while simultaneously preventing nicotine binding to these receptors." ([DailyMed: Chantix (varenicline tartrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ff4f27-5185-4881-a749-c6b7a0ca5696), 버전 2026-01-23; 확인일 2026-11-19). 다만 일반적으로 varenicline은 α4β2 니코틴성 아세틸콜린 수용체의 부분 작용제이며 α7 수용체에서는 완전 작용제로 알려져 있습니다. 니코틴성 콜린 신호가 삼차신경혈관 경로와 중추 통증 처리에 영향을 줄 가능성은 이론적으로 가능합니다.

그러나 varenicline이 편두통에 효과가 있다는 직접 근거는 없습니다. 오히려 두통은 varenicline의 흔한 이상반응으로 보고되어 있어 이득 가능성에 불리한 정보입니다. 높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 산출한 계산상 예측이며, 관련 질환 간에 모델이 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [19585710](https://pubmed.ncbi.nlm.nih.gov/19585710/) | 2009 | 증례 보고 | Therapie | Varenicline 투여 중 심정지 증례. 효능 근거가 아닌 안전성 신호 |

<!-- review:begin kr-lt-20261225-varenicline-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Varenicline을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00691483](https://clinicaltrials.gov/study/NCT00691483) | Randomized Study Comparing the Efficacy and Safety of Varenicline Tartrate to Placebo in Smoking Cessation When Subjects Are Allowed to Set Their Own… | Phase 4 | Completed | 659 | Pfizer Investigational Site | 2008-09 – 2009-12 |
| [NCT01312909](https://clinicaltrials.gov/study/NCT01312909) | Smoking Cessation Study In Healthy Adolescent Smokers | Phase 4 | Completed | 312 | Hallym University Sacred Heart Hospital · Seoul National University Bundang Hospital · The Catholic University of Korea St. Vincent Hospital 외 1곳 | 2011-04 – 2018-01 |
| [NCT00282984](https://clinicaltrials.gov/study/NCT00282984) | Efficacy and Safety of Varenicline in Smokers With Cardiovascular Disease Who Wish to Quit Smoking | Phase 3 | Completed | 714 | Pfizer Investigational Site | 2006-02 – 2008-08 |
| [NCT00141167](https://clinicaltrials.gov/study/NCT00141167) | A Twelve-Week Study of Varenicline for Safety and Efficacy in Comparison With Placebo for Smoking Cessation | Phase 3 | Completed | 250 | Pfizer Investigational Site | 2005-02 – 2006-01 |
| [NCT00523445](https://clinicaltrials.gov/study/NCT00523445) | The Effects of Varenicline on Cognitive Function in Patients With Schizophrenia | Phase 3 | Completed | 120 | Dongrae Hospital · Jamyeong · Busan Paik Hospital 외 2곳 | 2007-09 – 2009-07 |
| [NCT00744978](https://clinicaltrials.gov/study/NCT00744978) | Evaluation of the Efficacy of Varenicline on Cognition, Safety, Tolerability and Pharmacokinetics in Subjects With Mild-to-Moderate Alzheimer's Diseas… | Phase 2 | Completed | 66 | Pfizer Investigational Site | 2009-07 – 2010-11 |
| [NCT04631874](https://clinicaltrials.gov/study/NCT04631874) | A Clinical Trial to Compare Pharmacokinetics of the "CDFF0318" and "Champix Tab. 1mg" | Phase 1 | Completed | 32 | Chungbuk National University Hospital | 2019-07-24 – 2020-05-01 |
| [NCT04018378](https://clinicaltrials.gov/study/NCT04018378) | A Clinical Study to Evaluate the Pharmacokinetics, Safety and Tolerability of HIP1502 | Phase 1 | Completed | 30 | Dept. of Clinical Pharmacology & Toxicology, Anam Hospital, Korea University College of Medicine | 2017-01-06 – 2018-09-17 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 8건이 확인되었고 그중 8건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-varenicline-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202301090 | 노코틴정0.5밀리그램(바레니클린옥살산염수화물) | 흰색의 장방형 필름코팅정 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202301090/EE) | 유효 |
| 202301089 | 노코틴정1밀리그램(바레니클린옥살산염수화물) | 연한 파란색의 장방형 필름코팅정 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202301089/EE) | 유효 |

위 표는 허가 4건 중 2건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-varenicline-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Varenicline의 자료에는 허가 4건이 있고, 그중 2건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M265225]바레니클린옥살산염수화물 | 2 |
| 업체 | 한미약품(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-varenicline-1 -->

## 안전성 고려사항

- **지식 그래프상 금기 관련 질환** (허가사항이 아닌 TxGNN 지식 그래프 기반): 불안장애, 신경증, 기분부전장애, 양극성장애, 주요 정동장애, 물질 남용/의존, 급성 관상동맥증후군, 말초혈관질환, 간헐적 파행, 말초동맥질환, 조현병
- **약물 상호작용**: 총 104건이 확인되었습니다. 이 중 Cimetidine은 경미(Minor) 수준이며, 그 외 Phentermine, Metformin, Glimepiride, Morphine, Omeprazole, Simvastatin, Prednisone, Epinephrine 등 다수는 등급이 미분류(Unknown)입니다.
- 편두통 예측과 관련하여, 두통이 varenicline의 흔한 이상반응으로 보고되어 있고 심정지 증례 보고도 있어 주의가 필요합니다.

허가사항의 경고 및 금기는 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
편두통에 대한 임상시험과 효능 문헌이 없고, 두통이 오히려 이상반응으로 알려져 있어 예측을 뒷받침하지 못합니다. 높은 TxGNN 점수만으로는 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 원문 확보 및 분석
- 작용 기전(MOA) 데이터 보완
- 편두통에서의 전임상 또는 기전 연구 근거
- 두통 이상반응 위험과 이득의 비교 평가
- 정신과 질환 및 심혈관 질환 환자에 대한 안전성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Chantix (varenicline tartrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ff4f27-5185-4881-a749-c6b7a0ca5696) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 8건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

