---
layout: default
title: Capreomycin Sulfate
parent: 모델 예측만 (L5)
nav_order: 196
evidence_level: L5
indication_count: 9
drugbank_id: DB00314
monitor_inn: "Capreomycin"
predicted_indications: ["gout", "rheumatoid arthritis", "osteoarthritis", "sclerosing cholangitis", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "meningococcal infection", "pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type"]
last_modified_at: 2026-12-20
description: "Capreomycin Sulfate: 예측 신규 적응증 통풍 (gout) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Capreomycin Sulfate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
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

## Capreomycin Sulfate: 통풍 (gout)
{: .text-alpha }

## 한 문장 요약

Capreomycin Sulfate는 세균의 단백질 합성을 억제하는 고리형 펩타이드 항생제로, 2차 항결핵제로 알려져 있습니다.
TxGNN 모델은 **통풍(gout)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다.
따라서 이 예측은 모델 계산에만 근거한 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201104025/EE) |
| 예측 신규 적응증 | 통풍 (gout) |
| TxGNN 예측 점수 | 0.9991 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 1건 / 전체 1건) |
| 허가증 수 | 1건 (국내 0건 · 유효 0건 / 수출용 1건 · 유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Capreomycin Sulfate의 작용 기전(비공식 번역): “70S 리보솜 억제제”. 영어 원문: "70S ribosome inhibitor" ([ChEMBL CHEMBL2218913 (capreomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2218913), CC BY-SA 3.0; 확인일 2026-12-20). 알려진 일반 정보에 따르면 Capreomycin은 세균 리보솜에 결합해 단백질 합성을 억제하는 주사용 항생제입니다.

통풍은 요산 결정이 일으키는 염증 반응이 원인인 질환입니다. Capreomycin의 알려진 약리 작용 중에는 요산 대사나 염증 연쇄 반응에 작용하는 기전이 없습니다. 따라서 현재로서는 신뢰할 만한 기전적 연결고리를 찾을 수 없으며, 높은 점수는 모델의 계산 결과일 뿐입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201104025 | 카프레신주(카프레오마이신황산염)(수출용) | 백색-엷은 황백색의 분말이 들어있는 무색 바이알제 | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201104025/EE) | 유효 |

<!-- licenses:end -->

수출용 허가 1건만 있으며, 국내 시판 허가는 없습니다.

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

참고로, 이번 평가에 사용된 데이터에서는 약물 상호작용이 확인되지 않았습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
통풍에 대한 임상시험과 문헌이 전혀 없고, 알려진 기전과의 연결고리도 확인되지 않아 근거 수준은 L5입니다. 높은 TxGNN 점수만으로는 개발을 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 허가사항(제품설명서)의 경고·금기 정보 확보 (현재 안전성 평가 불가)
- 작용 기전(MOA) 데이터 보완
- 통풍과의 생물학적 연관성을 보여주는 전임상 또는 기전 연구
- 신독성·이독성 등 알려진 독성 프로파일을 감안한 위험-이익 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL2218913 (capreomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2218913) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL2218913 (capreomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2218913) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

