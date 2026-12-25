---
layout: default
title: Mitiglinide
parent: 모델 예측만 (L5)
nav_order: 522
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Mitiglinide: 예측 신규 적응증 오프시스모디스플라시아 (Opsismodysplasia) (근거 수준 L5). 기존 적응증: 이 약은 제2형 당뇨병 환자의 혈당조절을 향상시키기 위해 식사요법 및 운동요법의 보조제로 투여한다. 1…"
monitor_inn: "mitiglinide"
predicted_indications: ["opsismodysplasia"]
---

# Mitiglinide
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## Mitiglinide: 제2형 당뇨병에서 오프시스모디스플라시아(Opsismodysplasia)로
{: .text-alpha }

## 한 문장 요약

Mitiglinide는 짧은 시간 작용하는 인슐린 분비촉진제로, 한국 허가 자료의 제품명은 글루패스트정입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 희귀 골격 이형성증인 **오프시스모디스플라시아(Opsismodysplasia)**에 효과가 있을 수 있다고 예측했습니다.
다만 현재 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**이며, 모델 예측만 있는 단계입니다.

<!-- review:begin kr-lic-20261201s-mitiglinide-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Mitiglinide는 짧은 시간 작용하는 인슐린 분비촉진제로, 한국에서 글루패스트정으로 허가되어 시판 중입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-mitiglinide-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 제2형 당뇨병 환자의 혈당조절을 향상시키기 위해 식사요법 및 운동요법의 보조제로 투여한다. 1. 단독요법 2. 병용요법 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600049/EE)) |
| 예측 신규 적응증 | 오프시스모디스플라시아 (Opsismodysplasia) |
| TxGNN 예측 점수 | 0.9904 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 데이터상 약물의 상세한 작용 기전 정보는 확인되지 않습니다. 다만 mitiglinide는 일반적으로 췌장 베타세포의 ATP 감수성 칼륨(K-ATP) 채널(Kir6.2/SUR1)을 차단해 인슐린 분비를 촉진하는 약물로 알려져 있습니다.

오프시스모디스플라시아는 *INPPL1* 유전자의 기능상실 변이로 발생하는 희귀 골격 이형성증입니다. *INPPL1*은 PI3K/AKT 신호를 음성 조절하는 포스포이노시타이드 탈인산화효소 SHIP2를 만들며, 연골내골화(endochondral ossification)에 관여합니다.

K-ATP 채널 차단과 SHIP2 결핍 또는 성장판 병리 사이에 직접적인 기전적 연결고리는 확립되어 있지 않습니다. 높은 TxGNN 점수는 인슐린/PI3K 신호를 매개한 간접적 네트워크 연관성을 반영했을 가능성이 있는 모델 예측일 뿐입니다. 또한 이 질환은 단일 유전자 이상에 의한 구조적 골격 질환이므로, 증상 완화 목적의 인슐린 분비촉진제가 질환 경과를 바꿀 가능성은 낮습니다.

<!-- review:begin kr-lt-20261225-mitiglinide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Mitiglinide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00663884](https://clinicaltrials.gov/study/NCT00663884) | Glufast On Insulin Glargine Trial in Type 2 DM | Phase 4 | Completed | 167 | The Catholic Univ. of Korea, Kangnam ST. Mary's Hospital | 2008-02 – 2009-09 |
| [NCT01037842](https://clinicaltrials.gov/study/NCT01037842) | Effect of Combination of Mitiglinide and Metformin on Glycemic Control in Patients With Type 2 Diabetes Mellitus | Phase 3 | Completed | 145 | Pusan National University College of Medicine · Kyungpook National University School of Medicine · Chungnam National University College of Medicine 외 10곳 | 2006-08 – 2008-05 |
| [NCT01422590](https://clinicaltrials.gov/study/NCT01422590) | Pharmacodynamics of Mitiglinide/Sitagliptin Compared to Mitiglinide and Sitagliptin | Phase 1 | Completed | 26 | Samsung Medical Center | 2010-05 – 2011-04 |
| [NCT01443221](https://clinicaltrials.gov/study/NCT01443221) | Pharmacokinetics of Mitiglinide and Metformin in Free Combination and Fixed-dose Combination in Healthy Male Subjects. | Phase 1 | Completed | 24 | Samsung Medical Center | 2010-12 – 2011-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 4건이 확인되었고 그중 4건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-mitiglinide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200600049 | 글루패스트정10밀리그램(미티글리니드칼슘수화물) | 백색의 장방형정제 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600049/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-mitiglinide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Mitiglinide의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M252108]미티글리니드칼슘수화물 | 1 |
| 업체 | 제이더블유중외제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-mitiglinide-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
모델 예측 점수는 높지만 임상시험과 문헌 근거가 전혀 없고(L5), 기전적으로도 K-ATP 채널 차단과 SHIP2 결핍 질환을 잇는 직접적 연결이 없습니다. 단일 유전자 골격 질환에 인슐린 분비촉진제가 효과를 낼 가능성도 낮아 현 단계에서는 보류가 적절합니다.

**진행하려면 필요한 것:**
- 작용 기전(MOA) 데이터 보완 (DrugBank 조회)
- 허가사항(경고, 금기, 허가 적응증)의 구체적 내용 확인 (MFDS 첨부문서 PDF 확보 및 분석)
- 인슐린/PI3K 신호와 *INPPL1*/SHIP2 경로를 연결하는 전임상 기전 연구 근거
- 투여 경로 적합성 평가 및 약물 유사성 분석
- 오프시스모디스플라시아 관련 문헌 및 임상시험 탐색 (현재 없음)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „허가되어 시판 중“ → 허가 자료의 제품명 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 4건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

