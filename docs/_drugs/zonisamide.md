---
layout: default
title: Zonisamide
parent: 모델 예측만 (L5)
nav_order: 795
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Zonisamide: 예측 신규 적응증 투렛 증후군 (Tourette syndrome) (근거 수준 L5). 기존 적응증: 부분발작 및 전신발작의 다음 발작형 : 1. 부분발작 1) 단순부분발작[잭슨형 포함, 자율신경발작…"
monitor_inn: "Zonisamide"
predicted_indications: ["Tourette syndrome", "trichotillomania", "methemoglobinemia, alpha type", "methemoglobinemia", "Prinzmetal angina", "methemoglobin reductase deficiency", "manic bipolar affective disorder", "fibromyalgia", "conjunctivitis"]
---

# Zonisamide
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

## Zonisamide: 뇌전증 치료제에서 투렛 증후군으로
{: .text-alpha }

## 한 문장 요약

Zonisamide는 항경련제(뇌전증 치료제)입니다(한국의 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). TxGNN 모델은 **투렛 증후군(Tourette syndrome)**에 효과가 있을 수 있다고 예측하지만, 이 예측을 뒷받침하는 임상시험이나 문헌은 현재 **0건**입니다. 한편 예측 순위 7~9위의 양극성 장애, 소아 결신 뇌전증, 섬유근육통에는 일부 문헌 또는 임상시험이 있어 참고용으로 아래에 함께 정리했습니다.

<!-- review:begin kr-lic-20261201s-zonisamide-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Zonisamide는 항경련제(뇌전증 치료제)로 한국에서 허가·시판되고 있는 약물입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-zonisamide-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 부분발작 및 전신발작의 다음 발작형 : 1. 부분발작 1) 단순부분발작[잭슨형 포함, 자율신경발작, 정신운동발작] 2) 복합부분발작[정신운동발작, 초점발작] 3) 이차성 전신강직간대발작 2. 전신발작 1) 강직간대발작(대발작) 2) 강직발작 3) 비정형 결신발작[비정형 소발작] 3… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199000165/EE)) |
| 예측 신규 적응증 | 투렛 증후군 (Tourette syndrome) |
| TxGNN 예측 점수 | 0.9985 |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 2건) |
| 허가증 수 | 2건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전(MOA) 데이터가 이 보고서용으로 수집되지 않았습니다. 다만 일반적으로 알려진 바에 따르면 zonisamide는 나트륨 채널과 T형 칼슘 채널을 차단하고, 도파민·세로토닌 신경전달에 영향을 줄 수 있습니다. 이 때문에 틱 회로와 어느 정도 관련될 가능성은 이론상 있으나, 추측 수준입니다.

오히려 항경련제가 틱 장애나 강박장애를 **유발**할 수 있다는 검토 논문(PMID 36005856)이 확인되어, 이 예측은 이득보다 위험 신호일 수 있습니다. 투렛 증후군에 대한 직접적인 임상 근거는 없으므로 예측 점수가 높더라도 기전적 타당성은 약합니다.

### 참고: 다른 예측 적응증의 근거

| 순위 | 적응증 | 점수 | 근거 수준 | 요약 |
|------|--------|------|----------|------|
| 2 | 발모벽 (trichotillomania) | 0.9978 | L5 | 임상 근거 없음. 기전 연결은 가설 수준 |
| 3·4·6 | 메트헤모글로빈혈증 관련 질환 (3건) | 0.9964~0.9953 | L5 | 기전적 연결 없음. 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 관련 질환 간에 모델이 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아님 |
| 5 | 프린츠메탈 협심증 | 0.9955 | L5 | 칼슘 채널 조절이라는 느슨한 연관만 있음 |
| 7 | 조증형 양극성 장애 | 0.9935 | L5 | 양극성 우울증 예비 연구와 조증 유발 사례 보고가 상충 |
| 9 | 섬유근육통 | 0.9920 | L4 | 유일한 임상시험이 철회됨 |
| 10 | 결막염 | 0.9916 | L5 | 임상 근거 없음. 전신 사용은 비현실적 |

## 임상시험 근거

1위 예측 적응증(투렛 증후군)에 대해서는 현재 관련 임상시험 등록이 없습니다.

