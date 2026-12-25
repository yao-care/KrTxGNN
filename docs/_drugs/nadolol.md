---
layout: default
title: Nadolol
parent: 모델 예측만 (L5)
nav_order: 535
evidence_level: L5
indication_count: 4
monitor_inn: "NADOLOL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
last_modified_at: 2026-11-24
description: "Nadolol: 예측 신규 적응증 악성 고혈압성 신장질환 (malignant hypertensive renal disease) (근거 수준 L5). 기존 적응증: 고혈압, 협심증, 빈맥성부정맥, 편두통의 예방, 갑상선중독증(갑상선기능항진증의 완화 및 갑상선 수술전…"
---

# Nadolol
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

## Nadolol: 비선택적 베타차단제 → 악성 고혈압성 신장질환 (malignant hypertensive renal disease)
{: .text-alpha }

## 한 문장 요약

Nadolol은 비선택적 베타아드레날린 차단제 계열의 약물입니다. TxGNN 모델은 **악성 고혈압성 신장질환(malignant hypertensive renal disease)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험은 0건, 문헌도 0편**으로 모델 예측 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 고혈압, 협심증, 빈맥성부정맥, 편두통의 예방, 갑상선중독증(갑상선기능항진증의 완화 및 갑상선 수술전 처치제) ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201604248/EE)) |
| 예측 신규 적응증 | 악성 고혈압성 신장질환 (malignant hypertensive renal disease) |
| TxGNN 예측 점수 | 0.9959 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Nadolol 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “나돌롤은 비선택적 베타-아드레날린 수용체 차단제이다. 임상약리 연구에서 안정 시 및 운동 시 심박수 및 심박출량 감소, 안정 시 및 운동 시 수축기 및 이완기 혈압 감소, 이소프로테레놀 유발 빈맥의 억제, 반사성 기립성 빈맥의 감소를 나타냄으로써 베타 차단 활성이 입증되었다.” 영어 원문: "Nadolol is a nonselective beta-adrenergic receptor blocking agent. Clinical pharmacology studies have demonstrated beta-blocking activity by showing reduction in heart rate and cardiac output at rest and on exercise, reduction of systolic and diastolic blood pressure at rest and on exercise, inhibition of isoproterenol-induced tachycardia, and reduction of reflex orthostatic tachycardia." ([DailyMed: nadolol prescribing information, BluePoint Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f11553f1-18ec-41b0-a7ad-1c9f21ef2c9f), 버전 2026-09-07; 확인일 2026-11-19). 알려진 정보에 따르면 nadolol은 베타 수용체를 차단하여 심박수와 혈압을 낮추는 약물입니다. 이 혈압 강하 작용과 레닌-안지오텐신 축 억제를 통해 고혈압성 신장 손상을 줄일 가능성이 이론적으로 제기됩니다.

다만 이 예측은 근거가 독립적이지 않습니다. 같은 계열의 신혈관성 질환 항목과 거의 같은 점수(약 0.9959)를 보여, 서로 밀접하게 관련된 질환 분류에서 비롯된 신호일 가능성이 큽니다. 또한 nadolol은 신장으로 배설되므로 신장 기능이 저하된 환자에게는 용량 조절이 필요하며, 이는 추가적인 안전성 고려 사항입니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201604248 | 나도가드정40밀리그램(나도롤) | 흰색의 장방형 정제 | 주식회사큐엘파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201604248/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-nadolol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Nadolol의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M050112]나도롤 | 1 |
| 업체 | 주식회사큐엘파마 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-nadolol-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 보고서에 편집된 자료에서 총 100건의 상호작용이 확인되었으며, 그중 주요 항목은 다음과 같습니다.
  - 주의 필요(Major): Epinephrine
  - 중등도(Moderate): Hydrocortisone, Methscopolamine, Hyoscyamine, Bupropion, Triamcinolone, Morphine, Atropine, Dexamethasone, Betamethasone, Budesonide, Cimetidine, Canagliflozin, Dapagliflozin, Chlorpropamide 등
  - 경미(Minor): Acetylsalicylic acid, Clarithromycin, Magnesium oxide
- 허가사항의 경고 및 금기 정보는 이번 자료에 없으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
악성 고혈압성 신장질환에 대한 임상시험과 문헌이 전혀 없고 모델 예측 점수만 있어 근거 수준이 L5입니다. 인접 질환 항목과 점수가 동일하여 독립적인 신호로 보기도 어렵습니다.

**진행하려면 필요한 것:**
- 해당 질환에서 nadolol 또는 베타차단제를 직접 평가한 임상 및 전임상 연구
- 허가사항(경고, 금기)의 확보 및 분석
- 상세한 작용 기전(MOA) 데이터
- 신장 기능 저하 환자에 대한 용량 및 안전성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: nadolol prescribing information, BluePoint Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f11553f1-18ec-41b0-a7ad-1c9f21ef2c9f) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

