---
layout: default
title: Modafinil
parent: 모델 예측만 (L5)
nav_order: 525
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "MODAFINIL"
predicted_indications: ["insomnia (disease)"]
description: "Modafinil: 예측 신규 적응증 불면증 (insomnia (disease)) (근거 수준 L5). 기존 적응증: 성인에 있어서, 기면증과 관련한 과다졸음"
---

# Modafinil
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

## Modafinil: 불면증 (insomnia (disease))
{: .text-alpha }

## 한 문장 요약

Modafinil은 각성을 촉진하는 약물로, 한국에서 단일 성분 제제로 시판되고 있습니다.
TxGNN 모델은 **불면증(insomnia)**에 효과가 있을 수 있다고 예측하지만, 불면증 자체를 직접 다룬 근거는 충분하지 않아 근거 수준은 **L5**입니다.
관련 임상시험 2건 중 불면증 대상 시험(NCT00124384)은 결과가 공개되어 있지 않고, 문헌은 주로 주간 졸림이나 피로를 다룹니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 성인에 있어서, 기면증과 관련한 과다졸음 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200234/EE)) |
| 예측 신규 적응증 | 불면증 (insomnia (disease)) |
| TxGNN 예측 점수 | 0.9985 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Modafinil 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “modafinil이 각성을 촉진하는 기전은 알려져 있지 않다. Modafinil은 amphetamine 및 methylphenidate를 포함한 교감신경흥분제와 유사한 각성 촉진 작용을 나타내지만, 약리학적 프로파일은 교감신경흥분성 아민의 약리학적 프로파일과 동일하지 않다.” 영어 원문: "The mechanism(s) through which modafinil promotes wakefulness is unknown. Modafinil has wake-promoting actions similar to sympathomimetic agents including amphetamine and methylphenidate, although the pharmacologic profile is not identical to that of the sympathomimetic amines." ([DailyMed: Provigil (modafinil) prescribing information, Apotex Corp](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0391f182-1958-9fef-a944-53b229ce99e7), 버전 2026-09-16; 확인일 2026-11-19). 일반적으로 modafinil은 도파민 수송체 억제와 각성 관련 신경회로(히스타민, 오렉신, 글루타메이트)에 작용하는 각성 촉진제로 알려져 있습니다.

다만 각성을 높이는 작용은 불면증 치료의 목표(과각성 완화, 수면 개선)와 방향이 반대입니다. 따라서 기전상 불면증에 직접 적용할 근거는 약합니다. 0.9985라는 높은 점수는 수면-각성 질환 간의 데이터 상 근접성을 반영한 것일 가능성이 큽니다.

그나마 현실적인 관련 용도는 파킨슨병, 신경계 질환, 고령자 등에 동반되는 주간 졸림이나 수면-각성 장애로, 이는 불면증과는 다른 임상 표적입니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00124384](https://clinicaltrials.gov/study/NCT00124384) | Phase 4 | 완료 | 40 | 일차성 불면증에서 modafinil 단독 또는 인지행동치료(CBT-I)와 병용 시 주간 기능과 불면 중증도 변화를 평가. 공개된 결과 없음 |
| [NCT00626210](https://clinicaltrials.gov/study/NCT00626210) | Phase 4 | 종료 | 2 | 고령자의 수면/각성 장애에서 modafinil 평가. 2명만 등록되어 해석 가능한 결과 없음 |

## 문헌 근거

불면증 자체를 직접 연구한 문헌은 없습니다. 아래는 modafinil 또는 관련 수면 질환을 다룬 주요 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [18729534](https://pubmed.ncbi.nlm.nih.gov/18729534/) | 2008 | Review | Drugs | modafinil의 허가 및 연구 중인 용도를 무작위 대조시험 중심으로 고찰 |
| [24312590](https://pubmed.ncbi.nlm.nih.gov/24312590/) | 2013 | 체계적 문헌고찰/메타분석 | PLoS One | 신경계 질환에 동반된 피로와 주간 과도 졸림에 대한 modafinil의 효과와 안전성 평가 |
| [27010071](https://pubmed.ncbi.nlm.nih.gov/27010071/) | 2016 | 체계적 문헌고찰/메타분석 | Parkinsonism Relat Disord | 파킨슨병의 주간 졸림 및 수면 장애에 대한 약물 중재 검토 |
| [22021174](https://pubmed.ncbi.nlm.nih.gov/22021174/) | 2011 | 체계적 문헌고찰 | Mov Disord | 파킨슨병 비운동 증상 치료에 대한 근거 중심 검토 |
| [39535843](https://pubmed.ncbi.nlm.nih.gov/39535843/) | 2024 | Review | Expert Opin Pharmacother | 파킨슨병 수면 장애의 약물 및 비약물 관리 |
| [17181377](https://pubmed.ncbi.nlm.nih.gov/17181377/) | 2006 | Review | Drugs | 교대근무 수면장애의 질병 부담과 관리 방법 |
| [17060310](https://pubmed.ncbi.nlm.nih.gov/17060310/) | 2006 | 증례 시리즈 | Am J Hosp Palliat Care | 샤르코-마리-투스병 1A형 환자의 피로 감소 |

<!-- review:begin kr-lt-20261225-modafinil-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Modafinil을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02385656](https://clinicaltrials.gov/study/NCT02385656) | The Efficacy and Tolerability of Modafinil for Fatigue and Daytime Sleepiness in Cancer Patients: Preliminary Study | Phase 4 | Unknown | 20 | Seoul National University Bundang Hospital | 2013-03 – 2016-02 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-modafinil-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200200234 | 프로비질정200밀리그램(모다피닐) | 백색 또는 거의 백색의 장방형 정제 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200234/EE) | 유효 |
| 201104024 | 모다닐정200밀리그램(모다피닐) | 흰색 또는 거의 흰색의 장방형 정제 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201104024/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-modafinil-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Modafinil의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M100572]모다피닐 | 2 |
| 업체 | 제이더블유중외제약(주) | 1 |
| 업체 | 한미약품(주) | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-modafinil-1 -->

## 안전성 고려사항

- **약물 상호작용**: 조회된 상호작용은 총 100건이며, 일부는 다음과 같습니다.
  - 중등도: Rabeprazole, Omeprazole, Esomeprazole, Dexamethasone, Eliglustat, Linagliptin, Cisapride
  - 경미: Hydrocortisone, Pioglitazone, Aprepitant, Triamcinolone, Betamethasone, Cimetidine, Clarithromycin 등

허가사항의 경고 및 금기 정보는 허가 문서를 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
불면증을 직접 지지하는 완료된 연구 결과가 공개되어 있지 않아 근거 수준은 L5입니다. 또한 각성 촉진이라는 약리 작용은 불면증 치료 방향과 상충하므로, 현재로서는 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 불면증 환자를 대상으로 한 무작위 대조 임상시험 결과 (특히 NCT00124384의 결과 공개 여부 확인)
- 작용 기전 데이터 확보 및 불면증과의 기전적 연관성 검토
- 허가사항(경고, 금기) 확인 및 안전성 평가
- 주간 졸림 등 불면증과 구분되는 임상 표적에 대한 별도 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Provigil (modafinil) prescribing information, Apotex Corp](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0391f182-1958-9fef-a944-53b229ce99e7) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

