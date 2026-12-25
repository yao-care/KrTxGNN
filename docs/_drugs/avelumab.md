---
layout: default
title: Avelumab
parent: 모델 예측만 (L5)
nav_order: 108
evidence_level: L5
indication_count: 9
monitor_inn: "Avelumab"
predicted_indications: ["human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "adenosine deaminase deficiency", "reticular dysgenesis", "Immunoerythromyeloid hypoplasia", "non-severe combined immunodeficiency", "kidney pelvis sarcomatoid transitional cell carcinoma"]
last_modified_at: 2026-11-24
description: "Avelumab: 예측 신규 적응증 인간 헤르페스바이러스 8형 관련 종양 (human herpesvirus 8-related tumor) (근거 수준 L5). 기존 적응증: 1. 성인에서의 전이성 메르켈세포암 치료로 단독요법 2. 백금기반 화학요법치료에 질병이 진행되지 않은 국소…"
---

# Avelumab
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

## Avelumab: PD-L1 항체 → 인간 헤르페스바이러스 8형 관련 종양 (human herpesvirus 8-related tumor)
{: .text-alpha }

## 한 문장 요약

Avelumab은 PD-L1을 표적으로 하는 항체 의약품입니다. TxGNN 모델은 **인간 헤르페스바이러스 8형 관련 종양(human herpesvirus 8-related tumor)**에 효과가 있을 수 있다고 예측합니다. 다만 현재 이를 직접 뒷받침하는 임상시험이나 문헌은 확인되지 않았으며, 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 성인에서의 전이성 메르켈세포암 치료로 단독요법 2. 백금기반 화학요법치료에 질병이 진행되지 않은 국소 진행성 또는 전이성 요로상피세포암 성인 환자에서의 1차 단독유지요법 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201901720/EE)) |
| 예측 신규 적응증 | 인간 헤르페스바이러스 8형 관련 종양 (human herpesvirus 8-related tumor) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 Avelumab은 PD-L1을 차단하는 항체로, 종양이 면역 반응을 회피하는 경로를 풀어주는 면역관문억제제입니다.

인간 헤르페스바이러스 8형 관련 종양(카포시 육종, 원발성 삼출액 림프종 등)은 PD-L1 발현과 바이러스에 의한 면역 회피가 관찰될 수 있습니다. 따라서 면역관문 차단이 생물학적으로 가능성이 있는 접근입니다. 다른 PD-1/PD-L1 계열 약물에서 카포시 육종에 대한 활성이 보고된 바도 있습니다.

그러나 이번에 정리한 데이터에는 Avelumab에 대한 임상시험이나 문헌이 없습니다. 높은 TxGNN 점수(0.9997)는 모델 예측일 뿐이며, 실제 효능을 입증하는 근거가 아닙니다.

