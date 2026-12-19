---
layout: default
title: Ramosetron Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 802
evidence_level: L5
indication_count: 2
drugbank_id: DB09290
monitor_inn: "Ramosetron"
predicted_indications: ["insomnia (disease)", "migraine disorder"]
last_modified_at: 2026-12-19
description: "Ramosetron Hydrochloride: 예측 신규 적응증 불면증 (insomnia (disease)) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Ramosetron Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Ramosetron Hydrochloride: 불면증 (insomnia (disease))
{: .text-alpha }

## 한 문장 요약

Ramosetron은 선택적 5-HT3 수용체 길항제 계열의 약물입니다.
TxGNN 모델은 **불면증(insomnia (disease))**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199907135/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201110137/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202104276/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201110058/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202106796/EE);  |
| 예측 신규 적응증 | 불면증 (insomnia (disease)) |
| TxGNN 예측 점수 | 0.9973 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 20건 이상 (목록이 일부만 제시되었을 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Ramosetron Hydrochloride의 작용 기전(비공식 번역): “세로토닌 3(5-HT3) 수용체 길항제”. 영어 원문: "Serotonin 3 (5-HT3) receptor antagonist" ([ChEMBL CHEMBL3181841 (ramosetron hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3181841), CC BY-SA 3.0; 확인일 2026-12-19). 알려진 정보에 따르면 Ramosetron은 선택적 5-HT3 수용체 길항제이며, 이 계열은 화학요법 유발 구역·구토와 설사형 과민성 장증후군 치료에 쓰입니다.

불면증과의 연결 고리로는 세로토닌 신호가 수면 구조에 영향을 준다는 점, 그리고 과민성 장증후군에 수면 장애가 흔히 동반되어 장-뇌 축을 통한 효과가 있을 수 있다는 점을 가설로 생각해 볼 수 있습니다.

다만 이는 가설일 뿐입니다. 5-HT3 길항 작용은 수면을 촉진하는 기전으로 확립되어 있지 않으며, 높은 TxGNN 점수는 모델 예측값일 뿐 실제 연구로 검증된 것이 아닙니다.

## 한국 시판 정보

현재 확인된 허가 목록(일부일 수 있음)에서 대표적인 5건은 다음과 같습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199806728 | 나제아주사액0.3밀리그램(라모세트론염산염) | 이 약은 무색의 맑은 주사액이다. | 한국다이이찌산쿄(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199806728/EE) | 유효 |
| 199907135 | 나제아오디정0.1mg(라모세트론염산염) | 이 약은 둥근면이 엷은 적황색이고 평평한 면이 어두운 적황색으로 정상부가… | 한국다이이찌산쿄(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199907135/EE) | 유효 |
| 201110058 | 람트론오디정(라모세트론염산염) | 흰색의 원형 구강붕해정 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201110058/EE) | 유효 |
| 201110137 | 라모필름오디에프(라모세트론염산염)(수출용) | 엷은 빨간색의 직사각형 구강붕해필름 | 광동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201110137/EE) | 유효 |
| 201205269 | 나제론오디정0.1mg(라모세트론염산염) | 양면이 볼록한 원형의 엷은 적황색 구강붕해정 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201205269/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
불면증에 대한 예측은 모델 점수에만 근거하며, 이 질환을 직접 다룬 임상시험이나 문헌이 없어 근거 수준이 L5입니다. 또한 허가사항의 경고·금기 정보가 확보되지 않아 안전성 검토를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고 및 금기 정보 확보
- 작용 기전(MOA) 데이터 확보 및 불면증과의 기전적 연관성 분석
- 불면증에서의 5-HT3 길항제 관련 전임상 연구 또는 임상 문헌 탐색
- 경구·주사 등 제형별 투여 경로의 적합성 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL3181841 (ramosetron hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3181841) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

