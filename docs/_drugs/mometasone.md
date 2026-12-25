---
layout: default
title: Mometasone
parent: 모델 예측만 (L5)
nav_order: 528
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Mometasone: 예측 신규 적응증 원발성 피부 T세포 림프종 (Primary Cutaneous T-cell Lymphoma) (근거 수준 L5). 기존 적응증: 1. 성인 및 2세 이상의 소아 : 계절 알레르기비염 및 연중비염. 중등도 ∼ 중증의 계절 알레르기 비염의…"
monitor_inn: "mometasone"
predicted_indications: ["primary cutaneous T-cell lymphoma"]
---

# Mometasone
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

## Mometasone: 알레르기 비염 등 비강 질환에서 원발성 피부 T세포 림프종으로
{: .text-alpha }

## 한 문장 요약

Mometasone은 비강분무제와 크림·연고 등 외용제 형태로 한국에 시판 중인 코르티코스테로이드로, 알레르기 비염 등의 치료에 사용되어 왔습니다.
TxGNN 모델은 **원발성 피부 T세포 림프종(Primary Cutaneous T-cell Lymphoma)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험은 0건**이며 **증례 보고 2편**만 확인되어 근거는 매우 제한적입니다.

<!-- review:begin kr-lic-20261201f-mometasone-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Mometasone은 비강분무제 형태로 한국에 시판 중인 코르티코스테로이드로,” 정정: 원래 문장은 일부 허가 품목만 보고 제형을 단정하거나 일부 제형만 적었습니다. 같은 성분의 허가 품목 전체(원래 수집 규칙으로 집계된 품목; 식품의약품안전처 품목허가 상세 자료 2026-03과 현행 nedrug 허가 목록)의 제형으로 확인해 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201f-mometasone-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 성인 및 2세 이상의 소아 : 계절 알레르기비염 및 연중비염. 중등도 ∼ 중증의 계절 알레르기 비염의 증상이 있었던 환자에서 예방요 법은 화분기 시작 예정일(알러젠 노출예정일)의 2 ∼ 4주 전에 시작할 수 있다. 2. 18세 이상의 성인 : 비용종 3. 성인 및 12세 이상의… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201904800/EE)) |
| 예측 신규 적응증 | 원발성 피부 T세포 림프종 (Primary Cutaneous T-cell Lymphoma) |
| TxGNN 예측 점수 | 0.9936 |
| 근거 수준 | L5 (기전적 타당성만 있으며, 이 약물에 특이적인 연구는 없음) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 확보되지 않았습니다. 다만 약리학 자료에 따르면 mometasone은 글루코코르티코이드 수용체(NR3C1)에 작용하는 합성 코르티코스테로이드입니다. 이 수용체 신호를 통해 항염증, 면역억제, 항증식 효과를 나타냅니다.

이러한 작용은 T세포 활성화와 사이토카인 생성을 줄일 수 있습니다. 초기 피부 T세포 림프종(예: 반점기·판기 균상식육종)에서는 국소 코르티코스테로이드가 피부 국소 치료로 자리 잡고 있습니다. 이는 약물 계열 수준의 근거입니다.

다만 TxGNN 점수가 매우 높더라도 이는 컴퓨터 예측값이며, mometasone 자체의 근거라기보다 코르티코스테로이드 계열 전반의 연관성을 반영했을 가능성이 큽니다. 또한 한국 허가 제형에는 비강분무제 외에 피부에 바르는 크림제(에로콤크림 등)도 있습니다.

