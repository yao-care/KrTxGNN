---
layout: default
title: Bismuth Subsalicylate
parent: 모델 예측만 (L5)
nav_order: 151
evidence_level: L5
indication_count: 10
last_modified_at: 2027-01-01
description: "Bismuth Subsalicylate: 예측 신규 적응증 파라티푸스열 (paratyphoid fever) (근거 수준 L5). 기존 적응증: - 여행자 설사 및 설사의 완화 - 과식 및 과음으로 인한 복부 불편감 완화 : 속쓰림, 소화불량…"
monitor_inn: "Bismuth subsalicylate"
predicted_indications: ["paratyphoid fever", "diffuse scleroderma", "salmonellosis", "typhoid fever", "conjunctivitis", "relapsing fever", "acute contagious conjunctivitis", "gingivitis", "punctate epithelial keratoconjunctivitis", "otitis externa"]
---

# Bismuth Subsalicylate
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

## Bismuth subsalicylate: 위장관 질환에서 파라티푸스열로
{: .text-alpha }

## 한 문장 요약

Bismuth subsalicylate는 한국에서 현탁액 제제로 시판 중이며, 단일 성분 제제와 복합 성분 제제가 있습니다. 원래 위장관 질환 치료에 사용되는 약으로, 구체적인 허가 적응증 문구는 이번 자료에서 확인되지 않았습니다.
TxGNN 모델은 **파라티푸스열(paratyphoid fever)**에 효과가 있을 수 있다고 예측하지만, 이 예측을 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 모델 예측만 있는 상태입니다.

<!-- review:begin kr-lic-20261125b-bismuth_subsalicylate-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “Bismuth subsalicylate는 한국에서 시판 중인 단일 성분 현탁액 제제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 현행 허가 목록(2026-11-25 데이터) 기준으로 수정했습니다: 2026-03 이후 동아제약비스카르현탁액(비스무트서브살리실산염, DL-카르니틴염산염 복합)이 새로 허가되었습니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125b-bismuth_subsalicylate-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | - 여행자 설사 및 설사의 완화 - 과식 및 과음으로 인한 복부 불편감 완화 : 속쓰림, 소화불량, 오심(구역), 가스, 트림, 복부팽만감 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600587/EE)) |
| 예측 신규 적응증 | 파라티푸스열 (paratyphoid fever) |
| TxGNN 예측 점수 | 0.9998 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 6건 / 전체 6건) |
| 허가증 수 | 6건 (유효 6건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Bismuth Subsalicylate의 작용 기전(비공식 번역): “사이클로옥시게나제 억제제”. 영어 원문: "Cyclooxygenase inhibitor" ([ChEMBL CHEMBL1120 (bismuth subsalicylate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1120), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면 bismuth subsalicylate는 장관 내에서 세균에 결합해 사멸시키고 장 분비를 줄이는 것으로 알려져 있습니다. 이 때문에 장내 그람음성 병원체인 살모넬라에도 이론상 작용할 수 있습니다.

그러나 파라티푸스열은 장관 내에만 머무는 감염이 아니라 전신으로 퍼지는 침습성 감염(장열)입니다. 이 약은 비스무트의 전신 흡수가 거의 없어서, 장관 내 효과가 전신 감염 치료로 이어지기 어렵습니다. 따라서 이번 예측은 TxGNN 점수에만 의존하고 있으며, 기전상 연관성은 "그럴듯하나 제한적"인 수준입니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202600587 | 동아제약비스무트차살리실산염현탁액 | 무색투명한 플라스틱 용기에 든 분홍색의 현탁제 | 동아제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600587/EE) | 유효 |
| 202301183 | 펩토무스현탁액(비스무트차살리실산염) | 분홍색 액이 플라스틱병에 든 현탁액 | 맥널티제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202301183/EE) | 유효 |
| 202301911 | 싹프린현탁액(비스무트차살리실산염) | 포도향이 있는 분홍색 액이 알루미늄 호일 파우치에 든 현탁액 | (주)바스칸바이오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202301911/EE) | 유효 |
| 200710257 | 맥널티펩토비스몰현탁액(비스무트차살리실산염)(수출용) | 분홍색의 방향성 현탁액 | 맥널티제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200710257/EE) | 유효 |

위 표는 허가 6건 중 4건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-bismuth_subsalicylate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Bismuth Subsalicylate의 자료에는 허가 6건이 있고, 그중 6건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M251876]비스무트차살리실산염 | 4 |
| 주성분 (MFDS 원문) | 비스무트차살리실산염/DL-카르니틴염산염 | 1 |
| 주성분 (MFDS 원문) | 비스무트차살리실산염 | 1 |
| 업체 | 맥널티제약(주) | 3 |
| 업체 | 동아제약(주) | 2 |
| 업체 | (주)바스칸바이오제약 | 1 |
| 제형 구성 | 단일제 | 5 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 6건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2027-01-01.

<!-- review:end kr-lf-20261225-bismuth_subsalicylate-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 64건이 확인되었으며, 확인된 주요 항목은 모두 중등도(Moderate)입니다.
  - 테트라사이클린계 항생제: doxycycline, tetracycline, minocycline
  - 혈당강하제(경구): chlorpropamide, glimepiride, glipizide, glyburide, repaglinide, nateglinide, tolazamide
  - 인슐린 제제: insulin aspart, degludec, detemir, glargine, glulisine, human insulin 등
  - 기타: morphine, fenfluramine
- **지식그래프상 금기 관련 질환** (허가사항이 아닌 모델 지식그래프 기준): 간부전, 신장 질환, 간질, 당뇨병, 당뇨병성 케톤산증, 호중구감소증, 무과립구증, 통풍, 말초신경병증, 혈액응고 질환, *Clostridium difficile* 대장염, 신생아 괴사성 장염 등

허가사항의 경고 및 주의사항, 금기는 이번 자료에서 확인되지 않았으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
파라티푸스열에 대한 임상시험과 문헌이 전혀 없고 TxGNN 점수만 있습니다. 또한 전신 침습성 감염에 비해 이 약의 작용은 장관 내에 국한되며, 표준 항생제 치료가 이미 확립되어 있습니다.

**진행하려면 필요한 것:**
- 허가증 PDF에서 허가 적응증, 경고, 금기 정보 확보 (안전성 선별 진행의 필수 조건)
- 작용 기전(MOA) 데이터 확보
- 파라티푸스열 관련 임상시험 및 문헌 조사
- 참고: 같은 약물의 예측 중 **살모넬라증(salmonellosis)**(L4)과 **치은염(gingivitis)**(L4)은 전임상·기전 수준의 문헌이 있어 연구 과제로 검토할 수 있습니다. 다만 살모넬라증 관련 문헌은 시험관 연구, 소 설사 관련 수의학 연구, 서술형 리뷰이고, 치은염은 전임상 연구와 1946년 역사적 보고입니다. 사람 대상 RCT는 확인되지 않았습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL1120 (bismuth subsalicylate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1120) |
| 2026-11-25 | 허가 정보: “Bismuth subsalicylate는 한국에서 시판 중인 단일 성분 …” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2027-01-01 | 한국 품목허가 사실 요약 (유효 허가 6건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

