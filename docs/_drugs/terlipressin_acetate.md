---
layout: default
title: Terlipressin Acetate
parent: 모델 예측만 (L5)
nav_order: 1005
evidence_level: L5
indication_count: 7
drugbank_id: DB02638
monitor_inn: "Terlipressin"
predicted_indications: ["open-angle glaucoma", "primary hereditary glaucoma", "pulmonary hypertension", "kyphoscoliotic heart disease", "esotropia", "glaucoma 1, open angle", "headache disorder"]
last_modified_at: 2026-12-20
description: "Terlipressin Acetate: 예측 신규 적응증 개방각 녹내장 (open-angle glaucoma) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Terlipressin Acetate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Terlipressin Acetate: 개방각 녹내장 (open-angle glaucoma)
{: .text-alpha }

## 한 문장 요약

Terlipressin Acetate는 바소프레신 계열의 혈관수축제로, 한국에서 주사제로 시판되고 있습니다.
TxGNN 모델은 **개방각 녹내장(open-angle glaucoma)**에 효과가 있을 수 있다고 예측하지만, 이 예측을 뒷받침하는 임상시험이나 문헌은 현재 **없습니다**.
따라서 이 예측은 모델 출력에 그치며, 근거 수준은 L5입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201402420/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200302307/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200708881/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199604918/EE) |
| 예측 신규 적응증 | 개방각 녹내장 (open-angle glaucoma) |
| TxGNN 예측 점수 | 0.9978 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 단일제 허가 4건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Terlipressin Acetate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “테를리프레신은 바소프레신 V 2 수용체에 비해 바소프레신 V 1 수용체에 대해 2배의 선택성을 갖는 합성 바소프레신 유사체이다. 테를리프레신은 라이신-바소프레신의 전구약물로 작용할 뿐만 아니라 그 자체로도 약리학적 활성을 갖는다.” 영어 원문: "Terlipressin is a synthetic vasopressin analogue with twice the selectivity for vasopressin V 1 receptors versus V 2 receptors. Terlipressin acts as both a prodrug for lysine-vasopressin, as well as having pharmacologic activity on its own." ([DailyMed: Terlivaz (terlipressin) prescribing information, Keenova Hospital Products Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a35b86c-f451-4fac-8499-43019e4da354), 버전 2026-10-23; 확인일 2026-12-20). 알려진 정보에 따르면 Terlipressin은 바소프레신 V1 수용체를 선호하여 작용하는 혈관수축제입니다.

전신 혈관수축 작용이 안압을 낮추거나 녹내장에서 시신경을 보호한다는 근거는 확립되어 있지 않습니다. 따라서 이 약물과 개방각 녹내장을 잇는 기전상 연결고리는 제공된 데이터에서 확인되지 않습니다.

0.9978이라는 높은 점수는 모델의 예측값일 뿐이며, 이를 검증할 임상시험이나 문헌이 없습니다. 같은 보고서 내 다른 예측(원발성 유전성 녹내장, 녹내장 1형 개방각 등)도 같은 질환 개념과 중복되는 신호로 보이므로, 독립적인 근거로 간주해서는 안 됩니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199604918 | 글라이프레신1밀리그램(테를리프레신아세트산염) | 흰색의 가루가 든 무색투명한 유리 바이알 및 무색투명한 액이 든 무색투명… | 한국페링제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199604918/EE) | 유효 |
| 200302307 | 테리핀주(테를리프레신아세트산염) | 백색의 동결건조분말을 함유하는 무색투명한 유리바이알과 무색투명한 용제를… | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200302307/EE) | 유효 |
| 200708881 | 레메스팁1.0주사액(테를리프레신아세트산염) | 무색투명한 앰플에 든 무색투명한 주사액 | 한국페링제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200708881/EE) | 유효 |
| 201402420 | 테리핀에스주(테를리프레신아세트산염) | 무색투명한 앰플에 든 무색투명한 주사액 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201402420/EE) | 유효 |

<!-- licenses:end -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
개방각 녹내장에 대한 임상시험과 문헌이 전혀 없고, 혈관수축제라는 약리 특성상 안압 조절과의 기전적 연결도 확인되지 않습니다. 높은 점수는 모델 예측일 뿐입니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 상호작용) 확보: 식약처 허가 문서 PDF 확인
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 녹내장 모델에서의 전임상 연구 등 기전 검증 자료
- 전신 혈관수축 작용에 따른 안구 혈류 및 안전성 평가

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Terlivaz (terlipressin) prescribing information, Keenova Hospital Products Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a35b86c-f451-4fac-8499-43019e4da354) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Terlivaz (terlipressin) prescribing information, Keenova Hospital Products Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a35b86c-f451-4fac-8499-43019e4da354) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

