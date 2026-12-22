---
layout: default
title: Daunorubicin Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 314
evidence_level: L5
indication_count: 10
drugbank_id: DB00694
monitor_inn: "Daunorubicin"
predicted_indications: ["Hodgkins lymphoma", "vertebral anomalies and variable endocrine and T-cell dysfunction", "ganglioneuroblastoma (disease)", "neuroblastoma", "ALK-positive large B-cell lymphoma", "adenosarcoma", "retroperitoneal neoplasm", "small cell lung carcinoma", "primary pulmonary lymphoma", "pulmonary blastoma"]
last_modified_at: 2026-12-20
description: "Daunorubicin Hydrochloride: 예측 신규 적응증 호지킨 림프종 (Hodgkins lymphoma) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Daunorubicin Hydrochloride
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

## Daunorubicin Hydrochloride: 호지킨 림프종 (Hodgkins lymphoma)
{: .text-alpha }

## 한 문장 요약

Daunorubicin은 DNA에 삽입되어 topoisomerase II를 억제하는 안트라사이클린계 항종양제입니다.
TxGNN 모델은 **호지킨 림프종(Hodgkins lymphoma)**에 효과가 있을 수 있다고 예측하며(점수 0.9981), 관련 임상시험 4건과 문헌 20편이 검색되었으나 호지킨 림프종에서 daunorubicin을 직접 평가한 연구는 확인되지 않았습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202400632/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201309135/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199801567/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202204315/EE) |
| 예측 신규 적응증 | 호지킨 림프종 (Hodgkins lymphoma) |
| TxGNN 예측 점수 | 0.9981 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 4건) |
| 허가증 수 | 4건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 이 약의 상세한 작용 기전 데이터는 데이터베이스에 기재되어 있지 않습니다. 다만 daunorubicin은 안트라사이클린계 약물로 알려져 있으며, DNA 삽입과 topoisomerase II 억제를 통해 빠르게 증식하는 암세포를 죽이는 것으로 이해됩니다.

같은 계열의 doxorubicin은 호지킨 림프종의 표준 병용요법(ABVD)의 핵심 성분입니다. 이 때문에 기전상 가능성은 있다고 볼 수 있습니다. 그러나 검색된 임상시험과 문헌은 daunorubicin 자체를 호지킨 림프종에서 시험한 것이 아니며, 계열 수준의 유추에 머뭅니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00003650](https://clinicaltrials.gov/study/NCT00003650) | Phase 3 | 완료 | 179 | 소아 T세포·전구 B세포 비호지킨 림프종에서 병용 화학요법 평가. 호지킨 림프종은 아님 |
| [NCT04231877](https://clinicaltrials.gov/study/NCT04231877) | Phase 1/2 | 활성, 모집 종료 | 56 | 공격성 B세포 비호지킨 림프종에서 polatuzumab vedotin 병용요법 안전성 평가. 간접적 연관 |
| [NCT06164275](https://clinicaltrials.gov/study/NCT06164275) | Phase 2 | 활성, 모집 종료 | 30 | 고전적 호지킨 림프종에서 pembrolizumab 단독 후 제한적 화학요법(doxorubicin 등). daunorubicin은 시험 성분 아님 |
| [NCT00002471](https://clinicaltrials.gov/study/NCT00002471) | Phase 2 | 완료 | 미기재 | 고위험 림프종·급성 B림프모구성 백혈병에서 집중 단기 병용 화학요법 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [8535227](https://pubmed.ncbi.nlm.nih.gov/8535227/) | 1995 | RCT | Leuk Lymphoma | 진행성 중등도 비호지킨 림프종에서 CHOP과 CIOP 비교 (idarubicin) |
| [17610809](https://pubmed.ncbi.nlm.nih.gov/17610809/) | 2007 | 체계적 문헌고찰 | Health Technol Assess | 소아암 환자의 안트라사이클린 심장독성 보호 방법 평가 |
| [30231396](https://pubmed.ncbi.nlm.nih.gov/30231396/) | 2018 | Review | Am Soc Clin Oncol Educ Book | 안트라사이클린이 호지킨 림프종 등 소아암 치료의 중추이며, 심장독성이 주요 제한점 |
| [9769779](https://pubmed.ncbi.nlm.nih.gov/9769779/) | 1998 | Review | Jpn J Clin Oncol | 고령 환자의 화학요법. daunorubicin 등의 약동학 변화 |
| [14584273](https://pubmed.ncbi.nlm.nih.gov/14584273/) | 2003 | 기타 | Gan To Kagaku Ryoho | 진행성 호지킨 림프종의 1차 요법은 ABVD |
| [11699226](https://pubmed.ncbi.nlm.nih.gov/11699226/) | 2001 | 기타 | Leuk Lymphoma | 재발·불응성 비호지킨 림프종에서 리포좀 daunorubicin 병용요법(COP-X) 반응률 81% |
| [7751881](https://pubmed.ncbi.nlm.nih.gov/7751881/) | 1995 | 기타 | J Clin Oncol | 소아 림프모구성 비호지킨 림프종에서 daunorubicin 포함 요법(ADCOMP) 비교 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199801567 | 다우노신주(다우노루비신염산염)(수출용) | 적색의 동결건조분말이 든 바이알(첨부용제 : 투명한 용액이 든 앰플 또는… | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199801567/EE) | 유효 |
| 201309135 | 주사용다우노마이신20밀리그램(다우노루비신염산염)(수출용) | 빨간색의 결정 또는 가루가 든 무색투명한 바이알 | 동아에스티(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201309135/EE) | 유효 |
| 202204315 | 빅시오스리포좀주 | 보라색의 리포좀화한 동결건조 덩어리 또는 가루가 무색투명한 바이알에 든… | (주)한독 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202204315/EE) | 유효 |
| 202400632 | 다우노신주20밀리그램(다우노루비신염산염) | 빨간색의 동결건조분말이 무색투명한 바이알에 든 주사제(첨부용제 : 무색의… | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202400632/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (안트라사이클린 계열) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항을 참조하세요. 문헌상 안트라사이클린의 심장독성이 주요 제한점이므로 심기능 평가가 중요 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
호지킨 림프종을 직접 연구한 임상시험이나 문헌 중 daunorubicin을 평가한 것이 없어 근거 수준은 L5입니다. 같은 계열 약물에 근거한 기전적 가능성만 있고, 안전성 정보(허가사항 경고·금기)도 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(경고·금기·적응증) 확보 및 분석
- 작용 기전(MOA) 데이터 보완
- 호지킨 림프종에서 daunorubicin을 직접 평가한 임상 또는 전임상 근거 확인
- 기존 표준요법(ABVD의 doxorubicin)과 비교한 이점 및 심장독성 위험 평가
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