참고로 9위 예측인 섬유근육통에는 다음 시험이 등록되어 있습니다.

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00259636](https://clinicaltrials.gov/study/NCT00259636) | Phase 4 | 철회됨 | 0 | 섬유근육통·편두통 환자에서 zonisamide vs 위약 무작위 배정 계획. 참여자 0명으로 근거 없음 |

## 문헌 근거

1위 예측 적응증(투렛 증후군)에 대해서는 현재 관련 문헌이 없습니다. 아래는 투렛 증후군 관련 안전성 신호와, 순위가 낮은 예측 적응증 중 zonisamide 특이적 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [36005856](https://pubmed.ncbi.nlm.nih.gov/36005856/) | 2022 | Review | Expert Rev Neurother | 항경련제가 강박장애·틱 장애를 유발할 수 있음 (위험 신호) |
| [17163811](https://pubmed.ncbi.nlm.nih.gov/17163811/) | 2007 | 임상 연구 (설계 미확인) | Expert Opin Pharmacother | 양극성 우울증에 대한 공개 표지 예비 연구 평가 |
| [2109869](https://pubmed.ncbi.nlm.nih.gov/2109869/) | 1990 | Case report | Psychosomatics | Zonisamide로 유발된 조증 |
| [15847848](https://pubmed.ncbi.nlm.nih.gov/15847848/) | 2005 | 임상 보고 (차트 리뷰) | Epilepsy Res | 결신 발작 소아 45명 중 23명(51.1%)에서 발작 소실 |
| [24907183](https://pubmed.ncbi.nlm.nih.gov/24907183/) | 2014 | 증례 시리즈 | Epilepsy Res | 난치성 연소기 결신 뇌전증에서 zonisamide 효과 평가 |
| [15634623](https://pubmed.ncbi.nlm.nih.gov/15634623/) | 2004 | 후향 연구 | Epileptic Disord | 연소기 근간대 뇌전증 15명에서 효능·내약성 평가 |
| [35363878](https://pubmed.ncbi.nlm.nih.gov/35363878/) | 2022 | 네트워크 메타분석 | Cochrane Database Syst Rev | 뇌전증 단독요법 항경련제 비교 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199000165 | 엑세그란정(조니사미드) | 백색의 원형제피정 | 동아에스티(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199000165/EE) | 유효 |

위 표는 허가 2건 중 1건입니다.

<!-- licenses:end -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 이 보고서에 포함되지 않았으므로 허가사항을 참조하세요.

- **지식 그래프 기반 금기 신호 (허가 문서 아님)**: 불안장애, 정신병적 장애, 조현정동장애 등 정신 질환, 신장·간·담낭 질환, 신장결석, 대사성 산증, 무과립구증·호중구감소증 등이 보고되어 있습니다. 허가 문서가 아닌 지식 그래프 기반이므로 참고용입니다.
- **약물 상호작용**: 총 100건이 조회되었으며, 주요 항목은 다음과 같습니다.
  - **Major**: 항콜린제 계열(Methscopolamine, Hyoscyamine, Atropine, Scopolamine, Glycopyrronium, Clidinium, Dicyclomine, Trospium, Mepenzolate, Propantheline), Metformin
  - **Moderate**: Aprepitant, Morphine, Dexamethasone, Cimetidine, Clarithromycin, Dronabinol, Nabilone, Metoclopramide, Miconazole

## 결론 및 다음 단계

**결정: Hold**

**사유:**
투렛 증후군 예측은 점수(0.9985)가 높지만 임상시험과 문헌이 전혀 없는 모델 예측(L5)에 그치며, 항경련제 유발 틱 장애 보고가 오히려 위험 신호로 작용합니다. 허가사항 기반 안전성 정보와 작용 기전 데이터도 확보되지 않은 상태입니다.

**진행하려면 필요한 것:**
- 허가 문서에서 적응증, 경고, 금기 정보 확보 (현재 확인 불가)
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 투렛 증후군 및 틱 장애에 대한 zonisamide 특이적 문헌·임상 근거 탐색, 틱 유발 위험 평가
- 참고: 결신 뇌전증(L3)은 기존 적응증 계열과 가까워 후속 검토 대상(Research Question)으로 고려할 수 있으나, 대조 임상 근거는 제시되지 않았습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „허가·시판되고 있음“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

