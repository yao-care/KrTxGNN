---
layout: default
title: Biperiden Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 158
evidence_level: L5
indication_count: 10
drugbank_id: DB00810
monitor_inn: "Biperiden"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration", "transaldolase deficiency", "fructose-1,6-bisphosphatase deficiency", "progressive supranuclear palsy-corticobasal syndrome", "paralysis agitans, juvenile, of Hunt", "Lewy body dementia", "attention deficit-hyperactivity disorder", "X-linked intellectual disability-ataxia-apraxia syndrome"]
last_modified_at: 2026-12-20
description: "Biperiden Hydrochloride: 예측 신규 적응증 라스무센 아급성 뇌염 (Rasmussen subacute encephalitis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Biperiden Hydrochloride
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

## Biperiden Hydrochloride: 라스무센 아급성 뇌염 (Rasmussen subacute encephalitis)
{: .text-alpha }

## 한 문장 요약

Biperiden Hydrochloride는 중추 작용 무스카린 길항제 계열의 약물입니다.
TxGNN 모델은 **라스무센 아급성 뇌염(Rasmussen subacute encephalitis)**에 효과가 있을 수 있다고 예측했지만, 이를 뒷받침하는 임상시험과 문헌은 **0건**입니다. 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198501452/EE) |
| 예측 신규 적응증 | 라스무센 아급성 뇌염 (Rasmussen subacute encephalitis) |
| TxGNN 예측 점수 | 0.9994 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 1건 / 전체 1건) |
| 허가증 수 | 1건 (국내 0건 · 유효 0건 / 수출용 1건 · 유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Biperiden Hydrochloride의 작용 기전(비공식 번역): “무스카린성 아세틸콜린 수용체 M1 길항제”. 영어 원문: "Muscarinic acetylcholine receptor M1 antagonist" ([ChEMBL CHEMBL1201035 (biperiden hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201035), CC BY-SA 3.0; 확인일 2026-12-20). 알려진 정보에 따르면 biperiden은 중추 신경계에 작용하는 무스카린 수용체 길항제입니다.

라스무센 뇌염은 면역 매개 염증이 병리의 중심인 질환입니다. 항콜린 작용이 이 면역 병리에 관여한다는 근거는 확립되어 있지 않습니다. 따라서 높은 TxGNN 점수는 계산 모델의 예측일 뿐, 기전상 타당성이 확인된 것은 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198501452 | 비페린정(비페리덴염산염)(수출용) | 백색의 원형 정제 | (주)유영제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198501452/EE) | 유효 |

<!-- licenses:end -->

이 허가는 수출용 단일제 1건이며, 현재 유효합니다. 국내 판매용 허가는 없습니다.

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
라스무센 아급성 뇌염에 대한 임상시험이나 문헌이 전혀 없고, 기전상 연결 고리도 확인되지 않았습니다. 근거 수준은 L5(모델 예측만 존재)입니다.

**진행하려면 필요한 것:**
- 작용 기전(MOA) 데이터 확보 및 라스무센 뇌염 병리와의 기전적 연관성 분석
- 허가사항(경고, 금기, 약물 상호작용)의 확보 및 안전성 검토
- 라스무센 뇌염을 직접 다룬 전임상 또는 임상 연구 근거
- 국내 판매용 허가가 없으므로, 국내 적용 시 허가 및 공급 경로 확인

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1201035 (biperiden hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201035) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1201035 (biperiden hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201035) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

