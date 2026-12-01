---
layout: default
title: Voglibose
parent: 모델 예측만 (L5)
nav_order: 787
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Voglibose: 예측 신규 적응증 두피 단순 저모발증 (hypotrichosis simplex of the scalp) (근거 수준 L5). 기존 적응증: 당뇨병의 식후 고혈당개선(단, 식사요법, 운동요법을 행하고 있는 환자에서 충분한 효과를 얻을 수 없는…"
monitor_inn: "VOGLIBOSE"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "autoimmune oophoritis", "diffuse alopecia areata", "IDDM 1", "Wolman disease with hypolipoproteinemia and acanthocytosis", "familial apolipoprotein C-II deficiency", "cholesteryl ester storage disease", "opsismodysplasia"]
---

# Voglibose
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

## Voglibose: 당뇨병 식후 고혈당에서 두피 단순 저모발증으로
{: .text-alpha }

## 한 문장 요약

Voglibose는 알파-글루코시다아제 억제제로, 장에서 탄수화물 소화·흡수를 늦춰 당뇨병 환자의 식후 혈당을 조절하는 데 사용되어 왔습니다. TxGNN 모델은 이 약이 **두피 단순 저모발증(hypotrichosis simplex of the scalp)**에 효과가 있을 수 있다고 예측했지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 기전상 연관성도 찾기 어려워, 모델 점수만 높은 예측으로 판단됩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 당뇨병의 식후 고혈당개선(단, 식사요법, 운동요법을 행하고 있는 환자에서 충분한 효과를 얻을 수 없는 경우, 또는 식사요법, 운동요법에 추가하여 경구혈당강하제 또는 인슐린 제제를 사용하고 있는 환자에서 충분한 효과를 얻을 수 없는 경우에 한함.) ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201507617/EE)) |
| 예측 신규 적응증 | 두피 단순 저모발증 (hypotrichosis simplex of the scalp) |
| TxGNN 예측 점수 | 0.9986 |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 12건 / 전체 13건) |
| 허가증 수 | 13건 (유효 12건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Voglibose의 작용 기전(비공식 번역): “알파 글루코시다아제 억제제”. 영어 원문: "Alpha glucosidase inhibitor" ([ChEMBL CHEMBL476960 (voglibose): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL476960), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면 voglibose는 알파-글루코시다아제 억제제로 장관 내 탄수화물 소화를 지연시키고 식후 혈당 상승을 완화합니다.

이 작용은 모낭 생물학과 직접 관련이 없습니다. 저모발증은 모낭 발달과 유지의 유전적 이상으로 생기는 질환이고, 탄수화물 소화 억제로 설명할 수 있는 경로가 없습니다. 따라서 높은 점수는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 것일 수 있으며, 생물학적 근거는 아닙니다. 기전적으로 타당한 예측이라고 보기 어렵습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

12건 중 주요 5건입니다. 허가 적응증 본문은 이번 수집 데이터에 포함되지 않았고 허가 문서 링크만 확인되었습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199501072 | 베이슨정0.2밀리그램(보글리보스) | 흰색 내지 황백색의 정제 | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199501072/EE) | 유효 |
| 199501073 | 베이슨정0.3밀리그램(보글리보스) | 흰색 내지 황백색의 정제 | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199501073/EE) | 유효 |
| 200500545 | 대웅보글리보스정0.3밀리그램(보글리보스) | 흰색 내지 황백색의 정제 | (주)대웅제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200500545/EE) | 유효 |
| 200500230 | 다이보스정(보글리보스) | 백색 내지 황백색의 원형 정제 | 이연제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200500230/EE) | 유효 |
| 200806455 | 글리보스정0.3밀리그램(보글리보스) | 흰색 - 연한황색의 원형 정제 | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200806455/EE) | 유효 |

위 표는 허가 13건 중 5건입니다.

<!-- licenses:end -->

나머지 7건에는 구강붕해정(OD정) 수출용 허가 2건을 포함한 수출용 3건이 있습니다.

## 안전성 고려사항

- **금기 (지식 그래프 기반)**: 말초신경계 질환, 말초 신경병증, 신기능 저하 질환이 약물-질환 금기 관계로 연결되어 있습니다. 이는 허가 문구가 아니라 지식 그래프 정보이므로 허가사항으로 확인해야 합니다.

경고와 약물 상호작용 등 그 외 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
두피 단순 저모발증에 대해 임상시험과 문헌이 없고 기전상 연관성도 없어, 높은 모델 점수만으로는 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증 본문) 확보
- 상세한 작용 기전(MOA) 데이터 확보
- 모낭 관련 기전 근거 또는 전임상 데이터 (현재는 없음)

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL476960 (voglibose): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL476960) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

