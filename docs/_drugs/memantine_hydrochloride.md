---
layout: default
title: Memantine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 604
evidence_level: L5
indication_count: 4
drugbank_id: DB01043
monitor_inn: "Memantine"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "kyphoscoliotic heart disease", "migraine with brainstem aura"]
last_modified_at: 2026-12-19
description: "Memantine Hydrochloride: 예측 신규 적응증 폐고혈압 (pulmonary hypertension) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Memantine Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Memantine Hydrochloride: 폐고혈압 (pulmonary hypertension)
{: .text-alpha }

## 한 문장 요약

Memantine Hydrochloride는 NMDA 수용체를 차단하는 계열의 약물입니다. TxGNN 모델은 **폐고혈압(pulmonary hypertension)**에 효과가 있을 수 있다고 예측하지만(점수 0.9954), 이 질환을 직접 연구한 임상시험은 없으며 확인된 문헌 2편도 직접적인 근거가 되지 못합니다. 현재로서는 모델 예측 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202503086/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202301421/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200308324/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600564/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306987/EE);  |
| 예측 신규 적응증 | 폐고혈압 (pulmonary hypertension) |
| TxGNN 예측 점수 | 0.9954 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Memantine Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “흥분성 아미노산인 글루탐산에 의한 중추신경계 N-메틸-D-아스파르트산(NMDA) 수용체의 지속적 활성화가 알츠하이머병의 증상 발현에 기여하는 것으로 가정되어 왔다. 메만틴은 NMDA 수용체 작동 양이온 채널에 우선적으로 결합하는 저~중등도 친화도의 불경쟁적(개방 채널) NMDA 수용체 길항제로 작용함으로써 치료 효과를 나타내는 것으로 추정된다.” 영어 원문: "Persistent activation of central nervous system N-methyl-D-aspartate (NMDA) receptors by the excitatory amino acid glutamate has been hypothesized to contribute to the symptomatology of Alzheimer’s disease. Memantine is postulated to exert its therapeutic effect through its action as a low to moderate affinity uncompetitive (open-channel) NMDA receptor antagonist which binds preferentially to the NMDA receptor-operated cation channels." ([DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e), 버전 2026-11-20; 확인일 2026-12-19). 알려진 정보에 따르면 memantine은 NMDA 수용체를 비경쟁적으로 차단하는 약물입니다. 이 수용체의 글루타메이트 신호가 폐혈관 생물학에 관여할 가능성은 이론적으로 제기될 수 있습니다.

다만 이번에 수집된 문헌은 이를 입증하지 못합니다. 한 편은 NMDA 수용체와 인슐린 감수성 및 지질 대사의 관계를 다룬 전임상 연구로, 폐고혈압과의 연관성은 서론에서 언급되는 수준입니다. 다른 한 편은 memantine의 질산염 유도체인 MN-08(다른 화합물)의 건강한 지원자 대상 1상 약동학·안전성 연구입니다. 이 유도체가 폐동맥고혈압 치료제로 개발 중이라는 점은 흥미롭지만, memantine 자체의 효과를 뒷받침하는 근거는 아닙니다.

