---
layout: default
title: Atropine
parent: 중등도 근거 (L3-L4)
nav_order: 103
evidence_level: L4
indication_count: 2
last_modified_at: 2026-11-25
description: "Atropine: 예측 신규 적응증 편두통 (Migraine Disorder) (근거 수준 L4). 기존 적응증: 유기인계 신경작용제 중독의 치료"
monitor_inn: "ATROPINE"
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
---

# Atropine
{: .fs-9 }

근거 수준: **L4** | 예측 적응증: **2** 건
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

## Atropine: 점안·주사 적응증에서 편두통으로
{: .text-alpha }

## 한 문장 요약

Atropine은 비선택적 무스카린 아세틸콜린 수용체 길항제로, 한국에서 주사제와 점안제 형태로 허가되어 시판 중입니다.
TxGNN 모델은 **편두통(Migraine Disorder)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험은 0건**이며 문헌 10편도 대부분 전임상 또는 간접 근거입니다.
따라서 이 예측은 아직 모델 예측과 기전 연구 수준에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 유기인계 신경작용제 중독의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198100655/EE)) |
| 예측 신규 적응증 | 편두통 (Migraine Disorder) |
| TxGNN 예측 점수 | 0.9956 |
| 근거 수준 | L4 |
| 한국 시판 현황 | 시판 중 (유효 허가 19건 / 전체 20건) |
| 허가증 수 | 20건 (유효 19건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 다만 atropine은 잘 알려진 비선택적 무스카린 수용체 길항제로, 콜린성 신호를 차단합니다.

문헌은 편두통 병태생리에 콜린성(부교감) 요소가 관여할 가능성을 시사합니다. 수막 비만세포를 통한 콜린성 조절이 신경인성 염증에 관여한다는 보고(PMID 36485173), 부교감 신경절(접형구개신경절) 자극이 경막 혈장단백 유출을 유발한다는 보고(PMID 9344563), 삼차자율신경성 두통에서 자율신경이 관여한다는 보고(PMID 2943405)가 있습니다.

그러나 이들은 모두 전임상 또는 간접 관찰이며, atropine을 편두통 치료제로 사람에게 시험한 연구는 제공된 자료에 없습니다. 0.9956이라는 높은 TxGNN 점수는 계산상 예측일 뿐 임상 근거를 대체하지 못합니다.

참고로 두 번째 예측인 **전조 동반 뇌간 편두통(Migraine with Brainstem Aura, 점수 0.9942)**은 근거 수준 L5이며, 근거는 콜린성 활성화가 피질 확산성 억제(CSD)를 억제한다는 마우스 연구 1편(PMID 31945385)뿐입니다. 길항제인 atropine의 효과 방향은 불분명하며 오히려 불리할 수도 있습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [17186568](https://pubmed.ncbi.nlm.nih.gov/17186568/) | 2007 | Review | J Appl Toxicol | atropine 유도체 anisodamine의 약리학적 특성 (비선택적 콜린성 길항제, atropine보다 효력·독성 낮음) |
| [2943405](https://pubmed.ncbi.nlm.nih.gov/2943405/) | 1986 | 임상 관찰 | Cephalalgia | 만성 발작성 반두통 환자 4명에서 전신 atropine 투여 시 발작 관련 발한·눈물·비분비가 뚜렷이 감소 |
| [36485173](https://pubmed.ncbi.nlm.nih.gov/36485173/) | 2024 | 전임상 기전 연구 | Eur J Neurosci | 쥐 편두통 모델에서 수막 비만세포 매개 콜린성 조절이 신경인성 염증에 관여 |
| [9344563](https://pubmed.ncbi.nlm.nih.gov/9344563/) | 1997 | 전임상 (쥐) | Exp Neurol | 접형구개신경절 자극이 경막 혈장단백 유출을 유발, 편두통의 신경인성 염증 가설 지지 |
| [8930196](https://pubmed.ncbi.nlm.nih.gov/8930196/) | 1996 | 전임상 (설치류) | J Pharmacol Exp Ther | sumatriptan의 진통 효과에 중추 콜린성 시스템이 관여 |
| [10193781](https://pubmed.ncbi.nlm.nih.gov/10193781/) | 1999 | 전임상 (적출 조직) | Br J Pharmacol | 기니피그 기저동맥에서 일부 진통제가 니코틴 유발 이완을 억제 |
| [1786517](https://pubmed.ncbi.nlm.nih.gov/1786517/) | 1991 | 전임상 (새끼 돼지) | Br J Pharmacol | ergotamine과 DHE가 강력한 5-HT1C 수용체 작용제임을 확인 (atropine과 직접 관련 없음) |
| [40590589](https://pubmed.ncbi.nlm.nih.gov/40590589/) | 2024 | 증례 보고 | Pain Med Case Rep | 만성 편두통·다발성 경화증 환자에서 보툴리눔 치료 후 하수두 증후군 발생 (atropine과 직접 관련 없음) |

위 문헌 중 atropine을 편두통 치료제로 직접 평가한 연구는 없습니다.

<!-- review:begin kr-lic-20261105-atropine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “이 외에도 점안제(마이오텍트 0.05%·0.1%·0.125%, 마이오가드, 마이오캡, 알콘아트로핀 1%)와 주사제 등 총 14건이 유효 허가 상태입니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-atropine-1 -->

<!-- review:begin kr-lt-20261225-atropine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Atropine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00834470](https://clinicaltrials.gov/study/NCT00834470) | Adjunctive Atropine During Ketamine Sedation | Phase 4 | Completed | 140 | Seoul National University Bundang Hospital | 2008-08 – 2010-12 |
| [NCT02522858](https://clinicaltrials.gov/study/NCT02522858) | Anticholinergic Premedication for Sedation With Dexmedetomidine During Spinal Anesthesia | Phase 4 | Completed | 120 | Inje University Seoul Paik Hospital, Seoul, Korea | 2015-08 – 2016-01 |
| [NCT03984526](https://clinicaltrials.gov/study/NCT03984526) | Atropine or Ephedrine Pretreatment for Preventing Bradycardia in Elderly Patients | Phase 4 | Completed | 102 | Ajou universitiy school of medicine | 2019-06-25 – 2020-09-15 |
| [NCT05529056](https://clinicaltrials.gov/study/NCT05529056) | Study of Atropine Therapeutic Effect on Myopic Progression | Phase 3 | Completed | 475 | Gachon University Gil Hospital · Kim'S Eye Hospital · Korea University Ansan Hospital 외 15곳 | 2022-05-25 – 2026-03-04 |
| [NCT02228473](https://clinicaltrials.gov/study/NCT02228473) | Effect of Glycopyrrolate and Atropine on Catheter-Related Bladder Discomfort | N/A | Unknown | 76 | Seoul National University of Hospital | 2014-09 – 2015-03 |
| [NCT03322098](https://clinicaltrials.gov/study/NCT03322098) | Effect of Atropine or Glycopyrrolate on the Prevention of Bradycardia During Sedation Using Dexmedetomidine in Geriatric Patients Undergoing Total Kne… | N/A | Completed | 54 | Department of Anesthesiology and Pain Medicine, Anesthesia and Pain Research Institute, Yonsei University College of Medicine | 2017-10-16 – 2018-05-15 |
| [NCT01464489](https://clinicaltrials.gov/study/NCT01464489) | Intubation Time With Low Dose Rocuronium | N/A | Completed | 44 | Gachon University Gil Medical Center | 2011-05 – 2011-09 |
| [NCT03322150](https://clinicaltrials.gov/study/NCT03322150) | Effect of Atropine or Glycopyrrolate on the Prevention of Bradycardia During Sedation Using Dexmedetomidine in Adult Patients Undergoing Lower Extremi… | N/A | Terminated | 2 | Department of Anesthesiology and Pain Medicine, Anesthesia and Pain Research Institute, Yonsei University College of Medicine | 2017-10-01 – 2018-08-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 8건이 확인되었고 그중 8건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-atropine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198100655 | 삼양아트로핀주사제 | 무색 또는 밝은 갈색의 액이 스테인리스 용기의 1회용 프리필드 자동주사기… | 삼양화학공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198100655/EE) | 유효 |
| 202104961 | 제일약품아트로핀황산염주사액(수출용) | 무색투명한 액을 앰플에 충진한 것 | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202104961/EE) | 유효 |
| 202500932 | 드림피아점안액0.125%(아트로핀황산염수화물)(1회용) | 무색 투명한 액이 무색 투명한 플라스틱 용기에 든 점안제 | 대우제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500932/EE) | 유효 |
| 196400054 | 대원황산아트로핀주사액 | 무색 투명한 액이 충전된 갈색 앰플제로 불쾌한 자극성의 쓴 맛이 있다.… | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196400054/EE) | 취하 |
| 202502791 | 마이원점안액0.125%(아트로핀황산염수화물)(1회용) | 무색 투명한 액이 무색 투명한 플라스틱 용기에 든 점안제 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502791/EE) | 유효 |

위 표는 허가 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-atropine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Atropine의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223111]아트로핀황산염수화물 | 7 |
| 주성분 (MFDS 원문) | [M110023]아트로핀황산염 | 5 |
| 주성분 (MFDS 원문) | 아트로핀황산염 | 4 |
| 주성분 (MFDS 원문) | 아트로핀황산염수화물 | 2 |
| 주성분 (MFDS 원문) | [M084258]아트로핀 | 1 |
| 업체 | 대우제약(주) | 3 |
| 업체 | (주)태준제약 | 3 |
| 업체 | (주)라이트팜텍 | 3 |
| 업체 | (주)제일제약 | 2 |
| 업체 | 삼양화학공업(주) | 1 |
| 업체 | 그 밖에 7종 | 7 |
| 제형 구성 | 단일제 | 19 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-atropine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건의 상호작용이 확인되었으며, 대부분 중등도입니다. 주요 항목은 다음과 같습니다.
  - 항콜린제 및 항히스타민제: Hyoscyamine, Aclidinium, Chlorpheniramine, Acrivastine, Phenyltoloxamine
  - 아편계 진통제: Fentanyl, Alfentanil, Codeine, Dihydrocodeine, Tramadol
  - 기타: Amitriptyline, Amantadine, Galantamine, Acetylcholine, Loperamide, Acebutolol, Botulinum toxin type A, Ethanol
  - 경미(Minor) 수준: Acetaminophen, Hydrochlorothiazide
- 편두통에 사용할 경우 항콜린성 이상반응(시야 흐림, 빈맥, 구강 건조, 인지 기능 영향 등)과 높은 상호작용 부담을 이득과 함께 고려해야 합니다.

주요 경고와 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
편두통에 대한 근거는 전임상·간접 관찰과 모델 예측뿐이며 임상시험이 없습니다(근거 수준 L4). 또한 허가 경고·금기 정보가 확보되지 않아 안전성 검토를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가사항(경고·금기) 확보 및 분석
- DrugBank에서 상세 작용 기전(MOA) 데이터 확보
- 편두통에서 무스카린 길항제의 효과 방향을 확인하는 추가 기전 연구
- 사람 대상 임상시험 설계 전, 투여 경로와 용량 적합성 검토
- 항콜린성 이상반응과 다약제 상호작용에 대한 위험-이득 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “이 외에도 점안제(마이오텍트 0.05%·0.1%·0.125%, 마이오가드, 마이오캡, 알콘아트로핀 1%)와 주사제 등 총 14건이 유효 허가 상태입니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 8건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

