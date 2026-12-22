---
layout: default
title: Efonidipine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 355
evidence_level: L5
indication_count: 3
drugbank_id: DB09235
monitor_inn: "Efonidipine"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease"]
last_modified_at: 2026-12-19
description: "Efonidipine Hydrochloride: 예측 신규 적응증 폐 질환 및/또는 저산소증에 의한 폐고혈압 (pulmonary hypertension owing to lung disease and/or hypoxia) (근거 수준 L5)."
---

# Efonidipine Hydrochloride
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

## Efonidipine Hydrochloride: 폐 질환 및/또는 저산소증에 의한 폐고혈압 (pulmonary hypertension owing to lung disease and/or hypoxia)
{: .text-alpha }

## 한 문장 요약

Efonidipine Hydrochloride는 L형/T형 칼슘채널을 모두 차단하는 이중 칼슘채널 차단제입니다.
TxGNN 모델은 **폐 질환 및/또는 저산소증에 의한 폐고혈압(pulmonary hypertension owing to lung disease and/or hypoxia)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험이나 문헌은 없으며 간접적인 전임상 문헌 2편만 확인됩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200202793/EE) |
| 예측 신규 적응증 | 폐 질환 및/또는 저산소증에 의한 폐고혈압 (pulmonary hypertension owing to lung disease and/or hypoxia) |
| TxGNN 예측 점수 | 0.9914 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 다만 Efonidipine은 디히드로피리딘 계열의 이중 L형/T형 칼슘채널 차단제로 알려져 있으며, 혈관 확장을 통해 폐혈관 저항을 낮출 수 있다는 점에서 생물학적으로는 그럴듯합니다.

그러나 중요한 한계가 있습니다. 칼슘채널 차단제는 저산소성 폐혈관 수축 반응을 약화시켜 저산소성 폐질환에서 환기-관류 불일치를 악화시킬 수 있으며, 이 환자군에는 일반적으로 권장되지 않습니다. 따라서 기전상의 타당성은 제한적이며, 높은 예측 점수는 계산상의 예측일 뿐입니다.

## 문헌 근거

폐고혈압을 직접 다룬 문헌은 없으며, 아래 2편은 간접 근거입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [19374868](https://pubmed.ncbi.nlm.nih.gov/19374868/) | 2009 | 전임상 (세포 실험, 유사 약물 cilnidipine) | European Journal of Pharmacology | 혈관 세포에서 cilnidipine이 저산소 유도 인자 1(HIF-1) 활성을 선택적으로 억제함. Efonidipine이 아닌 유사 디히드로피리딘 약물의 결과임 |
| [7557732](https://pubmed.ncbi.nlm.nih.gov/7557732/) | 1995 | 전임상 (동물, 뇌허혈 모델) | Nihon Yakurigaku Zasshi | 마우스·쥐의 뇌허혈/무산소 모델에서 efonidipine의 보호 효과 확인. 폐고혈압과는 무관함 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200202793 | 핀테정(에포니디핀염산염) | 백색 또는 미황백색의 원형 필름코팅정이다 | (주)녹십자 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200202793/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 질환을 직접 연구한 임상시험이나 문헌이 없어 근거 수준은 L5(모델 예측만 존재)입니다. 또한 칼슘채널 차단제는 저산소성 폐질환에서 오히려 해로울 수 있어 높은 예측 점수만으로는 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 폐고혈압 모델에서 efonidipine을 직접 평가한 전임상 연구
- 저산소성 폐혈관 수축 반응 및 환기-관류 균형에 미치는 영향 평가
- 허가사항의 경고, 금기 및 상호작용 정보 확보
- 상세한 작용 기전(MOA) 데이터 확보
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

