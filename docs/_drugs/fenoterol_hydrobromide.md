---
layout: default
title: Fenoterol Hydrobromide
parent: 모델 예측만 (L5)
nav_order: 408
evidence_level: L5
indication_count: 8
drugbank_id: DB01288
monitor_inn: "Fenoterol"
predicted_indications: ["multiple system atrophy", "postural orthostatic tachycardia syndrome", "variably protease-sensitive prionopathy", "open-angle glaucoma", "Raynaud disease", "primary hereditary glaucoma", "sinoatrial block", "sinoatrial node disease"]
last_modified_at: 2026-12-19
description: "Fenoterol Hydrobromide: 예측 신규 적응증 다계통 위축증 (multiple system atrophy) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Fenoterol Hydrobromide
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

## Fenoterol Hydrobromide: 다계통 위축증 (multiple system atrophy)
{: .text-alpha }

## 한 문장 요약

Fenoterol Hydrobromide는 선택적 베타-2 아드레날린 작용제 계열의 약물입니다.
TxGNN 모델은 **다계통 위축증(multiple system atrophy)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험과 문헌은 각각 0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198700443/EE) |
| 예측 신규 적응증 | 다계통 위축증 (multiple system atrophy) |
| TxGNN 예측 점수 | 0.9970 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Fenoterol Hydrobromide의 작용 기전(비공식 번역): “베타-2 아드레날린 수용체 작용제”. 영어 원문: "Beta-2 adrenergic receptor agonist" ([ChEMBL CHEMBL32800 (fenoterol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL32800), CC BY-SA 3.0; 확인일 2026-12-19). 알려진 정보에 따르면 fenoterol은 선택적 베타-2 아드레날린 작용제입니다. 베타-2 자극은 이론적으로 자율신경 및 혈관 긴장도, 신경염증에 영향을 줄 수 있으나, 다계통 위축증과의 연결은 추측 수준입니다.

TxGNN 점수(0.9970)는 네트워크 기반 예측일 뿐 실제 연구 결과가 아닙니다. 오히려 베타 작용제에 의한 혈관 확장과 빈맥은 다계통 위축증의 핵심 증상인 기립성 저혈압을 악화시킬 수 있어 안전성 우려가 있습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198700443 | 코딜라트정(페노테롤브롬화수소산염) | 백색의 원형 정제 | 코오롱제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198700443/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-fenoterol_hydrobromide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Fenoterol Hydrobromide의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222898]페노테롤브롬화수소산염 | 1 |
| 업체 | 코오롱제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-fenoterol_hydrobromide-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요. 다만 약리학적으로 베타-2 작용제는 빈맥, 떨림, 저칼륨혈증을 일으킬 수 있으며, 특히 다계통 위축증 환자에서는 기립성 저혈압 악화 가능성에 유의해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
다계통 위축증에 대한 임상시험과 문헌이 없어 근거 수준이 L5(모델 예측만 있음)이며, 기전상 기립성 저혈압을 악화시킬 우려가 있습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보 및 안전성 검토
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 다계통 위축증에서의 전임상 또는 기전 연구 근거
- 기립성 저혈압 악화 위험에 대한 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL32800 (fenoterol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL32800) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

