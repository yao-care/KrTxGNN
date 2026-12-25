---
layout: default
title: Ertapenem Sodium
parent: 모델 예측만 (L5)
nav_order: 377
evidence_level: L5
indication_count: 1
drugbank_id: DB00303
monitor_inn: "Ertapenem"
predicted_indications: ["bacterial arthritis"]
last_modified_at: 2026-12-19
description: "Ertapenem Sodium: 예측 신규 적응증 세균성 관절염 (bacterial arthritis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Ertapenem Sodium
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

## Ertapenem Sodium: 세균성 관절염 (bacterial arthritis)
{: .text-alpha }

## 한 문장 요약

Ertapenem Sodium은 카바페넴계 β-락탐 항생제로, 세균 세포벽 합성을 억제하는 주사제입니다.
TxGNN 모델은 **세균성 관절염(bacterial arthritis)**에 효과가 있을 수 있다고 예측합니다.
다만 이 질환을 직접 다룬 임상시험은 없고, 관련 문헌은 증례 보고와 후향적 코호트 위주입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200307986/EE) |
| 예측 신규 적응증 | 세균성 관절염 (bacterial arthritis) |
| TxGNN 예측 점수 | 0.9972 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ertapenem Sodium 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “에르타페넴 나트륨은 카바페넴계 항생제이다. […] 에르타페넴은 그람 양성 및 그람 음성 호기성 및 혐기성 세균에 대해 시험관 내 활성을 가진다. 에르타페넴의 살균 활성은 세포벽 합성의 억제에 의한 것이며, 에르타페넴이 페니실린 결합 단백질(PBPs)에 결합함으로써 매개된다.” 영어 원문: "Ertapenem sodium is a carbapenem antibiotic. […] Ertapenem has in vitro activity against Gram-positive and Gram-negative aerobic and anaerobic bacteria. The bactericidal activity of ertapenem results from the inhibition of cell wall synthesis and is mediated through ertapenem binding to penicillin binding proteins (PBPs)." ([DailyMed: Invanz (ertapenem sodium) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33f3b99b-fa82-42e0-26bf-f49891ae3d22), 버전 2026-02-04; 확인일 2026-12-19). 일반적인 카바페넴 약리에 따르면, Ertapenem은 페니실린 결합 단백질에 결합하여 세균 세포벽 합성을 억제합니다. 장내세균목(ESBL 생성균 포함)과 혐기성균에 넓은 활성을 보입니다.

세균성 관절염과 골·관절 감염은 이러한 균이 원인이 될 수 있어, 기전상 적용 가능성은 있습니다. 다만 이는 공급된 데이터가 아니라 일반 약리 지식에서 추론한 것이며, TxGNN 점수는 컴퓨터 예측일 뿐 임상 근거가 아닙니다.

또한 Ertapenem은 녹농균, 아시네토박터, MRSA에는 활성이 없습니다. 이들 균이 의심되는 관절 감염에서는 경험적 치료로 사용하기 어렵습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

세균성 관절염 자체를 직접 평가한 임상시험이나 비교 연구는 확인되지 않았습니다. 아래는 관련성이 있는 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [24709258](https://pubmed.ncbi.nlm.nih.gov/24709258/) | 2014 | 후향적 코호트 | Antimicrob Agents Chemother | 외래 장기 Ertapenem 치료 306명 분석, 적응증에 골·관절 감염 포함 |
| [31220276](https://pubmed.ncbi.nlm.nih.gov/31220276/) | 2019 | 후향적 코호트 | J Antimicrob Chemother | 골·관절 감염에서 β-락탐 피하 억제요법의 안전성과 결과(10명) |
| [22233826](https://pubmed.ncbi.nlm.nih.gov/22233826/) | 2011 | 증례 보고 | J Chemother | Klebsiella pneumoniae 손목 화농성 관절염을 Ertapenem과 levofloxacin으로 치료 성공 |
| [31352398](https://pubmed.ncbi.nlm.nih.gov/31352398/) | 2019 | 증례 보고 | BMJ Case Rep | 당뇨발 골수염 및 Citrobacter koseri 화농성 관절염을 Ertapenem으로 치료 성공 |
| [37578166](https://pubmed.ncbi.nlm.nih.gov/37578166/) | 2023 | 증례 보고 및 문헌고찰 | J Investig Med High Impact Case Rep | Prevotella bivia에 의한 화농성 관절염 |
| [31585203](https://pubmed.ncbi.nlm.nih.gov/31585203/) | 2020 | 증례 보고 및 문헌고찰 | Anaerobe | Clostridium paraputrificum 어깨 화농성 관절염 및 골수염 |
| [39193962](https://pubmed.ncbi.nlm.nih.gov/39193962/) | 2024 | 후향적 코호트 | Clin Lab | 4세 미만 소아 골·관절 감염의 병원체 분포와 항생제 내성 |
| [41878879](https://pubmed.ncbi.nlm.nih.gov/41878879/) | 2026 | 리뷰/관찰 연구 | J Antimicrob Chemother | 3세대 세팔로스포린 내성 장내세균 골·관절 감염에서 temocillin의 대안 가능성(간접 관련) |

<!-- review:begin kr-lt-20261225-ertapenem_sodium-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ertapenem Sodium을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00366249](https://clinicaltrials.gov/study/NCT00366249) | Study Evaluating the Safety and Efficacy of a Once-daily Dose of Tigecycline vs Ertapenem in Diabetic Foot Infections (DFI) With a Substudy in Patient… | Phase 3 | Completed | 1061 | Gyeonggi-do · Seoul | 2007-01 – 2009-03 |
| [NCT01073059](https://clinicaltrials.gov/study/NCT01073059) | Pharmacokinetic Interactions in Combination Treatment of Valproic Acid and Ertapenem in Normal Subjects | Phase 1 | Completed | 10 | Chonbuk National University Hospital | 2009-08 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ertapenem_sodium-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200307986 | 인반즈주1그램(에르타페넴나트륨) | 무색투명한 바이알에 들어있는 백색 내지 회백색의 균일한 고형덩어리 | 한국엠에스디(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200307986/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-ertapenem_sodium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ertapenem Sodium의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M098170]에르타페넴나트륨 | 1 |
| 업체 | 한국엠에스디(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ertapenem_sodium-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
세균성 관절염을 직접 평가한 임상시험이나 연구가 없어 근거 수준은 L5입니다. 증례 보고와 간접 문헌만 있으며, 작용 기전과 허가사항의 안전성 정보도 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확인 및 안전성 검토
- DrugBank 등에서 작용 기전 데이터 확보
- 세균성 관절염에서 Ertapenem을 직접 평가한 임상 연구 또는 체계적 문헌고찰
- 녹농균, MRSA 등 비적용 균주를 배제하기 위한 원인균 기반 사용 기준 마련

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Invanz (ertapenem sodium) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33f3b99b-fa82-42e0-26bf-f49891ae3d22) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

