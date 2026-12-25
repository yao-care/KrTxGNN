---
layout: default
title: Rifabutin
parent: 모델 예측만 (L5)
nav_order: 652
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Rifabutin"
predicted_indications: ["HIV infectious disease", "multiple endocrine neoplasia", "sclerosing cholangitis", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "conjunctivitis", "leprosy", "endocarditis", "pneumocystosis", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection"]
description: "Rifabutin: 예측 신규 적응증 HIV 감염증 (HIV infectious disease) (근거 수준 L5). 기존 적응증: 1. CD4 림프구수가 200cells/μL 이하의 면역기능저하환자에 있어서 Mycobacterium…"
---

# Rifabutin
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

## Rifabutin: HIV 감염증 (HIV infectious disease)
{: .text-alpha }

## 한 문장 요약

Rifabutin은 세균의 RNA 중합효소(rpoB)를 억제하는 리파마이신계 항생제입니다.
TxGNN 모델은 **HIV 감염증(HIV infectious disease)**에 효과가 있을 수 있다고 예측하지만, 현재까지의 임상시험과 문헌은 HIV 감염 환자의 결핵·MAC 등 기회감염을 다루거나 항레트로바이러스제와의 약물 상호작용을 평가한 것이며, HIV 감염 자체를 치료한 연구는 없어 근거 수준은 **L5**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. CD4 림프구수가 200cells/μL 이하의 면역기능저하환자에 있어서 Mycobacterium avium intracellularecomplex(MAC) 감염억제 2. 비결핵성 마이코박테리아에 의한 감염증 3. 폐결핵 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400200/EE)) |
| 예측 신규 적응증 | HIV 감염증 (HIV infectious disease) |
| TxGNN 예측 점수 | 0.9988 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 Rifabutin은 세균 DNA 의존성 RNA 중합효소(rpoB)를 억제하는 리파마이신계 약물이며, 항레트로바이러스 작용은 없습니다.

HIV 환자에서 Rifabutin의 가치는 HIV 자체를 억제하는 데 있지 않고, 결핵과 MAC(Mycobacterium avium complex) 같은 기회감염의 치료와 예방에 있습니다. 또한 Rifampin보다 CYP3A4 유도 작용이 약해, 용량 조절을 전제로 프로테아제 억제제 등 항레트로바이러스제와 함께 쓸 수 있습니다.

따라서 모델의 높은 예측 점수는 HIV 환자군과의 연관성을 반영한 것으로 보이며, HIV 감염 자체에 대한 치료 효과를 뒷받침하는 기전적 근거는 확인되지 않았습니다.

## 임상시험 근거

