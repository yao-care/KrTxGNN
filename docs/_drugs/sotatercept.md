---
layout: default
title: Sotatercept
parent: 모델 예측만 (L5)
nav_order: 700
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Sotatercept: 예측 신규 적응증 급성 림프모구성 백혈병 (acute lymphoblastic leukemia) (근거 수준 L5). 기존 적응증: 다른 폐동맥고혈압 치료와 병용하여 WHO 기능분류 II-III 단계에 해당하는 성인 (18세 이상)…"
monitor_inn: "Sotatercept"
predicted_indications: ["acute lymphoblastic leukemia (disease)", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "drug-induced osteoporosis", "diabetic cataract", "HER2 positive breast carcinoma", "transitional cell carcinoma", "prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma", "infiltrating bladder urothelial carcinoma sarcomatoid variant"]
---

# Sotatercept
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

## Sotatercept: 폐동맥 고혈압에서 급성 림프모구성 백혈병으로
{: .text-alpha }

## 한 문장 요약

Sotatercept는 액티빈 수용체 IIA-Fc 융합 단백질로, 한국에서 주사제(제품명 윈레브에어)로 허가·시판되고 있습니다.
TxGNN 모델은 **급성 림프모구성 백혈병(acute lymphoblastic leukemia)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험과 문헌은 0건**으로 모델 예측만 있는 상태입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 다른 폐동맥고혈압 치료와 병용하여 WHO 기능분류 II-III 단계에 해당하는 성인 (18세 이상) 폐동맥고혈압 (WHO Group I) 치료로 운동 능력 개선 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202501874/EE)) |
| 예측 신규 적응증 | 급성 림프모구성 백혈병 (acute lymphoblastic leukemia) |
| TxGNN 예측 점수 | 0.9978 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 4건) |
| 허가증 수 | 4건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Sotatercept 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “재조합 액티빈 수용체 IIA형-Fc(ActRIIA-Fc) 융합 단백질인 소타터셉트-csrk는 액티빈 A 및 기타 TGF- β 상과 리간드에 결합하는 액티빈 신호전달 억제제이다. 그 결과, 소타터셉트-csrk는 증식 촉진(ActRIIA/Smad2/3 매개) 신호전달과 증식 억제(BMPRII/Smad1/5/8 매개) 신호전달 간의 균형을 개선하여 혈관 증식을 조절한다.” 영어 원문: "Sotatercept-csrk, a recombinant activin receptor type IIA-Fc (ActRIIA-Fc) fusion protein, is an activin signaling inhibitor that binds to activin A and other TGF- β superfamily ligands. As a result, sotatercept-csrk improves the balance between the pro-proliferative (ActRIIA/Smad2/3-mediated) and anti-proliferative (BMPRII/Smad1/5/8-mediated) signaling to modulate vascular proliferation." ([DailyMed: Winrevair (sotatercept-csrk) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21693ee2-cd23-4137-ac67-066bb3a4a9b7), 버전 2026-09-21; 확인일 2026-11-19). 알려진 정보에 따르면 Sotatercept는 TGF-beta 슈퍼패밀리에 속하는 액티빈과 성장분화인자(GDF)를 포획(trap)하는 액티빈 수용체 IIA-Fc 융합 단백질입니다. 이 경로는 조혈 조절과 관련이 있다고 알려져 있습니다.

다만 이 경로가 급성 림프모구성 백혈병과 직접 연결된다는 기전적 근거는 현재 데이터로 확인되지 않습니다. 기존 적응증과의 연관성도 평가할 수 없어, 이 예측은 계산 모델의 출력에 머물러 있으며 검증이 필요합니다.

