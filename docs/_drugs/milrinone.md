---
layout: default
title: Milrinone
parent: 모델 예측만 (L5)
nav_order: 517
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Milrinone: 예측 신규 적응증 탈모 (alopecia) (근거 수준 L5). 기존 적응증: ○ 성인 : 1. 다른 약물(경구용 디기탈리스류 강심제, 이뇨제, 혈관이완제)에 반응하지 않는 중증의…"
monitor_inn: "MILRINONE"
predicted_indications: ["alopecia", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "headache disorder", "migraine disorder", "migraine with brainstem aura", "trigeminal autonomic cephalalgia", "acute pulmonary heart disease"]
---

# Milrinone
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

## Milrinone: 울혈성 심부전에서 탈모로
{: .text-alpha }

## 한 문장 요약

Milrinone은 PDE3 억제제로, 원래 울혈성 심부전 치료에 사용되어 왔습니다.
TxGNN 모델은 **탈모(alopecia)**에 효과가 있을 수 있다고 예측하지만, 이 적응증을 직접 지지하는 **임상시험은 0건**, **문헌도 0편**입니다.
따라서 현재는 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 성인 : 1. 다른 약물(경구용 디기탈리스류 강심제, 이뇨제, 혈관이완제)에 반응하지 않는 중증의 울혈심부전의 단 기 치료 2. 심장수술 후 저심박출량을 포함한 급성 심부전 ○ 13세 미만 소아: 1. 다른 약물(경구용 디기탈리스류 강심제, 이뇨제, 혈관이완제)에 반응하지 않는… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200603898/EE)) |
| 예측 신규 적응증 | 탈모 (alopecia) |
| TxGNN 예측 점수 | 0.9991 (전체 순위 2,499위) |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 정리되어 있지 않습니다. 다만 약리학 자료상 milrinone은 PDE3(PDE3A, PDE3B)를 주 표적으로 하고 PDE2A, PDE5A에도 결합하는 것으로 확인됩니다. PDE3를 억제하면 세포 내 cAMP가 증가하여 심근 수축력이 강화되고 혈관이 확장됩니다. 이 때문에 심부전에서 강심·혈관확장제(inodilator)로 쓰입니다.

탈모와의 연결 고리는 가설 수준입니다. cAMP 신호 또는 모낭 혈류 개선과 이어질 가능성은 이론상 있습니다. 그러나 이를 뒷받침하는 임상시험이나 문헌은 찾지 못했습니다. 높은 예측 점수는 TxGNN 모델(딥러닝)이 산출한 값으로, 생물학적 근거가 아니라 모델이 관련 질환 사이에서 학습한 유사성을 반영했을 가능성이 있습니다.

참고로, 같은 PDE 억제 계열이라도 탈모 중 원형탈모(자가면역성, JAK/STAT 경로 중심)에서는 PDE3보다 PDE4가 더 관련 깊은 표적입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-milrinone-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Milrinone을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01621971](https://clinicaltrials.gov/study/NCT01621971) | Effect of Brief Nebulization of Milrinone on Pulmonary Arterial Pressure Before Cardiopulmonary Bypass on Mitral Valve Surgery Patients | Phase 3 | Completed | 20 | Konkuk University Medical Center | 2003-01 – 2004-01 |
| [NCT00966745](https://clinicaltrials.gov/study/NCT00966745) | Milrinone During Living Donor Hepatectomy | N/A | Completed | 38 | Seoul National University Hospital | 2008-01 – 2008-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-milrinone-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200603898 | 프리마코주(밀리논) | 무색내지 미황색 용액이 든 무색 앰플제이다. | (주)사노피-아벤티스코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200603898/EE) | 유효 |

<!-- licenses:end -->

- 제조사: (주)사노피-아벤티스코리아
- 단일제(허가 상태는 빠른 개요와 위 표 참조)
- 한국 허가 자료의 제형은 주사용 앰플이며, 탈모 치료에 일반적인 국소(외용) 제형은 없습니다.

<!-- review:begin kr-lic-20261201s-milrinone-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “단일제, 유효 상태” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-milrinone-1 -->

<!-- review:begin kr-lic-20261201s-milrinone-2 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “현재 한국 시판 제형은 주사용 앰플뿐이며, 탈모 치료에 일반적인 국소(외용) 제형은 없습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-milrinone-2 -->

<!-- review:begin kr-lf-20261225-milrinone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Milrinone의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M089902]밀리논 | 1 |
| 업체 | (주)사노피-아벤티스코리아 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-milrinone-1 -->

## 안전성 고려사항

- **약물 상호작용 (중등도)**: Amifostine, Diatrizoate, Anagrelide, Ozanimod, Procarbazine
- **지식 그래프상 금기 관련 질환**: 허가 문구가 아니라 모델의 지식 그래프에서 도출된 정보입니다.
  - 신장 질환, 농뇨관(pyoureter), 저혈압성 질환
  - 심근경색, 관상동맥 혈전증
  - 혈색소병증, 심정지, 심장 전도 질환
  - 폐동맥판 협착, 비후성 심근병증(가족성 포함)
- **임상적 유의점**: 저혈압과 부정맥 위험이 있고, 신장애 시 용량 조정이 필요합니다. 비심장 질환에 쓰면 이 위험이 이득보다 클 수 있습니다.

허가사항 상의 경고 및 금기 정보는 이번 자료에서 확인하지 못했으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
탈모 예측은 모델 점수만 있고 임상시험·문헌 근거가 전혀 없으며(L5), 기전 연결도 추측 수준입니다. 현재 제형이 주사제뿐이고 저혈압·부정맥 위험이 있는 약물이어서, 근거 없이 비심장 질환으로 확장하기에는 위험 대비 이득이 불확실합니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고·금기 내용 확보
- PDE3 억제와 모낭 생물학(cAMP 신호, 혈류)의 연관성을 보는 전임상·기전 연구
- 국소 제형 등 전신 노출을 줄이는 투여 경로의 타당성 검토
- 탈모 관련 소규모 탐색 연구 또는 문헌 근거 확보

**참고:** 같은 평가에서 울혈성 심부전과 급성 폐성 심장병은 L2 수준 근거로 "Proceed with Guardrails"로 평가되었습니다. 다만 이는 기존 허가 범위에 가깝거나 간접 근거에 의존하므로 진정한 재창출 발견으로 보기는 어렵습니다. 장기 경구 사용 시 사망률이 증가한 과거 자료가 있어, 단기·완화 목적 inotrope 지원에 한정하는 주의가 필요합니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „유효 상태“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | „현재 시판 제형은 주사용 앰플뿐“ → 허가 자료의 제형 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