수집된 시험은 대부분 HIV 환자의 결핵·MAC 치료/예방 또는 약물 상호작용(PK) 평가이며, HIV 감염 자체를 치료 대상으로 한 시험은 없습니다. 관련성이 높은 시험을 정리했습니다.

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00002101](https://clinicaltrials.gov/study/NCT00002101) | Phase 3 | 완료 | 450 | AIDS 환자의 MAC 균혈증에서 clarithromycin/ethambutol에 Rifabutin 두 용량 또는 위약을 비교 |
| [NCT00001047](https://clinicaltrials.gov/study/NCT00001047) | Phase 3 | 완료 | 400 | AIDS 환자의 파종성 MAC에서 4가지 병용요법(Rifabutin 또는 clofazimine 포함) 비교 |
| [NCT00001030](https://clinicaltrials.gov/study/NCT00001030) | Phase 3 | 완료 | 1100 | HIV 환자의 MAC 예방에서 clarithromycin, Rifabutin, 병용 비교 |
| [NCT00002122](https://clinicaltrials.gov/study/NCT00002122) | Phase 3 | 완료 | 720 | HIV 환자의 파종성 MAC 예방에서 azithromycin·Rifabutin 단독/병용 비교 |
| [NCT00001995](https://clinicaltrials.gov/study/NCT00001995) | 해당 없음 | 완료 | 200 | AIDS 환자의 MAC 균혈증에서 Rifabutin 요법의 이중맹검 무작위 시험 |
| [NCT00001058](https://clinicaltrials.gov/study/NCT00001058) | Phase 2 | 완료 | 246 | AIDS 환자의 파종성 MAC에서 clarithromycin 기반 3가지 병용요법 비교 |
| [NCT00651066](https://clinicaltrials.gov/study/NCT00651066) | Phase 2 | 완료 | 47 | 베트남 결핵/HIV 환자에서 Rifabutin과 항레트로바이러스 요법의 약동학 |
| [NCT00640887](https://clinicaltrials.gov/study/NCT00640887) | Phase 2 | 완료 | 48 | 남아프리카 결핵/HIV 환자에서 Rifabutin과 항레트로바이러스 요법의 약동학 |
| [NCT00810446](https://clinicaltrials.gov/study/NCT00810446) | 해당 없음 | 완료 | 72 | HIV 환자에서 Mycobutin 사용 시 시판 후 안전성 조사 |
| [NCT00000877](https://clinicaltrials.gov/study/NCT00000877) | Phase 1 | 완료 | 31 | Indinavir와 Rifabutin의 정상 상태 약물 상호작용 |

## 문헌 근거

대부분 HIV 환자의 결핵·MAC 관리, 약물 상호작용, 약동학에 관한 문헌이며, HIV 감염 자체의 치료 효과를 평가한 연구는 없습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [28233512](https://pubmed.ncbi.nlm.nih.gov/28233512/) | 2017 | Review | Microbiol Spectr | HIV와 결핵의 상호 영향 및 병용 치료 고찰 |
| [17181373](https://pubmed.ncbi.nlm.nih.gov/17181373/) | 2006 | Review | Drugs | HIV/결핵 동시감염의 실용적 치료 접근, 리파마이신과 항레트로바이러스제의 상호작용 |
| [21819645](https://pubmed.ncbi.nlm.nih.gov/21819645/) | 2012 | 문헌 분석 | Int J Tuberc Lung Dis | 프로테아제 억제제 포함 ART와 결핵 치료에서 Rifabutin의 대체 가능성 |
| [33294914](https://pubmed.ncbi.nlm.nih.gov/33294914/) | 2021 | Cohort | J Antimicrob Chemother | 결핵/HIV 동시감염 소아에서 Rifabutin 약동학과 안전성 |
| [31139825](https://pubmed.ncbi.nlm.nih.gov/31139825/) | 2019 | Cohort | J Antimicrob Chemother | 소아에서 Rifabutin의 안전성과 효능, 중성구감소증 우려 |
| [36385424](https://pubmed.ncbi.nlm.nih.gov/36385424/) | 2023 | PK 모델링 | Br J Clin Pharmacol | Rifabutin과 dolutegravir 병용 시 집단 약동학 모델 |
| [10456381](https://pubmed.ncbi.nlm.nih.gov/10456381/) | 1999 | Review | Drug Saf | MAC 감염 치료제의 위험-이익 평가 |
| [9093233](https://pubmed.ncbi.nlm.nih.gov/9093233/) | 1997 | Review | Med Clin North Am | AIDS 환자의 비결핵 마이코박테리아 감염과 치료 |

<!-- review:begin kr-lt-20261225-rifabutin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Rifabutin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04630145](https://clinicaltrials.gov/study/NCT04630145) | A Study of Bedaquiline Administered as Part of a Treatment Regimen With Clarithromycin and Ethambutol in Adult Patients With Treatment-refractory Myco… | Phase 2/3 | Completed | 129 | Chonnam National University Hospital · The Catholic University of Korea, Incheon St. Mary's Hospital · Asan Medical Center 외 1곳 | 2021-01-08 – 2025-11-14 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-rifabutin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200400200 | 유유마이코부틴캡슐(리파부틴) | 적자색 가루가 들어있는 상하부 적갈색의 경질캡슐제 | (주)유유제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400200/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

해당 약물은 항종양약이 아니므로 이 섹션은 적용되지 않습니다.

<!-- review:begin kr-lf-20261225-rifabutin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Rifabutin의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M089091]리파부틴 | 1 |
| 업체 | (주)유유제약 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-rifabutin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 수집된 상호작용 정보는 총 100건이며, 이 중 대표 항목은 다음과 같습니다.
  - 주요(Major): Eliglustat
  - 중등도(Moderate): Clarithromycin, Doxycycline, Metronidazole, Morphine, Aprepitant, Pioglitazone, Dexamethasone, Hydrocortisone 등
  - 경미(Minor): Dolasetron
- 임상시험·문헌에서는 항레트로바이러스제(프로테아제 억제제, 신약 후보 등)와의 병용 시 약물 농도 변화가 반복적으로 평가되었으며, 소아에서 중성구감소증이 보고되었습니다.

그 외 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
수집된 연구는 HIV 환자의 결핵·MAC 치료/예방과 약물 상호작용에 관한 것이며, HIV 감염 자체를 치료 대상으로 한 연구가 없습니다. Rifabutin에는 항레트로바이러스 기전이 없어 높은 예측 점수(0.9988)만으로는 HIV 감염증 적응증을 뒷받침하기 어렵습니다.

**진행하려면 필요한 것:**
- HIV 감염 자체에 대한 효과를 평가한 직접적인 임상시험 또는 전임상 근거
- 상세한 작용 기전(MOA) 데이터 확보
- 허가사항의 경고 및 금기 정보 확인
- 항레트로바이러스제 병용 시 상호작용 관리 계획

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

