---
layout: default
title: Givosiran
parent: 모델 예측만 (L5)
nav_order: 376
evidence_level: L5
indication_count: 9
monitor_inn: "Givosiran"
predicted_indications: ["primitive portal vein thrombosis", "idiopathic copper-associated cirrhosis", "hepatopulmonary syndrome", "early-onset familial noncirrhotic portal hypertension", "hepatoportal sclerosis", "chronic hepatitis C virus infection", "glycogen storage disease due to hepatic glycogen synthase deficiency", "chronic hepatitis B virus infection", "disorder of phenylalanine metabolism"]
last_modified_at: 2026-11-24
description: "Givosiran: 예측 신규 적응증 원발성 문맥혈전증 (근거 수준 L5). 기존 적응증: 성인에서의 급성 간성 포르피린증 (AHP) 치료"
---

# Givosiran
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

## Givosiran: 급성 간포르피린증에서 원발성 문맥혈전증으로
{: .text-alpha }

## 한 문장 요약

Givosiran은 간세포의 ALAS1을 표적으로 하는 GalNAc 결합 siRNA로, 급성 간포르피린증 치료에 사용되는 약물입니다. TxGNN 모델은 **원발성 문맥혈전증(primitive portal vein thrombosis)**에 효과가 있을 수 있다고 예측하지만, 이 방향을 직접 지지하는 **임상시험과 문헌은 한 건도 없습니다**. 따라서 이 예측은 모델 점수에만 의존하는 가설 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 성인에서의 급성 간성 포르피린증 (AHP) 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600588/EE)) |
| 예측 신규 적응증 | 원발성 문맥혈전증 |
| TxGNN 예측 점수 | 1.0000 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 수집되지 않았습니다. 일반적으로 알려진 바에 따르면 Givosiran은 간세포의 ALAS1 발현을 억제하여 포르피린 전구체(ALA, PBG)를 줄이는 siRNA입니다.

문맥혈전증은 응고 및 혈관 병리와 관련된 질환으로, 헴 생합성 조절과의 기전적 연결고리가 확립되어 있지 않습니다. 높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영했을 가능성이 있으며, 생물학적 근거는 아니고 이를 뒷받침하는 임상 또는 전임상 근거도 없습니다.

## 다른 상위 예측 질환

동일한 점수대 및 하위 순위에서 다음 질환들도 예측되었으나, 모두 임상시험과 문헌이 없고 기전적 근거도 부족합니다(모두 L5, Hold).

| 순위 | 질환 | TxGNN 점수 | 평가 |
|------|------|-----------|------|
| 2 | 특발성 구리 연관 간경변 | 1.0000 | 구리 대사와 ALAS1 억제 간 연관성 없음 |
| 3 | 간폐증후군 | 1.0000 | 폐내 혈관 확장 병리로 ALAS1과 무관 |
| 4 | 조기 발병 가족성 비경변성 문맥압항진증 | 1.0000 | 문맥 혈역학 질환으로 기전적 근거 없음 |
| 5 | 간문맥 경화증 | 1.0000 | 문맥 섬유화 병리를 다루지 못함 |
| 6 | 만성 C형 간염 바이러스 감염 | 0.9997 | 숙주 ALAS1 표적이며 항바이러스 활성 없음 |
| 7 | 간 글리코겐 합성효소 결핍 글리코겐 저장병 | 0.9996 | GYS2 결손과 직접적 대사 연결 없음 |
| 8 | 만성 B형 간염 바이러스 감염 | 0.9994 | HBV 전사체를 표적하지 않음 |
| 9 | 페닐알라닌 대사 장애 | 0.9990 | PAH 결핍과 헴 합성 조절 간 연관 없음 |

<!-- review:begin kr-lt-20261225-givosiran-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Givosiran을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03338816](https://clinicaltrials.gov/study/NCT03338816) | ENVISION: A Study to Evaluate the Efficacy and Safety of Givosiran (ALN-AS1) in Patients With Acute Hepatic Porphyrias (AHP) | Phase 3 | Completed | 94 | Clinical Trial Site | 2017-11-16 – 2021-05-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-givosiran-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202600588 | 기브라리주(기보시란나트륨) | 무색 내지 노란색의 투명한 용액이 무색 투명한 유리 바이알에 든 주사제 | (주)메디팁 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600588/EE) | 유효 |

<!-- licenses:end -->

제조사는 (주)메디팁이며, 단일 성분 제제입니다.

<!-- review:begin kr-lf-20261225-givosiran-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Givosiran의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M286185]기보시란나트륨 | 1 |
| 업체 | (주)메디팁 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-givosiran-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 87건이 확인되었으며, 그중 주요(Major) 등급은 **Eliglustat**입니다. 나머지 대부분은 중등도(Moderate) 등급입니다. 대표 항목은 다음과 같습니다.
  - 항진균제: Amphotericin B (일반, 지질 복합체, 콜레스테릴 황산염, 리포좀 제형)
  - 아미노글리코사이드·글리코펩타이드계 항생제: Vancomycin, Kanamycin, Neomycin, Streptomycin
  - 염증성 장질환 치료제: Mesalazine, Balsalazide, Olsalazine, Sulfasalazine
  - 기타: Alosetron, Naltrexone, Metoclopramide, Exenatide, Fenfluramine, Dexfenfluramine, Caffeine

주요 경고와 금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
원발성 문맥혈전증에 대한 임상시험과 문헌이 전혀 없고, 헴 생합성 억제와 혈전 병리 사이에 기전적 연결도 확인되지 않습니다. TxGNN 점수가 매우 높지만 이는 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영한 것일 뿐 생물학적 근거가 아니므로 근거 수준은 L5입니다.

**진행하려면 필요한 것:**
- 허가 적응증 본문 및 경고·금기 정보 확보 (한국 허가 문서 분석)
- 상세 작용 기전(MOA) 데이터 확보
- ALAS1 억제와 문맥혈전증 간 연관성을 보여주는 전임상 또는 기전 연구
- 한국 시판 상태(취소 여부) 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

