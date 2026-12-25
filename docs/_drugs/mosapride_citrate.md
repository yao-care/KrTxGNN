---
layout: default
title: Mosapride Citrate
parent: 모델 예측만 (L5)
nav_order: 648
evidence_level: L5
indication_count: 1
drugbank_id: DB11675
monitor_inn: "Mosapride"
predicted_indications: ["insomnia (disease)"]
last_modified_at: 2026-12-19
description: "Mosapride Citrate: 예측 신규 적응증 불면증 (insomnia (disease)) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Mosapride Citrate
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

## Mosapride Citrate: 불면증 (insomnia (disease))
{: .text-alpha }

## 한 문장 요약

Mosapride Citrate는 위장관 운동을 촉진하는 약물로, 한국에서 단일 성분 제제로 널리 시판되고 있습니다.
TxGNN 모델은 **불면증(insomnia)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 임상시험과 문헌은 **없습니다**.
따라서 이 예측은 모델 출력 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200702965/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100564/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100565/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606308/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606318/EE);  |
| 예측 신규 적응증 | 불면증 (insomnia (disease)) |
| TxGNN 예측 점수 | 0.9987 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 이 보고서에 정리된 자료에는 없습니다. 일반적인 약리학 지식에 따르면 mosapride는 선택적 5-HT4 수용체 작용제이며, 활성 대사체는 5-HT3 길항 작용도 가지는 위장관 운동 촉진제입니다. 이는 제공된 데이터가 아닌 일반 지식에 근거한 설명입니다.

불면증과의 연결 고리는 추측 수준입니다. 세로토닌 신호가 수면-각성 조절에 관여할 수 있고, 장-뇌 축을 통해 위장관 불편감이 줄면 수면 방해가 완화될 수 있다는 가설이 가능합니다. 다만 이를 지지하는 데이터는 이번 자료에 없습니다.

TxGNN의 높은 점수(0.9987)는 모델 내부의 연결 구조(예: 세로토닌 관련 표적의 공유)를 반영했을 가능성이 있으며, 실제 치료 신호와는 구분해야 합니다.

<!-- review:begin kr-lt-20261225-mosapride_citrate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Mosapride Citrate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02180334](https://clinicaltrials.gov/study/NCT02180334) | The Effect of Combination of Mosapride and DPP-4 Inhibitor on Plasma Concentration of Incretin Hormones | Phase 4 | Completed | 12 | Seoul National University Hospital | 2014-07 – 2015-04 |
| [NCT02831543](https://clinicaltrials.gov/study/NCT02831543) | Clinical Trial to Assess the Efficacy and Safety of Combination Therapy of Motireb 5/100 mg in Functional Dyspepsia Patients. | Phase 3 | Unknown | 354 | Seoul National University Bundang Hospital | 2016-04 – 2017-06 |
| [NCT01284764](https://clinicaltrials.gov/study/NCT01284764) | Efficacy Study of a Low Volume of Water Intake and Mosapride for Endoscopy in Patients With Subtotal Gastrectomy | Phase 3 | Completed | 144 | Haeundae Paik Hospital, Inje University School of Medicine | 2011-01 – 2011-09 |
| [NCT01505777](https://clinicaltrials.gov/study/NCT01505777) | Exploratory Clinical Study to Evaluate the Optimal Dosage of Mosapride and Probiotics in Irritable Bowel Syndrome Without Predominant Diarrhea | Phase 2 | Completed | 280 | 16 institutions including Gangnam Severance hospital | 2011-05 – 2012-06 |
| [NCT05966246](https://clinicaltrials.gov/study/NCT05966246) | The Effect of Prucalopride Succinate on Gastrointestinal Motility After Laparoscopic Gastrectomy : Prospective Double Blind Case-control Study | N/A | Completed | 106 | GangnamSeverance Hospital | 2022-01-25 – 2023-06-30 |
| [NCT04493125](https://clinicaltrials.gov/study/NCT04493125) | Effect of Mosapride Citrate on Gastrointestinal Motility After Laparoscopic Gastrectomy | N/A | Completed | 104 | GangnamSeverance Hospital | 2020-07-27 – 2021-03-30 |
| [NCT07096921](https://clinicaltrials.gov/study/NCT07096921) | The Effect of Two Prokinetics in Patients With Functional Dyspepsia | N/A | Active Not Recruiting | 92 | The Catholic University of Korea, Eunpyeong St. Mary's Hospital | 2025-07-08 – 2026-03-19 |
| [NCT02106130](https://clinicaltrials.gov/study/NCT02106130) | A Drug Interaction Study of Mosapride and Rebamipide | Phase 1 | Completed | 40 | Yonsei University Health System, Severance Hospital | 2013-05 – 2013-08 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 8건이 확인되었고 그중 8건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-mosapride_citrate-1 -->

## 한국 시판 정보

허가 목록은 일부만 포함되었을 수 있으며, 아래는 주요 5건입니다. 허가 적응증 텍스트는 데이터에 본문이 아닌 링크만 기록되어 있어 요약하지 않았습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200100564 | 가스모틴산제(모사프리드시트르산염수화물) | 이 약은 흰색의 산제로서, 무향이고 단맛이 있다 | (주)대웅제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100564/EE) | 유효 |
| 200100565 | 가스모틴정5밀리그램(모사프리드시트르산염수화물) | 이약은 분할선을 가진 흰색의 장방형 필름코팅정제이다 | (주)대웅제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100565/EE) | 유효 |
| 200606308 | 프라임모사프리드정5밀리그램(모사프리드시트르산염수화물) | 흰색의 장방형 필름코팅정제 | 한국프라임제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606308/EE) | 유효 |
| 200606318 | 모사프론정(모사프리드시트르산염수화물) | 흰색의 장방형 필름코팅정제 | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606318/EE) | 유효 |
| 200606321 | 모사무라정(모사프리드시트르산염수화물) | 흰색의 장방형 필름코팅정제 | 오스틴제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200606321/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-mosapride_citrate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Mosapride Citrate의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M253090]모사프리드시트르산염수화물 | 11 |
| 주성분 (MFDS 원문) | [M234050]모사프리드시트르산염수화물 | 7 |
| 주성분 (MFDS 원문) | [M243038]모사프리드시트르산염 | 1 |
| 주성분 (MFDS 원문) | [M269062]모사프리드시트르산염이수화물 | 1 |
| 업체 | (주)대웅제약 | 2 |
| 업체 | 삼천당제약(주) | 1 |
| 업체 | 한국프라임제약(주) | 1 |
| 업체 | 동국제약(주) | 1 |
| 업체 | 오스틴제약(주) | 1 |
| 업체 | 그 밖에 14종 | 14 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-mosapride_citrate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
불면증을 직접 다룬 임상시험이나 문헌이 없고, 근거는 TxGNN 모델 점수뿐이므로 근거 수준은 L5입니다. 기전 데이터와 안전성 정보도 부족해 현 단계에서는 진행을 보류합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보 및 안전성 검토
- DrugBank 등을 통한 작용 기전 데이터 확보
- 5-HT4/5-HT3 경로와 수면 조절의 연관성을 다룬 전임상·기전 연구 조사
- 불면증 대상 임상시험 또는 관찰 연구 문헌 탐색

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 8건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

