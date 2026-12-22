---
layout: default
title: Topotecan Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 1032
evidence_level: L5
indication_count: 2
drugbank_id: DB01030
monitor_inn: "Topotecan"
predicted_indications: ["female breast carcinoma", "adult germ cell tumor"]
last_modified_at: 2026-12-20
description: "Topotecan Hydrochloride: 예측 신규 적응증 여성 유방암 (female breast carcinoma) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Topotecan Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Topotecan Hydrochloride: 여성 유방암 (female breast carcinoma)
{: .text-alpha }

## 한 문장 요약

Topotecan Hydrochloride는 DNA 복제 과정의 토포이소머라제 I을 억제하는 항암 세포독성 약물입니다.
TxGNN 모델은 **여성 유방암(female breast carcinoma)**에 효과가 있을 수 있다고 예측합니다.
이를 직접 뒷받침하는 근거는 제한적이며, 현재 **3건의 임상시험**(모두 초기 또는 조기 종료)과 **20편의 문헌**(대부분 리뷰 및 전임상)이 검토되었습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200108697/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201109515/EE) |
| 예측 신규 적응증 | 여성 유방암 (female breast carcinoma) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 데이터베이스에 등록되어 있지 않습니다. 다만 알려진 정보에 따르면 topotecan은 토포이소머라제 I-DNA 절단 복합체를 안정화하여 S기 세포에서 복제 의존적 DNA 이중가닥 손상을 일으키는 세포독성 약물입니다.

전임상 연구(PMID 37987734)는 토포이소머라제 I 억제가 MYC 과발현 암에서 비정상적 R-loop 축적을 통해 합성 치사를 유도할 수 있음을 시사합니다. 이는 MYC 증폭 또는 삼중음성 유방암과 관련될 수 있습니다. 또한 topotecan은 BCRP/ABCG2 배출 수송체의 기질로, 유방 종양에서 이 수송체가 발현되어 내성을 유발할 수 있습니다.

다만 이러한 기전적 논의는 가설 수준이며, 0.9992라는 높은 점수도 컴퓨터 모델의 예측일 뿐입니다. 유방암에 대한 무작위 또는 유방암 특이적 효능 자료는 제공되지 않았습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Phase 2 | 조기 종료 | 미기재 | 전이성 유방암에서 고용량 topotecan, ifosfamide/mesna, etoposide(TIME) 병용 후 자가 줄기세포 구제 요법. 비무작위이며 결과 미확인 |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Phase 1 | 모집 중 | 426 | 진행성 고형암 대상 PHST001 최초 인체 용량 증량 시험. topotecan의 역할 불명확하며 효능 근거 없음 |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Phase 1 | 조기 종료 | 221 | 여러 표준 항암요법과 selinexor 병용 안전성 시험. 유방암 특이적 topotecan 효능 신호 없음 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [23512247](https://pubmed.ncbi.nlm.nih.gov/23512247/) | 2013 | 체계적 문헌고찰 | Breast Cancer Res Treat | 전이성 유방암에서 토포이소머라제 1 억제제 전향 시험 22건 검토. 3상 시험은 확인되지 않았고 표준 치료로 도입되지 않음 |
| [32885617](https://pubmed.ncbi.nlm.nih.gov/32885617/) | 2020 | 임상 연구 | Cancer Med | 유방암 연수막 전이 환자에서 뇌척수액 내 topotecan 투여 |
| [27084985](https://pubmed.ncbi.nlm.nih.gov/27084985/) | 2016 | Review | Aging | 삼중음성 유방암에서 메트로놈 항암요법 고찰 |
| [37987734](https://pubmed.ncbi.nlm.nih.gov/37987734/) | 2023 | 전임상 | Cancer Res | MYC 과발현 유방암 세포주에서 토포이소머라제 I 억제가 합성 치사를 유도 |
| [28069806](https://pubmed.ncbi.nlm.nih.gov/28069806/) | 2017 | 전임상 | J Immunol | topotecan 처리 유방암 세포 유래 엑소좀이 STING 경로를 활성화하여 항종양 면역 강화 |
| [39657238](https://pubmed.ncbi.nlm.nih.gov/39657238/) | 2024 | 전임상 | ACS Appl Mater Interfaces | topotecan-VEGF 안티센스 나노입자의 전이성 유방암 병용 요법 |
| [25236865](https://pubmed.ncbi.nlm.nih.gov/25236865/) | 2015 | Review | AAPS J | BCRP/ABCG2가 topotecan 등 약물 수송에 미치는 역할 |
| [11477562](https://pubmed.ncbi.nlm.nih.gov/11477562/) | 2001 | 전임상 | Int J Cancer | DNA 불일치 복구 결손에 의한 토포이소머라제 억제제 내성 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200108697 | 하이캄틴주4밀리그램(토포테칸염산염) | 연황색 내지 녹색의 동결건조분말 | 삼일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200108697/EE) | 유효 |
| 201109515 | 토포칸주(토포테칸염산염) | 연황색 내지 녹색 동결건조물이 무색 투명한 바이알에 든 주사제 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201109515/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (토포이소머라제 I 억제제, 캄프토테신 유도체) |
| 골수억제 위험 | 고 (용량 제한 독성이 골수억제로 알려져 있음) |
| 구토 유발성 등급 | 저~중등도 |
| 모니터링 항목 | CBC(호중구 분획 포함), 간·신기능 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요. 자세한 내용은 허가사항의 경고 및 주의사항을 참조하세요 |

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
유방암 자체를 직접 다룬 근거는 조기 종료된 단일군 Phase 2 시험 1건과 초기 병용 시험, 전임상 연구뿐입니다. 체계적 문헌고찰에서도 3상 시험이 확인되지 않아 근거 수준은 L5입니다.

**진행하려면 필요한 것:**
- 유방암 환자를 대상으로 한 topotecan 특이적 임상 효능 자료 (특히 삼중음성 또는 MYC 증폭 아형)
- 허가사항(경고, 금기, 적응증 본문) 확보 및 안전성 검토
- 상세한 작용 기전(MOA) 데이터 보완
- 기존 유방암 표준 치료 대비 위치 설정에 대한 검토
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

