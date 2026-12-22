---
layout: default
title: Selegiline Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 854
evidence_level: L5
indication_count: 4
drugbank_id: DB01037
monitor_inn: "Selegiline"
predicted_indications: ["polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "schizophrenia", "congenital disorder of glycosylation with defective fucosylation", "retinal dystrophy with or without extraocular anomalies"]
last_modified_at: 2026-12-19
description: "Selegiline Hydrochloride: 예측 신규 적응증 소뇌 저형성 및 관절구축을 동반한 실비안 주위 다소뇌회증 (polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis) (근거 수준 L5)."
---

# Selegiline Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Selegiline Hydrochloride: 소뇌 저형성 및 관절구축을 동반한 실비안 주위 다소뇌회증 (polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis)
{: .text-alpha }

## 한 문장 요약

Selegiline Hydrochloride는 비가역적 MAO-B 억제제로, 한국에서 단일 성분 제제로 시판되고 있습니다.
TxGNN 모델은 **소뇌 저형성 및 관절구축을 동반한 실비안 주위 다소뇌회증(polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis)**에 효과가 있을 수 있다고 예측하지만(점수 0.9915), 이를 뒷받침하는 임상시험이나 문헌은 **한 건도 없습니다**.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199602706/EE) |
| 예측 신규 적응증 | 소뇌 저형성 및 관절구축을 동반한 실비안 주위 다소뇌회증 (polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis) |
| TxGNN 예측 점수 | 0.9915 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Selegiline Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “셀레길린은 모노아민 산화효소(MAO)의 비가역적 억제제이며, MAO는 중추신경계 및 말초 조직에서 카테콜아민과 세로토닌의 대사적 분해를 조절한다. 권장 용량에서 셀레길린은 뇌에서 주된 형태인 MAO B형(MAO-B)에 선택적이다.” 영어 원문: "Selegiline is an irreversible inhibitor of monoamine oxidase (MAO), which regulates the metabolic degradation of catecholamines and serotonin in the central nervous system and peripheral tissues. At recommended doses, selegiline is selective for MAO type B (MAO-B), the major form in the brain." ([DailyMed: Zelapar (selegiline hydrochloride) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=380d7717-2a79-42f3-a712-efe5e7696ba0), 버전 2021-06-01; 확인일 2026-12-19). 알려진 정보에 따르면 selegiline은 비가역적 MAO-B 억제제로, 뇌 내 도파민 가용성을 높이는 약물입니다.

예측된 질환은 유전적 원인이 의심되는 매우 드문 신경발달 기형 증후군입니다. MAO-B 억제와 이 질환의 발생 기전 사이에 뚜렷한 연결고리는 현재 자료에서 확인되지 않습니다. 따라서 높은 TxGNN 점수는 계산 모델의 예측일 뿐이며, 기전적·임상적 뒷받침은 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199602706 | 마오비정(셀레길린염산염) | 담청색의 원형정제 | 초당약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199602706/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 질환에 대한 임상시험과 문헌이 전혀 없고, 기전적 연결고리도 확인되지 않습니다. 모델 점수만으로는 진행을 정당화하기 어렵습니다.

**진행하려면 필요한 것:**
- 약물 작용 기전(MOA) 데이터 보충 (DrugBank 조회)
- 허가사항(경고·금기) 확보 (식약처 허가 문서 분석)
- 예측 질환과 MAO-B 억제 사이의 기전적 연관성을 보여주는 전임상 근거
- 이 희귀 질환에 대한 관련 연구 문헌 탐색

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Zelapar (selegiline hydrochloride) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=380d7717-2a79-42f3-a712-efe5e7696ba0) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

