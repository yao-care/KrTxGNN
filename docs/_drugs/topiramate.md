---
layout: default
title: Topiramate
parent: 모델 예측만 (L5)
nav_order: 747
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-25
description: "Topiramate: 예측 신규 적응증 삼차신경 종양 (Trigeminal Nerve Neoplasm) (근거 수준 L5). 기존 적응증: 1. 뇌전증 1) 단독요법 : 6세 이상의 소아 및 성인에서의 2차성 전신발작을 동반하거나 동반하지 않은…"
monitor_inn: "TOPIRAMATE"
predicted_indications: ["trigeminal nerve neoplasm"]
---

# Topiramate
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

## Topiramate: 뇌전증에서 삼차신경 종양으로
{: .text-alpha }

## 한 문장 요약

Topiramate는 항경련제(항전간제)로 널리 쓰이는 약물입니다. 이 보고서에서 확인된 한국 허가 정보는 허가 문서 링크뿐이어서, 허가 적응증 본문은 이 데이터로 확인하지 못했습니다.
TxGNN 모델은 **삼차신경 종양(Trigeminal Nerve Neoplasm)**에 효과가 있을 수 있다고 예측합니다. 그러나 이 예측을 뒷받침하는 **임상시험은 0건, 문헌도 0편**이므로 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 뇌전증 1) 단독요법 : 6세 이상의 소아 및 성인에서의 2차성 전신발작을 동반하거나 동반하지 않은 부분발작 치료 2) 부가요법 : 기존 1차 항뇌전증약 투여로 적절하게 조절이 되지 않는 2세 이상의 소아 및 성인에게서 다음 질환에 사용된다. - 2차성 전신발작을 동반하거나… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200501162/EE)) |
| 예측 신규 적응증 | 삼차신경 종양 (Trigeminal Nerve Neoplasm) |
| TxGNN 예측 점수 | 0.9970 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 18건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Topiramate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Topiramate가 항경련 효과 및 편두통 예방 효과를 나타내는 정확한 기전은 알려져 있지 않다. 그러나 비임상 연구에서 topiramate의 뇌전증 및 편두통 예방 치료 효능에 기여할 수 있는 네 가지 특성이 밝혀졌다.” 영어 원문: "The precise mechanisms by which topiramate exerts its anticonvulsant and preventive migraine effects are unknown; however, preclinical studies have revealed four properties that may contribute to topiramate's efficacy for epilepsy and the preventive treatment of migraine." ([DailyMed: Trokendi Xr (topiramate) prescribing information, Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc7957e-a3e5-46bb-aa66-f3250f872f5e), 버전 2026-10-05; 확인일 2026-11-19). 알려진 항경련 기전은 전압 의존성 나트륨 채널 차단, GABA-A 매개 억제 강화, AMPA/카이닌산 수용체 길항, 약한 탄산탈수효소 억제입니다.

