---
layout: default
title: Talniflumate
parent: 모델 예측만 (L5)
nav_order: 716
evidence_level: L5
indication_count: 10
drugbank_id: DB09295
last_modified_at: 2026-11-24
description: "Talniflumate: 예측 신규 적응증 두통 질환 (headache disorder) (근거 수준 L5). 기존 적응증: 류마티스관절염, 골관절염(퇴행관절염)"
monitor_inn: "Talniflumate"
predicted_indications: ["headache disorder", "trigeminal autonomic cephalalgia", "hypotrichosis simplex of the scalp", "migraine disorder", "congenital hypotrichosis milia", "migraine with brainstem aura", "tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa", "alopecia"]
---

# Talniflumate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **10** 건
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

## Talniflumate: 허가 적응증에서 두통 질환으로
{: .text-alpha }

## 한 문장 요약

Talniflumate는 niflumic acid의 전구약물(prodrug)로, 한국에서 단일제 정제로 시판되고 있는 약물입니다.
TxGNN 모델은 **두통 질환(headache disorder)**에 효과가 있을 수 있다고 예측하지만, 현재 이 예측을 지지하는 **임상시험과 문헌은 각각 0건**으로 모델 예측만 존재합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 류마티스관절염, 골관절염(퇴행관절염) ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199400570/EE)) |
| 예측 신규 적응증 | 두통 질환 (headache disorder) |
| TxGNN 예측 점수 | 0.9968 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 알려진 정보에 따르면 Talniflumate는 fenamate 계열 비스테로이드 소염제(NSAID)인 niflumic acid의 전구약물입니다. 이 계열은 cyclooxygenase(COX)를 억제하여 프로스타글란딘 합성을 줄입니다.

프로스타글란딘이 매개하는 통증과 신경성 염증은 두통의 발생과 관련될 수 있어, 진통 효과가 기전상 가능할 수 있습니다. 다만 이는 약물 계열 수준의 추론일 뿐이며, 0.9968이라는 높은 TxGNN 점수도 임상적 뒷받침이 없는 계산상 예측입니다.

같은 모델이 예측한 다른 후보 중에서는 편두통(migraine disorder, 0.9959)이 NSAID의 확립된 급성기 치료 기전과 맞닿아 있어 생물학적으로 그럴듯합니다. 반면 군발두통 등 삼차신경자율신경두통은 NSAID 효과가 제한적이고, 탈모 관련 예측(두피 단순 저모발증, 선천성 저모발증 밀리아, 탈모증)은 뚜렷한 기전적 연결이 없어, 이 점수는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 것일 가능성이 높으며 생물학적 근거는 아닙니다. 건염(tendinitis)은 COX 억제와의 연관성이 가장 직접적이지만, 기존 적응증과 겹칠 수 있어 진정한 재창출이 아니라 적응증 확장일 수 있으므로 확인이 필요합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

주요 허가는 다음과 같습니다. 허가 적응증은 문서 링크로만 제공되어 구체적인 내용을 요약할 수 없습니다.

<!-- review:begin kr-lic-20261105-talniflumate-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “20건의 허가가 모두 유효한 단일제이며, 주요 5건은 다음과 같습니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-talniflumate-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199400570 | 탈멘정(탈니플루메이트) | 황색의 필름 코팅된 원형정제 | 대우제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199400570/EE) | 유효 |
| 200404214 | 탈루메이트정(탈니플루메이트) | 주황색의 원형 필름코팅정 | (주)넥스팜코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200404214/EE) | 유효 |
| 199500646 | 메이트정(탈니플루메이트) | 주황색의 원형 필름코팅정 | 알리코제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199500646/EE) | 유효 |
| 199401998 | 타프로스정(탈니플루메이트) | 백색의 원형 필름코팅정제 | (주)유영제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199401998/EE) | 유효 |
| 199702839 | 하원탈니플루메이트정 | 주황색의 원형 필름코팅정 | (주)하원제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199702839/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-talniflumate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Talniflumate의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M081412]탈니플루메이트 | 19 |
| 업체 | 대우제약(주) | 1 |
| 업체 | (주)넥스팜코리아 | 1 |
| 업체 | 알리코제약(주) | 1 |
| 업체 | (주)유영제약 | 1 |
| 업체 | (주)하원제약 | 1 |
| 업체 | 그 밖에 14종 | 14 |
| 제형 구성 | 단일제 | 19 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-talniflumate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
두통을 포함한 모든 예측 적응증에 대해 임상시험과 문헌이 전혀 없고 모델 점수만 있는 L5 단계입니다. NSAID 계열의 기전적 타당성(특히 편두통)만으로는 다음 단계로 진행하기에 충분하지 않습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기) 확보: 안전성 검토를 진행하기 위한 필수 선결 과제
- 한국 허가증의 기존 적응증 원문 확인 (특히 건염 등 기존 적응증과의 중복 여부)
- 상세한 약물 작용 기전(MOA) 데이터
- Talniflumate 또는 niflumic acid의 두통·편두통 관련 임상시험 및 문헌 검색
- 투여 경로 적합성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “20건의 허가가 모두 유효한 단일제이며” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

