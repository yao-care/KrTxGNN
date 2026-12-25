---
layout: default
title: Scopolamine
parent: 모델 예측만 (L5)
nav_order: 686
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Scopolamine: 예측 신규 적응증 마미 증후군 (Cauda Equina Syndrome) (근거 수준 L5). 기존 적응증: 멀미에 의한 구역·구토의 예방"
monitor_inn: "SCOPOLAMINE"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "papillary conjunctivitis", "atopic conjunctivitis", "rosacea conjunctivitis", "vernal conjunctivitis"]
---

# Scopolamine
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **6** 건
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

## Scopolamine: 멀미에서 마미 증후군(Cauda Equina Syndrome)으로
{: .text-alpha }

## 한 문장 요약

Scopolamine은 원래 멀미에 의한 구역·구토의 예방에 사용되는 약입니다.
TxGNN 모델은 **마미 증후군(Cauda Equina Syndrome)**에 효과가 있을 수 있다고 예측하지만, 현재 이 방향을 지지하는 **임상시험은 0건**, **문헌도 0편**입니다. 모델 예측만 존재하는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 멀미에 의한 구역·구토의 예방 |
| 예측 신규 적응증 | 마미 증후군 (Cauda Equina Syndrome) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Scopolamine 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “벨라돈나 알칼로이드인 스코폴라민은 항콜린제이다. 스코폴라민은 i) 부교감신경계의 신경절후 무스카린 수용체 부위에서 경쟁적 억제제로 작용하고, ii) 아세틸콜린에 반응하지만 콜린성 신경 지배가 없는 평활근에 작용한다.” 영어 원문: "Scopolamine, a belladonna alkaloid, is an anticholinergic. Scopolamine acts: i) as a competitive inhibitor at postganglionic muscarinic receptor sites of the parasympathetic nervous system, and ii) on smooth muscles that respond to acetylcholine but lack cholinergic innervation." ([DailyMed: Transderm Scop (scopolamine) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b877a694-a1d0-4280-937a-a06820b12a88), 버전 2025-06-10; 확인일 2026-11-19). 다만 scopolamine은 비선택적 무스카린 수용체 길항제로 알려져 있으며, 이를 바탕으로 한 이론적 연결고리만 검토할 수 있습니다.

마미 증후군은 신경 압박으로 신경인성 방광 기능장애를 일으킵니다. 무스카린 길항제는 방광 배뇨근의 과활동을 줄일 수 있어 증상 완화 측면에서 이론상 연결이 가능합니다.

그러나 한계가 분명합니다.
- 항무스카린제는 증상(배뇨근 과활동)만 다루며, 근본 원인인 신경 압박은 해결하지 못합니다.
- 이 질환에서 흔한 무긴장성 방광(요폐)은 항콜린 작용으로 오히려 악화될 수 있습니다.
- 높은 TxGNN 점수는 계산상의 예측일 뿐, 이를 뒷받침하는 임상시험이나 문헌이 없습니다.

### 참고: 기타 예측 적응증

모두 L5(모델 예측만 존재)이며 임상시험·문헌이 없습니다.

| 순위 | 예측 질환 | TxGNN 점수 | 기전적 타당성 평가 |
|-----|---------|-----------|----------------|
| 2 | 신경인성 방광 (온톨로지상 폐기 용어) | 0.9998 | 항무스카린제의 배뇨근 과활동 억제는 확립된 기전이나, scopolamine은 중추신경계 영향(혼동, 진정)이 크고 더 방광 선택적인 대안이 있음. 용어 매핑 재검토 필요 |
| 3 | 유두성 결막염 | 0.9998 | 기계적 자극·알레르기 기전이 주원인이며 항콜린 작용은 증상을 악화시킬 수 있어 근거 약함 |
| 4 | 아토피 결막염 | 0.9980 | 항히스타민·비만세포 안정화제 등이 표준이며 scopolamine에 관련 작용 없음 |
| 5 | 주사비 결막염 | 0.9940 | 항콜린제가 분비를 줄여 안구건조를 악화시킬 수 있어 치료 근거 없음 |
| 6 | 봄철 결막염 | 0.9908 | Th2/비만세포 매개 질환으로 무스카린 길항이 병태생리와 무관 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198501415 | 키미테패취(스코폴라민)(수출명:可弥特止暈貼濟) | 상부는 엷은 황갈색의 폴리에스테르필름이 부착되어 있으며, 하부는 4각형의… | 명문제약(주) | — | 유효 |

