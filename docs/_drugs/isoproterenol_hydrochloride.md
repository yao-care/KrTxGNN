---
layout: default
title: Isoproterenol Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 577
evidence_level: L5
indication_count: 10
drugbank_id: DB01064
monitor_inn: "Isoprenaline"
predicted_indications: ["nasal cavity disease", "headache disorder", "pharyngitis", "acute laryngopharyngitis", "trigeminal autonomic cephalalgia", "bronchial disease", "endobronchial leiomyoma", "allergic urticaria", "endobronchial lipoma", "bronchus adenoma"]
last_modified_at: 2026-12-20
description: "Isoproterenol Hydrochloride: 예측 신규 적응증 비강 질환 (nasal cavity disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Isoproterenol Hydrochloride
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

## Isoproterenol Hydrochloride: 비강 질환 (nasal cavity disease)
{: .text-alpha }

## 한 문장 요약

Isoproterenol Hydrochloride는 비선택적 베타 아드레날린 작용제 계열의 주사제 성분입니다.
TxGNN 모델은 **비강 질환(nasal cavity disease)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험과 문헌은 없습니다.
연결된 문헌은 **1편**(관상동맥 경련 증례 보고)뿐이며 비강 병리와는 관련이 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202400863/EE) |
| 예측 신규 적응증 | 비강 질환 (nasal cavity disease) |
| TxGNN 예측 점수 | 0.9995 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 2건) |
| 허가증 수 | 2건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Isoproterenol Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “이소프로테레놀은 알파‑아드레날린 수용체에 대한 친화도가 매우 낮은 강력한 비선택적 베타-아드레날린 작용제이다.” 영어 원문: "Isoproterenol is a potent nonselective beta-adrenergic agonist with very low affinity for alpha‑adrenergic receptors." ([DailyMed: isoproterenol hydrochloride prescribing information, KVK-Tech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=051acbc2-7bf8-4059-e063-6394a90a115b), 버전 2026-11-12; 확인일 2026-12-20). 알려진 정보에 따르면 Isoproterenol은 비선택적 베타 아드레날린 작용제로, 베타-2 수용체를 통해 혈관 긴장도와 점막 분비를 조절할 수 있다는 이론적 연결 가능성이 있습니다.

그러나 이를 뒷받침하는 자료는 제공되지 않았습니다. 연결된 유일한 문헌은 비강에 에피네프린을 적신 뒤 삽관한 환자에서 발생한 관상동맥 경련과 심실빈맥 증례 보고로, 비강 질환의 치료와는 무관합니다. 따라서 매우 높은 예측 점수(0.9995)는 모델 예측일 뿐 임상 근거로 확인된 것이 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [14711196](https://pubmed.ncbi.nlm.nih.gov/14711196/) | 2003 | 증례 보고 | Japanese Heart Journal | 26세 일본인 남성에서 비강 삽관 중 발생한 수술 중 심실빈맥을 검사하다 관상동맥 경련을 발견한 사례. 비강 질환 치료와는 무관 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202400863 | 휴온스이소프로테레놀염산염주사 | 무색의 액체가 들어있는 투명 앰플 주사제 | (주)휴온스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202400863/EE) | 유효 |
| 200803325 | 이수푸렐주(이소프로테레놀염산염) | 무색의 용액이 들어있는 앰플 | 한국화이자제약(주) | — | 유효기간만료 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
비강 질환을 직접 다룬 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 점수는 높지만 모델 예측에 그치며, 심장 자극과 부정맥 위험이 있는 약물이라 비강 질환에서 이득이 있을지도 불분명합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 적응증) 확보: 현재 안전성 데이터가 비어 있어 안전성 검토를 시작할 수 없음
- 작용 기전(MOA) 데이터 보완
- 비강 질환에서 베타 작용제의 역할을 다룬 직접적인 전임상 또는 임상 근거 탐색
- 투여 경로 적합성 검토: 현재 허가 제형은 주사제임

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: isoproterenol hydrochloride prescribing information, KVK-Tech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=051acbc2-7bf8-4059-e063-6394a90a115b) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

