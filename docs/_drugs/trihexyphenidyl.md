---
layout: default
title: Trihexyphenidyl
parent: 모델 예측만 (L5)
nav_order: 765
drugbank_id: DB00376
evidence_level: L5
indication_count: 10
monitor_inn: "Trihexyphenidyl"
predicted_indications: ["attention deficit-hyperactivity disorder", "faciodigitogenital syndrome", "attention deficit hyperactivity disorder, inattentive type", "Rasmussen subacute encephalitis", "PLA2G6-associated neurodegeneration", "congenital disorder of glycosylation with defective fucosylation", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "retinal dystrophy with or without extraocular anomalies", "myelitis", "Charcot-Marie-Tooth disease, demyelinating, type 1G"]
last_modified_at: 2026-11-24
description: "Trihexyphenidyl: 예측 신규 적응증 주의력결핍 과잉행동장애 (근거 수준 L5). 기존 적응증: 1. 특발성 파킨슨증 2. 기타의 파킨슨증(뇌염후, 동맥경화성) 3. 항정신병약 투여에 의한 파킨슨증…"
---

# Trihexyphenidyl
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

## Trihexyphenidyl: 한국 허가 적응증 정보 미확인 상태에서 주의력결핍 과잉행동장애(ADHD)로
{: .text-alpha }

## 한 문장 요약

Trihexyphenidyl은 중추 무스카린 계열 항콜린제로, 한국에는 허가증이 있습니다(허가 건수와 상태는 빠른 개요 참조). 다만 이번 보고서에 사용된 데이터에는 허가 적응증 본문이 담겨 있지 않아 기존 적응증을 확인할 수 없습니다.
TxGNN 모델은 **주의력결핍 과잉행동장애(ADHD)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험이나 문헌은 없습니다. 근거 수준은 **L5(모델 예측만 있음)**입니다.

<!-- review:begin kr-lic-20261124c-trihexyphenidyl-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Trihexyphenidyl은 중추 무스카린 계열 항콜린제로, 한국에는 단일제 허가증 2건이 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-trihexyphenidyl-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 특발성 파킨슨증 2. 기타의 파킨슨증(뇌염후, 동맥경화성) 3. 항정신병약 투여에 의한 파킨슨증, 운동장애(지발성은 제외), 정좌불능증 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199301084/EE)) |
| 예측 신규 적응증 | 주의력결핍 과잉행동장애 |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Trihexyphenidyl 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “트리헥시페니딜염산염은 치환 피페리딘 염인 3-(1-piperidyl)- 1-phenylcyclohexyl-1-propanol hydrochloride로, 부교감신경계에 직접적인 억제 효과를 나타낸다. 또한 평활근에 이완 효과를 가지며, 이는 근육 조직 자체에 직접적으로, 그리고 부교감신경계에 대한 억제 효과를 통해 간접적으로 발휘된다.” 영어 원문: "Trihexyphenidyl Hydrochloride is the substituted piperidine salt, 3-(1-piperidyl)- 1-phenylcyclohexyl-1-propanol hydrochloride, which exerts a direct inhibitory effect upon the parasympathetic nervous system. It also has a relaxing effect on smooth musculature; exerted both directly upon the muscle tissue itself and indirectly through an inhibitory effect upon the parasympathetic nervous system." ([DailyMed: trihexyphenidyl hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60ef86c-b8b6-4530-baaf-d4671ce961af), 버전 2026-07-23; 확인일 2026-11-19). 일반적으로 trihexyphenidyl은 M1 수용체 선호성의 중추 항콜린제로 알려져 있으며, 선조체의 콜린성-도파민성 균형을 조절한다는 점이 ADHD와의 가능한 연결고리로 거론됩니다.

그러나 이 연결은 가설 수준입니다. 검색된 유일한 문헌(PMID 21506147)은 근긴장이상을 동반한 일차성 틱 장애의 임상 사례군으로, ADHD 치료 근거가 아닙니다. 또한 항콜린제는 주의력과 기억력을 떨어뜨릴 수 있어 ADHD에서의 이득을 기전상 기대하기 어렵습니다. 매우 높은 예측 점수는 계산상의 예측일 뿐입니다.

