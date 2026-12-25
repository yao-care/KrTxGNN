---
layout: default
title: Brolucizumab
parent: 모델 예측만 (L5)
nav_order: 158
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "BROLUCIZUMAB"
predicted_indications: ["mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "esophageal varices without bleeding", "esophageal varices with bleeding", "exocrine pancreatic insufficiency"]
description: "Brolucizumab: 예측 신규 적응증 핵 DNA 이상에 의한 미토콘드리아 산화적 인산화 장애 (mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies) (근거 수준 L5). 기존 적응증: https://nedrug.mfds.go.kr/pbp/cmn/pdfDownloa…"
---

# Brolucizumab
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

## Brolucizumab: 핵 DNA 이상에 의한 미토콘드리아 산화적 인산화 장애 (mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies)
{: .text-alpha }

## 한 문장 요약

Brolucizumab은 VEGF-A를 억제하는 단쇄 항체 절편(scFv) 제제로, 안구 내(유리체 내) 주사용으로 허가되어 한국에서 시판 중입니다.
TxGNN 모델은 **핵 DNA 이상에 의한 미토콘드리아 산화적 인산화 장애**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다.
즉, 이 예측은 모델 예측 단계(L5)에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 신생혈관성 (습성) 연령관련 황반변성의 치료 당뇨병성 황반부종의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202004402/EE)) |
| 예측 신규 적응증 | 핵 DNA 이상에 의한 미토콘드리아 산화적 인산화 장애 (mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies) |
| TxGNN 예측 점수 | 0.9967 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

> 참고: 같은 약물에 대해 다음 예측도 있었으나 모두 근거가 없습니다: 식도 정맥류(출혈 없음/출혈 동반, 각 0.9912), 외분비 췌장 기능부전(0.9907).

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Brolucizumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “브롤루시주맙은 인간 VEGF 억제제이다. 브롤루시주맙은 VEGF-A의 세 가지 주요 동형(예: VEGF 110, VEGF 121 및 VEGF 165)에 결합하여 수용체 VEGFR-1 및 VEGFR-2와의 상호작용을 차단한다. VEGF-A를 억제함으로써 브롤루시주맙은 내피세포 증식, 신생혈관 형성 및 혈관 투과성을 억제한다.” 영어 원문: "Brolucizumab is a human VEGF inhibitor. Brolucizumab binds to the three major isoforms of VEGF-A (e.g., VEGF 110, VEGF 121, and VEGF 165 ), thereby preventing interaction with receptors VEGFR-1 and VEGFR-2. By inhibiting VEGF-A, brolucizumab suppresses endothelial cell proliferation, neovascularization, and vascular permeability." ([DailyMed: Beovu (brolucizumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d1dc1fa-a2d3-46ed-9e9a-c1a036590d3d), 버전 2026-10-26; 확인일 2026-11-19). 알려진 정보에 따르면 brolucizumab은 VEGF-A를 표적으로 하는 항체 절편이며, 안구 내 투여용으로 허가된 단일 성분 제제입니다.

핵 DNA 이상에 의한 미토콘드리아 산화적 인산화 장애는 호흡사슬의 조립 또는 기능 결손이 원인이며, VEGF 신호와는 직접적인 관련이 없습니다. 따라서 **현재까지 확립된 기전적 연결고리는 없습니다.** 0.9967이라는 높은 점수는 TxGNN 모델(딥러닝)에서 나온 값으로, 모델이 관련 질환 간에 학습한 유사성을 반영할 수 있으며 생물학적 근거가 아닙니다.

<!-- review:begin kr-lt-20261225-brolucizumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Brolucizumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04005352](https://clinicaltrials.gov/study/NCT04005352) | Study to Assess the Efficacy and Safety of Brolucizumab 6mg Compared to Aflibercept 2 mg in a Treat-to-control Regimen (TALON) | Phase 3 | Completed | 734 | Novartis Investigative Site | 2019-09-25 – 2022-09-09 |
| [NCT04278417](https://clinicaltrials.gov/study/NCT04278417) | Study of Efficacy and Safety of Brolucizumab Versus Panretinal Photocoagulation Laser in Patients With Proliferative Diabetic Retinopathy | Phase 3 | Completed | 689 | Novartis Investigative Site | 2020-11-19 – 2024-08-19 |
| [NCT03481660](https://clinicaltrials.gov/study/NCT03481660) | A Study of the Efficacy and Safety of Brolucizumab vs. Aflibercept in Patients With Visual Impairment Due to Diabetic Macular Edema | Phase 3 | Completed | 360 | Novartis Investigative Site | 2018-07-27 – 2021-06-08 |
| [NCT04597632](https://clinicaltrials.gov/study/NCT04597632) | An Extension Study Assessing the Efficacy and Safety of Brolucizumab in a Treat-to-Control Regimen in Patients With Neovascular Age-related Macular De… | Phase 3 | Completed | 248 | Novartis Investigative Site | 2020-12-16 – 2023-03-28 |
| [NCT05666804](https://clinicaltrials.gov/study/NCT05666804) | Study Assessing the Efficacy and Safety of a Personalized Monotherapy Regimen of Brolucizumab in Patients With Symptomatic Macular Polypoidal Choroida… | Phase 3 | Completed | 148 | Novartis Investigative Site | 2023-02-06 – 2025-09-10 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-brolucizumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202004402 | 비오뷰주(브롤루시주맙) | 투명하거나 옅은 유백광이 있는 무색 또는 엷은 황갈색의 액이 무색 투명한… | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202004402/EE) | 유효 |
| 202005466 | 비오뷰프리필드시린지(브롤루시주맙) | 투명하거나 옅은 유백광이 있는 무색 또는 엷은 황갈색의 액이 무색투명한… | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202005466/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-brolucizumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Brolucizumab의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M278892]브롤루시주맙 | 2 |
| 업체 | 한국노바티스(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-brolucizumab-1 -->

## 안전성 고려사항

- **지식 그래프 기반 금기 질환**(허가 문서가 아닌 TxGNN 지식 그래프 기준): 포도막염, 홍채 질환, 섬모체 질환, 범포도막염, 안구 감염성 질환, 결막염
- **참고 위험(예측 적응증 관련)**: 항 VEGF 제제는 출혈 및 혈전색전 위험이 우려되므로, 특히 출혈이 동반된 식도 정맥류에서는 안전성 방향이 불리할 수 있습니다.

그 외 경고·금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
임상시험과 문헌이 전혀 없고 기전적 연결고리도 확인되지 않아, 높은 TxGNN 점수만으로는 재창출을 추진하기 어렵습니다. 또한 안구 내 투여용 제제라 전신 노출 및 출혈 관련 안전성 문제가 있습니다.

**진행하려면 필요한 것:**
- 허가 적응증 본문 및 허가사항의 경고·금기 정보 확보
- 작용 기전(MOA) 데이터 보완
- 미토콘드리아 질환과 VEGF 경로의 연관성을 보여주는 전임상 또는 기전 연구
- 투여 경로 적합성 평가(안구 내 투여 제제의 전신 적용 가능성)
- 관련 임상시험 및 문헌 근거 재검색

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Beovu (brolucizumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d1dc1fa-a2d3-46ed-9e9a-c1a036590d3d) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

