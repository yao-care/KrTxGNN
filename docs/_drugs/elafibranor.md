---
layout: default
title: Elafibranor
parent: 모델 예측만 (L5)
nav_order: 301
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Elafibranor: 예측 신규 적응증 무월경 (Amenorrhea) (근거 수준 L5). 기존 적응증: 원발성 담즙성 담관염(PBC) 성인 환자의 치료 - 우르소데옥시콜산(UDCA)에 반응이 불충분한 환자에서…"
monitor_inn: "elafibranor"
predicted_indications: ["amenorrhea (disease)"]
---

# Elafibranor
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

## Elafibranor: 허가 적응증에서 무월경으로
{: .text-alpha }

## 한 문장 요약

Elafibranor(제품명: 아이커보정 80밀리그램)는 PPARα/δ 이중 작용제입니다(한국의 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 다만 한국 허가증의 적응증 항목에는 문서 링크만 기재되어 있어 허가 적응증 문구를 직접 확인할 수 없습니다. TxGNN 모델은 **무월경(Amenorrhea)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험과 문헌은 각각 0건**입니다.

<!-- review:begin kr-lic-20261201s-elafibranor-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Elafibranor(제품명: 아이커보정 80밀리그램)는 한국에서 허가를 받아 시판 중인 PPARα/δ 이중 작용제입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-elafibranor-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 원발성 담즙성 담관염(PBC) 성인 환자의 치료 - 우르소데옥시콜산(UDCA)에 반응이 불충분한 환자에서 UDCA와 병용요법 - UDCA에 내약성이 없는 환자에서 이 약의 단독요법 비대상성 간경화(예, 복수, 정맥류 출혈 및 간성 뇌 병증) 환자에 대한 이 약의 투여는 권장되지 않는다. ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202501891/EE)) |
| 예측 신규 적응증 | 무월경 (Amenorrhea) |
| TxGNN 예측 점수 | 0.9986 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Elafibranor 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “엘라피브라노르와 그 주요 활성 대사체인 GFT1007은 퍼옥시좀 증식인자 활성화 수용체(PPAR) 작용제로서, 둘 다 시험관 내에서 PPAR-alpha, PPAR-gamma 및 PPAR-delta를 활성화한다. 그러나 PBC 환자에서 엘라피브라노르가 치료 효과를 나타내는 기전은 잘 알려져 있지 않다.” 영어 원문: "Elafibranor and its main active metabolite GFT1007 are peroxisome proliferator-activated receptor (PPAR) agonists, both of which activate PPAR-alpha, PPAR-gamma, and PPAR-delta in vitro. However, the mechanism by which elafibranor exerts its therapeutic effects in patients with PBC is not well understood." ([DailyMed: Iqirvo (elafibranor) prescribing information, Ipsen Biopharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d78aa14f-6ec1-4b1d-a4ae-e48658137a25), 버전 2026-08-11; 확인일 2026-11-19). 다만 약리학 자료에 따르면 elafibranor는 PPARα(PPARA)와 PPARβ/δ(PPARD)를 표적으로 하는 합성 유기 화합물이며, 간에서 주 활성 대사체인 GFT-1007로 전환됩니다. 개발 초기에는 비알코올성 지방간염(NASH)을 목표로 했으나 3상 중간 분석에서 위약 대비 이점이 없어 2020년 중반 개발이 중단되었습니다. 이후 원발성 담즙성 담관염(PBC) 치료제로 재배치되어 2024년 6월 FDA, 2024년 9월 EMA 승인을 받았습니다.

PPAR 신호는 지질·포도당 대사와 염증에 관여하며, 난소 스테로이드 생성이나 과립막세포 기능에도 영향을 줄 가능성이 있습니다. 무월경은 시상하부, 뇌하수체, 난소(예: 다낭성 난소 증후군), 자궁 등 다양한 원인으로 발생합니다. 그러나 PPARα/δ 이중 작용이 월경 기능 회복으로 이어진다는 구체적 기전은 이번 자료에서 확인되지 않았습니다. 따라서 이 연관성은 가설 수준이며, 높은 TxGNN 점수도 모델 예측일 뿐 임상·문헌 근거로 확인된 것이 아닙니다.

<!-- review:begin kr-lt-20261225-elafibranor-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Elafibranor을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07387549](https://clinicaltrials.gov/study/NCT07387549) | A Study to Assess How Well and Safely Elafibranor Works in Adult Participants With Primary Sclerosing Cholangitis | Phase 3 | Recruiting | 350 | Asan Medical Center (AMC) · Pusan National University Hospital (PNUH) · Samsung Medical Center 외 1곳 | 2026-05-14 – 2031-05-31 |
| [NCT06016842](https://clinicaltrials.gov/study/NCT06016842) | A Long-Term Study of Elafibranor in Adult Participants With Primary Biliary Cholangitis | Phase 3 | Recruiting | 276 | Soon Chun Hyang University Bucheon Hospital · Pusan National University Hospital (PNUH) · Keimyung University Dongsan Hospital 외 17곳 | 2023-08-31 – 2029-05-31 |
| [NCT06383403](https://clinicaltrials.gov/study/NCT06383403) | A Study of Elafibranor in Adults With Primary Biliary Cholangitis and Inadequate Response or Intolerance to Ursodeoxycholic Acid. | Phase 3 | Completed | 92 | Korea University Ansan Hospital · Keimyung University Dongsan Hospital · Kyungpook National University Hospital (KNUH) 외 7곳 | 2024-07-09 – 2026-06-16 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-elafibranor-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202501891 | 아이커보정80밀리그램(엘라피브라노) | 한 쪽면에 “ELA 80”이 새겨진 주황색의 모서리가 있는 편평한 원형… | 입센코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202501891/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-elafibranor-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Elafibranor의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M285676]엘라피브라노(미분화) | 1 |
| 업체 | 입센코리아(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-elafibranor-1 -->

## 안전성 고려사항

- **약물 상호작용**: 약리학 자료상 PPARα와 PPARβ/δ를 표적으로 하는 것으로 확인되었으나, 구체적인 약물 간 상호작용 등급이나 임상적 상호작용 정보는 없습니다.

그 밖의 경고·금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
무월경에 대한 예측은 TxGNN 점수(0.9986)에만 의존하며, 관련 임상시험과 문헌이 없어 근거 수준이 L5입니다. 기전적 연결도 문서화되어 있지 않고, 허가 문구와 안전성 정보도 확인되지 않아 현 단계에서 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- MFDS 허가사항(적응증, 경고, 금기) 원문 확보 및 분석
- DrugBank 등에서 상세 작용 기전(MOA) 데이터 확보
- PPARα/δ 작용과 무월경(시상하부·난소 기능 등)의 연관성에 대한 기전·전임상 근거 조사
- 무월경 관련 임상시험 및 문헌 검색
- 투여 경로 적합성 및 기존 적응증과의 유사성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Iqirvo (elafibranor) prescribing information, Ipsen Biopharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d78aa14f-6ec1-4b1d-a4ae-e48658137a25) |
| 2026-12-01 | „허가를 받아 시판 중“ → 표 안내 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

