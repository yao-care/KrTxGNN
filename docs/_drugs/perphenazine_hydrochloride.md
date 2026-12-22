---
layout: default
title: Perphenazine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 810
evidence_level: L5
indication_count: 9
drugbank_id: DB00850
monitor_inn: "Perphenazine"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "syndromic myopia", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "hydranencephaly (disease)", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "myopia 26, X-linked, female-limited", "congenital disorder of glycosylation with defective fucosylation", "myopia X-linked", "atypical glycine encephalopathy"]
last_modified_at: 2026-12-20
description: "Perphenazine Hydrochloride: 예측 신규 적응증 망막 이영양증 (retinal dystrophy with or without extraocular anomalies) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Perphenazine Hydrochloride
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

## Perphenazine Hydrochloride: 망막 이영양증 (retinal dystrophy with or without extraocular anomalies)
{: .text-alpha }

## 한 문장 요약

Perphenazine Hydrochloride는 페노티아진 계열 약물로, 한국에서 단일 성분 제제로 허가되어 시판 중입니다.
TxGNN 모델은 **망막 이영양증 (retinal dystrophy with or without extraocular anomalies)**에 효과가 있을 수 있다고 예측하지만, 현재 이 질환을 직접 연구한 **임상시험은 0건**이고 관련 문헌 1편은 다른 페노티아진 약물의 망막 독성 보고여서 근거가 매우 부족합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199600631/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500622/EE) |
| 예측 신규 적응증 | 망막 이영양증 (retinal dystrophy with or without extraocular anomalies) |
| TxGNN 예측 점수 | 0.9996 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Perphenazine Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “퍼페나진은 중추신경계의 모든 수준, 특히 시상하부에 작용한다. 그러나 치료 효과의 작용 부위 및 기전은 알려져 있지 않다.” 영어 원문: "Perphenazine has actions at all levels of the central nervous system, particularly the hypothalamus. However, the site and mechanism of action of therapeutic effect are not known." ([DailyMed: perphenazine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=18c20201-ad92-40ac-8f99-6048c2d32c68), 버전 2026-12-08; 확인일 2026-12-20). 일반적으로 perphenazine은 도파민 D2 수용체를 차단하는 페노티아진계 약물로 알려져 있으나, 이 기전이 유전성 망막 이영양증과 연관된다는 근거는 확인되지 않았습니다.

이번 데이터에서 검색된 문헌은 1964년 사례 보고 1건(PMID 14129300)입니다. 이 보고는 perphenazine이 아니라 다른 페노티아진인 thioridazine에 의한 색소성 망막병증을 다룬 것으로, 치료 근거가 아닌 독성 신호입니다. 오히려 망막 질환에 대한 사용에 불리한 정보로 해석됩니다.

따라서 매우 높은 예측 점수(0.9996)는 모델 계산 결과일 뿐이며, 임상 자료로 뒷받침되지 않습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [14129300](https://pubmed.ncbi.nlm.nih.gov/14129300/) | 1964 | 사례 보고 | The American Journal of Psychiatry | thioridazine(다른 페노티아진) 최대 1,400 mg/일 투여와 연관된 색소성 망막병증 1례 보고. 초록 없음, perphenazine 아님 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198500622 | 명인페르페나진정4밀리그램 | 분홍색의 원형 정제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500622/EE) | 유효 |
| 199600631 | 페로친주(페르페나진염산염)(수출용) | 무색 내지 엷은 황색의 투명한 액이 든 갈색 투명한 앰플주사제 | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199600631/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

해당 없음(항종양약이 아님)으로 판단되어, 이 항목은 다루지 않습니다.

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 질환을 직접 연구한 임상시험이나 문헌이 없고, 유일한 문헌은 유사 약물의 망막 독성을 보고한 것이어서 근거 수준은 L5입니다. 기전상 연결고리도 확인되지 않아 현 시점에서 진행할 근거가 없습니다.

**진행하려면 필요한 것:**
- 망막 이영양증에 대한 perphenazine의 전임상 또는 기전 연구
- 작용 기전(MOA) 데이터 확보
- 허가사항(경고·금기) 확인, 특히 페노티아진계의 망막 독성 관련 안전성 검토
- 이 질환을 직접 대상으로 한 임상시험 또는 문헌

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: perphenazine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=18c20201-ad92-40ac-8f99-6048c2d32c68) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: perphenazine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=18c20201-ad92-40ac-8f99-6048c2d32c68) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

