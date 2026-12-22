---
layout: default
title: Clomifene Citrate
parent: 모델 예측만 (L5)
nav_order: 274
evidence_level: L5
indication_count: 10
drugbank_id: DB00882
monitor_inn: "Clomifene"
predicted_indications: ["46,XY disorder of sex development due to testicular steroidogenesis defect", "longitudinal vaginal septum", "transverse vaginal septum", "symptomatic form of fragile X syndrome in female carrier", "blepharophimosis-epicanthus inversus-ptosis", "blepharophimosis-epicanthus inversus-ptosis due to 3q23 rearrangement syndrome", "partial trisomy/tetrasomy of the short arm of chromosome 18", "partial trisomy/tetrasomy of the short arm of chromosome 5", "partial trisomy/tetrasomy of the short arm of chromosome 12", "ovarian remnant syndrome"]
last_modified_at: 2026-12-20
description: "Clomifene Citrate: 예측 신규 적응증 46,XY disorder of sex development due to testicular steroidogenesis defect (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Clomifene Citrate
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

## Clomifene Citrate: 46,XY disorder of sex development due to testicular steroidogenesis defect
{: .text-alpha }

## 한 문장 요약

Clomifene Citrate는 선택적 에스트로겐 수용체 조절제로 알려진 약물입니다.
TxGNN 모델은 **고환 스테로이드 생합성 결함에 의한 46,XY 성분화 장애(46,XY disorder of sex development due to testicular steroidogenesis defect)**에 효과가 있을 수 있다고 예측하지만, 이를 지지하는 **임상시험과 문헌은 현재 0건**이며 모델 예측만 있는 상태입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199502153/EE) |
| 예측 신규 적응증 | 46,XY disorder of sex development due to testicular steroidogenesis defect |
| TxGNN 예측 점수 | 0.9990 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Clomifene Citrate 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “클로미펜 시트르산염은 시상하부, 뇌하수체, 난소, 자궁내막, 질 및 자궁경부를 포함한 에스트로겐 수용체 함유 조직과 상호작용할 수 있다. 이는 에스트로겐 수용체 결합 부위를 두고 에스트로겐과 경쟁할 수 있으며, 세포 내 에스트로겐 수용체의 보충을 지연시킬 수 있다.” 영어 원문: "Clomiphene citrate is capable of interacting with estrogen-receptor-containing tissues, including the hypothalamus, pituitary, ovary, endometrium, vagina, and cervix. It may compete with estrogen for estrogen-receptor-binding sites and may delay replenishment of intracellular estrogen receptors." ([DailyMed: Milophene (clomiphene citrate) prescribing information, Burel Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b56131e5-efc7-43af-ac13-4a2ae918df4e), 버전 2025-10-07; 확인일 2026-12-20). 일반적으로 clomifene은 시상하부의 에스트로겐 음성 되먹임을 차단하여 GnRH, LH, FSH 분비를 높이는 선택적 에스트로겐 수용체 조절제로 알려져 있습니다.

그러나 고환 스테로이드 생합성 결함은 고환 효소 자체의 차단이 원인입니다. 따라서 성선자극호르몬 자극을 늘려도 안드로겐 합성이 회복될 가능성은 낮습니다. 이 연결은 모델 예측에 근거할 뿐이며, 이를 뒷받침하는 임상시험이나 문헌은 제공되지 않았습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199502153 | 영풍클로미펜시트르산염정 | 등황색 원형의 정제 이다. | 영풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199502153/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 임상시험과 문헌 근거가 없어 근거 수준은 L5입니다. 고환 효소 결함이라는 질환 특성상 기전적 타당성도 낮습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기)의 확보 및 분석
- 작용 기전(MOA) 데이터 보완
- 해당 질환에 대한 전임상 또는 임상 근거 탐색
- 해당 질환 환자군에서의 효능과 안전성에 대한 타당성 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Milophene (clomiphene citrate) prescribing information, Burel Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b56131e5-efc7-43af-ac13-4a2ae918df4e) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

