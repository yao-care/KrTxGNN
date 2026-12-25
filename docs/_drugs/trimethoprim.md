---
layout: default
title: Trimethoprim
parent: 모델 예측만 (L5)
nav_order: 767
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Trimethoprim: 예측 신규 적응증 점상 상피성 각결막염 (Punctate Epithelial Keratoconjunctivitis) (근거 수준 L5). 기존 적응증: 허가 적응증 문구는 확인되지 않았습니다(허가사항 문서 참조). 항균제로서 세균 감염 치료에 사용됩니다"
monitor_inn: "TRIMETHOPRIM"
predicted_indications: ["punctate epithelial keratoconjunctivitis"]
---

# Trimethoprim
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## Trimethoprim: 세균 감염증에서 점상 상피성 각결막염으로
{: .text-alpha }

## 한 문장 요약

Trimethoprim은 세균의 디하이드로엽산 환원효소(DHFR)를 억제하는 항균제로, 세균 감염 치료에 사용되어 왔습니다.
TxGNN 모델은 **점상 상피성 각결막염(Punctate Epithelial Keratoconjunctivitis)**에 효과가 있을 수 있다고 예측합니다. 다만 이 질환을 직접 뒷받침하는 **임상시험은 0건, 문헌도 0편**이어서 모델 예측 외의 근거는 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 허가 적응증 문구는 확인되지 않았습니다(허가사항 문서 참조). 항균제로서 세균 감염 치료에 사용됩니다. |
| 예측 신규 적응증 | 점상 상피성 각결막염 (Punctate Epithelial Keratoconjunctivitis) |
| TxGNN 예측 점수 | 0.9957 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 2건) |
| 허가증 수 | 2건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

Trimethoprim은 세균의 DHFR을 억제해 테트라하이드로엽산 합성을 차단하고, 이를 통해 세균 증식을 막습니다. 안과 영역에서는 polymyxin B와의 복합 점안액이 세균성 안구 표면 감염에 쓰이고 있습니다. 모델의 매우 높은 점수는 TxGNN 모델(딥러닝)이 산출한 값이며, 결막염 등 관련 질환 사이에서 모델이 학습한 유사성을 반영했을 수 있으나 생물학적 근거를 뜻하지는 않습니다.

그러나 기전상 연결은 약합니다. 점상 상피성 각결막염은 아데노바이러스 같은 **바이러스성 원인**이나 **면역 매개 기전**이 흔합니다. 항균 기전의 약물이 이런 원인에 직접 작용한다고 보기 어렵습니다. 따라서 높은 예측 점수는 근거가 충분하다는 뜻이 아니라, 유사 질환(세균성 결막염)과의 연관성이 반영된 결과로 해석하는 편이 안전합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-trimethoprim-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Trimethoprim을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05199324](https://clinicaltrials.gov/study/NCT05199324) | Early Oral Switch for Uncomplicated Gram-negative Bacteraemia | Phase 4 | Completed | 720 | Seoul National University Bandang Hospital · Samsung Medical Center | 2022-06-03 – 2026-07-23 |
| [NCT01599806](https://clinicaltrials.gov/study/NCT01599806) | Ceftazidime-Avibactam Compared With Doripenem Followed by Oral Therapy for Hospitalized Adults With Complicated UTIs (Urinary Tract Infections) | Phase 3 | Completed | 641 | Research Site | 2012-10 – 2014-08 |
| [NCT01595438](https://clinicaltrials.gov/study/NCT01595438) | Ceftazidime-Avibactam Compared With Doripenem Followed by Oral Therapy for Hospitalized Adults With Complicated UTIs (Urinary Tract Infections) | Phase 3 | Completed | 598 | Research Site | 2012-10 – 2014-08 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-trimethoprim-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197000049 | 셉트린정 | 흰색 또는 거의 흰색의 원형 정제 | 삼일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197000049/EE) | 유효 |

위 표는 허가 2건 중 1건입니다.

<!-- licenses:end -->

한국 허가 자료의 제품에는 경구 정제(셉트린정)가 있습니다(허가 건수와 상태는 빠른 개요와 위 표 참조). 점안 제형 허가는 이번 데이터에서 확인되지 않았으며, 안구 질환에 쓰려면 투여 경로 적합성을 별도로 검토해야 합니다.

<!-- review:begin kr-lic-20261201s-trimethoprim-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “한국에서 허가된 제형은 경구 정제 1건입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-trimethoprim-1 -->

<!-- review:begin kr-lf-20261225-trimethoprim-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Trimethoprim의 자료에는 허가 2건이 있고, 그중 1건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M051623]트리메토프림\|[M040283]설파메톡사졸 | 1 |
| 업체 | 삼일제약(주) | 1 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-trimethoprim-1 -->

## 안전성 고려사항

허가사항의 경고·금기 문구는 이번 데이터에서 확인되지 않았으므로 허가사항을 직접 참조하세요. 아래는 지식 그래프에서 확인된 참고 정보입니다.

- **지식 그래프상 금기 관련 질환(허가 문구가 아님)**: 포르피린증(유전성 포함), 포르피린 대사 질환, 신장 질환, 간 질환, 담낭 질환, 혈소판감소증, 호중구감소증, 무과립구증, *Clostridium difficile* 대장염, 신생아 괴사성 장염, G6PD 결핍증, 당원 저장 질환, 시스틴뇨증, 갈락토오스혈증, 엽산 결핍성 빈혈, 농뇨(pyoureter)
- **약물 상호작용** (총 100건 중 일부 표시)
  - **Major**: 칼륨 제제(구연산칼륨, 중탄산칼륨, 염화칼륨, 글루콘산칼륨)
  - **Moderate**: Metformin, Pioglitazone, Rosiglitazone, Repaglinide, Balsalazide, Picosulfuric acid, Sapropterin
  - 등급 미상인 병용 약물도 다수 있습니다(예: Pantoprazole, Omeprazole, Doxycycline, Vancomycin, Simvastatin).

## 결론 및 다음 단계

**결정: Hold**

**사유:**
모델 점수는 매우 높지만 점상 상피성 각결막염에 대한 임상시험과 문헌이 전혀 없어 근거 수준이 L5입니다. 이 질환은 바이러스성·면역 매개 원인이 흔해 항균 기전과의 연결도 불분명합니다.

**진행하려면 필요한 것:**
- 점상 상피성 각결막염에서 trimethoprim의 효과를 직접 검토한 임상 또는 전임상 근거
- 이 질환의 주된 원인(세균성 여부)과 trimethoprim 작용 기전의 연관성 분석
- 점안 제형 등 투여 경로 적합성 검토 (한국 허가 자료의 제품은 위 표 참조)
- 허가사항(경고·금기·적응증) 원문 확보 및 안전성 검토
- 참고로, 같은 약물의 두 번째 예측 질환인 **결막염**은 polymyxin B/trimethoprim 점안액의 임상 연구 문헌이 있습니다(근거 수준 L3). 이는 신규 재창출이라기보다 기존 사용 근거의 정식 평가에 가깝고, 별도 검토할 가치가 있습니다.

<!-- review:begin kr-lic-20261201s-trimethoprim-2 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “점안 제형 등 투여 경로 적합성 검토 (한국 허가 제형은 경구 정제뿐)” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-trimethoprim-2 -->

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „허가된 제형은 경구 정제 1건“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | „한국 허가 제형은 경구 정제뿐“ → 위 표 참조 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

