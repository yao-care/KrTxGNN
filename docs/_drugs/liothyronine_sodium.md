---
layout: default
title: Liothyronine Sodium
parent: 모델 예측만 (L5)
nav_order: 638
evidence_level: L5
indication_count: 9
drugbank_id: DB00279
monitor_inn: "Liothyronine"
predicted_indications: ["renal hypodysplasia/aplasia", "bilateral renal agenesis", "Carney complex", "peripheral dysostosis", "Potter sequence", "acrodysostosis with or without hormone resistance", "myxoma", "angiomyxoma", "hypotrichosis simplex of the scalp"]
last_modified_at: 2026-12-20
description: "Liothyronine Sodium: 예측 신규 적응증 신장 저형성/무형성 (renal hypodysplasia/aplasia) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Liothyronine Sodium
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

## Liothyronine Sodium: 신장 저형성/무형성 (renal hypodysplasia/aplasia)
{: .text-alpha }

## 한 문장 요약

Liothyronine Sodium은 합성 트리요오드티로닌(T3) 갑상선 호르몬 제제입니다.
TxGNN 모델은 **신장 저형성/무형성(renal hypodysplasia/aplasia)**에 효과가 있을 수 있다고 예측하지만, 이 예측을 직접 뒷받침하는 임상시험과 문헌은 **0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503196/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201707572/EE) |
| 예측 신규 적응증 | 신장 저형성/무형성 (renal hypodysplasia/aplasia) |
| TxGNN 예측 점수 | 0.9995 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 2건 (단일제 2건, 모두 유효) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Liothyronine Sodium 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “갑상선 호르몬은 DNA 전사 및 단백질 합성의 조절을 통해 생리적 작용을 나타낸다. Triiodothyronine(T3) 및 L-thyroxine(T4)은 세포핵 내로 확산되어 DNA에 부착된 갑상선 수용체 단백질에 결합한다.” 영어 원문: "Thyroid hormones exert their physiologic actions through control of DNA transcription and protein synthesis. Triiodothyronine (T3) and L-thyroxine (T4) diffuse into the cell nucleus and bind to thyroid receptor proteins attached to DNA." ([DailyMed: Cytomel (liothyronine sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51452b31-ff68-4e0c-b982-c15502ebf1d3), 버전 2026-05-18; 확인일 2026-12-20). 일반적으로 갑상선 호르몬 신호는 신장을 포함한 장기 발달에 관여하는 것으로 알려져 있습니다.

그러나 신장 저형성/무형성은 구조적 선천 기형입니다. 출생 후 호르몬을 보충하는 것으로 이미 형성되지 않았거나 덜 발달한 신장을 되돌릴 가능성은 낮습니다. 기존 약물과 이 질환 사이의 기전적 유사성도 아직 평가되지 않았습니다.

TxGNN 점수 0.9995는 계산 모델의 예측값일 뿐입니다. 임상적 효과를 보여주는 근거가 아니므로, 이 예측은 가설 수준으로 해석해야 합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201503196 | 테트로닌정5㎍(리오티로닌나트륨) | 흰색의 타원형 정제 | (주)다림바이오텍 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503196/EE) | 유효 |
| 201707572 | 테트로닌정(리오티로닌나트륨)(수출용) | 흰색의 원형정제 | (주)다림바이오텍 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201707572/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
신장 저형성/무형성에 대해 연구된 임상시험이나 문헌이 없고, 이 질환은 약물로 교정하기 어려운 구조적 선천 기형입니다. 높은 모델 점수만으로는 임상 개발을 정당화하기 어렵습니다.

**진행하려면 필요한 것:**
- 갑상선 호르몬 신호와 신장 발달의 연결을 보여주는 전임상 또는 기전 연구
- 이 질환을 직접 다룬 임상시험 또는 문헌 근거
- 작용 기전(MOA) 데이터 확보
- 허가사항(경고·금기) 확인 및 안전성 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Cytomel (liothyronine sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51452b31-ff68-4e0c-b982-c15502ebf1d3) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Cytomel (liothyronine sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51452b31-ff68-4e0c-b982-c15502ebf1d3) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

