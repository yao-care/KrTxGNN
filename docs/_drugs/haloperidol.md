---
layout: default
title: Haloperidol
parent: 모델 예측만 (L5)
nav_order: 398
evidence_level: L5
indication_count: 9
monitor_inn: "Haloperidol"
predicted_indications: ["congenital disorder of glycosylation with defective fucosylation", "retinal dystrophy with or without extraocular anomalies", "hydranencephaly (disease)", "myopia X-linked", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "myopia 26, X-linked, female-limited", "syndromic myopia", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "atypical glycine encephalopathy"]
last_modified_at: 2026-11-24
description: "Haloperidol: 예측 신규 적응증 푸코실화 결함을 동반한 선천성 당화 이상증 (congenital disorder of glycosylation with defective fucosylation) (근거 수준 L5). 기존 적응증: 정신분열증(조현병), 제1형 양극성 장애와 관련된 조증삽화, 정신병적 장애의 증상, 투렛증후군(Gilles…"
---

# Haloperidol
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

## Haloperidol: 푸코실화 결함을 동반한 선천성 당화 이상증 (congenital disorder of glycosylation with defective fucosylation)
{: .text-alpha }

## 한 문장 요약

Haloperidol은 도파민 D2 수용체를 차단하는 약물로, 한국에서 허가되어 있습니다(허가 건수와 상태는 빠른 개요 참조). TxGNN 모델은 **푸코실화 결함을 동반한 선천성 당화 이상증(congenital disorder of glycosylation with defective fucosylation)**에 효과가 있을 수 있다고 예측합니다(점수 0.9991). 그러나 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**이어서 모델 예측만 있는 단계입니다.

<!-- review:begin kr-lic-20261124c-haloperidol-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Haloperidol은 도파민 D2 수용체를 차단하는 약물로, 한국에서 단일 성분제 12건이 허가되어 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-haloperidol-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 정신분열증(조현병), 제1형 양극성 장애와 관련된 조증삽화, 정신병적 장애의 증상, 투렛증후군(Gilles de laTourette's syndrome) ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500618/EE)) |
| 예측 신규 적응증 | 푸코실화 결함을 동반한 선천성 당화 이상증 (congenital disorder of glycosylation with defective fucosylation) |
| TxGNN 예측 점수 | 0.9991 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 12건 / 전체 12건) |
| 허가증 수 | 12건 (유효 12건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Haloperidol 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “성인 조현병 치료에 있어 할로페리돌데카노에이트의 작용기전은 명확하지 않다. 그러나 조현병에서의 효과는 중추 도파민 2형 수용체에서 길항제로 작용하는 활성을 통해 매개될 수 있다.” 영어 원문: "The mechanism of action of haloperidol decanoate for the treatment of schizophrenia in adults is unclear. However, its effect in schizophrenia could be mediated through its activity as an antagonist at central dopamine type 2 receptors." ([DailyMed: haloperidol decanoate prescribing information, BluePoint Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3d011250-a517-4c27-8ce3-d59d441ea61c), 버전 2026-11-03; 확인일 2026-11-19). 이번 데이터에서 확인되는 것은 Haloperidol이 도파민 D2 수용체 길항제라는 점뿐입니다.

D2 차단과 푸코실화 경로를 잇는 기전적 연결 고리는 확인되지 않았습니다. 이 질환에 대한 임상시험이나 문헌도 없습니다. 따라서 높은 예측 점수는 모델 출력일 뿐이며, 기전이나 임상 근거로 확인된 것이 아닙니다.

<!-- review:begin kr-lt-20261225-haloperidol-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Haloperidol을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01193621](https://clinicaltrials.gov/study/NCT01193621) | Early Clinical Evaluation of the Pharmacokinetics and Mechanism Based Pharmacodynamics of Haloperidol Using Positron Emission Tomography in Healthy Vo… | Phase 1 | Completed | 12 | Asan Medical Center | 2008-01 – 2012-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-haloperidol-1 -->

## 한국 시판 정보

허가 건수와 상태는 빠른 개요와 아래 표에 있습니다. 허가 적응증 본문은 제공되지 않았고 허가사항 문서 링크만 있어, 아래에는 주요 5건을 제시했습니다.

<!-- review:begin kr-lic-20261124c-haloperidol-2 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “12건 모두 단일 성분제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-haloperidol-2 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198500618 | 명인할로페리돌정1.5밀리그램 | 백색의 원형정제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500618/EE) | 유효 |
| 198500715 | 페리돌정3밀리그램(할로페리돌) | 황색의 원형정제 | 환인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500715/EE) | 유효 |
| 198400475 | 페리돌정10밀리그램(할로페리돌) | 청색 원형정제 | 환인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400475/EE) | 유효 |
| 198301325 | 페리돌주(할로페리돌) | 무색투명한 액체가 든 갈색앰플제. | 환인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198301325/EE) | 유효 |
| 198200323 | 페리돌정5밀리그램(할로페리돌) | 연두색의 원형정제 | 환인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198200323/EE) | 유효 |

위 표는 허가 12건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-haloperidol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Haloperidol의 자료에는 허가 12건이 있고, 그중 12건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040766]할로페리돌 | 12 |
| 업체 | 명인제약(주) | 6 |
| 업체 | 환인제약(주) | 6 |
| 제형 구성 | 단일제 | 12 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 12건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-haloperidol-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 기록되어 있습니다. 이 중 위험도가 높은 **Major** 등급으로 확인된 약물은 Bupropion, Morphine, Clarithromycin, Dolasetron입니다. Famotidine, Epinephrine, Hydrocortisone, Atropine 등 다수는 중등도(Moderate)입니다.
- 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 이 적응증을 직접 다룬 임상시험과 문헌이 없고, 기전적 연결 고리도 확인되지 않았습니다. 근거는 TxGNN 예측뿐이므로 L5이며, 현 단계에서 진행하기는 어렵습니다.
- 다만 이는 기존에 알려진 항정신병약 용도에 가까워 신규 재창출로 보기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항 본문(적응증, 경고, 금기) 확보
- 작용 기전 데이터 확보
- D2 차단과 푸코실화 결함 질환을 잇는 기전 또는 전임상 근거
- 이 질환 환자를 대상으로 한 연구 근거

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: haloperidol decanoate prescribing information, BluePoint Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3d011250-a517-4c27-8ce3-d59d441ea61c) |
| 2026-11-24 | 단일·복합 표기: “Haloperidol은 도파민 D2 수용체를 차단하는 약물로, 한국에서 …” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-24 | 단일·복합 표기: “12건 모두 단일 성분제입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 12건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

