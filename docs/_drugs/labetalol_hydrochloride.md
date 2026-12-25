---
layout: default
title: Labetalol Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 545
evidence_level: L5
indication_count: 3
drugbank_id: DB00598
monitor_inn: "Labetalol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism"]
last_modified_at: 2026-12-19
description: "Labetalol Hydrochloride: 예측 신규 적응증 악성 고혈압성 신질환 (malignant hypertensive renal disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Labetalol Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Labetalol Hydrochloride: 악성 고혈압성 신질환 (malignant hypertensive renal disease)
{: .text-alpha }

## 한 문장 요약

Labetalol Hydrochloride는 알파-1 및 비선택적 베타 아드레날린 수용체를 함께 차단하는 혈압강하제입니다.
TxGNN 모델은 **악성 고혈압성 신질환(malignant hypertensive renal disease)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험과 문헌은 현재 **0건**입니다.
따라서 이 예측은 모델 예측 단계(L5)에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402816/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199702371/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202103092/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199302795/EE) |
| 예측 신규 적응증 | 악성 고혈압성 신질환 (malignant hypertensive renal disease) |
| TxGNN 예측 점수 | 0.9908 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 5건) |
| 허가 수 | 5건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 labetalol은 알파-1 차단과 비선택적 베타 차단을 겸한 약물로, 말초혈관 저항과 심박출량을 낮춰 혈압을 떨어뜨립니다.

악성 고혈압성 신질환은 심한 혈압 상승으로 신장이 손상되는 질환입니다. 혈압을 빠르게 조절하는 약물이 기전상 도움이 될 가능성은 있습니다. 다만 이 연결은 일반적인 약리 지식에 근거한 추정이며, 이번에 정리한 데이터로는 검증되지 않았습니다.

또한 labetalol은 이미 고혈압 응급 상황 전반에 임상적으로 쓰이는 약물이라, 이 예측이 진정한 재창출이라기보다 기존 사용 범위와 겹칠 수 있습니다. 허가사항과 진료지침으로 확인이 필요합니다.

<!-- review:begin kr-lt-20261225-labetalol_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Labetalol Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04205305](https://clinicaltrials.gov/study/NCT04205305) | Outcome in Patients Treated with Intraarterial Thrombectomy - OptiMAL Blood Pressure Control (OPTIMAL-BP) | Phase 4 | Completed | 306 | Department of Neurology, Yonsei University College of Medicine | 2020-06-18 – 2023-07-23 |
| [NCT06677970](https://clinicaltrials.gov/study/NCT06677970) | Outcome in Patients Treated With Endovascular Thrombectomy - optIMAL Blood Pressure Control 2 (OPTIMAL-BP 2) | Phase 3 | Recruiting | 176 | Department of Neurology, Yonsei University College of Medicine | 2024-10-01 – 2029-12-03 |
| [NCT01041066](https://clinicaltrials.gov/study/NCT01041066) | Nicardipine Versus Labetalol During Intubation | N/A | Unknown | 70 | Seoul National University Bundang Hospital | 2009-09 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-labetalol_hydrochloride-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199302795 | 라베신주사20밀리그람(라베탈롤염산염) | 무색내지 미황색의 투명한 용액이 들어있는 갈색앰플 주사제 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199302795/EE) | 유효 |
| 199702371 | 베타신주사(라베타롤염산염) | 무색투명한 액체가 든 갈색투명한 앰플 주사제이다 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199702371/EE) | 유효 |
| 202103092 | 라베탈주(라베탈롤염산염)(수출용) | 무색 또는 미황색의 투명한 용액이 들어있는 갈색 앰플 주사제 | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202103092/EE) | 유효 |
| 202402816 | 라베신주사(라베탈롤염산염)(수출용) | 무색 또는 미황색의 투명한 용액이 들어있는 갈색 앰플 주사제 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402816/EE) | 유효 |
| 199202474 | 라베신주사(라베탈롤염산염) | 무색 또는 미황색의 투명한 용액이 들어있는 갈색 앰플 주사제 | 명문제약(주) | — | 유효기간만료 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-labetalol_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Labetalol Hydrochloride의 자료에는 허가 5건이 있고, 그중 4건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M257566]라베탈롤염산염 | 3 |
| 주성분 (MFDS 원문) | [M257161]라베타롤염산염 | 1 |
| 업체 | 명문제약(주) | 2 |
| 업체 | 하나제약(주) | 1 |
| 업체 | 대한약품공업(주) | 1 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 4건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-labetalol_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
악성 고혈압성 신질환에 대한 임상시험과 문헌이 없고, 높은 TxGNN 점수(0.9908)는 모델 예측에 불과합니다. 기전 데이터와 허가사항 정보도 부족해 현 시점에서 진행 여부를 판단하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기 포함) 확보 및 분석
- 작용 기전(MOA) 데이터 보완
- 악성 고혈압성 신질환에 대한 임상시험 및 문헌 검색
- 기존 허가 적응증 및 진료지침과의 중복 여부 확인
- 약물 상호작용 데이터 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 4건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