<!-- review:begin kr-lt-20261225-sotatercept-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Sotatercept을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07218029](https://clinicaltrials.gov/study/NCT07218029) | A Clinical Study of Sotatercept (MK-7962) in People With Pulmonary Arterial Hypertension (MK-7962-038) | Phase 3 | Active Not Recruiting | 815 | Gachon University Gil Medical Center ( Site 3103) · Severance Hospital, Yonsei University Health System ( Site 3101) · Samsung Medical Center ( Site 3106) | 2021-05-12 – 2028-12-07 |
| [NCT04576988](https://clinicaltrials.gov/study/NCT04576988) | A Study of Sotatercept for the Treatment of Pulmonary Arterial Hypertension (MK-7962-003/A011-11)(STELLAR) | Phase 3 | Completed | 324 | Gachon University Gil Medical Center (Site 3103) · Seoul National University Hospital (Site 3102) · Severance Hospital Yonsei University Health System - PPDS (Site 3101) | 2021-01-25 – 2022-12-06 |
| [NCT04811092](https://clinicaltrials.gov/study/NCT04811092) | Study of Sotatercept in Newly Diagnosed Intermediate- and High-Risk PAH Participants (MK-7962-005/A011-13) | Phase 3 | Terminated | 321 | Gachon University Gil Medical Center ( Site 3103) · Chonnam National University Hospital ( Site 3105) · Samsung Medical Center ( Site 3106) 외 3곳 | 2022-03-18 – 2025-04-03 |
| [NCT06664801](https://clinicaltrials.gov/study/NCT06664801) | A Clinical Study of Sotatercept (MK-7962) in People With Pulmonary Arterial Hypertension (PAH) (MK-7962-024) | Phase 2 | Completed | 164 | Chonnam National University Hospital (CNUH) ( Site 1304) · Pusan National University Hospital ( Site 1305) · Seoul National University Hospital ( Site 1302) 외 3곳 | 2024-11-14 – 2025-11-20 |
| [NCT06925750](https://clinicaltrials.gov/study/NCT06925750) | A Clinical Study of Sotatercept (MK-7962) in People With Pulmonary Arterial Hypertension (MK-7962-031/LIGHTRAY EXTENSION) | Phase 2 | Active Not Recruiting | 130 | Chonnam National University Hospital ( Site 1304) · Pusan National University Hospital ( Site 1305) · Seoul National University Hospital ( Site 1302) 외 3곳 | 2025-05-12 – 2028-06-16 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-sotatercept-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202501871 | 윈레브에어키트주45밀리그램(소타터셉트) | 흰색 내지 미백색의 동결건조 케이크 또는 분말이 무색투명한 바이알에 든… | 한국엠에스디(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202501871/EE) | 유효 |
| 202501872 | 윈레브에어주45밀리그램(소타터셉트) | 흰색 내지 미백색의 동결건조 케이크 또는 분말이 무색투명한 바이알에 든… | 한국엠에스디(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202501872/EE) | 유효 |
| 202501873 | 윈레브에어주60밀리그램(소타터셉트) | 흰색 내지 미백색의 동결건조 케이크 또는 분말이 무색투명한 바이알에 든… | 한국엠에스디(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202501873/EE) | 유효 |
| 202501874 | 윈레브에어키트주60밀리그램(소타터셉트) | 흰색 내지 미백색의 동결건조 케이크 또는 분말이 무색투명한 바이알에 든… | 한국엠에스디(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202501874/EE) | 유효 |

<!-- licenses:end -->

모두 한국엠에스디(주)의 제품입니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261124c-sotatercept-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “4건 모두 한국엠에스디(주)의 단일제이며 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-sotatercept-1 -->

## 다른 예측 적응증 (참고)

TxGNN이 예측한 다른 후보도 모두 임상시험·문헌 근거가 없는 L5 수준이며 권장 결정은 Hold입니다.

| 순위 | 예측 질환 | TxGNN 점수 | 비고 |
|------|---------|-----------|------|
| 2 | 중증 비증식성 당뇨망막병증 | 0.9977 | 망막 혈관 재형성과의 연관은 추측 수준이며, 안구 내 안전성은 알려져 있지 않음 |
| 3 | 당뇨망막병증 | 0.9972 | 위와 동일한 추측성 근거 |
| 4 | 약물 유발 골다공증 | 0.9965 | 액티빈 억제와 뼈 대사의 연관은 그럴듯하나 미검증 |
| 5 | 당뇨병성 백내장 | 0.9949 | 뚜렷한 기전적 연결 없음 |
| 6 | HER2 양성 유방암 | 0.9943 | 액티빈 경로의 종양 영향은 맥락에 따라 달라 확립되지 않음 |
| 7-10 | 요로상피(이행세포) 암종 및 아형 | 99.34~0.9939 | 질환 온톨로지 유사성에 의한 예측일 가능성이 높음 |

<!-- review:begin kr-lf-20261225-sotatercept-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Sotatercept의 자료에는 허가 4건이 있고, 그중 4건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M285534]소타터셉트 | 4 |
| 업체 | 한국엠에스디(주) | 4 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 4건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-sotatercept-1 -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
급성 림프모구성 백혈병에 대한 예측은 점수(0.9978)가 높지만 임상시험과 문헌이 전혀 없고 기전 연결도 확인되지 않아 모델 예측 단계(L5)에 머물러 있습니다.

**진행하려면 필요한 것:**
- 상세한 작용 기전(MOA) 데이터 확보와 액티빈/GDF 신호와 급성 림프모구성 백혈병 간 연관성 검토
- 관련 임상시험 및 문헌 탐색 (현재 없음)
- 허가사항(첨부문서)의 경고, 금기, 약물 상호작용 정보 확보 및 안전성 검토
- 기존 허가 적응증 본문 확인 (현재 문서 링크만 확인됨)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Winrevair (sotatercept-csrk) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21693ee2-cd23-4137-ac67-066bb3a4a9b7) |
| 2026-11-24 | 단일·복합 표기: “4건 모두 한국엠에스디(주)의 단일제이며 유효 상태입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 4건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

