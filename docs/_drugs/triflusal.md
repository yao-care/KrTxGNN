---
layout: default
title: Triflusal
parent: 모델 예측만 (L5)
nav_order: 764
evidence_level: L5
indication_count: 5
drugbank_id: DB08814
last_modified_at: 2026-11-24
description: "Triflusal: 예측 신규 적응증 인자 V 과다에 의한 자발성 혈전증 (factor 5 excess with spontaneous thrombosis) (근거 수준 L5). 기존 적응증: 혈전증에 의한 합병증을 포함한 동맥혈전색전질환 재발방지(2차 예방) 및 혈소판 응집억제 - 불안정…"
monitor_inn: "TRIFLUSAL"
predicted_indications: ["factor 5 excess with spontaneous thrombosis", "heparin cofactor 2 deficiency", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis"]
---

# Triflusal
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

## Triflusal: 인자 V 과다에 의한 자발성 혈전증
{: .text-alpha }

## 한 문장 요약

Triflusal은 항혈소판제로, 한국에서 단일 성분 캡슐제로 허가되어 시판 중입니다. TxGNN 모델은 **인자 V 과다에 의한 자발성 혈전증(factor 5 excess with spontaneous thrombosis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 혈전증에 의한 합병증을 포함한 동맥혈전색전질환 재발방지(2차 예방) 및 혈소판 응집억제 - 불안정 협심증으로 인한 급성 심근경색의 예방 - 혈관수술후 혈전증 - 일과성 허혈에 의한 뇌혈관 장애 또는 가역적 허혈성 신경학적 결손(Reversible Ischemic… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199901534/EE)) |
| 예측 신규 적응증 | 인자 V 과다에 의한 자발성 혈전증 (factor 5 excess with spontaneous thrombosis) |
| TxGNN 예측 점수 | 0.9960 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 9건) |
| 허가증 수 | 9건 (유효 7건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 확보되어 있지 않습니다. 알려진 정보에 따르면 Triflusal은 살리실산 유도체 계열의 항혈소판제로, 혈소판 COX-1을 비가역적으로 억제하여 트롬복산 A2 생성을 줄입니다. 활성 대사체인 HTB는 포스포디에스테라제를 억제하고 혈관내피의 프로스타사이클린과 일산화질소 생성을 보존할 가능성이 있습니다. 따라서 일반적인 항혈전 효과에 대한 근거는 있습니다.

그러나 인자 V 과다는 혈소판 기능 이상이 아니라 응고 연쇄반응(coagulation cascade)의 이상입니다. Triflusal은 주로 혈소판 응집에 작용하므로 기전상 연결은 간접적입니다. 예측 점수가 매우 높더라도 이는 컴퓨터 모델의 예측일 뿐, 임상적 검증은 이루어지지 않았습니다.

같은 순위권의 다른 예측(헤파린 보조인자 2 결핍, 항트롬빈 결핍 2형, 혈전성향증)도 응고 억제 인자의 이상을 다루는 질환입니다. 이들 역시 항혈소판제인 Triflusal과의 연결이 간접적입니다. 류마티스 관절염은 살리실산 유도체로서 NF-κB 및 COX-2 억제에 따른 항염 효과라는 이론적 근거가 전임상 수준에서 보고되었을 뿐입니다.

## 문헌 근거

상위 예측(인자 V 과다)에 대한 문헌은 없습니다. 참고로, 5위권 내 예측 질환 중 혈전성향증(thrombophilia, 4위)에 대해서는 다음 1편이 있으며, 이는 간접 근거입니다.

<!-- review:begin kr-lic-20261105-triflusal-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “이 외에 티그린캡슐(하나제약), 명인디스그렌캡슐 150mg(명인제약)이 허가되어 있어 총 7건이 모두 유효한 단일 성분 제제입니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-triflusal-1 -->

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [8200721](https://pubmed.ncbi.nlm.nih.gov/8200721/) | 1993 | 약력학 연구 | Int J Clin Pharmacol Res | 혈소판 과응집으로 혈전 위험이 있는 환자 15명에게 Triflusal 300 mg/일(5일), 600 mg/일(5일)을 투여하고 위약과 비교하여 혈소판 기능을 평가했습니다. 혈전성향증 환자나 임상 혈전 결과를 평가한 연구는 아닙니다. |

<!-- review:begin kr-lt-20261225-triflusal-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Triflusal을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01174693](https://clinicaltrials.gov/study/NCT01174693) | Comparison of Triflusal and Clopidogrel in Secondary Prevention of Stroke Based on the Genotyping | Phase 4 | Completed | 795 | Department of Neurology, Wonju Christian Hospital, Yonei University Wonju College of Medicine · Department of Neurology, National Health Insurance Corporation Ilsan Hospital · Department of Neurology, CHA Bundang Medical Center, CHA University School of Medicine 외 15곳 | 2010-03 – 2015-03 |
| [NCT01612273](https://clinicaltrials.gov/study/NCT01612273) | The Effect of Triflusal on Peripheral Microcirculation Dysfunction | Phase 4 | Completed | 92 | Division of Cardiology, Department of Internal Medicine, severance hospital | 2011-04 – 2013-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-triflusal-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199901534 | 플루런트캡슐(트리플루살) | 침상 결정 또는 백색 결정성 분말이 든 상.하부 무색투명의 경질캡슐제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199901534/EE) | 유효 |
| 200400019 | 신풍트리플루살캡슐 | 침상 결정 또는 흰색 결정성 분말이 든 상, 하부 무색투명의 경질캡슐제 | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400019/EE) | 유효 |
| 199301193 | 명인디스그렌캡슐300밀리그램(트리플루살) | 침상 결정 또는 흰색 결정성 분말이 든 상·하부 흰색의 경질캡슐제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199301193/EE) | 유효 |
| 199901215 | 트리살캡슐(트리플루살) | 상부 백색, 하부 백색의 경질캅셀제 | 환인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199901215/EE) | 유효 |
| 200402037 | 도리스캡슐(트리플루살) | 침상 결정 또는 흰색 결정성 분말이 든 상.하부 무색투명의 경질캡슐제 | 오스틴제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200402037/EE) | 유효 |

위 표는 허가 9건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-triflusal-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Triflusal의 자료에는 허가 9건이 있고, 그중 7건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M085754]트리플루살 | 7 |
| 업체 | 명인제약(주) | 2 |
| 업체 | 삼진제약(주) | 1 |
| 업체 | 신풍제약(주) | 1 |
| 업체 | 환인제약(주) | 1 |
| 업체 | 오스틴제약(주) | 1 |
| 업체 | 그 밖에 1종 | 1 |
| 제형 구성 | 단일제 | 7 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 7건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-triflusal-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 임상시험과 문헌이 전혀 없는 L5(모델 예측만 존재) 수준입니다. 인자 V 과다는 응고 인자 이상 질환이어서 혈소판에 작용하는 Triflusal과의 기전적 연결이 약합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 허가 적응증) 확인: 안전성 검토의 필수 선행 자료입니다.
- 상세한 작용 기전(MOA) 데이터 확보
- 인자 V 과다 및 관련 혈전성향 질환에서 Triflusal의 효과를 평가한 전임상 또는 임상 근거
- 혈전성향증 환자 대상의 임상 결과 연구 (기존 약력학 연구는 간접 근거에 그침)
- 항응고제와의 병용 가능성 등 약물 상호작용 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “이 외에 티그린캡슐(하나제약), 명인디스그렌캡슐 150mg(명인제약)이 허가되어 있어 총 7건이 모두 유효한 단일 성분 제제입니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 7건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

