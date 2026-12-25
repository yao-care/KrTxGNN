---
layout: default
title: Cytarabine
parent: 모델 예측만 (L5)
nav_order: 244
evidence_level: L5
indication_count: 8
monitor_inn: "CYTARABINE"
predicted_indications: ["primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "pulmonary blastoma", "upper aerodigestive tract neoplasm", "ganglioneuroblastoma (disease)", "vertebral anomalies and variable endocrine and T-cell dysfunction", "retroperitoneal neoplasm", "neuroblastoma"]
last_modified_at: 2026-11-24
description: "Cytarabine: 예측 신규 적응증 원발성 폐 림프종 (근거 수준 L5). 기존 적응증: 급성골수성백혈병, 급성림프성백혈병, 만성골수성백혈병(모세포 단계), 적백혈병, 수막성백혈병, 소아의…"
---

# Cytarabine
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## 시타라빈(Cytarabine): 허가 적응증 원문 미확인에서 원발성 폐 림프종으로
{: .text-alpha }

## 한 문장 요약

시타라빈은 피리미딘 계열 핵산 유사체(항대사제)로, 한국에는 주사제 5건이 허가되어 있습니다. 다만 이번 보고서에 수집된 데이터에는 허가 적응증 원문이 링크로만 들어 있어 기존 적응증을 확인하지 못했습니다.
TxGNN 모델은 **원발성 폐 림프종(Primary Pulmonary Lymphoma)**에 효과가 있을 수 있다고 예측합니다(점수 0.9978).
그러나 이 질환을 직접 다룬 임상시험은 **0건**이고, 문헌 18편은 모두 중추신경계 림프종 등 인접 질환이나 이식 상황을 다룬 것이어서 간접 근거에 그칩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 급성골수성백혈병, 급성림프성백혈병, 만성골수성백혈병(모세포 단계), 적백혈병, 수막성백혈병, 소아의 비호지킨 림프종 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200110136/EE)) |
| 예측 신규 적응증 | 원발성 폐 림프종 |
| TxGNN 예측 점수 | 0.9978 |
| 근거 수준 | L5 (이 질환을 직접 연구한 시험·문헌 없음) |
| 한국 시판 현황 | 시판 중 (유효 허가 5건 / 전체 7건) |
| 허가증 수 | 7건 (유효 5건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Cytarabine 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “작용 기전이 완전히 이해되지는 않았으나, 시타라빈은 DNA 중합효소의 억제를 통해 작용하는 것으로 보인다. 또한 시타라빈이 DNA 및 RNA 모두에 제한적이지만 유의하게 혼입된다는 것도 보고되었다.” 영어 원문: "Although the mechanism of action is not completely understood, it appears that cytarabine acts through the inhibition of DNA polymerase. A limited, but significant, incorporation of cytarabine into both DNA and RNA has also been reported." ([DailyMed: cytarabine prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e3a8c0e9-19ed-49b7-8464-11e8806f47fd), 버전 2026-10-19; 확인일 2026-11-19). 알려진 정보에 따르면 시타라빈은 S기 DNA 합성을 억제하는 피리미딘 핵산 유사체 항대사제입니다. 공격적 림프종 치료에서 고용량 시타라빈 요법, 이식 전처치, 구제요법 등에 쓰이는 약물이므로, 림프계 악성종양에는 기전상 적용 가능할 수 있습니다.

다만 이 연결은 간접적입니다. 수집된 문헌은 중추신경계 림프종, CD30 양성 림프종, 이식 상황을 다룰 뿐 원발성 폐 림프종 자체를 다루지 않습니다. 따라서 이 예측은 기전적 개연성에 TxGNN 점수를 더한 가설 수준으로 보아야 합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

아래 문헌 중 원발성 폐 림프종을 직접 연구한 것은 없습니다. 모두 인접 질환의 근거입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [42486133](https://pubmed.ncbi.nlm.nih.gov/42486133/) | 2026 | 무작위 3상 | Lancet | 새로 진단된 원발성 중추신경계 림프종에서 티오테파 기반 고용량 화학요법+자가줄기세포이식과 비골수제거 공고요법 비교 |
| [41117344](https://pubmed.ncbi.nlm.nih.gov/41117344/) | 2025 | 무작위 2상 | Hematological Oncology | CD30 양성 림프종에서 고용량 화학요법(BeEAM, 시타라빈 포함)에 브렌툭시맙 베도틴 추가 |
| [38024477](https://pubmed.ncbi.nlm.nih.gov/38024477/) | 2023 | 무작위 2상 | EClinicalMedicine | 재발 림프종 자가이식 전처치에서 BendaEAM과 BEAM 비교 |
| [12860951](https://pubmed.ncbi.nlm.nih.gov/12860951/) | 2003 | 2상 | J Clin Oncol | 60세 초과 원발성 중추신경계 림프종에서 화학요법 단독의 효능과 독성 |
| [12241119](https://pubmed.ncbi.nlm.nih.gov/12241119/) | 2002 | 2상 | J Neurooncol | 원발성 중추신경계 림프종에서 고용량 메토트렉세이트+시타라빈 병용(14명) |
| [11244328](https://pubmed.ncbi.nlm.nih.gov/11244328/) | 2001 | 임상 연구 | Oncology | 원발성 중추신경계 림프종에서 고용량 메토트렉세이트 기반 병용 후 방사선 공고요법 |
| [38555923](https://pubmed.ncbi.nlm.nih.gov/38555923/) | 2024 | 1상 | Lancet Haematol | 고위험 CD30 양성 림프종에서 자가이식 후 항CD30 CAR-T 공고요법의 안전성 |
| [6381657](https://pubmed.ncbi.nlm.nih.gov/6381657/) | 1984 | 임상 연구 | J Clin Oncol | 재발 소아 림프종에서 시타라빈 포함 고용량 병용화학요법+골수이식, 16명 중 11명 완전관해 |
| [29217775](https://pubmed.ncbi.nlm.nih.gov/29217775/) | 2018 | 전임상 | Haematologica | 시타라빈 등에 의한 B세포 림프종의 세포주기 정지 양상 차이와 Wee1 억제제 감수성 |
| [32922862](https://pubmed.ncbi.nlm.nih.gov/32922862/) | 2018 | 증례 보고 | Chin Neurosurg J | 리툭시맙 포함 화학요법(R-MAD) 중 발생한 간질성 폐렴 |

<!-- review:begin kr-lt-20261225-cytarabine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Cytarabine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07007312](https://clinicaltrials.gov/study/NCT07007312) | Studies to Assess Ziftomenib in Combination With Ven+Aza or 7+3 in Patients With Untreated NPM1-m or KMT2A-r AML | Phase 3 | Recruiting | 1300 | Chungnam National University Daejeon Hospital · Daegu Catholic University Hospital · Pusan National University Hospital 외 7곳 | 2025-09-26 – 2031-11 |
| [NCT03416179](https://clinicaltrials.gov/study/NCT03416179) | A Study Evaluating Intensive Chemotherapy With or Without Glasdegib or Azacitidine With or Without Glasdegib In Patients With Previously Untreated Acu… | Phase 3 | Completed | 730 | Chonbuk National University Hospital · Inje University Busan Paik Hospital · Keimyung University Dongsan Hospital 외 6곳 | 2018-04-20 – 2022-01-17 |
| [NCT01191801](https://clinicaltrials.gov/study/NCT01191801) | Study of Vosaroxin or Placebo in Combination With Cytarabine in Patients With First Relapsed or Refractory AML | Phase 3 | Completed | 711 | Seoul National University Hospital · Division of Hematology-Oncology, Department of Medicine, Samsung Medical Center, Sungkyunkwan University School of Medicine · Seoul St. Mary's Hospital 외 1곳 | 2010-12-17 – 2017-03-01 |
| [NCT01721876](https://clinicaltrials.gov/study/NCT01721876) | Volasertib in Combination With Low-dose Cytarabine in Patients Aged 65 Years and Above With Previously Untreated Acute Myeloid Leukaemia, Who Are Inel… | Phase 3 | Completed | 666 | Chonnam National University Hwasun Hospital · The Catholic University of Korea, Seoul St.Mary's Hospital · Seoul National University Hospital 외 3곳 | 2013-01-29 – 2021-05-28 |
| [NCT02545283](https://clinicaltrials.gov/study/NCT02545283) | A Study of Idasanutlin With Cytarabine Versus Cytarabine Plus Placebo in Participants With Relapsed or Refractory Acute Myeloid Leukemia (AML) | Phase 3 | Terminated | 447 | Pusan National University Hospital · Chonnam National University Hwasun Hospital · Seoul National University Hospital 외 2곳 | 2015-12-30 – 2020-04-24 |
| [NCT00715637](https://clinicaltrials.gov/study/NCT00715637) | Phase III Randomized Study of Amonafide (AS1413) and Cytarabine Versus Daunorubicin and Cytarabine in Patients With Secondary Acute Myeloid Leukemia (… | Phase 3 | Unknown | 420 | Inje University Busan Paik Hospital · Seoul National University Hospital · Severance Hospital in YUHS 외 4곳 | 2007-06 |
| [NCT03507842](https://clinicaltrials.gov/study/NCT03507842) | A Prospective Randomized Comparison of HDAC Vs AD in the Induction Chemothrapy for AML. | Phase 3 | Enrolling By Invitation | 380 | Asan Medical Center, University of Ulsan College of Medicine | 2018-03-01 – 2028-12-31 |
| [NCT02421939](https://clinicaltrials.gov/study/NCT02421939) | A Study of ASP2215 Versus Salvage Chemotherapy in Patients With Relapsed or Refractory Acute Myeloid Leukemia (AML) With FMS-like Tyrosine Kinase (FLT… | Phase 3 | Completed | 371 | Site KR82005 · Site KR82010 · Site KR82009 외 7곳 | 2015-10-20 – 2025-02-25 |
| [NCT01564784](https://clinicaltrials.gov/study/NCT01564784) | A Study Of Inotuzumab Ozogamicin Versus Investigator's Choice Of Chemotherapy In Patients With Relapsed Or Refractory Acute Lymphoblastic Leukemia | Phase 3 | Completed | 326 | Chonnam National University, Hwasun Hospital · Asan Medical Center · Samsung Medical Center | 2012-08-02 – 2017-01-04 |
| [NCT02577406](https://clinicaltrials.gov/study/NCT02577406) | An Efficacy and Safety Study of AG-221 (CC-90007) Versus Conventional Care Regimens in Older Subjects With Late Stage Acute Myeloid Leukemia Harboring… | Phase 3 | Completed | 319 | Local Institution - 953 · Local Institution - 952 | 2015-12-30 – 2024-03-25 |
| [NCT01145846](https://clinicaltrials.gov/study/NCT01145846) | Idarubicin Versus High Dose Daunorubicin in Acute Myelogenous Leukemia (AML) | Phase 3 | Unknown | 316 | Asan Medical Center | 2010-05 – 2014-04 |
| [NCT03589326](https://clinicaltrials.gov/study/NCT03589326) | A Study of Ponatinib Versus Imatinib in Adults With Acute Lymphoblastic Leukemia | Phase 3 | Active Not Recruiting | 245 | The Catholic University of Korea St. Vincent's Hospital · Kyungpook National University Hospital · Chonbuk National University Hospital 외 2곳 | 2018-10-04 – 2030-06-30 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 39건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-cytarabine-1 -->

## 한국 시판 정보

허가 적응증은 원문 링크로만 제공되어 내용을 요약할 수 없습니다. 허가 건수와 상태는 빠른 개요와 아래 표에 있습니다.

<!-- review:begin kr-lic-20261124c-cytarabine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “5건 모두 단일 성분 제제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목에는 단일 성분 제제와 복합 성분 제제가 함께 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-cytarabine-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200110136 | 화이자시타라빈주 | 무색투명한 액체가 들어있는 무색투명한 바이알 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200110136/EE) | 유효 |
| 200200232 | 중외시타라빈바이알주사액 | 백색의 바이알에 충진한 무색의 주사액 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200232/EE) | 유효 |
| 200108881 | 화이자시타라빈주100mg/5ml | 무색투명한 액이 무색투명한 바이알에 들어있는 주사제 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200108881/EE) | 유효 |
| 202204315 | 빅시오스리포좀주 | 보라색의 리포좀화한 동결건조 덩어리 또는 가루가 무색투명한 바이알에 든… | (주)한독 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202204315/EE) | 유효 |
| 198900253 | 중외시타라빈주사액100밀리그램(수출용) | 백색의 앰플에 충진한 무색의 주사액 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900253/EE) | 유효 |

위 표는 허가 7건 중 5건입니다.

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (피리미딘 핵산 유사체 항대사제) |
| 골수억제 위험 | 고 (일반적으로 알려진 위험이며, 허가 문서에서 직접 확인된 내용은 아님) |
| 구토 유발성 등급 | 용량에 따라 달라지므로 허가사항 참조 |
| 모니터링 항목 | 일반혈액검사(CBC, 분획 포함), 간기능, 신기능 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

허가사항의 경고 및 주의사항을 참조하세요.

<!-- review:begin kr-lf-20261225-cytarabine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cytarabine의 자료에는 허가 7건이 있고, 그중 5건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040334]시타라빈 | 4 |
| 주성분 (MFDS 원문) | [M040334]시타라빈\|[M222833]다우노루비신염산염 | 1 |
| 업체 | 한국화이자제약(주) | 2 |
| 업체 | 제이더블유중외제약(주) | 2 |
| 업체 | (주)한독 | 1 |
| 제형 구성 | 단일제 | 4 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 5건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cytarabine-1 -->

## 안전성 고려사항

- **지식그래프상 금기 관계**: 아래는 허가 문서가 아니라 지식그래프(PrimeKG)에 기록된 관계입니다. 허가된 금기로 확정된 내용이 아닙니다. 신장 질환, 간 질환, 췌장염, 담낭 질환, 혈소판감소증, 빈혈, 백혈구감소증, 호중구감소증 및 무과립구증, 말초신경병증, 설사 질환, 폐부종, 진균 감염 등이 기록되어 있습니다.
- **약물 상호작용**: 조회된 상호작용은 총 100건입니다. 이 중 중등도는 날트렉손, 경미는 레보플록사신입니다. 만니톨, 판토프라졸, 글리메피리드, 독시사이클린, 모르핀, 메트포르민, 오메프라졸 등 나머지는 등급이 불명입니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
원발성 폐 림프종을 직접 연구한 임상시험과 문헌이 없어 근거 수준은 L5이며, 근거는 TxGNN 예측 점수와 림프종 전반에 대한 간접적 기전 개연성뿐입니다. 또한 허가 적응증과 안전성 정보를 허가 문서에서 확인하지 못해 안전성 검토 단계로 넘어갈 수 없습니다.

**진행하려면 필요한 것:**
- 식약처 허가 문서(첨부문서) 확보 및 분석: 허가 적응증, 경고, 금기 확인
- 상세 작용 기전 데이터 보완
- 원발성 폐 림프종(예: 폐 MALT 림프종, 원발성 폐 미만성 거대 B세포 림프종)에서 시타라빈 단독 또는 병용 요법을 직접 다룬 문헌과 시험 검색
- 해당 질환에서 시타라빈이 표준 치료의 일부로 쓰이는지, 용량과 투여 경로는 어떠한지 임상 전문가 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: cytarabine prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e3a8c0e9-19ed-49b7-8464-11e8806f47fd) |
| 2026-11-24 | 단일·복합 표기: “5건 모두 단일 성분 제제입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 5건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

