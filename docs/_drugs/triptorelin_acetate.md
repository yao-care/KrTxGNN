---
layout: default
title: Triptorelin Acetate
parent: 모델 예측만 (L5)
nav_order: 1059
evidence_level: L5
indication_count: 9
drugbank_id: DB06825
monitor_inn: "Triptorelin"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "allergic urticaria", "familial male-limited precocious puberty", "familial isolated trichomegaly", "aromatase excess syndrome"]
last_modified_at: 2026-12-20
description: "Triptorelin Acetate: 예측 신규 적응증 다모증 (hypertrichosis (disease)) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Triptorelin Acetate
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

## Triptorelin Acetate: 다모증 (hypertrichosis (disease))
{: .text-alpha }

## 한 문장 요약

Triptorelin Acetate는 GnRH(성선자극호르몬 분비호르몬) 작용제 계열 약물로, 뇌하수체-성선 축을 억제해 성호르몬 수치를 낮추는 약입니다.
TxGNN 모델은 **다모증(hypertrichosis (disease))**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험은 없고 문헌은 사이클로스포린 유발 다모증 증례 보고 **1편**뿐입니다. 이 문헌은 치료 효과가 아니라 약물 유발 이상반응을 기술하므로 근거는 매우 약합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200109188/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199604919/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199604920/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201100197/EE) |
| 예측 신규 적응증 | 다모증 (hypertrichosis (disease)) |
| TxGNN 예측 점수 | 1.0000 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 4건) |
| 허가증 수 | 4건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Triptorelin Acetate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “트립토렐린은 생식샘자극호르몬방출호르몬(GnRH)의 합성 데카펩타이드 작용제 유사체이다. 비교 시험관 내 연구에서 트립토렐린은 배양된 분산 랫드 뇌하수체 세포 단층으로부터의 황체형성호르몬 방출 자극에 있어 천연 GnRH보다 100배 더 활성이 높았으며, 뇌하수체 수용체 부위로부터 125 I-GnRH를 치환하는 데 있어 천연 GnRH보다 20배 더 활성이 높았다.” 영어 원문: "Triptorelin is a synthetic decapeptide agonist analog of gonadotropin releasing hormone (GnRH). Comparative in vitro studies showed that triptorelin was 100-fold more active than native GnRH in stimulating luteinizing hormone release from monolayers of dispersed rat pituitary cells in culture and 20-fold more active than native GnRH in displacing 125 I-GnRH from pituitary receptor sites." ([DailyMed: Trelstar (triptorelin pamoate) prescribing information, Verity Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1b84d62-a369-a4b7-5c41-dd1f553a18f3), 버전 2026-06-30; 확인일 2026-12-20). 알려진 정보에 따르면 Triptorelin은 GnRH 작용제로서 뇌하수체-성선 축을 억제하고 성호르몬 수치를 낮춥니다.

다모증은 다모(hirsutism)와 달리 안드로겐 의존적이지 않으므로, 성호르몬 억제와의 기전적 연결 고리는 약합니다. 유일한 문헌은 테스토스테론 차단 치료를 받던 환자에서 사이클로스포린이 다모증을 일으킨 사례입니다. 이는 치료 효과가 아니라 약물 유발 이상반응을 시사합니다. 따라서 높은 TxGNN 점수는 모델 내 모발 관련 표현형 간 근접성에서 비롯된 것으로 보이며, 기전적 타당성이 충분히 입증되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [41822646](https://pubmed.ncbi.nlm.nih.gov/41822646/) | 2026 | 증례 보고 | Cureus | 에스트라디올과 triptorelin을 병용하며 테스토스테론 차단 치료 중인 트랜스젠더 여성에서 사이클로스포린 투여 후 전신 다모증이 발생함. 치료 효과를 보여주는 근거가 아님 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199604919 | 데카펩틸-데포(트립토렐린아세트산염) | 무색투명한 액체가 든 위가 고무마개로 막힌 유리용기, 흰색 내지 연한 노… | 한국페링제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199604919/EE) | 유효 |
| 199604920 | 데카펩틸주0.1밀리그램(트립토렐린아세트산염) | 회색의 마개, 흑색의 고무가 달린 자루 및 스테인레스 스틸 주사침이 주사… | 한국페링제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199604920/EE) | 유효 |
| 200109188 | 디페렐린피알3.75밀리그람주(트립토렐린아세트산염) | 부서지기 쉬운 백색 덩어리가 든 바이알과 부유물이 없는 무색투명한 용액이… | 입센코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200109188/EE) | 유효 |
| 201100197 | 동국트립토렐린아세트산염데포주사(수출용) | 흰색 또는 미황색의 가루가 든 무색투명한 바이알주사제 및 무색투명한 액이… | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201100197/EE) | 유효 |

<!-- licenses:end -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
다모증을 직접 다룬 임상시험이 없고, 유일한 문헌은 치료 효과가 아닌 약물 유발 이상반응을 보고한 증례입니다. 기전적 연결도 약해 현 단계에서 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 다모증에서 GnRH 작용제의 효과를 직접 평가한 임상 또는 전임상 근거
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 허가사항(경고, 금기, 약물 상호작용) 확인 및 안전성 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Trelstar (triptorelin pamoate) prescribing information, Verity Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1b84d62-a369-a4b7-5c41-dd1f553a18f3) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Trelstar (triptorelin pamoate) prescribing information, Verity Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1b84d62-a369-a4b7-5c41-dd1f553a18f3) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

