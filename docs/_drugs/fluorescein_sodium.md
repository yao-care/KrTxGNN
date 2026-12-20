---
layout: default
title: Fluorescein Sodium
parent: 모델 예측만 (L5)
nav_order: 468
evidence_level: L5
indication_count: 10
drugbank_id: DB00693
monitor_inn: "Fluorescein"
predicted_indications: ["Prinzmetal angina", "antithrombin deficiency type 2", "rheumatoid arthritis", "factor 5 excess with spontaneous thrombosis", "hemoglobinopathy", "heparin cofactor 2 deficiency", "thrombophilia", "hyperthyroidism", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations"]
last_modified_at: 2026-12-20
description: "Fluorescein Sodium: 예측 신규 적응증 프린츠메탈 협심증 (Prinzmetal angina) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Fluorescein Sodium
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

## Fluorescein Sodium: 프린츠메탈 협심증 (Prinzmetal angina)
{: .text-alpha }

## 한 문장 요약

Fluorescein Sodium은 혈관 조영 등에 쓰이는 진단용 형광 염료입니다.
TxGNN 모델은 **프린츠메탈 협심증(Prinzmetal angina)**에 효과가 있을 수 있다고 예측하지만, 이 예측을 직접 뒷받침하는 임상시험이나 문헌은 **0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200511259/EE) |
| 예측 신규 적응증 | 프린츠메탈 협심증 (Prinzmetal angina) |
| TxGNN 예측 점수 | 0.9981 |
| 근거 수준 | L5 |
| 한국 시판 현황 | ✓ 시판 중 |
| 허가증 수 | 1건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Fluorescein Sodium 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “플루오레세인나트륨은 465~490 nm 파장 사이의 전자기 복사 및 빛에 반응하여 형광을 발한다. 즉, 520~530 nm 파장의 빛을 방출한다. 따라서 이 탄화수소는 청색광에 의해 여기되어 황록색으로 보이는 빛을 방출한다.” 영어 원문: "Fluorescein sodium responds to electromagnetic radiation and light between the wavelengths of 465 to 490 nm and fluoresces, i.e., emits light at wavelengths of 520 to 530 nm. Thus, the hydrocarbon is excited by blue light and emits light that appears yellowish green." ([DailyMed: Ak-Fluor (fluorescein) prescribing information, Long Grove Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73511e79-c050-4dc0-aa2f-a79ed320b5b0), 버전 2026-02-26; 확인일 2026-12-20). Fluorescein Sodium은 혈관 조영에 쓰이는 형광 진단 염료로, 혈관 확장이나 혈관 경련 억제와 같은 치료적 활성이 알려져 있지 않습니다.

따라서 프린츠메탈 협심증과의 기전적 연결 고리는 확인되지 않았습니다. 높은 예측 점수(0.9981)는 모델 계산 결과일 뿐이며, 이를 뒷받침하는 임상시험이나 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200511259 | 후루오레사이트주사10%(플루오레세인나트륨)(바이알) | 무색의 유리 바이알에 충전된 적색 용액 | 한국알콘(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200511259/EE) | 유효 |

<!-- licenses:end -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
프린츠메탈 협심증에 대한 임상시험과 문헌이 모두 없고, 약물의 성격(진단용 염료)상 기전적 근거도 확인되지 않아 모델 예측만 존재하는 L5 단계입니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기)의 확보 및 분석
- 작용 기전(MOA) 데이터 확보
- 프린츠메탈 협심증과의 기전적 연관성을 보여주는 전임상 또는 임상 근거
- 투여 경로 및 제형의 적합성 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ak-Fluor (fluorescein) prescribing information, Long Grove Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73511e79-c050-4dc0-aa2f-a79ed320b5b0) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Ak-Fluor (fluorescein) prescribing information, Long Grove Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73511e79-c050-4dc0-aa2f-a79ed320b5b0) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

