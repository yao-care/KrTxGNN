---
layout: default
title: Galcanezumab
parent: 모델 예측만 (L5)
nav_order: 370
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "GALCANEZUMAB"
predicted_indications: ["heparin cofactor 2 deficiency", "antithrombin deficiency type 2", "factor 5 excess with spontaneous thrombosis"]
description: "Galcanezumab: 예측 신규 적응증 헤파린 보조인자 2 결핍증 (heparin cofactor 2 deficiency) (근거 수준 L5). 기존 적응증: 성인에서의 편두통의 예방"
---

# Galcanezumab
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Galcanezumab: 헤파린 보조인자 2 결핍증 (heparin cofactor 2 deficiency)
{: .text-alpha }

## 한 문장 요약

Galcanezumab은 CGRP(칼시토닌 유전자 관련 펩타이드)에 결합하는 단클론항체로, 원래 편두통 예방과 삽화성 군발두통 치료에 사용되는 약입니다.
TxGNN 모델은 **헤파린 보조인자 2 결핍증(heparin cofactor 2 deficiency)**에 효과가 있을 수 있다고 예측했지만, 현재 이를 지지하는 **임상시험 0건**, **문헌 0편**으로 모델 예측 외의 근거는 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 성인에서의 편두통의 예방 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201906307/EE)) |
| 예측 신규 적응증 | 헤파린 보조인자 2 결핍증 (heparin cofactor 2 deficiency) |
| TxGNN 예측 점수 | 0.9950 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 3건) |
| 허가증 수 | 3건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Galcanezumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “갈카네주맙-gnlm은 칼시토닌 유전자 관련 펩티드(CGRP) 리간드에 결합하여 이 리간드의 수용체 결합을 차단하는 인간화 단일클론항체이다.” 영어 원문: "Galcanezumab-gnlm is a humanized monoclonal antibody that binds to calcitonin gene-related peptide (CGRP) ligand and blocks its binding to the receptor." ([DailyMed: Emgality (galcanezumab-gnlm) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33a147be-233a-40e8-a55e-e40936e28db0), 버전 2026-06-05; 확인일 2026-11-19). 알려진 정보에 따르면 galcanezumab은 CGRP 리간드를 중화하는 단클론항체이며, 편두통 예방과 군발두통에서 효능이 입증되어 있습니다.

헤파린 보조인자 2 결핍증은 트롬빈 억제를 담당하는 세르핀(serpin) 기능이 유전적으로 떨어지는 질환입니다. CGRP 중화와 더마탄 황산 의존적 트롬빈 억제 사이에서 타당한 기전적 연결고리는 확인되지 않았습니다. 따라서 높은 점수(0.9950)는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영했을 수 있으나 생물학적 근거는 아니며, 현 시점에서 기전상 적용 가능성을 뒷받침하기 어렵습니다.

같은 모델이 예측한 다른 후보(antithrombin 결핍증 2형 0.9941, 인자 V 과잉에 의한 자발성 혈전증 0.9941)도 모두 응고 계통 질환으로, 마찬가지로 임상시험이나 문헌 근거가 없습니다.

<!-- review:begin kr-lt-20261225-galcanezumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Galcanezumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02614196](https://clinicaltrials.gov/study/NCT02614196) | Evaluation of Efficay & Safety of Galcanezumab in the Prevention of Episodic Migraine- the EVOLVE-2 Study | Phase 3 | Completed | 986 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. · For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician | 2015-12-04 – 2018-10-05 |
| [NCT03559257](https://clinicaltrials.gov/study/NCT03559257) | A Study of Galcanezumab (LY2951742) in Adults With Treatment-Resistant Migraine | Phase 3 | Completed | 463 | Nowon Eulji Medical Center, Eulji University · Seoul National University Hospital · Kangbuk Samsung Hosp 외 1곳 | 2018-07-31 – 2019-09-19 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-galcanezumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201906307 | 앰겔러티120밀리그램/밀리리터프리필드시린지주(갈카네주맙, 유전자재조합) | 눈에 보이는 입자를 포함하지 않는 투명에서 유백광을 띄는 무색에서 약간… | 한국릴리(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201906307/EE) | 유효 |
| 201906308 | 앰겔러티120밀리그램/밀리리터프리필드펜주(갈카네주맙, 유전자재조합) | 눈에 보이는 입자를 포함하지 않는 투명에서 유백광을 띄는 무색에서 약간… | 한국릴리(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201906308/EE) | 유효 |

위 표는 허가 3건 중 2건입니다.

<!-- licenses:end -->

두 제품 모두 한국릴리(유)가 허가받았습니다.

<!-- review:begin kr-lf-20261225-galcanezumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Galcanezumab의 자료에는 허가 3건이 있고, 그중 2건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M270248]갈카네주맙 | 2 |
| 업체 | 한국릴리(유) | 2 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-galcanezumab-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

다만 참고로, CGRP는 혈관 확장 작용이 있어 CGRP 경로 억제제에는 혈관 관련 안전성 고려가 따릅니다. 혈전 성향이 있는 환자에서의 안전성은 확인되지 않았습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 높지만(0.9950) 임상시험과 문헌이 전혀 없고, CGRP 중화와 헤파린 보조인자 2 기능 사이의 기전적 연관성도 확인되지 않았습니다. 근거 수준은 L5(모델 예측만 존재)입니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기)의 확보 및 분석
- 상세한 작용 기전(MOA) 데이터 확보
- 예측 질환과의 기전적 연관성을 뒷받침하는 전임상 또는 문헌 근거
- 혈전성 질환 환자에서의 혈관 안전성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Emgality (galcanezumab-gnlm) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33a147be-233a-40e8-a55e-e40936e28db0) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

