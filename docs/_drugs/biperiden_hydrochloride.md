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
last_modified_at: 2026-12-23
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

Biperiden Hydrochloride는 무스카린 M1 수용체 선택적 항콜린제입니다.
TxGNN 모델은 **라스무센 아급성 뇌염(Rasmussen subacute encephalitis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험과 문헌은 현재 없어 **모델 예측만 존재하는 단계**입니다.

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

ChEMBL(EMBL-EBI)에 등록된 Biperiden Hydrochloride의 작용 기전(비공식 번역): “무스카린성 아세틸콜린 수용체 M1 길항제”. 영어 원문: "Muscarinic acetylcholine receptor M1 antagonist" ([ChEMBL CHEMBL1201035 (biperiden hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201035), CC BY-SA 3.0; 확인일 2026-12-22). 다만 Biperiden은 중추 무스카린 M1 수용체를 선택적으로 차단하는 항콜린제로 알려져 있습니다.

라스무센 뇌염은 T세포가 주도하는 면역 매개 질환으로, 항콜린 작용과의 기전적 연결고리는 확인되지 않았습니다. 높은 예측 점수는 치료 기전보다는 네트워크상의 근접성을 반영했을 가능성이 큽니다. 따라서 이 예측은 가설 수준으로 보아야 합니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198501452 | 비페린정(비페리덴염산염)(수출용) | 백색의 원형 정제 | (주)유영제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198501452/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 예측 질환을 직접 연구한 임상시험이나 문헌이 없고 근거 수준이 L5입니다.
- 면역 매개 질환인 라스무센 뇌염과 항콜린 기전 사이의 타당한 연결도 확인되지 않았습니다.

**진행하려면 필요한 것:**
- 라스무센 뇌염에서 Biperiden의 효과를 다룬 전임상 또는 임상 근거
- 작용 기전(MOA) 데이터 보완
- 허가사항(경고·금기) 확보 및 안전성 검토
- 약물 상호작용 정보 확인

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1201035 (biperiden hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201035) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1201035 (biperiden hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201035) |
| 2026-12-22 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1201035 (biperiden hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201035) |
| 2026-12-22 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1201035 (biperiden hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201035) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

