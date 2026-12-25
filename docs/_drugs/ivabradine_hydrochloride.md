---
layout: default
title: Ivabradine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 534
evidence_level: L5
indication_count: 6
drugbank_id: DB09083
monitor_inn: "Ivabradine"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-12-19
description: "Ivabradine Hydrochloride: 예측 신규 적응증 다모증 (hypertrichosis (disease)) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Ivabradine Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **6** 건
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

## Ivabradine Hydrochloride: 다모증 (hypertrichosis (disease))
{: .text-alpha }

## 한 문장 요약

Ivabradine Hydrochloride는 심장 동방결절의 HCN 채널(If 전류)을 억제하는 약물입니다.
TxGNN 모델은 **다모증(hypertrichosis (disease))**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200906066/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200906065/EE) |
| 예측 신규 적응증 | 다모증 (hypertrichosis (disease)) |
| TxGNN 예측 점수 | 0.9979 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ivabradine Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Corlanor는 심박수를 조절하는 심장 박동조율 I f 전류를 담당하는 과분극 활성화 고리형 뉴클레오티드 개폐(HCN) 채널을 차단한다. 임상 전기생리학 연구에서 심장 효과는 동방(SA) 결절에서 가장 두드러졌으나, PR 간격 연장과 마찬가지로 AH 간격 연장도 발생하였다.” 영어 원문: "Corlanor blocks the hyperpolarization-activated cyclic nucleotide-gated (HCN) channel responsible for the cardiac pacemaker I f current, which regulates heart rate. In clinical electrophysiology studies, the cardiac effects were most pronounced in the sinoatrial (SA) node, but prolongation of the AH interval has occurred as has PR interval prolongation." ([DailyMed: Corlanor (ivabradine) prescribing information, Amgen Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92018a65-38f6-45f7-91d4-a34921b81d0d), 버전 2026-11-09; 확인일 2026-12-19). 알려진 정보에 따르면 Ivabradine은 동방결절의 HCN4 채널을 주로 억제하여 심박수를 낮추는 약물입니다. HCN 채널은 모낭 등 다른 조직에도 발현되지만, HCN 억제와 모발 성장 조절 사이에 확립된 연관성은 없습니다.

따라서 기전상 타당성은 약하며 검증되지 않았습니다. 높은 예측 점수(0.9979)는 모델 내부의 예측값일 뿐 생물학적 근거를 의미하지 않습니다. 같은 목록의 Ambras형 다모증은 TRPS1 발현에 영향을 주는 유전체 재배열과 관련되어 있으며, 이는 Ivabradine의 알려진 표적이 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-ivabradine_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ivabradine Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01804010](https://clinicaltrials.gov/study/NCT01804010) | Pharmacokinetic, Pharmacodynamic Profiles and Safety After Oral Administration of Ivabradine in Male Healthy Korean Volunteers | Phase 1 | Completed | 48 | Asan Medical Center | 2007-05 – 2007-11 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ivabradine_hydrochloride-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200906065 | 프로코라란정7.5밀리그램(이바브라딘염산염) | 한 면에 모양, 다른 면에 “7.5” 가 새겨진 흐린 노란주황색의 삼각형… | 한국세르비에(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200906065/EE) | 유효 |
| 200906066 | 프로코라란정5밀리그램(이바브라딘염산염) | 한 면에 모양, 다른 면에 “5” 가 새겨진 흐린 노란주황색의 장방형 필… | 한국세르비에(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200906066/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-ivabradine_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ivabradine Hydrochloride의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M245775]이바브라딘염산염 | 2 |
| 업체 | 한국세르비에(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ivabradine_hydrochloride-1 -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
다모증에 대한 임상시험과 문헌이 전혀 없고, 기전적 연관성도 확인되지 않아 근거 수준은 L5(모델 예측만 존재)입니다. 현재로서는 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 상호작용) 확보 및 안전성 검토
- 작용 기전(MOA) 데이터 확보
- HCN 채널과 모낭 생물학의 연관성을 보여주는 전임상 또는 기전 연구
- 다모증 환자를 대상으로 한 근거 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Corlanor (ivabradine) prescribing information, Amgen Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92018a65-38f6-45f7-91d4-a34921b81d0d) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