따라서 이 예측은 임상 근거나 직접적인 전임상 근거 없이 모델 점수에만 의존하고 있습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [33500723](https://pubmed.ncbi.nlm.nih.gov/33500723/) | 2021 | 전임상/기전 연구 | Theranostics | 글루타메이트/NMDA 수용체 축이 인슐린 감수성과 지질 대사를 조절함. 폐고혈압은 배경 설명으로만 언급되며 직접 검증되지 않음 |
| [41739394](https://pubmed.ncbi.nlm.nih.gov/41739394/) | 2026 | 1상 약동학/안전성 | Clinical Drug Investigation | memantine의 질산염 유도체 MN-08(폐동맥고혈압 대상 개발 중)을 건강한 중국인 지원자에게 투여한 약동학·안전성 연구. memantine 자체의 근거는 아님 |

<!-- review:begin kr-lt-20261225-memantine_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Memantine Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01025466](https://clinicaltrials.gov/study/NCT01025466) | Exelon Patch and Combination With Memantine Comparative Trial | Phase 4 | Completed | 206 | Soonchunhyang University Hospital · The Catholic University of Korea Hospital · Donga University Hospital 외 23곳 | 2008-12 – 2010-04 |
| [NCT01849042](https://clinicaltrials.gov/study/NCT01849042) | Effect of Memantine Oral Pump on Language in Patients With Probable Alzheimer's Disease | Phase 4 | Unknown | 188 | Konkuk university medical center | 2013-01 – 2015-08 |
| [NCT01592786](https://clinicaltrials.gov/study/NCT01592786) | An Open-Label Safety Study of Memantine in Pediatric Patients With Autism, Asperger's Disorder, or Pervasive Developmental Disorder Not Otherwise Spec… | Phase 2 | Completed | 906 | Forest Investigative Site 704 · Forest Investigative Site 702 · Forest Investigative Site 703 외 1곳 | 2012-06 – 2013-08 |
| [NCT01592773](https://clinicaltrials.gov/study/NCT01592773) | Safety Study of Memantine in Pediatric Patients With Autism, Asperger's Disorder or Pervasive Developmental Disorder Not Otherwise Specified (PDD-NOS) | Phase 2 | Terminated | 747 | Forest Investigative Site 704 · Forest Investigative Site 702 · Forest Investigative Site 703 외 1곳 | 2012-10 – 2014-03 |
| [NCT01677754](https://clinicaltrials.gov/study/NCT01677754) | A Study of RO4602522 in Participants With Moderate Severity Alzheimer Disease on Background Alzheimer Disease Therapy | Phase 2 | Completed | 542 | Dong-A University Hospital · Seoul National University Bundang Hospital · Ajou University Hospital 외 6곳 | 2012-10-24 – 2015-06-12 |
| [NCT01592747](https://clinicaltrials.gov/study/NCT01592747) | Withdrawal Study of Memantine in Pediatric Patients With Autism, Asperger's Disorder, or Pervasive Developmental Disorder Not Otherwise Specified Prev… | Phase 2 | Completed | 479 | Forest Investigative Site 704 · Forest Investigative Site 702 · Forest Investigative Site 703 외 1곳 | 2012-09 – 2013-10 |
| [NCT03802162](https://clinicaltrials.gov/study/NCT03802162) | A Clinical Study to Evaluate the Pharmacokinetics, Safety and Tolerability of CKD-355 | Phase 1 | Completed | 60 | Korea University Anam Hospital | 2019-02-15 – 2019-08-31 |
| [NCT03569579](https://clinicaltrials.gov/study/NCT03569579) | CKD-355 Drug-drug Interaction Study (CKD-355 DDI P1) | Phase 1 | Completed | 20 | Chonbuk National University Hospital | 2018-04-16 – 2018-06-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 8건이 확인되었고 그중 8건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-memantine_hydrochloride-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200308324 | 에빅사정(메만틴염산염) | 양쪽 면에 분할선이 있고, 한쪽 면에는 M이, 다른 쪽 면에는 1, 0이… | 한국룬드벡(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200308324/EE) | 유효 |
| 200502472 | 디멘틴정(메만틴염산염) | 흰색 타원형의 필름코팅정 | 영풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200502472/EE) | 유효 |
| 200600564 | 유넥스정(메만틴염산염)(수출용) | 흰색의 장방형 필름코팅정 | (주)유영제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600564/EE) | 유효 |
| 201306987 | 동구메만틴염산염정10밀리그램(수출용) | 흰색 내지 미백색의 장방형 필름코팅정 | (주)동구바이오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201306987/EE) | 유효 |
| 201503647 | 메모틴정10밀리그램(메만틴염산염) | 연한 노랑에서 노란색의 타원형 필름코팅정제 | (주)셀트리온제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503647/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

허가 목록은 일부만 포함되었을 수 있습니다.

<!-- review:begin kr-lf-20261225-memantine_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Memantine Hydrochloride의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M242614]메만틴염산염 | 20 |
| 업체 | 위더스제약(주) | 2 |
| 업체 | (주)이든파마 | 1 |
| 업체 | 명인제약(주) | 1 |
| 업체 | 한국룬드벡(주) | 1 |
| 업체 | (주)유영제약 | 1 |
| 업체 | 그 밖에 14종 | 14 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-memantine_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
폐고혈압에 대한 TxGNN 점수는 높지만, 이 질환을 직접 다룬 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 확인된 문헌은 일반적인 수용체 생물학 연구와 다른 화합물(MN-08)의 1상 연구뿐입니다.

**진행하려면 필요한 것:**
- memantine의 NMDA 수용체 차단이 폐혈관 리모델링 및 폐동맥압에 미치는 영향을 보여주는 전임상 연구(동물 모델 등)
- 상세한 작용 기전(MOA) 데이터 확보
- 허가사항(첨부문서)의 경고, 금기 및 약물 상호작용 정보 확인
- MN-08 개발 자료와 memantine 자체의 연관성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 8건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