<!-- review:begin kr-lic-20261124b-mometasone-2 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “또한 한국 허가 제형은 모두 **비강분무제**입니다. 피부 질환에 쓰는 국소 제형과는 투여 경로가 달라 적용 가능성은 별도 검토가 필요합니다” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 제형에 대한 설명이 자료와 맞지 않아 자료에 있는 제형으로 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-mometasone-2 -->

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [40821495](https://pubmed.ncbi.nlm.nih.gov/40821495/) | 2025 | 증례 보고 | Proceedings (Baylor Univ. Med. Center) | 피부 가성림프종 환자에서 mometasone과 tacrolimus 치료가 실패한 후 tapinarof로 치료한 사례. 림프종 자체에 대한 mometasone 효능 근거는 아님 |
| [25442255](https://pubmed.ncbi.nlm.nih.gov/25442255/) | 2015 | 증례 보고 | Journal of Cutaneous Pathology | CD8+CD56+ 세포독성 면역표현형을 보인 소아 균상식육종 사례. 진단 관련 보고이며 mometasone 효능 근거는 아님 |

<!-- review:begin kr-lt-20261225-mometasone-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Mometasone을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02554786](https://clinicaltrials.gov/study/NCT02554786) | A Multicenter Randomized 52 Week Treatment Double-blind, Triple Dummy Parallel Group Study to Assess the Efficacy and Safety of QMF149 Compared to Mom… | Phase 3 | Completed | 2216 | Novartis Investigative Site | 2015-12-29 – 2019-06-28 |
| [NCT02498509](https://clinicaltrials.gov/study/NCT02498509) | Clinical Trial to Evaluate the Efficacy and Safety of CKD-342 | Phase 3 | Completed | 459 | Samsung Medical Center | 2015-05 – 2016-05 |
| [NCT01470053](https://clinicaltrials.gov/study/NCT01470053) | Efficacy and Safety of Mometasone Furoate Plus Azelastine HCl Combination Versus Mometasone Furoate Alone or Azelastine Alone in Patients With Perenni… | Phase 3 | Completed | 347 | Seoul National University Hospital | 2011-03 – 2012-11 |
| [NCT06834347](https://clinicaltrials.gov/study/NCT06834347) | A Phase 3 Study to Assess the Efficacy, Safety, and Tolerability of Itepekimab (Anti-IL-33 mAb) in Participants With Inadequately-controlled Chronic R… | Phase 3 | Active Not Recruiting | 231 | Investigational Site Number : 4100005 · Investigational Site Number : 4100009 · Investigational Site Number : 4100008 외 5곳 | 2025-02-12 – 2027-03-26 |
| [NCT00941798](https://clinicaltrials.gov/study/NCT00941798) | Safety of QMF149 Twisthaler® in Adolescent and Adult Patients With Asthma | Phase 2 | Completed | 2283 | Novartis Investigative Site · Novartis Investigator Site | 2009-07 – 2011-05 |
| [NCT01609478](https://clinicaltrials.gov/study/NCT01609478) | Efficacy, Safety and Pharmacokinetics of Indacaterol Acetate in Patients With Persistent Asthma | Phase 2 | Completed | 335 | Novartis Investigative Site | 2012-08 – 2013-07 |
| [NCT06691113](https://clinicaltrials.gov/study/NCT06691113) | A Proof-of-Concept Study to Assess the Efficacy, Safety and Tolerability of Itepekimab (Anti--IL-33 mAb) in Participants With Chronic Rhinosinusitis W… | Phase 2 | Completed | 66 | Investigational Site Number : 4100005 · Investigational Site Number : 4100003 · Investigational Site Number : 4100004 외 2곳 | 2024-12-16 – 2026-08-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 7건이 확인되었고 그중 7건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-mometasone-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201904800 | 나조메타나잘스프레이(모메타손푸로에이트(미분화)) | 흰색 또는 거의 흰색에 가까운 불투명한 현탁액이 일정량씩 분무되는 용기에… | 신일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201904800/EE) | 유효 |
| 201307304 | 모메트나잘스프레이(모메타손푸로에이트(미분화)) | 흰색 또는 거의 흰색에 가까운 불투명한 현탁액이 일정량씩 분무되는 용기에… | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307304/EE) | 유효 |
| 201208429 | 나자플렉스나잘스프레이(모메타손푸로에이트(미분화), 아젤라스틴염산염) | 흰색 또는 거의 흰색에 가까운 불투명한 현탁액이 일정량씩 분무되는 불투명… | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201208429/EE) | 유효 |
| 201003169 | 나자티브나잘스프레이(모메타손푸로에이트(미분화)) | 흰색 또는 거의 흰색에 가까운 불투명한 현탁액이 일정량씩 분무되는 용기에… | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003169/EE) | 유효 |
| 201406314 | 라니넥스나잘스프레이(모메타손푸로에이트(미분화)) | 흰색 또는 거의 흰색에 가까운 불투명한 현탁액이 일정량씩 분무되는 용기에… | (주)바이넥스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201406314/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

그 외에도 유효한 비강분무제 허가가 있으며, 에로콤크림 등 크림제 허가도 있습니다. 허가 건수와 상태는 빠른 개요와 위 표에 있습니다.

<!-- review:begin kr-lic-20261124b-mometasone-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “그 외 5건(총 10건)도 모두 유효한 허가이며 비강분무제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 제형에 대한 설명이 자료와 맞지 않아 자료에 있는 제형으로 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-mometasone-1 -->

<!-- review:begin kr-lf-20261225-mometasone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Mometasone의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M070188]모메타손푸로에이트 | 9 |
| 주성분 (MFDS 원문) | [M281840]모메타손푸로에이트(미분화) | 7 |
| 주성분 (MFDS 원문) | [M222870]아젤라스틴염산염\|[M281840]모메타손푸로에이트(미분화) | 2 |
| 주성분 (MFDS 원문) | [M070188]모메타손푸로에이트\|[M281840]모메타손푸로에이트(미분화) | 1 |
| 주성분 (MFDS 원문) | [M264264]모메타손푸로에이트일수화물 | 1 |
| 업체 | 한림제약(주) | 2 |
| 업체 | (주)바이넥스 | 2 |
| 업체 | 한국오가논(주) | 2 |
| 업체 | 신일제약(주) | 1 |
| 업체 | 동국제약(주) | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 단일제 | 17 |
| 제형 구성 | 복합제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-mometasone-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
원발성 피부 T세포 림프종에 대해 mometasone 특이적인 임상시험이나 효능 문헌이 없고, 확인된 문헌은 증례 보고 2편뿐이며 효능을 뒷받침하지 않습니다. 높은 TxGNN 점수는 계열 효과를 반영한 예측으로 보입니다(한국 허가 제형에는 비강분무제 외에 크림·연고 등 피부용 외용제도 있습니다).

<!-- review:begin kr-lic-20261201f-mometasone-2 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “보이며, 한국 허가 제형(비강분무제)과 피부 질환용 국소 제형 간 투여 경로 불일치도 있습니다.” 정정: 원래 문장은 일부 허가 품목만 보고 제형을 단정하거나 일부 제형만 적었습니다. 같은 성분의 허가 품목 전체(원래 수집 규칙으로 집계된 품목; 식품의약품안전처 품목허가 상세 자료 2026-03과 현행 nedrug 허가 목록)의 제형으로 확인해 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201f-mometasone-2 -->

**진행하려면 필요한 것:**
- 한국 허가사항(경고·금기 포함) 확보 및 안전성 검토
- 상세한 약물 작용 기전(MOA) 데이터
- 피부 T세포 림프종에 대한 mometasone 특이적 임상·문헌 근거 (국소 제형 근거 포함)
- 국소 제형 필요 여부 등 투여 경로 적합성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 허가 제형: “그 외 5건(총 10건)도 모두 유효한 허가이며 비강분무제입니다.” → 자료 기준으로 수정 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-24 | 허가 제형: “또한 한국 허가 제형은 모두 **비강분무제**입니다. 피부 질환에 쓰는 국소 제형과는 …” → 자료 기준으로 수정 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | 제형: 비강분무제 외에 외용제 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | 전제 삭제: 비강분무제만 있다는 전제 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 7건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

