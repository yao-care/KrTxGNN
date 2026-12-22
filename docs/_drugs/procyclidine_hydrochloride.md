---
layout: default
title: Procyclidine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 867
evidence_level: L5
indication_count: 10
drugbank_id: DB00387
monitor_inn: "Procyclidine"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration", "attention deficit-hyperactivity disorder", "faciodigitogenital syndrome", "transaldolase deficiency", "progressive supranuclear palsy-corticobasal syndrome", "paralysis agitans, juvenile, of Hunt", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "fructose-1,6-bisphosphatase deficiency"]
last_modified_at: 2026-12-20
description: "Procyclidine Hydrochloride: 예측 신규 적응증 라스무센 아급성 뇌염 (Rasmussen subacute encephalitis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Procyclidine Hydrochloride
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

## Procyclidine Hydrochloride: 라스무센 아급성 뇌염 (Rasmussen subacute encephalitis)
{: .text-alpha }

## 한 문장 요약

Procyclidine Hydrochloride는 중추 작용 무스카린 수용체 길항제(항콜린제)입니다.
TxGNN 모델은 **라스무센 아급성 뇌염(Rasmussen subacute encephalitis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 임상시험과 문헌은 **0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201210742/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206444/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199803128/EE) |
| 예측 신규 적응증 | 라스무센 아급성 뇌염 (Rasmussen subacute encephalitis) |
| TxGNN 예측 점수 | 0.9974 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 4건) |
| 허가증 수 | 4건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Procyclidine Hydrochloride의 작용 기전(비공식 번역): “무스카린성 아세틸콜린 수용체 M1 길항제”. 영어 원문: "Muscarinic acetylcholine receptor M1 antagonist" ([ChEMBL CHEMBL1761 (procyclidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1761), CC BY-SA 3.0; 확인일 2026-12-20). 알려진 정보에 따르면 Procyclidine은 중추 신경계에 작용하는 무스카린 수용체 길항제입니다.

라스무센 뇌염은 면역 매개성 만성 일측성 뇌염으로, 치료가 어려운 간질을 동반합니다. 병리는 주로 T세포 매개이며 글루탐산 수용체와의 연관 가능성이 제기되어 있습니다. 무스카린 수용체 차단과 이 질환의 병리 사이에 확립된 연관성은 없습니다.

따라서 높은 예측 점수는 네트워크 기반 추론 결과일 뿐이며, 기전상의 근거로 해석하기는 어렵습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199803128 | 프로이머정(프로싸이클리딘염산염) | 연한 청색의 타원형 정제 | 초당약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199803128/EE) | 유효 |
| 201206444 | 영프로마정(프로시클리딘염산염) | 연한 청색의 타원형 정제 | 영진약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206444/EE) | 유효 |
| 201210742 | 파마프로시클리딘정(프로시클리딘염산염) | 연한 청색의 타원형 정제 | (주)한국파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201210742/EE) | 유효 |

위 표는 허가 4건 중 3건입니다.

<!-- licenses:end -->

위 3건은 유효 허가이며, 이 외에 취소된 허가 1건이 있습니다.

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
라스무센 아급성 뇌염에 대한 임상시험과 문헌이 없고, 기전상 연관성도 확인되지 않아 근거 수준은 L5(모델 예측만 존재)입니다. 점수가 높더라도 실제 근거가 없어 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기) 확보 및 안전성 검토
- 상세한 작용 기전(MOA) 데이터 확보
- 무스카린 차단과 라스무센 뇌염 병리 간 연관성에 대한 전임상 또는 기전 연구
- 해당 질환을 직접 다룬 임상시험 또는 문헌 확인

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1761 (procyclidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1761) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1761 (procyclidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1761) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

