---
layout: default
title: Bromocriptine Mesylate
parent: 모델 예측만 (L5)
nav_order: 172
evidence_level: L5
indication_count: 10
drugbank_id: DB01200
monitor_inn: "Bromocriptine"
predicted_indications: ["congenital disorder of glycosylation with defective fucosylation", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "retinal dystrophy with or without extraocular anomalies", "atypical glycine encephalopathy", "myopia 26, X-linked, female-limited", "hydranencephaly (disease)", "myopia X-linked", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "schizophrenia", "syndromic myopia"]
last_modified_at: 2026-12-20
description: "Bromocriptine Mesylate: 예측 신규 적응증 당화 결함을 동반한 선천성 당화 장애 (congenital disorder of glycosylation with defective fucosylation) (근거 수준 L5)."
---

# Bromocriptine Mesylate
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

## Bromocriptine Mesylate: 당화 결함을 동반한 선천성 당화 장애 (congenital disorder of glycosylation with defective fucosylation)
{: .text-alpha }

## 한 문장 요약

Bromocriptine Mesylate는 도파민 D2 수용체 작용제로 분류되는 약물입니다.
TxGNN 모델은 **당화 결함을 동반한 선천성 당화 장애(congenital disorder of glycosylation with defective fucosylation)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 임상시험과 문헌은 **0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200410070/EE) |
| 예측 신규 적응증 | 당화 결함을 동반한 선천성 당화 장애 (congenital disorder of glycosylation with defective fucosylation) |
| TxGNN 예측 점수 | 0.9983 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Bromocriptine Mesylate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “CYCLOSET은 교감신경 억제제이자 도파민 D2 수용체 작용제인 브로모크립틴 메실산염을 함유한다. 제2형 당뇨병 환자에서, 시간을 맞춘 CYCLOSET의 아침 투여는 혈장 인슐린 수치를 높이지 않으면서 인슐린 감수성 및 포도당 처리의 증가, 그리고 하루의 식사 전반에 걸친 공복 및 식후 고혈당의 감소와 관련이 있다.” 영어 원문: "CYCLOSET contains bromocriptine mesylate, a sympatholytic, dopamine D2 receptor agonist. In patients with type 2 diabetes, timed morning administration of CYCLOSET is associated with increased insulin sensitivity and glucose disposal and reduced fasting and postprandial hyperglycemia throughout the meals of the day without raising plasma insulin levels." ([DailyMed: Cycloset (bromocriptine mesylate) prescribing information, Avvisto Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e42ba916-16b9-4d1c-8d09-9d2fbb1b6c20), 버전 2026-01-12; 확인일 2026-12-20). 알려진 정보에 따르면 Bromocriptine은 도파민 D2 수용체 작용제이며, 이 기전은 푸코실화(fucosylation) 경로와 연결되는 근거가 확인되지 않았습니다.

TxGNN 점수는 매우 높지만(0.9983), 이 질환에 대한 임상시험이나 문헌이 전혀 없습니다. 기전상 타당한 연결 고리를 찾을 수 없어, 이 예측은 모델 내부 구조에서 비롯된 인공적 결과일 가능성이 높습니다.

따라서 현 단계에서는 이 예측을 실제 치료 가능성의 근거로 보기 어렵고, 가설 수준으로만 취급해야 합니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200410070 | 팔로델정(브로모크립틴메실산염) | 백색의 원형정제 | 삼일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200410070/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높으나 이 질환에 대한 임상시험과 문헌이 없고, 기전상 연결 고리도 확인되지 않아 근거 수준은 L5입니다. 현재로서는 개발을 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 도파민 D2 작용과 푸코실화 경로 사이의 기전적 연관성에 대한 근거
- 약물 작용 기전(MOA) 데이터 보완
- 허가사항(경고·금기) 확인
- 해당 질환 관련 전임상 연구 또는 증례 근거 확보

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Cycloset (bromocriptine mesylate) prescribing information, Avvisto Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e42ba916-16b9-4d1c-8d09-9d2fbb1b6c20) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

