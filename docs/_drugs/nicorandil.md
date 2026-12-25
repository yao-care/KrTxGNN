---
layout: default
title: Nicorandil
parent: 중등도 근거 (L3-L4)
nav_order: 544
evidence_level: L4
indication_count: 6
last_modified_at: 2026-11-24
description: "Nicorandil: 예측 신규 적응증 양성 전립선 비대증 (benign prostatic hyperplasia) (근거 수준 L4). 기존 적응증: 협심증 (만성 안정형 협심증)"
monitor_inn: "Nicorandil"
predicted_indications: ["benign prostatic hyperplasia (disease)", "alopecia", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "osteoarthritis"]
---

# Nicorandil
{: .fs-9 }

근거 수준: **L4** | 예측 적응증: **6** 건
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

## Nicorandil: 협심증에서 양성 전립선 비대증으로
{: .text-alpha }

## 한 문장 요약

Nicorandil은 K-ATP 채널 개방제이자 일산화질소(NO) 공여체로, 만성 안정형 협심증 치료에 사용되어 온 약물입니다.
TxGNN 모델은 **양성 전립선 비대증(Benign Prostatic Hyperplasia)**에 효과가 있을 수 있다고 예측하며, 현재 등록된 임상시험은 없고 **3편의 문헌**(리뷰 2편, 동물 실험 1편)이 이 방향을 제한적으로 지지합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 협심증 (만성 안정형 협심증) |
| 예측 신규 적응증 | 양성 전립선 비대증 (Benign Prostatic Hyperplasia) |
| TxGNN 예측 점수 | 0.9971 |
| 근거 수준 | L4 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 4건) |
| 허가증 수 | 4건 (유효 4건) |
| 권장 결정 | Hold (연구 과제 단계) |

> 참고: 기존 적응증은 허가증에 첨부된 허가사항 문서 링크만 확인되어, 약리학 자료에 기재된 임상적 용도(만성 안정형 협심증)를 기준으로 작성했습니다. 허가 적응증 원문은 확인이 필요합니다.

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 DrugBank에서 확보되지 않았습니다. 다만 약리학 자료에 따르면 Nicorandil은 Kir6.1 및 Kir6.2(KCNJ11)를 표적으로 하는 K-ATP 채널 개방제이며, NO 공여체로서 혈관 확장 작용을 가집니다.

문헌에서는 전립선의 혈류 저하와 허혈이 양성 전립선 비대증 및 하부요로증상(LUTS)의 발생에 관여할 수 있다고 제안합니다. 따라서 혈관 확장으로 미세순환을 개선하는 것이 기전상 적용 가능한 가설입니다. 고혈압 쥐(SHR) 모델에서 전립선 허혈이 복측 전립선 비대를 유도한다는 결과가 보고되었으며, 일본 리뷰에서는 LUTS를 혈관 기능 이상으로 보고 Nicorandil의 혈관 확장 효과를 논의했습니다.

