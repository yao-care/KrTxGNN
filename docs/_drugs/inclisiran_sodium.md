---
layout: default
title: Inclisiran Sodium
parent: 모델 예측만 (L5)
nav_order: 554
evidence_level: L5
indication_count: 9
drugbank_id: DB14901
monitor_inn: "Inclisiran"
predicted_indications: ["potassium deficiency disease", "esophageal disease", "atypical coarctation of aorta", "migraine disorder", "non-syndromic esophageal malformation", "migraine with brainstem aura", "aortic malformation", "esophageal ulcer", "Raynaud disease"]
last_modified_at: 2026-12-20
description: "Inclisiran Sodium: 예측 신규 적응증 칼륨 결핍 질환 (potassium deficiency disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Inclisiran Sodium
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

## Inclisiran Sodium: 칼륨 결핍 질환 (potassium deficiency disease)
{: .text-alpha }

## 한 문장 요약

Inclisiran Sodium은 간에서 PCSK9를 침묵시켜 LDL 콜레스테롤을 낮추는 siRNA 계열 약물입니다.
TxGNN 모델은 **칼륨 결핍 질환(potassium deficiency disease)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험이나 문헌은 없습니다. 현재 근거는 모델 예측뿐입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401494/EE) |
| 예측 신규 적응증 | 칼륨 결핍 질환 (potassium deficiency disease) |
| TxGNN 예측 점수 | 0.9993 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 1건 (단일 성분 제제 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Inclisiran Sodium 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “인클리시란은 간세포에 의한 흡수를 촉진하기 위해 센스 가닥에 삼지형 N-아세틸갈락토사민(GalNAc)이 접합된 이중가닥 소간섭 리보핵산(siRNA)이다. 간세포에서 인클리시란은 RNA 간섭 기전을 이용하여 PCSK9에 대한 mRNA의 촉매적 분해를 유도한다.” 영어 원문: "Inclisiran is a double-stranded small interfering ribonucleic acid (siRNA), conjugated on the sense strand with triantennary N-Acetylgalactosamine (GalNAc) to facilitate uptake by hepatocytes. In hepatocytes, inclisiran utilizes the RNA interference mechanism and directs catalytic breakdown of mRNA for PCSK9." ([DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44), 버전 2026-08-19; 확인일 2026-12-20). 알려진 정보에 따르면 Inclisiran은 간세포의 PCSK9 합성을 억제하여 LDL 수용체 재순환을 늘리고 LDL 콜레스테롤을 낮추는 siRNA입니다.

이 작용 기전은 칼륨 항상성과 직접 관련된 경로가 없습니다. 따라서 칼륨 결핍 질환에 대한 기전상 연결 고리는 확인되지 않으며, 높은 TxGNN 점수(0.9993)는 모델 예측일 뿐 임상시험이나 문헌의 뒷받침이 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202401494 | 렉비오프리필드시린지(인클리시란나트륨) | 이 약은 무색 내지 연한 노란색의 주사액이 충전되어 있는 주사침이 부착된… | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401494/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
칼륨 결핍 질환을 직접 연구한 임상시험이나 문헌이 없고, Inclisiran의 PCSK9 억제 기전과 칼륨 항상성 사이에 타당한 연결 고리도 확인되지 않습니다. 근거는 모델 예측(L5)뿐입니다.

**진행하려면 필요한 것:**
- 칼륨 결핍 질환과 PCSK9 억제 사이의 기전적 연관성을 뒷받침하는 전임상 또는 기전 연구
- 허가사항(경고, 금기)의 확보 및 분석
- 상세한 작용 기전(MOA) 데이터 확보
- 해당 질환을 직접 대상으로 한 임상시험 또는 문헌 근거

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