이 기전들은 종양 생물학과 직접 연결되는 근거가 없습니다. 삼차신경 종양에서 항종양 효과가 있다고 볼 만한 기전적 연결고리는 확인되지 않았습니다. 예측 점수는 TxGNN 모델(딥러닝)에서 나온 것으로, 모델이 관련 질환 사이에서 학습한 유사성을 반영했을 수 있으며 생물학적 근거는 아닙니다. 종양을 억제해서가 아니라, 신경병증성 통증이나 발작 같은 증상 조절에서 간접적인 이득이 있을 수는 있습니다. 다만 그 가능성도 이번 데이터로는 검증되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-topiramate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Topiramate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01229735](https://clinicaltrials.gov/study/NCT01229735) | Levetiracetam Versus Topiramate as Adjunctive Therapy to Evaluate Efficacy and Safety in Subjects With Refractory Partial Onset Seizures | Phase 4 | Completed | 343 | 14 · 21 · 8 외 21곳 | 2010-11 – 2015-05 |
| [NCT01060111](https://clinicaltrials.gov/study/NCT01060111) | An Efficacy and Tolerability Study of Topiramate in Participants With Migraine | Phase 4 | Completed | 250 | Busan · Daegu · Kwangjoo 외 3곳 | 2006-07 – 2008-07 |
| [NCT00154076](https://clinicaltrials.gov/study/NCT00154076) | A Multicenter Comparative Trial of Zonisamide and Topiramate as Initial Monotherapy in Untreated Epilepsies | Phase 4 | Completed | 140 | Daegu Catholic University Medical Center | 2005-09 – 2008-12 |
| [NCT00113815](https://clinicaltrials.gov/study/NCT00113815) | Topiramate as Adjunctive Therapy in Infants 1-24 Months for the Control of Partial Onset Seizures | Phase 3 | Completed | 118 | Seoul | 2005-05 – 2007-11 |
| [NCT04401137](https://clinicaltrials.gov/study/NCT04401137) | The Evaluation of Pharmacokinetic/Pharmacodynamic Characteristics and Safety of QDX in Healthy Korean Male Subjects | Phase 1 | Completed | 42 | Seoul National University Hospital, Dept. of Clinical Pharmacology | 2020-07-01 – 2020-10-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-topiramate-1 -->

## 한국 시판 정보

한국에는 유효 허가가 여러 건 있으며(허가 건수와 상태는 빠른 개요 참조), 그중 주요 5건은 다음과 같습니다. 허가 적응증 본문은 수집되지 않았고, 허가 문서 링크만 확인되었습니다.

<!-- review:begin kr-lic-20261125b-topiramate-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “한국에는 총 20건의 유효 허가가 있으며, 그중 주요 5건은 다음과 같습니다.” 식품의약품안전처 의약품안전나라(nedrug) 현행 허가 목록(2026-11-25 데이터) 기준으로 수정했습니다: 유효 허가 건수가 자료와 맞지 않습니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125b-topiramate-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200501162 | 토파메이트정25밀리그램(토피라메이트) | 백색의 원형 필름코팅정제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200501162/EE) | 유효 |
| 202107518 | 토피탑정100밀리그램(토피라메이트) | 황색의 원형 필름코팅정제 | 에이치엘비제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202107518/EE) | 유효 |
| 200604212 | 토파씬정25밀리그램(토피라메이트) | 황색의 원형 필름코팅 정제 | (주)바이넥스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200604212/EE) | 유효 |
| 201707452 | 토라펜정100밀리그램(토피라메이트) | 황색의 원형 필름코팅정제 | (주)씨엠지제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201707452/EE) | 유효 |
| 202500741 | 토파미정25밀리그램(토피라메이트) | 황색의 원형 필름코팅 정제 | 케이엠에스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500741/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-topiramate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Topiramate의 자료에는 허가 20건이 있고, 그중 18건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M087104]토피라메이트 | 18 |
| 업체 | (주)바이넥스 | 2 |
| 업체 | 명인제약(주) | 1 |
| 업체 | 에이치엘비제약(주) | 1 |
| 업체 | (주)씨엠지제약 | 1 |
| 업체 | 케이엠에스제약(주) | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 단일제 | 18 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 18건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-topiramate-1 -->

## 안전성 고려사항

허가사항의 경고·금기 정보는 이번 데이터에 포함되지 않았으므로 허가사항을 직접 참조하세요.

- **약물 상호작용**: 100건의 상호작용이 확인되었고, 그중 상위 20건이 수집되었습니다.
  - **Major**: Metformin, 항콜린제 계열(Hyoscyamine, Atropine, Scopolamine, Glycopyrronium, Clidinium, Dicyclomine, Mepenzolate, Methscopolamine, Propantheline, Trospium)
  - **Moderate**: Pioglitazone, Glyburide, Morphine, Dronabinol, Nabilone, Phentermine, Metoclopramide, Phenylbutyric acid, Glycerol phenylbutyrate
- **지식 그래프상 금기 관련 질환**(허가 문구가 아닌 모델 지식 그래프 기반 정보): 신장 질환, 신결석, 급성 요산 신병증, 대사성 산증, 간 질환, 담낭 질환, 설사성 질환, 고안압증, 불안장애, 신경증, 기분부전장애, 기억상실 관련 질환

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 모델(딥러닝)의 점수는 매우 높지만(0.9970), 임상시험과 문헌이 없고 항종양 기전과의 연결고리도 확인되지 않았습니다. 이 점수는 모델이 관련 질환 사이에서 학습한 유사성을 반영했을 수 있으며 생물학적 근거는 아니므로, 현재 단계에서 진행을 권고하기 어렵습니다.

**진행하려면 필요한 것:**
- 삼차신경 종양 또는 삼차신경 관련 통증에 대한 topiramate의 전임상·임상 문헌 검색 및 확보
- 허가사항의 경고·금기, 허가 적응증 본문 확보 (MFDS 허가 문서 PDF 확인)
- 상세 작용 기전(MOA) 데이터 보완 및 종양과의 기전적 연관성 검토
- 같은 약물의 다른 예측 중 뇌전증 관련 반사성 발작류(시각성 뇌전증, 청각 유발 발작 등)는 문헌 근거가 있어(L4) 우선 검토 대상으로 비교 가능

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Trokendi Xr (topiramate) prescribing information, Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc7957e-a3e5-46bb-aa66-f3250f872f5e) |
| 2026-11-25 | 허가 정보: “한국에는 총 20건의 유효 허가가 있으며, 그중 주요 5건은 다음과 같습…” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 18건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

