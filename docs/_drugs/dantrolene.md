---
layout: default
title: Dantrolene
parent: 모델 예측만 (L5)
nav_order: 249
evidence_level: L5
indication_count: 7
monitor_inn: "dantrolene"
predicted_indications: ["moderate multiminicore disease with hand involvement", "King-Denborough syndrome", "congenital multicore myopathy with external ophthalmoplegia", "central core myopathy", "hypokalemic periodic paralysis", "thyrotoxic periodic paralysis", "myopathy, centronuclear"]
last_modified_at: 2026-11-24
description: "Dantrolene: 예측 신규 적응증 중등도 손 침범을 동반한 다중미세코어병 (moderate multiminicore disease with hand involvement) (근거 수준 L5). 기존 적응증: 척추손상, 뇌성마비 또는 다발성경화증 등의 중증 만성 질환으로 인한 경직 증상. 단, 류마티스 질환에는…"
---

# Dantrolene
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Dantrolene: 리아노딘 수용체 길항제 → 중등도 손 침범을 동반한 다중미세코어병 (moderate multiminicore disease with hand involvement)
{: .text-alpha }

## 한 문장 요약

Dantrolene의 한국 허가 자료상 제품은 단일 성분 캡슐제입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). TxGNN 모델은 **중등도 손 침범을 동반한 다중미세코어병(moderate multiminicore disease with hand involvement)**에 효과가 있을 수 있다고 예측하며(예측 점수 0.9990), 이 질환을 직접 다룬 임상시험이나 문헌은 현재 없습니다. 근거는 모델 예측만 있는 수준입니다.

<!-- review:begin kr-lic-20261201s-dantrolene-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Dantrolene은 국내에서 단일 성분 캡슐제로 허가된 약물입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-dantrolene-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 척추손상, 뇌성마비 또는 다발성경화증 등의 중증 만성 질환으로 인한 경직 증상. 단, 류마티스 질환에는 사용하지 않는다. ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199903365/EE)) |
| 예측 신규 적응증 | 중등도 손 침범을 동반한 다중미세코어병 (moderate multiminicore disease with hand involvement) |
| TxGNN 예측 점수 | 0.9990 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Dantrolene 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “분리된 신경-근육 표본에서 단트롤렌은 신경근 접합부 너머의 부위에서 근육의 수축 반응에 영향을 미쳐 이완을 일으키는 것으로 나타났다. 골격근에서 단트롤렌은 아마도 근소포체로부터의 Ca ++ 방출을 방해함으로써 흥분-수축 연관을 해리시킨다.” 영어 원문: "In isolated nerve-muscle preparation, dantrolene has been shown to produce relaxation by affecting the contractile response of the muscle at a site beyond the myoneural junction. In skeletal muscle, dantrolene dissociates the excitation-contraction coupling, probably by interfering with the release of Ca ++ from the sarcoplasmic reticulum." ([DailyMed: Ryanodex Dantrolene Sodium (dantrolene sodium) prescribing information, Eagle Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f7b3ac0-604d-4c78-b545-5e0f8ea3d698), 버전 2024-10-30; 확인일 2026-11-19). 다만 dantrolene은 문헌상 골격근 소포체의 리아노딘 수용체 1(RyR1)에 작용하여 칼슘 방출을 억제하는 약물로 알려져 있으며, 악성 고열증 치료에 사용됩니다.

다중미세코어병은 RYR1(또는 SEPN1) 변이와 연관될 수 있어, RyR1 관련 경로를 통한 연결 가능성은 있습니다. 그러나 이는 가설 수준이며, 이 예측을 뒷받침하는 것은 모델 점수뿐입니다. 이 질환에서 dantrolene의 효과를 확인한 임상시험이나 문헌은 확인되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199903365 | 아노렉스캡슐25밀리그램(단트롤렌나트륨수화물) | 황색을 띤 등색~진한 등색의 분말이 든 상부 등적색, 하부 분홍색의 캅셀… | (주)유영제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199903365/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-dantrolene-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Dantrolene의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222949]단트롤렌나트륨수화물 | 1 |
| 업체 | (주)유영제약 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-dantrolene-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 72건이 확인되었습니다. 주요(Major) 상호작용은 모르핀, 리포좀 모르핀입니다. 중등도(Moderate) 상호작용은 드로나비놀, 메토클로프라미드, 나빌론, 날트렉손, 아편, 시부트라민, 에탄올, 프로메타진 등입니다.

허가사항의 경고 및 금기는 이번에 확보된 자료에 없으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 이 질환을 직접 다룬 임상시험이나 문헌이 없어 근거 수준이 L5입니다. RYR1 관련 기전 연결은 가설 수준에 머물러 있습니다.

**진행하려면 필요한 것:**
- 다중미세코어병에서 dantrolene의 효과를 직접 다룬 전임상·임상 연구
- 상세한 작용 기전 데이터 확보
- 허가사항의 경고·금기 정보 확인 (간 질환, 근육 질환 등 안전성 검토 포함)
- 한국 시판 상태(허가 유지 여부) 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ryanodex Dantrolene Sodium (dantrolene sodium) prescribing information, Eagle Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f7b3ac0-604d-4c78-b545-5e0f8ea3d698) |
| 2026-12-01 | „허가된 약물“ → 허가 자료상 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

