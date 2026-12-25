---
layout: default
title: Ceftizoxime Sodium
parent: 모델 예측만 (L5)
nav_order: 215
evidence_level: L5
indication_count: 5
drugbank_id: DB01332
monitor_inn: "Ceftizoxime"
predicted_indications: ["Ureaplasma urethritis", "xanthogranulomatous pyelonephritis", "uterine inflammatory disease", "epiglottitis", "urogenital tuberculosis"]
last_modified_at: 2026-12-19
description: "Ceftizoxime Sodium: 예측 신규 적응증 우레아플라스마 요도염 (Ureaplasma urethritis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Ceftizoxime Sodium
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Ceftizoxime Sodium: 우레아플라스마 요도염 (Ureaplasma urethritis)
{: .text-alpha }

## 한 문장 요약

Ceftizoxime Sodium은 세포벽 합성을 억제하는 3세대 세팔로스포린 계열 주사 항생제입니다.
TxGNN 모델은 **우레아플라스마 요도염(Ureaplasma urethritis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험이나 문헌은 **0건**입니다.
또한 Ureaplasma는 세포벽이 없는 세균이어서 베타락탐계 약물의 작용 기전과 맞지 않아, 예측의 생물학적 타당성이 낮습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200164/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201103499/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200165/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199802079/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201103574/EE);  |
| 예측 신규 적응증 | 우레아플라스마 요도염 (Ureaplasma urethritis) |
| TxGNN 예측 점수 | 0.9991 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 10건 / 전체 13건) |
| 허가증 수 | 13건 (유효 10건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 일반적으로 ceftizoxime은 3세대 세팔로스포린으로, 페니실린 결합 단백질에 결합해 세균 세포벽 합성을 억제하는 것으로 알려져 있습니다.

그러나 Ureaplasma 속은 세포벽이 없어 베타락탐계 항생제에 본질적으로 효과가 없을 것으로 예상됩니다. TxGNN 점수가 높게 나왔더라도, 이는 다른 요도염 병원체와의 연관성이 반영된 결과일 가능성이 큽니다. 이 질환의 표준 치료제는 테트라사이클린, 마크로라이드, 플루오로퀴놀론 계열입니다.

따라서 기전상 이 예측을 뒷받침하기 어렵습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199600244 | 에포세린주1그램(세프티족심나트륨) | 흰색~연한 노란색의 가루가 충전된 무색투명한 바이알 | 동아에스티(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199600244/EE) | 유효 |
| 199700029 | 바루세파주1그램(세프티족심나트륨)(수출명:ADVANCEF Injection) | 흰색-엷은 황색의 가루가 든 무색 바이알 주사제 | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199700029/EE) | 유효 |
| 199802079 | 세티심주1그램(세프티족심나트륨)(수출용) | 흰색~연한 노란색 가루가 충진된 바이알 | (주)화이트생명과학 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199802079/EE) | 유효 |
| 200200164 | 종근당세프티족심주0.5그램(세프티족심나트륨)(수출명:웰족스주0.5그램) | 흰색-연한 노란색의 가루가 든 무색투명한 바이알 주사제 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200164/EE) | 유효 |
| 200200165 | 종근당세프티족심주1그램(세프티족심나트륨)(수출명:웰족스주1그램) | 흰색-연한 노란색의 가루가 든 무색투명한 바이알 주사제 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200165/EE) | 유효 |

위 표는 허가 13건 중 5건입니다.

<!-- licenses:end -->

허가 13건 중 상당수가 수출용이며, 위 표는 주요 5건만 나열한 것입니다.

<!-- review:begin kr-lf-20261225-ceftizoxime_sodium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ceftizoxime Sodium의 자료에는 허가 13건이 있고, 그중 10건이 유효하며 3건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M249621]세프티족심나트륨 | 6 |
| 주성분 (MFDS 원문) | [M085680]세프티족심나트륨 | 4 |
| 업체 | (주)종근당 | 2 |
| 업체 | 한국코러스(주) | 2 |
| 업체 | 화일약품(주) | 1 |
| 업체 | (주)화이트생명과학 | 1 |
| 업체 | (주)비씨월드제약 | 1 |
| 업체 | 그 밖에 3종 | 3 |
| 제형 구성 | 단일제 | 10 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 10건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ceftizoxime_sodium-1 -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
Ureaplasma는 세포벽이 없어 세팔로스포린의 작용 기전이 적용되기 어렵고, 이 질환을 직접 다룬 임상시험과 문헌도 없습니다. 모델 예측만 있는 L5 단계이므로 진행을 보류하는 것이 타당합니다.

**진행하려면 필요한 것:**
- Ureaplasma에 대한 ceftizoxime의 in vitro 감수성 자료
- 허가사항(경고, 금기, 상호작용) 확보 및 안전성 검토
- 작용 기전(MOA) 데이터 보충
- 표준 치료제(테트라사이클린, 마크로라이드, 플루오로퀴놀론 계열)와 비교할 때 이 약을 쓸 근거가 있는지 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 10건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

