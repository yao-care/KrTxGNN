---
layout: default
title: Phentolamine Mesylate
parent: 모델 예측만 (L5)
nav_order: 821
evidence_level: L5
indication_count: 9
drugbank_id: DB00692
monitor_inn: "Phentolamine"
predicted_indications: ["visceral calciphylaxis", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "neurogenic thoracic outlet syndrome", "blue toe syndrome", "angiodysplasia of stomach", "hemangioendothelioma", "atheroembolism of kidney", "idiopathic spontaneous coronary artery dissection"]
last_modified_at: 2026-12-20
description: "Phentolamine Mesylate: 예측 신규 적응증 내장 칼시필락시스 (visceral calciphylaxis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Phentolamine Mesylate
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

## Phentolamine Mesylate: 내장 칼시필락시스 (visceral calciphylaxis)
{: .text-alpha }

## 한 문장 요약

Phentolamine Mesylate는 비선택적 알파 아드레날린 차단제로 혈관을 확장시키는 약물입니다.
TxGNN 모델은 **내장 칼시필락시스(visceral calciphylaxis)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 뒷받침하는 임상시험과 문헌은 **0건**으로 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200196/EE) |
| 예측 신규 적응증 | 내장 칼시필락시스 (visceral calciphylaxis) |
| TxGNN 예측 점수 | 1.0000 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Phentolamine Mesylate 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “Phentolamine Mesylate for Injection, USP는 비교적 짧은 지속시간의 알파-아드레날린성 차단을 일으킨다. 또한 심근에 대한 직접적이지만 덜 현저한 양성 변력 및 변시 효과와 혈관 평활근에 대한 혈관확장 효과를 가진다.” 영어 원문: "Phentolamine Mesylate for Injection, USP produces an alpha-adrenergic block of relatively short duration. It also has direct, but less marked, positive inotropic and chronotropic effects on cardiac muscle and vasodilator effects on vascular smooth muscle." ([DailyMed: phentolamine mesylate prescribing information, Precision Dose Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e146c7ee-d2fa-433c-8768-0945e4ff0990), 버전 2024-08-19; 확인일 2026-12-20). 알려진 정보에 따르면 Phentolamine은 비선택적 알파 아드레날린 차단제로, 혈관 확장을 일으켜 미세순환 관류를 개선할 수 있습니다.

칼시필락시스(석회화 요독성 세동맥병증)는 미세혈관 석회화와 혈전을 특징으로 하므로, 미세혈관 관류 개선이라는 이론적 연결고리는 있습니다. 그러나 이 질환은 주로 무기질 대사 이상과 혈관 석회화가 원인이며, 알파 차단은 이를 직접 다루지 못합니다. 따라서 이 연결은 추측 수준이며 TxGNN 예측 점수에만 근거합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200200196 | 펜톨민주사(펜토라민메실레이트) | 투명한 무색에서 미황색의 액체가 들어있는 앰플 | 이연제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200196/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 예측 점수는 매우 높지만 이 질환을 직접 다룬 임상시험이나 문헌이 없고, 기전적 연결도 추측 수준이어서 근거 수준은 L5입니다.
- 허가사항의 경고·금기 정보도 확보되지 않아 안전성 검토를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)에서 경고 및 금기 정보 확보
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 내장 칼시필락시스에 대한 전임상 또는 임상 근거 탐색
- 질환 병태생리(무기질 대사 이상, 혈관 석회화)와 알파 차단의 연관성에 대한 기전 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: phentolamine mesylate prescribing information, Precision Dose Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e146c7ee-d2fa-433c-8768-0945e4ff0990) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