<!-- review:begin kr-lt-20261225-avelumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Avelumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02576574](https://clinicaltrials.gov/study/NCT02576574) | Avelumab in First-line NSCLC (JAVELIN Lung 100) | Phase 3 | Completed | 1214 | Yonsei University Wonju Severance Christian Hospital · Inje University Haeundae Paik Hospital · National Cancer Center 외 16곳 | 2015-10-29 – 2024-01-29 |
| [NCT02718417](https://clinicaltrials.gov/study/NCT02718417) | Avelumab in Previously Untreated Patients With Epithelial Ovarian Cancer (JAVELIN OVARIAN 100) | Phase 3 | Terminated | 998 | Center for Uterine Cancer, National Cancer Center · Clinical Trial Pharmacy, National Cancer Center · CHA Bundang Medical Center, CHA University, Clinical Trial Pharmacy 외 12곳 | 2016-05-19 – 2019-05-16 |
| [NCT02684006](https://clinicaltrials.gov/study/NCT02684006) | A Study of Avelumab With Axitinib Versus Sunitinib In Advanced Renal Cell Cancer (JAVELIN Renal 101) | Phase 3 | Completed | 886 | Clinical Trial Pharmacy, National Cancer Center · National Cancer Center · Seoul National University Bundang Hospital, Clinical Pharmacy 외 12곳 | 2016-03-23 – 2024-06-26 |
| [NCT02395172](https://clinicaltrials.gov/study/NCT02395172) | Avelumab in Non-Small Cell Lung Cancer (JAVELIN Lung 200) | Phase 3 | Completed | 792 | Chungbuk National University Hospital · Chonnam National University Hwasun Hospital · Gachon University Gil Medical Center 외 7곳 | 2015-03-24 – 2019-12-03 |
| [NCT02603432](https://clinicaltrials.gov/study/NCT02603432) | A Study Of Avelumab In Patients With Locally Advanced Or Metastatic Urothelial Cancer (JAVELIN Bladder 100) | Phase 3 | Completed | 700 | National Cancer Center - Clinical Trial Pharmacy · National Cancer Center Urology center for Prostate Cancer · Seoul National University Bundang Hospital, Clinical Pharmacy 외 8곳 | 2016-04-25 – 2023-03-28 |
| [NCT02952586](https://clinicaltrials.gov/study/NCT02952586) | Study To Compare Avelumab In Combination With Standard of Care Chemoradiotherapy (SoC CRT) Versus SoC CRT for Definitive Treatment In Patients With Lo… | Phase 3 | Terminated | 697 | Center for Proton Therapy, National Cancer Center · Center for Specific Organ Cancer, National Cancer Center · Department of Radiation Oncology, CHA Bundang Medical Center, CHA University 외 9곳 | 2016-11-28 – 2020-08-25 |
| [NCT02580058](https://clinicaltrials.gov/study/NCT02580058) | A Study Of Avelumab Alone Or In Combination With Pegylated Liposomal Doxorubicin Versus Pegylated Liposomal Doxorubicin Alone In Patients With Platinu… | Phase 3 | Completed | 566 | National Cancer Center · Clinical Trial Pharmacy, Keimyung University Dongsan Medical Center · Keimyung University Dongsan Medical Center 외 10곳 | 2015-12-21 – 2022-07-12 |
| [NCT02625610](https://clinicaltrials.gov/study/NCT02625610) | Avelumab in First-Line Maintenance Gastric Cancer (JAVELIN Gastric 100) | Phase 3 | Completed | 499 | National Cancer Center · Seoul National University Bundang Hospital · Chonnam National University Hwasun Hospital 외 9곳 | 2015-12-24 – 2021-06-03 |
| [NCT02625623](https://clinicaltrials.gov/study/NCT02625623) | Avelumab in Third-Line Gastric Cancer (JAVELIN Gastric 300) | Phase 3 | Completed | 371 | National Cancer Center · Seoul National University Bundang Hospital · Chonnam National University Hwasun Hospital 외 7곳 | 2015-12-28 – 2019-11-13 |
| [NCT03815643](https://clinicaltrials.gov/study/NCT03815643) | Avelumab Program Rollover Study | Phase 3 | Active Not Recruiting | 205 | Chungbuk National University Hospital · Chonnam National University Hwasun Hospital · National Cancer Center 외 6곳 | 2019-03-22 – 2027-04-30 |
| [NCT03642132](https://clinicaltrials.gov/study/NCT03642132) | Avelumab and Talazoparib in Untreated Advanced Ovarian Cancer (JAVELIN OVARIAN PARP 100) | Phase 3 | Terminated | 79 | Korea University Anam Hospital · Severance Hospital, Yonsei University Health System · Asan Medical Center 외 3곳 | 2018-07-19 – 2021-12-22 |
| [NCT05059522](https://clinicaltrials.gov/study/NCT05059522) | Continued Access Study for Participants Deriving Benefit in Pfizer-Sponsored Avelumab Parent Studies That Are Closing | Phase 3 | Active Not Recruiting | 77 | Gachon University Gil Medical Center · National Cancer Center · Seoul National University Bundang Hospital 외 3곳 | 2021-09-29 – 2026-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 34건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-avelumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201901720 | 바벤시오주(아벨루맙) | 맑고 무색 내지 미황색의 액체가 무색투명한 바이알에 충전된 주사제로, 실… | 머크(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201901720/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-avelumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Avelumab의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M264740]아벨루맙 | 1 |
| 업체 | 머크(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-avelumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 다음 3개 약물과 주요(Major) 등급 상호작용이 보고되어 있습니다.
  - Lenalidomide
  - Pomalidomide
  - Thalidomide

그 밖의 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 예측을 직접 뒷받침하는 임상시험과 문헌이 없어 근거 수준이 L5(모델 예측만 존재)입니다. 기전상 가능성은 있으나 아직 검증된 바가 없습니다.

**진행하려면 필요한 것:**
- 인간 헤르페스바이러스 8형 관련 종양(카포시 육종 등)에서 Avelumab을 직접 평가한 임상시험 및 문헌 확보
- 허가 적응증 본문, 경고 및 금기 등 허가사항 정보 확보
- 상세한 작용 기전(MOA) 데이터 보완
- 면역 관련 이상반응을 포함한 안전성 모니터링 계획 수립

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

