---
layout: default
title: Clidinium Bromide
parent: 모델 예측만 (L5)
nav_order: 251
evidence_level: L5
indication_count: 9
drugbank_id: DB00771
monitor_inn: "Clidinium"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "gastroduodenitis", "myasthenia gravis with thymus hyperplasia", "myasthenia, limb-girdle, autoimmune", "neonatal myasthenia gravis", "autoimmune disease of peripheral nervous system", "disease of receptor activity", "large intestine disease"]
last_modified_at: 2026-12-19
description: "Clidinium Bromide: 예측 신규 적응증 마미총 증후군 (cauda equina syndrome) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Clidinium Bromide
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

## Clidinium Bromide: 마미총 증후군 (cauda equina syndrome)
{: .text-alpha }

## 한 문장 요약

Clidinium Bromide는 4급 암모늄 구조의 항무스카린제입니다.
TxGNN 모델은 **마미총 증후군(cauda equina syndrome)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험이나 문헌은 **0건**입니다. 따라서 현재는 모델 예측 수준의 근거입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199907281/EE) |
| 예측 신규 적응증 | 마미총 증후군 (cauda equina syndrome) |
| TxGNN 예측 점수 | 0.9993 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Clidinium Bromide의 작용 기전(비공식 번역): “무스카린성 아세틸콜린 수용체 M3 길항제; 무스카린성 아세틸콜린 수용체 M1 길항제”. 영어 원문: "Muscarinic acetylcholine receptor M3 antagonist; Muscarinic acetylcholine receptor M1 antagonist" ([ChEMBL CHEMBL1200950 (clidinium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200950), CC BY-SA 3.0; 확인일 2026-12-19). 알려진 정보에 따르면 Clidinium은 무스카린 수용체를 차단하는 4급 항무스카린제로, 방광과 장 평활근의 과활동을 이론적으로 줄일 수 있습니다.

그러나 마미총 증후군은 수술적 감압이 필요한 구조적 신경계 응급질환입니다. 항콜린제는 증상을 일부 완화할 수는 있어도 원인을 해결하지 못합니다. 이 질환에 대한 임상시험이나 문헌 근거는 확인되지 않았으며, 기전상 연관성도 간접적인 추정에 그칩니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199907281 | 리브락스정(클리디늄브롬화물,클로르디아제폭시드) | 녹색의 원형 필름코팅정 | 고려제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199907281/EE) | 유효 |

<!-- licenses:end -->

이 허가는 클로르디아제폭시드와의 복합제 허가입니다.

<!-- review:begin kr-lf-20261225-clidinium_bromide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Clidinium Bromide의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M088403]클로르디아제폭시드\|[M253729]클리디늄브롬화물 | 1 |
| 업체 | 고려제약(주) | 1 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-clidinium_bromide-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
마미총 증후군에 대한 임상시험과 문헌이 없고 모델 예측만 있습니다. 원인 치료가 수술 감압인 질환이어서, 항콜린제는 기전상 증상 완화 이상의 역할을 기대하기 어렵습니다.

**진행하려면 필요한 것:**
- 마미총 증후군에서 Clidinium(또는 항무스카린제)의 방광·장 증상 완화 효과를 다룬 임상 또는 전임상 근거
- 작용 기전(MOA) 데이터 확보
- 허가사항의 경고, 금기 등 안전성 정보 확보 (현재 허가 문서 내용은 파싱되지 않음)
- 단일 성분 기준의 안전성 및 약물 상호작용 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1200950 (clidinium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200950) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

