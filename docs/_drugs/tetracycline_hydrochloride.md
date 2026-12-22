---
layout: default
title: Tetracycline Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 907
evidence_level: L5
indication_count: 4
drugbank_id: DB00759
monitor_inn: "Tetracycline"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "chronic ethmoidal sinusitis", "chronic rhinosinusitis", "paranasal sinus neoplasm (disease)"]
last_modified_at: 2026-12-19
description: "Tetracycline Hydrochloride: 예측 신규 적응증 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Tetracycline Hydrochloride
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

## Tetracycline Hydrochloride: 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## 한 문장 요약

Tetracycline Hydrochloride는 테트라사이클린계 항생제로, 국내에서 단일 성분 캡슐제로 시판되고 있습니다.
TxGNN 모델은 **점상 상피성 각결막염(punctate epithelial keratoconjunctivitis)**에 효과가 있을 수 있다고 예측합니다.
다만 현재 이 예측을 지지하는 임상시험은 없고, 클라미디아 결막염 이후 발생한 점상 각막염을 다룬 **증례 보고 1편**만 있어 근거는 매우 제한적입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196000001/EE) |
| 예측 신규 적응증 | 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis) |
| TxGNN 예측 점수 | 0.9958 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Tetracycline Hydrochloride의 작용 기전(비공식 번역): “세균 70S 리보솜 억제제”. 영어 원문: "Bacterial 70S ribosome inhibitor" ([ChEMBL CHEMBL1440 (tetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1440), CC BY-SA 3.0; 확인일 2026-12-19). 알려진 정보에 따르면 Tetracycline은 테트라사이클린계 항생제로, 클라미디아(*Chlamydia trachomatis*)를 포함한 여러 병원체에 항균 활성이 있고, 항염증 및 MMP(기질 금속단백분해효소) 억제 특성도 보고되어 있습니다. 이러한 특성이 각막 상피의 염증을 줄일 가능성은 있으나, 이는 가설 수준입니다.

검색된 문헌은 클라미디아 여포성 결막염이 해소된 뒤 지속된 점상 상피성 각막염 2례를 보고한 것입니다. 이 환자들은 초기에 경구 테트라사이클린 또는 독시사이클린으로 치료받았지만, 이후 각막 병변이 재발했습니다. 따라서 이 문헌은 치료 효과를 입증하기보다 특정 원인(클라미디아)과 관련된 간접적 연관성을 보여 줄 뿐입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [1424659](https://pubmed.ncbi.nlm.nih.gov/1424659/) | 1992 | 증례 보고 | Cornea | 클라미디아 여포성 결막염 치료(경구 테트라사이클린 또는 독시사이클린) 후 여포는 해소되었으나, 양안에 점상 상피성 각막염이 재발한 2례 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 196000001 | 테라싸이클린캅셀250밀리그람(염산테트라싸이클린) | 황색의 결정 또는 결정성 가루가 들어 있는 상부는 갈색, 하부는 담회색의… | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196000001/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
점상 상피성 각결막염을 직접 연구한 임상시험이 없고, 문헌도 2례의 오래된 증례 보고뿐입니다. TxGNN 점수(0.9958)는 컴퓨터 예측일 뿐이므로 근거 수준은 L5이며, 현 단계에서 진행을 권하기 어렵습니다.

**진행하려면 필요한 것:**
- 점상 상피성 각결막염에서 테트라사이클린의 효과를 직접 평가한 임상 연구 또는 전임상 연구
- 작용 기전(MOA) 데이터 확보
- 허가사항(경고, 금기, 약물 상호작용)을 확인하여 안전성 검토
- 안과 적응증에 적합한 투여 경로(전신 또는 국소) 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1440 (tetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1440) |
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1440 (tetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1440) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

