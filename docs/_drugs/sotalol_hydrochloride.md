---
layout: default
title: Sotalol Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 870
evidence_level: L5
indication_count: 6
drugbank_id: DB00489
monitor_inn: "Sotalol"
predicted_indications: ["sick sinus syndrome 2, autosomal dominant", "Wildervanck syndrome", "sarcoglycanopathy", "stroke disorder", "manic bipolar affective disorder", "macrocephaly, dysmorphic facies, and psychomotor retardation"]
last_modified_at: 2026-12-19
description: "Sotalol Hydrochloride: 예측 신규 적응증 Sick sinus syndrome 2, autosomal dominant (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Sotalol Hydrochloride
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

## Sotalol Hydrochloride: Sick sinus syndrome 2, autosomal dominant
{: .text-alpha }

## 한 문장 요약

Sotalol은 베타차단 작용과 칼륨 채널 차단(class III 항부정맥) 작용을 함께 가진 약물입니다.
TxGNN 모델은 **sick sinus syndrome 2, autosomal dominant(상염색체 우성 동기능부전증후군 2형)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 임상시험과 문헌은 **0건**입니다.
오히려 심박수를 늦추고 방실 전도를 지연시키는 작용 때문에 동결절 기능부전을 악화시킬 수 있어 안전성 우려가 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200204308/EE) |
| 예측 신규 적응증 | Sick sinus syndrome 2, autosomal dominant |
| TxGNN 예측 점수 | 0.9976 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 확보되어 있지 않습니다. 알려진 정보에 따르면 sotalol은 베타차단 작용과 class III 항부정맥(칼륨 채널 차단) 작용을 함께 가진 약물입니다.

동기능부전증후군 2형은 HCN4 채널 변이로 인해 심박조율 전류가 영향을 받는 질환입니다. 심장 이온 채널과 동결절 기능이라는 개념적 연결은 있으나, 이는 치료적 근거라기보다 모델이 포착한 간접적 연관에 가깝습니다.

더 중요한 점은 sotalol이 심박수를 늦추고 방실 전도를 지연시키므로 동결절 기능부전을 오히려 악화시킬 수 있다는 것입니다. 심박조율기 없이 동기능부전증후군이 있는 환자에게는 금기에 해당할 수 있는 잠재적 안전성 문제입니다. 이 예측을 지지하는 임상시험이나 문헌은 확인되지 않았습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200204308 | 소타론정(소타롤염산염) | 백색의 원형정제 | (주)휴온스생명과학 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200204308/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-sotalol_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Sotalol Hydrochloride의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M259053]소타롤염산염 | 1 |
| 업체 | (주)휴온스생명과학 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-sotalol_hydrochloride-1 -->

## 안전성 고려사항

- **기전상 우려**: 심박수 감소 및 방실 전도 지연 작용으로 동결절 기능부전이 악화될 수 있습니다. 심박조율기 없는 동기능부전증후군 환자에서는 특히 주의가 필요합니다.

그 외 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 예측은 모델 점수만 있을 뿐 직접 뒷받침하는 임상시험과 문헌이 없습니다(근거 수준 L5). 또한 약리 작용상 대상 질환을 악화시킬 수 있는 안전성 우려가 있어 진행을 권고하기 어렵습니다.

**진행하려면 필요한 것:**
- 한국 허가사항(경고 및 금기)의 확보와 분석
- 작용 기전(MOA) 데이터 보완
- HCN4 변이 동기능부전증후군에서 sotalol의 영향을 다룬 전임상 또는 임상 근거
- 동결절 기능부전 환자에서의 안전성 평가 (심박조율기 유무에 따른 구분 포함)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

