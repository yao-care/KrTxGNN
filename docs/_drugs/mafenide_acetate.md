---
layout: default
title: Mafenide Acetate
parent: 모델 예측만 (L5)
nav_order: 656
evidence_level: L5
indication_count: 10
drugbank_id: DB06795
monitor_inn: "Mafenide"
predicted_indications: ["irritable bowel syndrome", "cauda equina syndrome", "panuveitis (disease)", "iris disease", "uveitis", "acne (disease)", "isolated iridoschisis", "abnormal pupillary function (disease)", "benign neoplasm of iris", "iris cancer"]
last_modified_at: 2026-12-20
description: "Mafenide Acetate: 예측 신규 적응증 과민성 대장 증후군 (irritable bowel syndrome) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Mafenide Acetate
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

## Mafenide Acetate: 과민성 대장 증후군 (irritable bowel syndrome)
{: .text-alpha }

## 한 문장 요약

Mafenide Acetate는 국소 도포용 설파제 계열 항균제로, 한국에서 크림제로 허가되어 있습니다.
TxGNN 모델은 **과민성 대장 증후군(irritable bowel syndrome)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다.
현재로서는 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200301079/EE) |
| 예측 신규 적응증 | 과민성 대장 증후군 (irritable bowel syndrome) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 2건) |
| 허가증 수 | 2건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Mafenide Acetate 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “SULFAMYLON 크림을 국소 도포하면 2도 및 3도 화상의 무혈관 조직에 존재하는 세균 수가 현저히 감소한다. SULFAMYLON 크림 도포 후 세균 증식의 감소는 심재성 부분층 화상의 자연 치유를 가능하게 하여, 화상 창상이 부분층에서 전층으로 전환되는 것을 예방한다고도 보고되었다.” 영어 원문: "SULFAMYLON Cream, applied topically produces a marked reduction in the bacterial population present in the avascular tissues of second- and third-degree burns. Reduction in bacterial growth after application of SULFAMYLON Cream has also been reported to permit spontaneous healing of deep partial-thickness burns, and thus prevent conversion of burn wounds from partial-thickness to full-thickness." ([DailyMed: Sulfamylon (mafenide acetate) prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=008eaa23-8f19-4e39-85ff-540c1c834a9e), 버전 2023-07-03; 확인일 2026-12-20). Mafenide는 화상 부위 감염에 쓰이는 국소 설파제 계열 항균제로 알려져 있으나, 이 보고서에 정리된 자료만으로는 기전을 확인할 수 없습니다.

과민성 대장 증후군은 장 기능 이상과 관련된 질환입니다. 국소 도포 약물이 장 기능에 작용할 가능성은 낮으며, 기전상 연결고리는 확립되어 있지 않습니다. 0.9997이라는 높은 점수는 모델이 계산한 값일 뿐, 임상시험이나 문헌으로 확인된 것이 아닙니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200301079 | 메페드크림(마페니드아세트산염) | 미황색 내지 흰색의 크림제 | (주)동구바이오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200301079/EE) | 유효 |
| 201503974 | 설파론크림(마페니드아세테이트) | 흰색∼미황색의 크림제 | 시믹씨엠오코리아주식회사 | — | 유효기간만료 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
과민성 대장 증후군에 대한 임상시험과 문헌이 모두 없고, 국소 제형 약물과 장 질환 사이의 기전적 연결도 확인되지 않습니다. 모델 점수만으로는 진행 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보: 현재 안전성 데이터가 없어 안전성 선별을 진행할 수 없음
- 작용 기전 데이터 확보 (DrugBank 등)
- 과민성 대장 증후군에 대한 전임상 또는 임상 근거 탐색
- 국소 제형과 장 질환 간 투여 경로 적합성 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Sulfamylon (mafenide acetate) prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=008eaa23-8f19-4e39-85ff-540c1c834a9e) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Sulfamylon (mafenide acetate) prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=008eaa23-8f19-4e39-85ff-540c1c834a9e) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

