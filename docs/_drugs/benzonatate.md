---
layout: default
title: Benzonatate
parent: 모델 예측만 (L5)
nav_order: 137
evidence_level: L5
indication_count: 2
drugbank_id: DB00868
last_modified_at: 2026-11-24
description: "Benzonatate: 예측 신규 적응증 마미증후군 (Cauda Equina Syndrome) (근거 수준 L5). 기존 적응증: 허가 적응증 본문이 확인되지 않음 (허가증에는 문서 링크만 등록되어 있으며, 진해제로 알려져 있음)"
monitor_inn: "BENZONATATE"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)"]
---

# Benzonatate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Benzonatate: 기침 치료제에서 마미증후군으로
{: .text-alpha }

## 한 문장 요약

Benzonatate는 호흡기 신전 수용체를 마취하는 말초 작용 진해제로, 한국 허가 자료의 제품은 연질캡슐 제제입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **마미증후군(Cauda Equina Syndrome)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다.
모델 예측 점수만 있는 상태(근거 수준 L5)이므로 현 단계에서는 보류가 적절합니다.

<!-- review:begin kr-lic-20261201s-benzonatate-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Benzonatate는 호흡기 신전 수용체를 마취하는 말초 작용 진해제로, 국내에서는 연질캡슐 제제로 시판되고 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-benzonatate-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 허가 적응증 본문이 확인되지 않음 (허가증에는 문서 링크만 등록되어 있으며, 진해제로 알려져 있음) |
| 예측 신규 적응증 | 마미증후군 (Cauda Equina Syndrome) |
| TxGNN 예측 점수 | 0.9966 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Benzonatate 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “벤조나테이트는 호흡기 통로, 폐 및 흉막에 위치한 신장 수용체를 마취시켜 그 활성을 약화시킴으로써 말초적으로 작용하며, 이를 통해 기침 반사를 그 발생원에서 감소시킨다. 이 약은 15~20분 이내에 작용하기 시작하며 그 효과는 3~8시간 동안 지속된다.” 영어 원문: "Benzonatate acts peripherally by anesthetizing the stretch receptors located in the respiratory passages, lungs, and pleura by dampening their activity and thereby reducing the cough reflex at its source. It begins to act within 15 to 20 minutes and its effect lasts for 3 to 8 hours." ([DailyMed: Benzonatate 100 Mg (benzonatate) prescribing information, TIME CAP LABORATORIES, INC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5adfd324-b6d6-f624-e063-6294a90ab26e), 버전 2026-09-07; 확인일 2026-11-19). 알려진 정보에 따르면 Benzonatate는 테트라카인·프로카인과 구조적으로 유사한 국소마취 계열 진해제로, 호흡기의 신전 수용체를 마취하여 기침 반사를 줄입니다.

가능성 있는 연결 고리는 나트륨 채널 차단이 신경병증성 통증이나 감각 신호 전달에 영향을 줄 수 있다는 점입니다. 그러나 이는 검증되지 않은 가설입니다. 마미증후군은 신경근 압박이 원인이며 감압 수술이 필요한 응급 질환입니다. Benzonatate가 이 압박 병태를 치료할 수 있다는 근거는 없습니다.

따라서 현재로서는 이 예측이 생물학적·임상적으로 뒷받침되지 않습니다.

참고로 2순위 예측은 **신경인성 방광**(점수 0.9939)입니다. 방광 구심성 감각 신호를 억제한다는 추정이 있으나, 경구 투여 시 방광 구심성 신경에 도달하는 전신 노출이 확립되어 있지 않습니다. 또한 해당 질환 용어가 온톨로지에서 폐기(obsolete)된 용어여서, 현재 용어(예: 신경인성 하부요로 기능장애)로 매핑한 뒤 재평가해야 합니다. 이 항목 역시 임상시험과 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199701054 | 지콜연질캡슐(벤조나테이트) | 미황색 유상액이 들어 있는 미황색의 투명한 타원형 연질캅셀 | 동성제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701054/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-benzonatate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Benzonatate의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M086520]벤조나테이트 | 1 |
| 업체 | 동성제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-benzonatate-1 -->

## 안전성 고려사항

- **약물 상호작용**: Tizanidine과 병용 시 중등도(Moderate) 수준의 상호작용이 보고되어 있습니다 (DDInter 기준).

그 외 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
마미증후군 예측은 TxGNN 점수(0.9966) 외에 임상시험·문헌 근거가 전혀 없고, 질환의 병태(신경근 압박, 수술적 감압 필요)와 약물 기전 사이의 연결도 설득력이 부족합니다.

**진행하려면 필요한 것:**
- 허가 적응증 및 경고·금기 정보 확보 (허가사항 PDF 내려받아 분석)
- 상세한 작용 기전(MOA) 데이터 확보 (DrugBank 조회)
- 신경인성 방광 예측의 경우 폐기된 질환 용어를 현재 용어로 재매핑한 뒤 재평가
- 전임상 또는 관찰 연구 등 최소한의 지지 근거 탐색 및 투여 경로 적합성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Benzonatate 100 Mg (benzonatate) prescribing information, TIME CAP LABORATORIES, INC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5adfd324-b6d6-f624-e063-6294a90ab26e) |
| 2026-12-01 | „연질캡슐로 시판“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

