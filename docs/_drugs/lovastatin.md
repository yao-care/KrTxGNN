---
layout: default
title: Lovastatin
parent: 모델 예측만 (L5)
nav_order: 486
evidence_level: L5
indication_count: 1
monitor_inn: "LOVASTATIN"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-11-24
description: "Lovastatin: 예측 신규 적응증 콜레스테롤 에스테르 전달 단백질 결핍증 (근거 수준 L5). 기존 적응증: 1. 원발성고지혈증 : 고콜레스테롤혈증(Ⅱa형), 고콜레스테롤혈증과 고트리글리세라이드혈증의 복합형(Ⅱb형)…"
---

# Lovastatin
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

## Lovastatin: 지질 대사 질환에서 콜레스테롤 에스테르 전달 단백질 결핍증으로
{: .text-alpha }

## 한 문장 요약

Lovastatin은 HMG-CoA 환원효소 억제제 계열의 지질강하제로, 한국에서 단일 성분 제제로 허가되어 있습니다. 다만 허가 적응증 본문은 이번에 정리된 자료에 담겨 있지 않아 구체적인 적응증은 확인하지 못했습니다.
TxGNN 모델은 **콜레스테롤 에스테르 전달 단백질 결핍증(cholesterol-ester transfer protein deficiency)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험이나 문헌은 **없습니다**. 근거 수준은 L5(모델 예측만 있음)입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 원발성고지혈증 : 고콜레스테롤혈증(Ⅱa형), 고콜레스테롤혈증과 고트리글리세라이드혈증의 복합형(Ⅱb형) 2. 고지혈증에 의한 관동맥심질환의 발병 위험성 감소 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701294/EE)) |
| 예측 신규 적응증 | 콜레스테롤 에스테르 전달 단백질 결핍증 |
| TxGNN 예측 점수 | 0.9942 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 7건) |
| 허가증 수 | 7건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Lovastatin 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “로바스타틴의 LDL 저하 효과의 기전은 VLDL-C 농도의 감소와 LDL 수용체의 유도를 모두 포함할 수 있으며, 이로 인해 LDL-C의 생성 감소 및/또는 이화 증가가 초래된다. 로바스타틴 투여 중에는 아포지단백 B도 감소한다. 로바스타틴은 HMG-CoA가 메발론산으로 전환되는 것을 촉매하는 효소인 HMG-CoA 환원효소의 특이적 억제제이다.” 영어 원문: "The mechanism of the LDL-lowering effect of lovastatin may involve both reduction of VLDL-C concentration, and induction of the LDL receptor, leading to reduced production and/or increased catabolism of LDL-C. Apolipoprotein B also falls during treatment with lovastatin. Lovastatin is a specific inhibitor of HMG-CoA reductase, the enzyme which catalyzes the conversion of HMG-CoA to mevalonate." ([DailyMed: lovastatin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac86821f-d741-4ab1-bd03-ce8797dd4f34), 버전 2026-11-13; 확인일 2026-11-19). 일반적으로 lovastatin은 HMG-CoA 환원효소를 억제하여 간의 콜레스테롤 합성을 줄이고 LDL 콜레스테롤을 낮추는 약물로 알려져 있습니다. 다만 이 내용은 이번에 정리된 자료에서 확인된 것이 아니므로 허가사항과 대조가 필요합니다.

CETP 결핍증은 HDL 콜레스테롤 상승과 지단백 대사 변화를 특징으로 하는 유전적 상태입니다. 이 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있습니다. 생물학적 근거는 아닙니다.

그러나 CETP 결핍증은 대개 그 자체로 치료가 필요하지 않은 검사·유전적 표현형입니다. 스타틴의 명확한 치료 표적이라고 보기 어렵고, 이 질환에서 lovastatin의 효과를 뒷받침하는 임상 근거도 없습니다.

## 문헌 근거

이 질환에서 lovastatin을 직접 연구한 문헌은 없습니다. 아래 1편은 지질 전달 단백질과 관련된 전임상 연구이며, 예측 질환이나 lovastatin을 직접 다루지 않습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [19965609](https://pubmed.ncbi.nlm.nih.gov/19965609/) | 2010 | 전임상 (동물 연구) | Journal of Lipid Research | StARD4(지질 전달 단백질) 결손 시 체중이 소폭 감소하고 지질 대사가 경미하게 변화함 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199701294 | 로바콜정(로바스타틴)(수출용) | 담청색의 원형정제. | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701294/EE) | 유효 |
| 199904161 | 로바타딘정(로바스타틴)(수출명:LovacTablet) | - 내수용, 수출용1: 담청색의 원형정제 - 수출용2: 녹색의 원형정제 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199904161/EE) | 유효 |
| 200402848 | 로바이틴정(로바스타틴) | 담청색의 원형 정제 | 위더스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200402848/EE) | 유효 |

위 표는 허가 7건 중 3건입니다.

<!-- licenses:end -->

허가 건수와 상태는 빠른 개요와 위 표에 있습니다.

<!-- review:begin kr-lic-20261124c-lovastatin-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “3건 모두 단일 성분 제제이며 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-lovastatin-1 -->

<!-- review:begin kr-lf-20261225-lovastatin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Lovastatin의 자료에는 허가 7건이 있고, 그중 3건이 유효하며 4건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M083392]로바스타틴 | 3 |
| 업체 | 명인제약(주) | 1 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | 위더스제약(주) | 1 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-lovastatin-1 -->

## 안전성 고려사항

허가사항의 경고·금기 정보는 확보하지 못했으므로 허가사항을 참조하세요.

- **지식 그래프상 금기 관계** (허가 문서가 아닌 TxGNN 지식 그래프 기반): 간 질환, 담낭 질환, 근육병증, 횡문근융해증, 통풍, 당뇨병, 당뇨병성 케톤산증, 혈소판감소증, 소화성 궤양, 급성 관상동맥 증후군, 심근경색, 혈액응고 질환 등 25개 질환과 금기 관계가 기록되어 있습니다. 실제 허가 금기와는 다를 수 있으므로 허가사항과 대조해야 합니다.
- **약물 상호작용**: 총 100건이 조회되었으며, 이 중 일부를 아래에 정리합니다.
  - 주의가 필요한 **Major** 등급: Clarithromycin
  - **Moderate** 등급: Aprepitant, Omeprazole, Esomeprazole, Lansoprazole, Pantoprazole, Metronidazole, Tinidazole, Cimetidine, Clotrimazole, Miconazole, Rosuvastatin, Simvastatin, Troglitazone, Naltrexone, Eluxadoline, Pectin
  - **Minor** 등급: Exenatide

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 질환에서 lovastatin을 직접 연구한 임상시험이나 문헌이 없어 근거 수준이 L5이고, 예측은 모델 점수에만 의존합니다. 또한 CETP 결핍증은 일반적으로 치료 대상이 아닌 표현형이라 임상적 필요성도 불분명합니다.

**진행하려면 필요한 것:**
- 허가 문서에서 허가 적응증, 경고, 금기 정보 확보 (현재 안전성 검토를 진행할 수 없는 상태)
- 작용 기전(MOA) 데이터 확보 및 기전적 연관성 재검토
- CETP 결핍증에서 치료가 필요한 임상적 시나리오가 있는지 검토
- 해당 질환 또는 관련 지질 표현형에서 lovastatin을 직접 평가한 연구 탐색
- 한국 시판·취하 상태 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: lovastatin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac86821f-d741-4ab1-bd03-ce8797dd4f34) |
| 2026-11-24 | 단일·복합 표기: “3건 모두 단일 성분 제제이며 유효 상태입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

