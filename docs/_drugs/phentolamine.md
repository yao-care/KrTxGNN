---
layout: default
title: Phentolamine
parent: 모델 예측만 (L5)
nav_order: 599
drugbank_id: DB00692
evidence_level: L5
indication_count: 9
monitor_inn: "Phentolamine"
predicted_indications: ["visceral calciphylaxis", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "neurogenic thoracic outlet syndrome", "blue toe syndrome", "angiodysplasia of stomach", "hemangioendothelioma", "atheroembolism of kidney", "idiopathic spontaneous coronary artery dissection"]
last_modified_at: 2026-11-24
description: "Phentolamine: 예측 신규 적응증 내장 석회화 방어 (visceral calciphylaxis) (근거 수준 L5). 기존 적응증: 1. 크롬친화세포종 환자의 수술전·수술중의 고혈압 2. 크롬친화세포종 진단 3. 노르에피네프린의 정맥 또는…"
---

# Phentolamine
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

## Phentolamine: 비선택적 알파 아드레날린 수용체 차단제 → 내장 석회화 방어(visceral calciphylaxis)
{: .text-alpha }

## 한 문장 요약

Phentolamine은 비선택적 알파 아드레날린 수용체 길항제로, 혈관을 확장시키는 작용을 합니다.
TxGNN 모델은 **내장 석회화 방어(visceral calciphylaxis)**에 효과가 있을 수 있다고 예측하며(점수 0.9999), 이를 직접 뒷받침하는 임상시험이나 문헌은 현재 **0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 크롬친화세포종 환자의 수술전·수술중의 고혈압 2. 크롬친화세포종 진단 3. 노르에피네프린의 정맥 또는 정맥주위 투여(유출) 후의 피부괴사와 허물벗기(sloughing)의 예방 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200196/EE)) |
| 예측 신규 적응증 | 내장 석회화 방어 (visceral calciphylaxis) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 데이터베이스에 등록되어 있지 않습니다. 다만 Phentolamine은 일반적으로 비선택적 알파 아드레날린 길항제로 알려져 있으며, 혈관 확장 작용을 나타냅니다.

내장 석회화 방어(칼시필락시스, 석회화 요독성 세동맥병증)는 미세혈관 폐색과 허혈이 특징입니다. 혈관 확장이 이론적으로 관류를 개선할 수 있다는 연관성은 있습니다. 그러나 이는 가설 수준이며, 이 예측은 모델 점수에만 근거하고 있고 이를 뒷받침하는 임상시험이나 문헌은 확인되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200200196 | 펜톨민주사(펜토라민메실레이트) | 투명한 무색에서 미황색의 액체가 들어있는 앰플 | 이연제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200196/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-phentolamine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Phentolamine의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M097154]펜토라민메실레이트 | 1 |
| 업체 | 이연제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-phentolamine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이 보고서용으로 확인된 상호작용 조회 결과는 100건이며, 일부는 다음과 같습니다.
  - 중등도: Bupropion, Morphine, Dronabinol, SGLT2 억제제(Canagliflozin, Dapagliflozin, Empagliflozin, Ertugliflozin)
  - 경미: 각종 인슐린 제제(Insulin human, aspart, degludec, detemir, glargine, glulisine, lispro 등)

경고 및 금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
내장 석회화 방어에 대한 예측은 모델 점수에만 의존하며, 이 질환을 직접 다룬 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 알파 차단에 의한 저혈압과 반사성 빈맥 등 안전성 우려도 고려해야 합니다.

**진행하려면 필요한 것:**
- 내장 석회화 방어에서 Phentolamine의 효과를 다룬 전임상 또는 임상 연구
- 상세한 작용 기전(MOA) 데이터 확보
- 허가사항(경고 및 금기) 확인
- 한국 시판 현황(허가 유효 여부) 확인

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