같은 ADHD 계열인 ADHD, 부주의형(점수 0.9975)도 TxGNN 모델(딥러닝)의 예측이며, 이 점수는 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [21506147](https://pubmed.ncbi.nlm.nih.gov/21506147/) | 2011 | 코호트(임상 사례군) | Movement Disorders | 틱과 지속성 근긴장이상이 함께 나타나는 환자군의 임상 특징을 보고. ADHD 치료 근거는 아님 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199301084 | 트리헥신정(트리헥시페니딜염산염) | 연한 노란색의 원형 필름코팅정 | 태극제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199301084/EE) | 유효 |
| 202501896 | 파킨정(트리헥시페니딜염산염)(수출용) | 연한 노란색의 원형 필름코팅정 | 유니메드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202501896/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-trihexyphenidyl-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Trihexyphenidyl의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223252]트리헥시페니딜염산염 | 2 |
| 업체 | 태극제약(주) | 1 |
| 업체 | 유니메드제약(주) | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-trihexyphenidyl-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 조회에서 상호작용 100건이 확인되었으며, 그중 일부를 아래에 정리합니다.
  - **주요(Major)**: 염화칼륨, 구연산칼륨
  - **중등도(Moderate)**: 항콜린제 및 유사 약물(히오시아민, 아트로핀, 글리코피롤레이트, 디사이클로민, 스코폴라민, 트로스퓸 등), 오피오이드(모르핀), 위장관 운동 관련 약물(로페라마이드, 메토클로프라미드, 프루칼로프라이드, 엘룩사돌린), 카나비노이드(드로나비놀, 나빌론), 프람린타이드, 수산화마그네슘
- 항콜린 작용이 겹치는 약물과 병용하면 부작용이 커질 수 있으므로 주의가 필요합니다.
- 항콜린제는 주의력·기억력 저하를 일으킬 수 있어 ADHD 환자에서 특히 고려해야 합니다.

경고 및 금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
ADHD를 직접 연구한 임상시험이나 문헌이 없고, 예측은 모델 점수에만 의존합니다. 항콜린제의 인지 부작용을 고려하면 기전상 이득도 불확실합니다. 한국 허가 적응증과 허가사항 경고·금기 정보도 확인되지 않은 상태입니다.

**진행하려면 필요한 것:**
- 식약처 허가사항 문서에서 허가 적응증, 경고, 금기 확인 (현재 안전성 선별을 진행할 수 없는 상태)
- 작용 기전 데이터 확보 (DrugBank 등)
- ADHD에서 trihexyphenidyl을 평가한 임상 또는 전임상 연구 검색
- 인지 기능에 미치는 항콜린성 부작용에 대한 위험-이득 평가

### 참고: 다른 예측 질환

상위 10개 예측 중 ADHD를 포함한 대부분은 질환을 직접 다룬 연구가 없어 L5로 평가됩니다. 아래는 간단한 정리입니다.

| 순위 | 예측 질환 | TxGNN 점수 | 비고 |
|-----|---------|-----------|------|
| 2 | 안면지판생식기 증후군 | 0.9986 | 근거 없음 |
| 3 | 부주의형 ADHD | 0.9975 | 근거 없음 |
| 4 | 라스무센 아급성 뇌염 | 0.9966 | 근거 없음, 항콜린제가 경련 역치를 낮출 수 있음 |
| 5 | PLA2G6 연관 신경퇴행 | 0.9958 | 증례 보고 1건(PMID 41769496)이 있으나 trihexyphenidyl 효능을 다루지 않음. 증상 완화 목적의 간접 연관만 있음 |
| 6 | 푸코실화 결함 선천성 당화 장애 | 0.9956 | 근거 없음 |
| 7 | 소뇌 저형성·관절구축을 동반한 다소뇌회증 | 0.9956 | 근거 없음 |
| 8 | 안외 이상 동반 또는 비동반 망막 이영양증 | 0.9954 | 증례 1건(PMID 7826714)은 비타민 E 결핍 사례로 직접 관련 없음 |
| 9 | 척수염 | 0.9954 | 근거 없음 |
| 10 | 샤르코-마리-투스병 1G형 | 0.9954 | 근거 없음 |

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: trihexyphenidyl hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60ef86c-b8b6-4530-baaf-d4671ce961af) |
| 2026-11-24 | 단일·복합 표기: “Trihexyphenidyl은 중추 무스카린 계열 항콜린제로, 한국에는 …” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

