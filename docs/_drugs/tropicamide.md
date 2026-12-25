---
layout: default
title: Tropicamide
parent: 모델 예측만 (L5)
nav_order: 769
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Tropicamide: 예측 신규 적응증 마미 증후군 (Cauda Equina Syndrome) (근거 수준 L5). 기존 적응증: 안과의 진단용 산동 및 조절마비"
monitor_inn: "TROPICAMIDE"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome"]
---

# Tropicamide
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

## Tropicamide: 안과 산동제에서 마미 증후군(Cauda Equina Syndrome)으로
{: .text-alpha }

## 한 문장 요약

Tropicamide는 점안제로 사용되는 항무스카린 약물로, 안과 검사를 위한 단시간 작용 산동제입니다.
TxGNN 모델은 **마미 증후군(Cauda Equina Syndrome)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다. 현재는 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 안과의 진단용 산동 및 조절마비 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199704515/EE)) |
| 예측 신규 적응증 | 마미 증후군 (Cauda Equina Syndrome) |
| TxGNN 예측 점수 | 0.9953 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 4건) |
| 허가증 수 | 4건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Tropicamide 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “이 항콜린 제제는 콜린성 자극에 대한 홍채 조임근과 섬모체근의 반응을 차단하여 동공을 확장시킨다(산동). 고농도 제제(1%)는 조절 마비도 일으킨다.” 영어 원문: "This anticholinergic preparation blocks the responses of the sphincter muscle of the iris and the ciliary muscle to cholinergic stimulation, dilating the pupil (mydriasis). The stronger preparation (1%) also paralyzes accommodation." ([DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d), 버전 2023-02-15; 확인일 2026-11-19). 약리 자료에 따르면 Tropicamide는 무스카린 수용체(M2, M3, M4, M5)에 작용하는 길항제이며, 특히 M4 선택성이 높은 것으로 알려져 있습니다. 안과에서는 산동과 조절마비 목적으로 점안 투여합니다.

TxGNN 예측은 항콜린제 계열의 공통된 약물군 연관성에서 비롯된 것으로 보입니다. 마미 증후군에서는 신경인성 방광 기능장애가 흔한 후유증이므로, 항무스카린 계열이 방광 증상 완화와 연결되었을 가능성이 있습니다.

그러나 타당성은 매우 낮습니다. Tropicamide는 점안제여서 전신 노출이 거의 없고, 마미 증후군은 주로 수술적 감압이 필요한 응급 질환입니다. 약물 치료는 기껏해야 증상 완화 수준에 그칩니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199704515 | 미드리아실1%점안액(트로픽아미드) | 무색의 맑은 액이 무색반투명 플라스틱 용기에 든 점안제 | 한국알콘(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199704515/EE) | 유효 |

위 표는 허가 4건 중 1건입니다.

<!-- licenses:end -->

위 표의 제품은 제조사가 한국알콘(주)인 단일 성분제입니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261201s-tropicamide-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “제조사는 한국알콘(주)이며, 단일 성분제로 유효한 허가 상태입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-tropicamide-1 -->

<!-- review:begin kr-lf-20261225-tropicamide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Tropicamide의 자료에는 허가 4건이 있고, 그중 3건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222724]페닐레프린염산염\|[M040657]트로픽아미드 | 2 |
| 주성분 (MFDS 원문) | [M040657]트로픽아미드 | 1 |
| 업체 | 한국알콘(주) | 1 |
| 업체 | 한미약품(주) | 1 |
| 업체 | 한국산텐제약(주) | 1 |
| 제형 구성 | 복합제 | 2 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-tropicamide-1 -->

## 안전성 고려사항

- **약물 상호작용**: 14건이 조회되었습니다. 그중 10건은 위험 등급이 정해지지 않은 상호작용으로, Atropine, Potassium chloride, Vancomycin, Simvastatin, Prednisolone, Famotidine, Warfarin, Lidocaine, Fluconazole, Brimonidine이 해당합니다. 나머지 4건은 무스카린 수용체(M2, M3, M4, M5) 결합 정보이며 약물 간 상호작용이 아닌 약리 표적 정보입니다.
- **지식 그래프 기반 금기 관련 질환** (허가사항 문구가 아닌 모델 지식 그래프 기준): 고혈압, 개방각 녹내장, 폐쇄각 녹내장, 안압 상승, 당뇨병, 당뇨병성 케톤산증, 심장 전도 질환, 심장 돌연사, 갑상선 기능 항진증(그레이브스병 포함), 심근허혈, 관상동맥질환

허가사항의 경고 및 금기 본문은 확인되지 않았으므로 허가사항을 직접 참조해야 합니다.

## 다른 예측 적응증 (참고)

| 순위 | 예측 질환 | TxGNN 점수 | 근거 수준 | 비고 |
|------|---------|-----------|---------|------|
| 2 | 신경인성 방광 (온톨로지상 폐기된 용어) | 0.9913 | L5 | 항무스카린제는 신경인성 배뇨근 과활동에 확립된 계열 근거가 있으나, Tropicamide는 점안제 전용이며 M4 선호적이고 기존 약제 대비 이점이 없음 |
| 3 | 과민성 대장 증후군 | 0.9912 | L5 | 항경련성 항콜린제의 계열 근거는 있으나, Tropicamide는 전신 제형과 위장관 개발 이력이 없음 |

두 항목 모두 임상시험과 문헌이 없으며 모델 점수에만 의존합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
임상시험과 문헌 근거가 전혀 없고 모델 예측(L5)만 존재합니다. 점안제 제형으로는 전신 노출이 미미해 마미 증후군에 대한 치료 효과를 기대하기 어렵습니다. 또한 허가사항의 경고·금기 정보가 확보되지 않아 안전성 검토도 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 허가사항 전문(적응증, 경고, 금기)의 확보 및 분석
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 신경인성 방광 등 증상 중심 적응증에 대한 전임상·문헌 근거 탐색
- 전신 투여를 위한 새로운 제형, 약동학, 안전성 평가 가능성 검토
- 기존 항무스카린제 대비 이점이 있는지 비교 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d) |
| 2026-12-01 | „단일 성분제로 유효한 허가 상태“ → 단일 성분제 + 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

