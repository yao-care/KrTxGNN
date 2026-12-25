---
layout: default
title: Ethambutol Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 385
evidence_level: L5
indication_count: 5
drugbank_id: DB00330
monitor_inn: "Ethambutol"
predicted_indications: ["epiglottitis", "laryngitis", "meningococcal infection", "peritonitis", "infectious otitis media"]
last_modified_at: 2026-12-19
description: "Ethambutol Hydrochloride: 예측 신규 적응증 후두개염 (epiglottitis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Ethambutol Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Ethambutol Hydrochloride: 후두개염 (epiglottitis)
{: .text-alpha }

## 한 문장 요약

Ethambutol Hydrochloride는 결핵균의 세포벽 합성을 억제하는 항결핵제로, 현재 한국에서 단일 성분 제제와 복합제로 시판되고 있습니다.
TxGNN 모델은 **후두개염(epiglottitis)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 검증한 임상시험은 없고 후두 결핵 증례 연구 **1편**만 관련되어 있습니다.
이 문헌에서도 ethambutol은 표준 다제 항결핵 요법의 일부였을 뿐, 단독으로 평가되지 않았습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197400038/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196700060/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400101/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197400039/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206793/EE) |
| 예측 신규 적응증 | 후두개염 (epiglottitis) |
| TxGNN 예측 점수 | 0.9990 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 5건 / 전체 7건) |
| 허가증 수 | 7건 (유효 5건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 compiled data에 기록되어 있지 않습니다. 일반적으로 알려진 바에 따르면 ethambutol은 결핵균의 아라비노실 전이효소(embA/B/C)를 억제하여 세포벽의 아라비노갈락탄 합성을 방해합니다.

이 기전은 후두개염이 결핵균 감염에 의해 생긴 경우에만 의미가 있습니다. 후두 결핵 증례에서는 후두개가 침범 부위 중 하나로 보고되었습니다. 그러나 일반적인 세균성 후두개염의 원인균(Haemophilus influenzae, Streptococcus 속 등)에는 ethambutol이 활성을 보일 것으로 기대되지 않습니다.

따라서 0.9990이라는 높은 점수는 결핵과 연결된 모델 내 연관성을 반영했을 가능성이 높으며, 새로운 재창출 신호로 보기는 어렵습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [2806495](https://pubmed.ncbi.nlm.nih.gov/2806495/) | 1989 | 증례 시리즈 | The European Respiratory Journal | 1975~1985년 후두 결핵 41례 분석. 침범 부위는 진성 성대, 후두개 순으로 많았음. 환자들은 isoniazid, rifampicin, ethambutol 등으로 치료받음 |

이 문헌은 결핵성 후두 침범에 관한 것으로, 일반 후두개염에서 ethambutol의 효과를 평가한 연구가 아닙니다.

<!-- review:begin kr-lt-20261225-ethambutol_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ethambutol Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04485156](https://clinicaltrials.gov/study/NCT04485156) | Treatment Shortening of Drug-Sensitive Pulmonary Tuberculosis Using High Dose Rifampicin (Hi-DoRi-3) | Phase 3 | Not Yet Recruiting | 926 | Division of Pulmonology and Critical Care Medicine, Department of Internal Medicine and Lung Institute of Medical Research Center, Seoul National University College of Medicine | 2020-09 – 2026-12 |
| [NCT04677569](https://clinicaltrials.gov/study/NCT04677569) | Study to Evaluate ALIS (Amikacin Liposome Inhalation Suspension) in Participants With Nontuberculous Mycobacterial Lung Infection Caused by Mycobacter… | Phase 3 | Completed | 425 | KOR008 · KOR005 · KOR007 외 6곳 | 2021-04-01 – 2026-01-15 |
| [NCT04630145](https://clinicaltrials.gov/study/NCT04630145) | A Study of Bedaquiline Administered as Part of a Treatment Regimen With Clarithromycin and Ethambutol in Adult Patients With Treatment-refractory Myco… | Phase 2/3 | Completed | 129 | Chonnam National University Hospital · The Catholic University of Korea, Incheon St. Mary's Hospital · Asan Medical Center 외 1곳 | 2021-01-08 – 2025-11-14 |
| [NCT04677543](https://clinicaltrials.gov/study/NCT04677543) | Validation of Patient Reported Outcome Measures in Participants With Nontuberculous Mycobacterial Lung Infection Caused by Mycobacterium Avium Complex | Phase 3 | Completed | 99 | KOR005 · KOR002 · KOR003 | 2020-12-22 – 2023-05-09 |
| [NCT01994460](https://clinicaltrials.gov/study/NCT01994460) | Linezolid Instead of Ethambutol in Treatment of Drug-susceptible Tuberculosis | Phase 2 | Unknown | 429 | Seoul National University Bundang Hospital · National Medical Center · SMG-SNU Boramae Medical Center | 2014-01 – 2016-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ethambutol_hydrochloride-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 196700060 | 마이암부톨제피정400밀리그램(에탐부톨염산염) | 황색의 원형필름코팅정제 | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196700060/EE) | 유효 |
| 197400038 | 에산부톨정250밀리그램(수출용) | 제 1법:이 약은 황색의 제피된 정제이다. 제 2법:백색 또는 미황색의… | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197400038/EE) | 유효 |
| 197400039 | 탐부톨정400밀리그램(에탐부톨염산염)(수출용) | 연한 노란색의 제피된 정제 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197400039/EE) | 유효 |
| 200400101 | 에산부톨정125밀리그램(에탐부톨염산염)(수출용) | 백색 또는 미황색의 원형 필름코팅정 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400101/EE) | 유효 |
| 201206793 | 튜비스정 | 타원형의 양쪽이 볼록한 오렌지색의 필름코팅정 | (주)비씨월드제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206793/EE) | 유효 |

위 표는 허가 7건 중 5건입니다.

<!-- licenses:end -->

전체 5건 중 유효 허가는 4건(단일 성분 1건, 복합제 1건)이며, 2건은 취소되었습니다.

<!-- review:begin kr-lf-20261225-ethambutol_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ethambutol Hydrochloride의 자료에는 허가 7건이 있고, 그중 5건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040412]염산에탐부톨 | 2 |
| 주성분 (MFDS 원문) | [M223143]에탐부톨염산염 | 2 |
| 주성분 (MFDS 원문) | [M020042]리팜피신\|[M040746]피라진아미드\|[M223170]이소니아지드\|[M223143]에탐부톨염산염 | 1 |
| 업체 | (주)종근당 | 3 |
| 업체 | (주)유한양행 | 1 |
| 업체 | (주)비씨월드제약 | 1 |
| 제형 구성 | 단일제 | 4 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 5건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ethambutol_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
후두개염을 직접 연구한 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 유일한 관련 문헌은 결핵성 후두 침범 증례 연구이며, 일반적인 세균성 후두개염에는 기전상 근거가 없습니다.

**진행하려면 필요한 것:**
- 후두개염 자체를 대상으로 한 임상 또는 전임상 연구
- 결핵성 후두개염에 한정할 경우, ethambutol 단독 기여도를 평가한 자료
- 허가사항(경고, 금기, 적응증) 원문 확보 및 상세 작용 기전 데이터 보완

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 5건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

