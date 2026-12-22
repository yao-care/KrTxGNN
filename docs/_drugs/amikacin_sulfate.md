---
layout: default
title: Amikacin Sulfate
parent: 모델 예측만 (L5)
nav_order: 56
evidence_level: L5
indication_count: 10
drugbank_id: DB00479
monitor_inn: "Amikacin"
predicted_indications: ["paratyphoid fever", "diffuse scleroderma", "punctate epithelial keratoconjunctivitis", "typhoid fever", "epiglottitis", "salmonellosis", "congenital analbuminemia", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "meningococcemia"]
last_modified_at: 2026-12-20
description: "Amikacin Sulfate: 예측 신규 적응증 Paratyphoid fever (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Amikacin Sulfate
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

## Amikacin Sulfate: Paratyphoid fever
{: .text-alpha }

---

## 한 문장 요약

Amikacin Sulfate는 아미노글리코사이드 계열 항생제로 알려진 약물이나, 이번 Evidence Pack에는 기존 적응증 및 작용 기전 데이터가 포함되지 않았습니다.
TxGNN 모델의 예측 적응증이 생성되지 않아 신규 적응증 후보를 평가할 수 없는 상태이며,
임상시험·문헌 근거 또한 확보되지 않았습니다.

---

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201002333/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900080/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502807/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199202953/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199301170/EE);  |
| 예측 신규 적응증 | Paratyphoid fever |
| TxGNN 예측 점수 | 0.9982 |
| 근거 수준 | 평가 불가 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

---

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198900066 | 신풍아미카신황산염주사액250밀리그램(수출명:AMIKAYE Injection 250mg) | 바이알 : 무색 또는 미황색의 투명한 액상의 바이알주사제이다. 프리필드… | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900066/EE) | 유효 |
| 198900080 | 신풍아미카신황산염주사액500밀리그램(수출명:AMIKAYE Injection) | 바이알: 무색또는 미황색의 투명한 액상의 바이알 주사제이다. 프리필드:… | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900080/EE) | 유효 |
| 199200930 | 삼천당아미카신주250mg(아미카신황산염) | 무색 내지 미황색의 투명한 액이 충진된 무색투명한 앰플제 | 삼천당제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199200930/EE) | 유효 |
| 199202953 | 아디칸주사액500밀리그램(아미카신황산염)(수출명:황산아미카신주500밀리그램, 유니카신주500밀리그램, 유카젝트500밀리그램, 유니디칸주) | 무색 내지 미황색의 용액이든 갈색의 앰플제 또는 갈색 바이알제 | 유니메드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199202953/EE) | 유효 |
| 199301170 | 명인아미카신주250밀리그램(황산아미카신)(수출용) | 무색-엷은 황색의 투명한 용액이 들어있는 바이알 주사제. | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199301170/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

---

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측 적응증이 생성되지 않았고, 기존 적응증 및 작용 기전(MOA) 데이터가 모두 누락되어 재창출 가능성을 평가할 수 없습니다. DrugBank 조회는 성공(1건)하였으나 결과가 Evidence Pack에 반영되지 않아 후속 처리가 필요합니다.

**진행하려면 필요한 것:**
- DrugBank 조회 결과(DrugBank ID, MOA, 적응증, 경고)를 Evidence Pack에 반영 후 TxGNN 예측 재실행 — DG002 해소 필수
- 허가사항(MFDS/TFDA) PDF 검토를 통한 경고·금기 항목 확보 — DG001 해소 필수
- 예측 적응증 확보 후 임상시험(ClinicalTrials.gov, CRIS) 및 PubMed 근거 수집 재진행
- 해당 시장 내 시판 현황 재확인 (현재 허가 0건)
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

