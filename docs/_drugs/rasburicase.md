---
layout: default
title: Rasburicase
parent: 모델 예측만 (L5)
nav_order: 645
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Rasburicase: 예측 신규 적응증 신장성 저요산혈증 (hypouricemia, renal) (근거 수준 L5). 기존 적응증: 화학요법중인 악성종양 환자에서의 고뇨산혈증"
monitor_inn: "RASBURICASE"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "hepatic porphyria", "hepatoportal sclerosis", "hepatopulmonary syndrome", "idiopathic copper-associated cirrhosis", "early-onset familial noncirrhotic portal hypertension", "primitive portal vein thrombosis", "renal tubular acidosis", "disorder of phenylalanine metabolism"]
---

# Rasburicase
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

## Rasburicase: 허가 적응증 정보 미확인에서 신장성 저요산혈증으로
{: .text-alpha }

## 한 문장 요약

Rasburicase는 요산을 알란토인으로 분해하는 재조합 요산 산화효소로, 한국 허가 자료의 제품명은 패스터텍주입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 다만 이번 보고서에 사용된 데이터에는 허가 적응증 본문이 포함되어 있지 않습니다.
TxGNN 모델은 **신장성 저요산혈증(hypouricemia, renal)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험과 문헌은 0건**입니다. 게다가 기전상 요산이 이미 낮은 질환에서 요산을 더 낮추는 것이므로 오히려 부적절할 가능성이 큽니다.

<!-- review:begin kr-lic-20261201s-rasburicase-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Rasburicase는 요산을 알란토인으로 분해하는 재조합 요산 산화효소로, 한국에서 1건의 허가를 받아 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-rasburicase-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 화학요법중인 악성종양 환자에서의 고뇨산혈증 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200603896/EE)) |
| 예측 신규 적응증 | 신장성 저요산혈증 (hypouricemia, renal) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 다만 Rasburicase는 요산 산화효소 계열 약물로, 요산을 알란토인으로 전환하여 혈중 요산 농도를 낮추는 것으로 알려져 있습니다.

신장성 저요산혈증은 URAT1/GLUT9 기능 소실 등으로 혈중 요산이 비정상적으로 낮은 상태입니다. 여기에 요산을 더 줄이는 약물을 쓰는 것은 약리학적으로 역행하며 해로울 수 있습니다. 따라서 높은 점수(0.9999)는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 것일 수 있으며, 생물학적 근거로 보기는 어렵습니다.

같은 방식으로 상위 10개 예측 중 다른 질환도 검토했습니다.
- **HPRT 부분 결핍증**: 급성 고요산혈증 위기에서 요산을 빠르게 낮춘다는 간접적 근거는 있습니다. 그러나 만성 관리는 allopurinol이나 febuxostat이 일반적이며, Rasburicase는 면역원성 때문에 반복 사용이 제한됩니다.
- **간성 포르피린증, 간폐증후군 등**: 뚜렷한 기전적 연결이 확인되지 않았습니다.
- **비경화성 문맥압항진증, 간문맥 경화증, 특발성 구리 연관 간경변, 원발성 문맥 혈전증**: 뚜렷한 기전적 연결이 확인되지 않았습니다. 앞의 세 질환은 점수가 동일하며(0.9997), 이는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 것일 수 있고 생물학적 근거는 아닙니다.
- **신세뇨관 산증, 페닐알라닌 대사 장애**: 뚜렷한 기전적 연결이 확인되지 않았습니다.

<!-- review:begin kr-lt-20261225-rasburicase-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Rasburicase을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00563771](https://clinicaltrials.gov/study/NCT00563771) | Rasburicase for Treatment of Hyperuricemia in Children and Adolescence Patients With Tumor Lysis Syndrome | Phase 4 | Completed | 38 | Sanofi-Aventis | 2003-03 – 2004-01 |
| [NCT07952789](https://clinicaltrials.gov/study/NCT07952789) | Rasburicase in Hyperuricemic Neonates With Acute Kidney Injury | Phase 2 | Not Yet Recruiting | 55 | Samsung Medical Center | 2026-12-31 – 2028-06-30 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-rasburicase-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200603896 | 패스터텍주1.5밀리그램(라스부리카제) | 흰색-거의 흰색의 전체 또는 부서진 작은 알갱이 형태의 동결건조분말이 무… | (주)사노피-아벤티스코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200603896/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-rasburicase-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Rasburicase의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M096158]라스부리카제 | 1 |
| 업체 | (주)사노피-아벤티스코리아 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-rasburicase-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 13건이 확인되었습니다.
  - 주요(Major) 등급:
    - Prilocaine
    - Nitrous acid
  - 중등도(Moderate) 등급:
    - 국소·점안·비강용 마취제(Tetracaine, Lidocaine, Benzocaine, Cocaine, Proparacaine, Oxybuprocaine, Cinchocaine)
    - Idelalisib
- **예측 질환 관련 우려**: Rasburicase는 용혈과 메트헤모글로빈혈증을 일으킬 수 있습니다(특히 G6PD 결핍 시). 이는 포르피린증 관리를 복잡하게 하거나 간폐증후군의 산소 공급을 악화시킬 수 있습니다.

허가사항의 경고 및 금기는 이번 데이터에 포함되지 않았으므로 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
상위 예측 모두 임상시험과 문헌 근거가 없는 모델 예측(L5)뿐입니다. 1순위인 신장성 저요산혈증은 기전상 부적절하며, 나머지도 뚜렷한 기전적 연결이 없습니다. 안전성 정보(경고·금기)와 작용 기전 데이터도 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 적응증 본문) 확보: MFDS 첨부문서 PDF 다운로드 및 분석
- 작용 기전(MOA) 데이터 보완: DrugBank 조회
- 기전 타당성이 상대적으로 있는 HPRT 부분 결핍증 등 급성 고요산혈증 상황에 대한 문헌 및 임상시험 검색
- 메트헤모글로빈혈증·용혈 위험(G6PD 결핍 포함)에 대한 안전성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „1건의 허가를 받아 시판 중“ → 허가 자료의 제품명 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

