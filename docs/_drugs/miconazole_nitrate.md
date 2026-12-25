---
layout: default
title: Miconazole Nitrate
parent: 모델 예측만 (L5)
nav_order: 626
evidence_level: L5
indication_count: 1
drugbank_id: DB01110
monitor_inn: "Miconazole"
predicted_indications: ["acne (disease)"]
last_modified_at: 2026-12-19
description: "Miconazole Nitrate: 예측 신규 적응증 여드름 (acne (disease)) (근거 수준 L5). 기존 적응증: 이 약은 무좀, 완선(사타구니백선(증)), 체부백선에 사용합니다"
---

# Miconazole Nitrate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## Miconazole Nitrate: 여드름 (acne (disease))
{: .text-alpha }

## 한 문장 요약

Miconazole Nitrate는 이미다졸 계열 항진균제입니다. TxGNN 모델은 **여드름(acne (disease))**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험은 없고 관련 문헌 4편만 확인되었습니다. 현재는 모델 예측 단계의 가설입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 무좀, 완선(사타구니백선(증)), 체부백선에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199803441/EE) |
| 예측 신규 적응증 | 여드름 (acne (disease)) |
| TxGNN 예측 점수 | 0.9954 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 2건 / 전체 2건) |
| 허가증 수 | 2건 (국내 0건 · 유효 0건 / 수출용 2건 · 유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Miconazole Nitrate의 작용 기전(비공식 번역): “시토크롬 P450 51 억제제”. 영어 원문: "Cytochrome P450 51 inhibitor" ([ChEMBL CHEMBL91 (miconazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL91), CC BY-SA 3.0; 확인일 2026-12-19). 알려진 정보에 따르면 miconazole은 이미다졸 계열 항진균제로, 진균의 에르고스테롤 합성에 관여하는 CYP51(lanosterol 14-alpha-demethylase)을 억제하는 것으로 알려져 있습니다.

여드름과 연결될 수 있는 경로로는 다음 세 가지가 제시됩니다. 첫째, 여드름과 비슷해 보이는 말라세지아(Pityrosporum) 모낭염에 대한 항진균 작용입니다. 둘째, 여드름 원인균인 *Propionibacterium (Cutibacterium) acnes*에 대한 아졸계 약물의 시험관 내 활성입니다. 셋째, 피부에서 보고된 항염·항균 효과입니다.

다만 이 연결 고리는 문헌 제목과 초록 일부에 근거한 추정입니다. 점수가 매우 높더라도 이는 컴퓨터 예측일 뿐 임상 근거가 아닙니다. 말라세지아 모낭염은 여드름과 다른 질환이므로, 해당 연구가 곧 여드름에 대한 효과를 입증하는 것은 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [18627330](https://pubmed.ncbi.nlm.nih.gov/18627330/) | 2008 | Review | Expert Opin Pharmacother | 피부 질환에서 miconazole의 다양한 효과를 정리한 종설 |
| [8593718](https://pubmed.ncbi.nlm.nih.gov/8593718/) | 1995 | 임상 연구 | Clin Exp Dermatol | 여드름으로 오진되기 쉬운 말라세지아 모낭염 62명의 진단 및 치료 시험 |
| [15536660](https://pubmed.ncbi.nlm.nih.gov/15536660/) | 2004 | 임상 연구 | Skin Res Technol | 경도 염증성 월경 주기성 여드름의 split-face 평가 (miconazole의 역할은 제목만으로 확인 불가) |
| [20045949](https://pubmed.ncbi.nlm.nih.gov/20045949/) | 2010 | 시험관 내 연구 | Biol Pharm Bull | 여드름 환자에서 분리한 *P. acnes*에 대한 아졸계 항진균제의 시험관 내 활성 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199601069 | 발무졸크림(수출용) | 담백색의 크림제. | 명인제약(주) | — | 유효 |
| 199803441 | 바르졸크림(수출용) | 미백색의 전질균등한 크림제 | (주)서울제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199803441/EE) | 유효 |

<!-- licenses:end -->

이 두 허가는 모두 수출용 제품이며, 국내 시판 허가는 없습니다. 이 데이터에는 복합제로 분류된 허가만 있어 단일 성분의 국내 허가 현황으로 해석할 수 없습니다.

<!-- review:begin kr-lf-20261225-miconazole_nitrate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Miconazole Nitrate의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040131]리도카인\|[M256386]글리시리진산이칼륨\|[M051499]크로타미톤\|[M223037]미코나졸질산염 | 2 |
| 업체 | 명인제약(주) | 1 |
| 업체 | (주)서울제약 | 1 |
| 제형 구성 | 복합제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-miconazole_nitrate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
여드름을 직접 연구한 임상시험이 없고, 문헌도 간접적이거나 시험관 내 수준이어서 근거 수준은 L5입니다. 또한 허가사항의 경고·금기 정보가 확보되지 않아 안전성 평가를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(경고·금기) 확보 및 안전성 검토
- 작용 기전(MOA) 데이터 보완 (DrugBank 조회)
- 여드름에 대한 miconazole의 직접 연구 문헌 및 임상 근거 탐색
- 국소 적용 가능한 제형과 투여 경로의 적합성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL91 (miconazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL91) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

