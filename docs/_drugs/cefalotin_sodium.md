---
layout: default
title: Cefalotin Sodium
parent: 모델 예측만 (L5)
nav_order: 199
evidence_level: L5
indication_count: 8
drugbank_id: DB00456
monitor_inn: "Cefalotin"
predicted_indications: ["gonococcal urethritis", "Ureaplasma urethritis", "bronchitis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "congenital analbuminemia"]
last_modified_at: 2026-12-19
description: "Cefalotin Sodium: 예측 신규 적응증 임질성 요도염 (gonococcal urethritis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Cefalotin Sodium
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## Cefalotin Sodium: 임질성 요도염 (gonococcal urethritis)
{: .text-alpha }

## 한 문장 요약

Cefalotin Sodium은 세균 세포벽 합성을 억제하는 1세대 세팔로스포린계 주사 항생제입니다.
TxGNN 모델은 **임질성 요도염(gonococcal urethritis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 임상시험과 문헌은 **0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200302197/EE) |
| 예측 신규 적응증 | 임질성 요도염 (gonococcal urethritis) |
| TxGNN 예측 점수 | 0.9925 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 1건 / 전체 1건) |
| 허가증 수 | 1건 (국내 0건 · 유효 0건 / 수출용 1건 · 유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 다만 Cefalotin은 1세대 세팔로스포린계 항생제로, 페니실린 결합 단백질에 결합하여 세균 세포벽 합성을 억제하는 것으로 알려져 있습니다. 임균(*Neisseria gonorrhoeae*)은 세균성 병원체이므로 일반적인 항균 기전상 접근 가능성은 있습니다.

그러나 1세대 세팔로스포린은 임균에 대한 활성이 제한적입니다. 현재 치료 지침은 ceftriaxone 같은 3세대 세팔로스포린을 선호합니다. 높은 예측 점수는 계산 모델의 결과일 뿐이며, 이 질환을 직접 다룬 연구가 없으므로 근거 수준은 L5로 판단합니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200302197 | 세포딘주1그람(세팔로틴나트륨)(수출용) | 백색-엷은 황백색의 결정성 가루가 든 바이알 주사제 | (주)유영제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200302197/EE) | 유효 |

<!-- licenses:end -->

이 허가는 수출용 1건이며, 국내 시판 허가는 없습니다.

<!-- review:begin kr-lf-20261225-cefalotin_sodium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cefalotin Sodium의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M020068]세팔로틴나트륨 | 1 |
| 업체 | (주)유영제약 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cefalotin_sodium-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
임질성 요도염에 대한 임상시험과 문헌이 없고, 1세대 세팔로스포린은 임균에 대한 활성이 제한적이며 현행 지침도 다른 계열을 권고합니다. 또한 국내에서는 수출용 허가만 있어 실제 적용 가능성도 낮습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기)의 확보 및 분석
- 상세한 작용 기전(MOA) 데이터 확보
- 임균에 대한 Cefalotin의 in vitro 감수성 및 임상 자료
- 3세대 세팔로스포린 대비 필요성에 대한 근거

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

