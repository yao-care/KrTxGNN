---
layout: default
title: Famciclovir
parent: 모델 예측만 (L5)
nav_order: 337
evidence_level: L5
indication_count: 9
monitor_inn: "FAMCICLOVIR"
predicted_indications: ["post-infectious neuralgia", "sequela of COVID-19", "hepatitis C induced liver cirrhosis", "malignant pleural mesothelioma", "AIDS-related disorder", "malignant epithelioid mesothelioma", "chickenpox", "sarcomatoid mesothelioma", "malignant visceral pleura tumor"]
last_modified_at: 2026-11-25
description: "Famciclovir: 예측 신규 적응증 사후 감염성 신경통 (post-infectious neuralgia) (근거 수준 L5). 기존 적응증: 1. 대상포진 바이러스 감염증 2. 생식기포진 감염증의 치료 및 재발성 생식기포진의 억제"
---

# Famciclovir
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

## Famciclovir: 항바이러스제(펜시클로버 전구약물) → 사후 감염성 신경통 (post-infectious neuralgia)
{: .text-alpha }

## 한 문장 요약

Famciclovir는 체내에서 펜시클로버(penciclovir)로 전환되어 헤르페스 바이러스의 DNA 중합효소를 억제하는 항바이러스제입니다.
TxGNN 모델은 **사후 감염성 신경통(post-infectious neuralgia)**에 효과가 있을 수 있다고 예측하지만, 현재 이 질환을 직접 다룬 근거는 famciclovir를 시험하지 않은 **임상시험 1건**뿐이며 문헌은 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 대상포진 바이러스 감염증 2. 생식기포진 감염증의 치료 및 재발성 생식기포진의 억제 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306322/EE)) |
| 예측 신규 적응증 | 사후 감염성 신경통 (post-infectious neuralgia) |
| TxGNN 예측 점수 | 0.9975 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 famciclovir는 펜시클로버의 전구약물로, 수두대상포진바이러스(VZV)의 DNA 중합효소를 억제합니다.

이 기전은 급성 대상포진의 중증도를 줄일 수 있고, 그 결과 대상포진 후 신경통의 위험이나 지속 기간을 간접적으로 낮출 가능성이 있습니다. 다만 이는 기전에 근거한 추정일 뿐, famciclovir 자체가 이 질환에서 효과를 보였다는 직접 근거는 아닙니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT03120962](https://clinicaltrials.gov/study/NCT03120962) | 해당 없음 | 불명 | 140 | 대상포진 급성기에 옥시코돈을 조기 사용해 대상포진 후 신경통을 예방하는 연구. famciclovir는 시험 약물이 아니며 참고용 |

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201306322 | 팜시정250밀리그램(팜시클로비르) | 흰색의 원형 필름코팅정 | (주)한국비엠아이 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306322/EE) | 유효 |
| 201403232 | 팜시날정(팜시클로비르) | 흰색의 원형 필름코팅정 | (주)킵스바이오파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403232/EE) | 유효 |
| 202200268 | 팜시론정750밀리그램(팜시클로비르) | 흰색의 장방형 필름코팅 정제 | (주)넥스팜코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202200268/EE) | 유효 |
| 200600500 | 팜시르정250밀리그램(팜시클로비르) | 흰색 원형의 필름코팅정 | 광동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600500/EE) | 유효 |
| 200500714 | 클로비어정(팜시클로비르) | 흰색원형의 필름코팅정제 | 동화약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200500714/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

위 표는 허가 중 5건만 나열한 것이며, 허가 기록은 일부만 포함되었을 수 있습니다(허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261125c-famciclovir-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “위 표는 전체 20건 중 5건만 나열한 것이며, 허가 기록은 일부만 포함되었을 수 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-famciclovir-1 -->

<!-- review:begin kr-lf-20261225-famciclovir-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Famciclovir의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M250929]팜시클로비르 | 20 |
| 업체 | (주)넥스팜코리아 | 2 |
| 업체 | (주)한국비엠아이 | 1 |
| 업체 | (주)킵스바이오파마 | 1 |
| 업체 | 광동제약(주) | 1 |
| 업체 | 동화약품(주) | 1 |
| 업체 | 그 밖에 14종 | 14 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-famciclovir-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 보고서용으로 수집된 데이터에서 84건이 확인되었습니다. 예로 calcitriol, doxycycline, clotrimazole, pantoprazole, glimepiride, morphine, metformin, omeprazole 등이 있으며, 개별 위험 등급은 구분되어 있지 않습니다(등급 미상).

경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 이 질환을 직접 다룬 근거는 famciclovir를 평가하지 않은 임상시험 1건뿐이고 문헌이 없어, 현재는 모델 예측 수준(L5)에 머뭅니다.

**진행하려면 필요한 것:**
- famciclovir를 대상포진 후 신경통 예방·치료 목적으로 평가한 임상시험 또는 문헌
- 허가사항(경고·금기·적응증)의 확보 및 검토
- 작용 기전(MOA) 데이터 보완
- 병용 약물과의 상호작용 위험 등급 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-25 | 허가 건수: “위 표는 전체 20건 중 5건만 나열한 것이며, 허가 기록은 일부만 포함되었을 수…” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