위 표는 허가 최소 20건 중 1건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-scopolamine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Scopolamine의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M204304]피리독신염산염\|[M040096]디멘히드리네이트\|[M040064]니코틴산아미드\|[M223081]스코폴라민브롬화수소산염수화물\|[M223183]카페인무수물 | 7 |
| 주성분 (MFDS 원문) | [M222972]디페니돌염산염\|[M223081]스코폴라민브롬화수소산염수화물\|[M040133]리보플라빈 | 4 |
| 주성분 (MFDS 원문) | [M040096]디멘히드리네이트\|[M223081]스코폴라민브롬화수소산염수화물 | 3 |
| 주성분 (MFDS 원문) | [M081309]스코폴라민 | 1 |
| 주성분 (MFDS 원문) | [M223008]메클리진염산염수화물\|[M223081]스코폴라민브롬화수소산염수화물\|[M223183]카페인무수물 | 1 |
| 주성분 (MFDS 원문) | [M204304]피리독신염산염\|[M203437]아미노벤조산에틸\|[M223081]스코폴라민브롬화수소산염수화물\|[M223183]카페인무수물\|[M223211]클로르페니라민말레산염 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 3종 | 3 |
| 업체 | 명문제약(주) | 2 |
| 업체 | 태극제약(주) | 2 |
| 업체 | 동성제약(주) | 2 |
| 업체 | 일양약품(주) | 2 |
| 업체 | 경진제약(주) | 2 |
| 업체 | 그 밖에 10종 | 10 |
| 제형 구성 | 복합제 | 19 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-scopolamine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건의 상호작용이 확인되었으며, 대부분 중등도(Moderate)입니다. 주요 항목은 다음과 같습니다.
  - 오피오이드계: fentanyl, alfentanil, codeine, dihydrocodeine, tramadol
  - 항콜린 작용 약물: hyoscyamine, aclidinium, amitriptyline, loperamide
  - 항히스타민제: chlorpheniramine, acrivastine, phenyltoloxamine
  - 기타: ethanol, amantadine, phenylephrine, acebutolol, botulinum toxin type A, acetylcholine
  - 경미(Minor): acetaminophen, hydrochlorothiazide
- **지식그래프 기반 금기 질환 (허가사항 아님)**: 고혈압, 간부전, 간질, 만성폐쇄성폐질환, 위궤양, 불안장애, 포르피린증, 신장질환, 췌장염, 담낭질환, 혈소판감소증, 개방각 녹내장, 정신병적 장애(조현병 계열 포함), 당뇨병, 당뇨병성 케톤산증, 양성 전립선 비대증, 호중구감소증, 무과립구증, 간성 혼수 등이 연결되어 있습니다. 이는 모델 지식그래프의 관계이므로 허가사항 확인이 필요합니다.

허가사항상 경고 및 금기 정보는 이번 데이터에 포함되지 않았으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
모든 예측 적응증이 L5 단계로, 임상시험과 문헌 근거가 전혀 없습니다. 또한 마미 증후군에서는 항콜린 작용이 요폐를 악화시킬 수 있고, 안과 질환 예측은 기전상 오히려 증상을 악화시킬 가능성이 있어 진행을 권장하지 않습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보 및 안전성 검토
- 상세 작용 기전(MOA) 데이터 보완
- 신경인성 방광 관련 용어의 온톨로지 매핑 재검토 및 해당 적응증에 대한 문헌·임상시험 조사
- 투여 경로 적합성 평가 (현재 허가에는 경피 패취(키미테패취) 외에 정제·내용액 등 경구 복합제도 있음)
- 마미 증후군에서의 요폐 악화 위험에 대한 전임상·기전 근거 확보

<!-- review:begin kr-lic-20261124b-scopolamine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “(현재 경피 패취 제형만 허가)” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 제형에 대한 설명이 자료와 맞지 않아 자료에 있는 제형으로 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-scopolamine-1 -->

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Transderm Scop (scopolamine) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b877a694-a1d0-4280-937a-a06820b12a88) |
| 2026-11-24 | 허가 제형: “(현재 경피 패취 제형만 허가)” → 자료 기준으로 수정 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

