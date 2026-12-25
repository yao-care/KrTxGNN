---
layout: default
title: Nortriptyline Hydrochloride
parent: 높은 근거 (L1-L2)
nav_order: 681
evidence_level: L1
indication_count: 2
drugbank_id: DB00540
monitor_inn: "Nortriptyline"
predicted_indications: ["attention deficit-hyperactivity disorder", "attention deficit hyperactivity disorder, inattentive type"]
last_modified_at: 2026-12-19
description: "Nortriptyline Hydrochloride: 예측 신규 적응증 주의력결핍 과잉행동장애 (attention deficit-hyperactivity disorder) (근거 수준 L1). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Nortriptyline Hydrochloride
{: .fs-9 }

근거 수준: **L1** | 예측 적응증: **2** 건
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

## Nortriptyline Hydrochloride: 주의력결핍 과잉행동장애 (attention deficit-hyperactivity disorder)
{: .text-alpha }

## 한 문장 요약

Nortriptyline 염산염은 노르에피네프린 재흡수 억제 작용을 가진 삼환계 항우울제입니다.
TxGNN 모델은 **주의력결핍 과잉행동장애(attention deficit-hyperactivity disorder)**에 효과가 있을 수 있다고 예측하며, 현재 이 방향을 다루는 **무작위 대조시험 2건을 포함한 문헌**이 있으나 등록된 임상시험은 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197300150/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197300151/EE) |
| 예측 신규 적응증 | 주의력결핍 과잉행동장애 (attention deficit-hyperactivity disorder) |
| TxGNN 예측 점수 | 0.9942 |
| 근거 수준 | L1 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Proceed with Guardrails |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Nortriptyline Hydrochloride 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “삼환계 항우울제에 의한 기분 고양의 기전은 현재 알려져 있지 않다. Pamelor는 모노아민 산화효소 억제제가 아니다. 이 약은 히스타민, 5-하이드록시트립타민 및 아세틸콜린과 같은 다양한 물질의 활성을 억제한다.” 영어 원문: "The mechanism of mood elevation by tricyclic antidepressants is at present unknown. Pamelor is not a monoamine oxidase inhibitor. It inhibits the activity of such diverse agents as histamine, 5-hydroxytryptamine, and acetylcholine." ([DailyMed: Pamelor (nortriptyline hydrochloride) prescribing information, SpecGx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e17dc299-f52d-414d-ab6e-e809bd6f8acb), 버전 2024-12-04; 확인일 2026-12-19). 다만 문헌에 따르면 nortriptyline은 노르에피네프린 수송체(NET)에 선택적으로 작용하는 삼환계 항우울제이며, 환자 대상 PET 연구(PMID 24345533)에서 NET 점유가 확인되었습니다.

노르에피네프린 신호를 강화하는 경로는 atomoxetine 같은 비자극제 ADHD 치료제가 표적으로 하는 경로와 같습니다. 문헌에서도 2차 아민계 삼환계 항우울제(desipramine, nortriptyline)는 ADHD의 대체 치료로 언급됩니다. 이 때문에 주의력과 과잉행동 개선이 기전상 가능하다고 볼 수 있습니다.

다만 좁은 치료 지수와 심혈관 독성 가능성 때문에 사용이 제한되어 왔습니다.

## 문헌 근거

등록된 임상시험은 없으며, 아래는 ADHD와 직접 관련된 주요 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [11052409](https://pubmed.ncbi.nlm.nih.gov/11052409/) | 2000 | RCT | J Child Adolesc Psychopharmacol | 소아·청소년 ADHD에서 nortriptyline의 효능과 내약성을 평가한 대조시험 |
| [22700161](https://pubmed.ncbi.nlm.nih.gov/22700161/) | 2012 | RCT | Pediatr Nephrol | ADHD 아동의 야뇨증에서 nortriptyline의 효능, 내약성, 이상반응을 평가한 이중맹검 시험 |
| [25238582](https://pubmed.ncbi.nlm.nih.gov/25238582/) | 2014 | 체계적 문헌고찰 | Cochrane Database Syst Rev | 소아·청소년 ADHD에서 삼환계 항우울제의 2차 치료 사용을 검토 |
| [15064003](https://pubmed.ncbi.nlm.nih.gov/15064003/) | 2004 | Review | Psychiatr Clin North Am | 성인 ADHD 비자극제 치료 검토. 노르아드레날린성 2차 아민(nortriptyline 포함)은 대체 치료이나 심혈관 독성으로 제한적 |
| [12270803](https://pubmed.ncbi.nlm.nih.gov/12270803/) | 2002 | Review | Adolesc Med | 청소년 ADHD 약물치료 개관. nortriptyline을 효과가 입증된 삼환계 항우울제로 포함 |
| [8428873](https://pubmed.ncbi.nlm.nih.gov/8428873/) | 1993 | 임상 연구 | J Am Acad Child Adolesc Psychiatry | ADHD와 틱 장애 또는 투렛 증후군을 동반한 아동에서 nortriptyline 치료 |
| [8444763](https://pubmed.ncbi.nlm.nih.gov/8444763/) | 1993 | 후향적 차트 리뷰 | J Am Acad Child Adolesc Psychiatry | ADHD 환아 58例에서 nortriptyline의 효과 평가 |
| [8444754](https://pubmed.ncbi.nlm.nih.gov/8444754/) | 1993 | 후향적 연구 | J Am Acad Child Adolesc Psychiatry | 소아·청소년에서 nortriptyline의 혈중 농도와 심전도 영향 평가 |
| [4075308](https://pubmed.ncbi.nlm.nih.gov/4075308/) | 1985 | 초기 임상 연구 | Clin Neuropharmacol | 주의력결핍장애에서 nortriptyline 사용 |
| [22303520](https://pubmed.ncbi.nlm.nih.gov/22303520/) | 2012 | 가이드라인 | Ann Clin Psychiatry | 기분장애와 ADHD 동반 환자의 관리 권고(CANMAT) |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197300150 | 센시발정10밀리그램(염산노르트립틸린) | 엷은 적색의 필름코팅정 | 일성아이에스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197300150/EE) | 유효 |
| 197300151 | 센시발정25밀리그램(염산노르트립틸린) | 흰색의 필름코팅정 | 일성아이에스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197300151/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-nortriptyline_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Nortriptyline Hydrochloride의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M050132]염산노르트립틸린 | 2 |
| 업체 | 일성아이에스(주) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-nortriptyline_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요. 다만 문헌상 삼환계 항우울제는 좁은 치료 지수와 심혈관 독성 가능성이 지적되며, 소아 대상 연구에서 혈중 농도와 심전도 영향이 평가된 바 있습니다.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
소아·청소년 ADHD를 직접 다룬 무작위 대조시험(PMID 11052409)과 체계적 문헌고찰이 있고, 노르에피네프린 기전도 타당합니다. 다만 완료된 Phase 3 임상시험은 없고, 심혈관 안전성 우려가 있어 신중한 진행이 필요합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보 및 안전성 검토
- 공식 작용 기전 데이터(DrugBank 등) 보강
- 심전도 및 혈중 농도 모니터링을 포함한 안전성 관리 계획
- ADHD 적응증을 직접 검증하는 등록 임상시험 확인 또는 설계

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Pamelor (nortriptyline hydrochloride) prescribing information, SpecGx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e17dc299-f52d-414d-ab6e-e809bd6f8acb) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