다만 이 연관성은 가설·전임상 수준이며, 사람 대상 임상시험으로 검증되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [31735753](https://pubmed.ncbi.nlm.nih.gov/31735753/) | 2019 | Review | Nihon Yakurigaku Zasshi | 전립선 혈류 저하와 동맥경화성 질환이 양성 전립선 비대증 발생과 연관됨을 정리하고, 전립선 혈류를 치료 표적으로 제시 |
| [26165338](https://pubmed.ncbi.nlm.nih.gov/26165338/) | 2015 | Review | Nihon Yakurigaku Zasshi | LUTS를 혈관 기능 이상으로 보고 혈관 확장제인 Nicorandil의 효과를 논의 (초록 없음) |
| [24448152](https://pubmed.ncbi.nlm.nih.gov/24448152/) | 2014 | 전임상 (동물 모델) | Scientific Reports | 고혈압 쥐에서 전립선 허혈이 복측 전립선 비대를 유발하며, Nicorandil을 6주간 투여하여 전립선 혈류와 비대의 관계를 평가 |

<!-- review:begin kr-lt-20261225-nicorandil-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Nicorandil을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05427786](https://clinicaltrials.gov/study/NCT05427786) | A Study to Evaluate the Impact of Pre-procedural Intracoronary Nicorandil Injection to PREVENT reductioN Of decREased TIMI FLOW in Patients Who Underg… | Phase 4 | Recruiting | 458 | Korea University Anam Hospital | 2022-12-14 – 2028-05 |
| [NCT01331902](https://clinicaltrials.gov/study/NCT01331902) | Comparison of Hyperemic Efficacy Between Nicorandil and Adenosine for Fractional Flow Reserve (FFR) Measurement | Phase 4 | Unknown | 200 | Cardiovascular Center, Seoul National University Hospital | 2011-03 – 2011-09 |
| [NCT01103336](https://clinicaltrials.gov/study/NCT01103336) | Preventive Effect of the PRetreatment With Intravenous Nicorandil on Contrast-Induced Nephropathy in Patients With RenaL Dysfunction UndEergoing Coron… | Phase 4 | Completed | 173 | Severance Hospital | 2010-03 – 2011-06 |
| [NCT02449070](https://clinicaltrials.gov/study/NCT02449070) | Effects of Nicorandil on Cardiac Infarct Size in Patients With ST-segment Elevation Acute Myocardial Infarction | Phase 3 | Unknown | 86 | Pusan National University Hospital | 2015-05 – 2018-10 |
| [NCT03235700](https://clinicaltrials.gov/study/NCT03235700) | Hyperemic Efficacy of IV Adenosine in HFrEF | N/A | Unknown | 125 | Sejong general hospital, 91-121 Sosa 2-Dong, Sosa-Gu | 2017-03-01 – 2020-02-28 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-nicorandil-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198500125 | 시그마트정5밀리그램(니코란딜) | 백색 원형의 정제 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500125/EE) | 유효 |
| 200008882 | 시그마트주48밀리그램(니코란딜) | 동결 건조한 백색의 분말 또는 덩어리가 무색 투명한 바이알에 든 주사제 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200008882/EE) | 유효 |
| 198901319 | 바딜정(니코란딜) | 흰색의 원형정제이다 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198901319/EE) | 유효 |
| 201310935 | 니코란정(니코란딜) | 흰색의 원형정제 | 주식회사제뉴원사이언스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201310935/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-nicorandil-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Nicorandil의 자료에는 허가 4건이 있고, 그중 4건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M081543]니코란딜 | 4 |
| 업체 | 제이더블유중외제약(주) | 2 |
| 업체 | 한국유나이티드제약(주) | 1 |
| 업체 | 주식회사제뉴원사이언스 | 1 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 4건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-nicorandil-1 -->

## 안전성 고려사항

- **약물 상호작용**: 약리학 자료상 Nicorandil의 표적은 Kir6.1(KCNJ8)과 Kir6.2(KCNJ11) 채널입니다. 이는 표적 정보이며, 개별 약물 간 상호작용 등급은 제공되지 않았습니다.

그 외 경고 및 금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 높지만(0.9971) 등록된 임상시험이 없고, 문헌도 리뷰와 동물 실험 수준에 그쳐 근거 수준은 L4입니다. 허가사항 기반 안전성 검토도 아직 이루어지지 않아 현 단계에서는 연구 과제로 두는 것이 적절합니다.

**진행하려면 필요한 것:**
- MFDS 허가사항(경고, 금기) 확보 및 안전성 검토. 특히 혈압 저하 가능성을 고려해야 합니다.
- DrugBank에서 상세 작용 기전(MOA) 데이터 확보
- 문헌의 연구 설계 확인 및 관련성 평가
- 사람 대상 탐색적 임상시험(예: LUTS 환자 대상 Phase 2) 설계 검토

> 참고: 이 데이터에서 TxGNN 예측 2위 이하(탈모증, 골관절염 등)는 모두 근거 수준 L5(모델 예측만 있음)이며, 지지하는 임상시험이나 문헌이 없습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 4건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

