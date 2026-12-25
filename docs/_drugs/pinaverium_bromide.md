---
layout: default
title: Pinaverium Bromide
parent: 모델 예측만 (L5)
nav_order: 746
evidence_level: L5
indication_count: 1
drugbank_id: DB09090
monitor_inn: "Pinaverium"
predicted_indications: ["benign prostatic hyperplasia (disease)"]
last_modified_at: 2026-12-19
description: "Pinaverium Bromide: 예측 신규 적응증 Benign prostatic hyperplasia (disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Pinaverium Bromide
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

## Pinaverium Bromide: Benign prostatic hyperplasia (disease)
{: .text-alpha }

## 한 문장 요약

Pinaverium bromide는 위장관 선택적 L형 칼슘 채널 차단제 계열의 진경제입니다.
TxGNN 모델은 **양성 전립선 비대증(benign prostatic hyperplasia)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험과 문헌은 없습니다**.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500673/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701470/EE) |
| 예측 신규 적응증 | Benign prostatic hyperplasia (disease) |
| TxGNN 예측 점수 | 0.9922 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 3건) |
| 허가증 수 | 3건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 일반적인 약리학 지식에 따르면 pinaverium bromide는 위장관에 선택적으로 작용하는 L형 칼슘 채널 차단제입니다. 이 설명은 이번 보고서에 수집된 데이터가 아닌 일반 지식에 근거합니다.

BPH와의 연결 가능성은 가설 수준입니다. L형 칼슘 채널을 차단하면 전립선, 방광경부, 배뇨근의 평활근 긴장이 줄어 하부요路증상이 완화될 수 있습니다. 다만 TxGNN 점수가 매우 높더라도 이는 모델이 계산한 예측값일 뿐 임상적 근거가 아닙니다.

또한 이 약은 전신 흡수가 낮고 위장관에 선택적으로 분포하는 특성이 있어, 전립선 조직에 충분히 노출되지 않을 수 있습니다. 이 부분은 아직 평가된 바 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198500673 | 일양디세텔정(피나베륨브롬화물) | 흰색의 원형 필름코팅정제 | 일양약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500673/EE) | 유효 |
| 199701470 | 피나브로정50mg(브롬화피나베리움)(수출용) | 주황색의 필름코팅정제 | (주)동구바이오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701470/EE) | 유효 |
| 200100383 | 핀베린정(피나베륨브롬화물) | 주황색의 원형 필름코팅정 | 일동제약(주) | — | 취하 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-pinaverium_bromide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pinaverium Bromide의 자료에는 허가 3건이 있고, 그중 2건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M249750]피나베륨브롬화물 | 1 |
| 주성분 (MFDS 원문) | [M080663]브롬화피나베리움 | 1 |
| 업체 | 일양약품(주) | 1 |
| 업체 | (주)동구바이오제약 | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pinaverium_bromide-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
BPH에 대한 예측은 모델 점수에만 근거하며, 이를 직접 연구한 임상시험이나 문헌이 없어 근거 수준이 L5입니다. 작용 기전과 안전성 데이터도 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고·금기 정보 확보 및 안전성 검토
- DrugBank 등에서 작용 기전 데이터 확보
- BPH 또는 하부요路증상에 대한 전임상·임상 연구 및 문헌 조사
- 전립선 조직 노출 가능성(약동학) 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

