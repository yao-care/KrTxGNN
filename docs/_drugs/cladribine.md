---
layout: default
title: Cladribine
parent: 모델 예측만 (L5)
nav_order: 218
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Cladribine: 예측 신규 적응증 수막주위 배아형 횡문근육종 (parameningeal embryonal rhabdomyosarcoma) (근거 수준 L5). 기존 적응증: 재발 이장성 다발성경화증 치료"
monitor_inn: "CLADRIBINE"
predicted_indications: ["parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "embryonal extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "rhabdomyosarcoma (disease)", "liver sarcoma"]
---

# Cladribine
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Cladribine: 기존 적응증에서 배아형 횡문근육종으로
{: .text-alpha }

## 한 문장 요약

Cladribine은 퓨린 뉴클레오시드 유사체로, 한국에서 경구 정제(마벤클라드정)와 주사제(류스타틴주사액)로 허가되어 시판 중입니다.
TxGNN 모델은 **배아형 횡문근육종(parameningeal embryonal rhabdomyosarcoma)**에 효과가 있을 수 있다고 예측하지만(점수 0.9977), 이 예측을 지지하는 **임상시험은 0건, 문헌은 0건**으로 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 재발 이장성 다발성경화증 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201904640/EE)) |
| 예측 신규 적응증 | 수막주위 배아형 횡문근육종 (parameningeal embryonal rhabdomyosarcoma) |
| TxGNN 예측 점수 | 0.9977 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

> 참고: 상위 예측 6건(횡문근육종 및 그 하위 유형)은 점수가 99.74~0.9977로 서로 매우 비슷합니다. 질환 분류 체계의 구조에서 비롯된 신호로 보이므로 독립된 예측 여러 건이 아니라 **하나의 예측 군집**으로 해석하는 것이 적절합니다.

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Cladribine 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “다발성 경화증 환자에서 클라드리빈이 치료 효과를 나타내는 기전은 완전히 규명되지 않았으나, DNA 합성 장애를 통한 B 및 T 림프구에 대한 세포독성 효과로 림프구가 고갈되는 것과 관련이 있는 것으로 생각된다.” 영어 원문: "The mechanism by which cladribine exerts its therapeutic effects in patients with multiple sclerosis has not been fully elucidated but is thought to involve cytotoxic effects on B and T lymphocytes through impairment of DNA synthesis, resulting in depletion of lymphocytes." ([DailyMed: Mavenclad (cladribine) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9c75e30a-a410-40f1-b653-04d532bd9144), 버전 2026-05-27; 확인일 2026-11-19). 일반적으로 알려진 바에 따르면 Cladribine(2-chloro-2'-deoxyadenosine)은 아데노신 탈아미노효소에 분해되지 않는 퓨린 뉴클레오시드 유사체입니다. 데옥시시티딘 키나아제 활성이 5'-뉴클레오티드분해효소보다 높은 세포 안에서 삼인산 형태로 축적되어 DNA 가닥 손상과 세포자멸사를 일으킵니다. 이 작용은 림프구 계열 세포에서 잘 확립되어 있습니다.

그러나 횡문근육종이라는 고형 종양에서 이 기전이 작동한다는 근거는 현재 자료에 없습니다. 뉴클레오시드 유사체의 세포독성이 고형 종양에도 적용될 수 있다는 가설은 추측 단계입니다. 높은 점수는 TxGNN 모델(딥러닝)이 산출한 값으로, 관련 질환 사이에서 모델이 학습한 유사성을 반영할 수 있으며 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

횡문근육종 예측에 직접 해당하는 문헌은 없습니다. 참고로, 7순위 예측인 간 육종(liver sarcoma)에 연결된 문헌은 다음 1편뿐이며 간 육종을 직접 다룬 것이 아닙니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [15241520](https://pubmed.ncbi.nlm.nih.gov/15241520/) | 2004 | Case report | Der Hautarzt | 무증상형(smoldering) 전신 비만세포증에서 Cladribine 치료 성공 사례. 혈액 종양에 대한 보고이며 간 육종의 직접 근거는 아님 |

<!-- review:begin kr-lt-20261225-cladribine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Cladribine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00725985](https://clinicaltrials.gov/study/NCT00725985) | Oral Cladribine in Early Multiple Sclerosis (MS) | Phase 3 | Completed | 617 | National Cancer Center, Department of Neurology, · Department of Neurology, 50 Ilwon-dong, Gangnam-gu · Department of Neurology, Asan Medical Center, 388-1 Pungnap 2-dong, Songpa-gu 외 2곳 | 2008-12-31 – 2012-04-30 |
| [NCT06463587](https://clinicaltrials.gov/study/NCT06463587) | Efficacy and Safety of a New Formulation of Oral Cladribine Compared With Placebo in Participants With Generalized Myasthenia Gravis (MyClad) | Phase 3 | Recruiting | 264 | Kyungpook National University Chilgok Hospital · Chonnam National University Hospital · Severance Hospital, Yonsei University Health System - Division of Infectious Diseases 외 5곳 | 2024-06-25 – 2030-11-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-cladribine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201904640 | 마벤클라드정(클라드리빈) | 흰색의 원형 정제 | 머크(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201904640/EE) | 유효 |
| 199704348 | 류스타틴주사액(클라드리빈) | 투명한 무색 용액이 든 바이알 | 지피테라퓨틱스코리아주식회사 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199704348/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

Cladribine은 퓨린 유사체 계열의 세포독성 항대사제로 판단됩니다. 이 데이터에는 세포독성 관련 상세 정보가 없으므로 허가사항의 경고 및 주의사항을 참조하세요. 다만 지식 그래프에는 호중구감소증, 혈소판감소증, 무과립구증, 빈혈과 같은 혈액학적 이상이 금기 질환으로 연결되어 있어, 사용 시 혈구 수치 모니터링이 필요할 가능성이 큽니다.

<!-- review:begin kr-lf-20261225-cladribine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cladribine의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M094161]클라드리빈 | 2 |
| 업체 | 머크(주) | 1 |
| 업체 | 지피테라퓨틱스코리아주식회사 | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cladribine-1 -->

## 안전성 고려사항

- **지식 그래프 기반 금기 질환**(허가사항 문구가 아닌 TxGNN 지식 그래프의 약물-질환 금기 관계): 신장 질환, 요관 농양(pyoureter), 혈소판감소증, 고요산혈증, 호중구감소증, 무과립구증, 말초신경계 질환, 말초신경병증, 빈혈, 대적혈구성 빈혈
- **약물 상호작용**(총 100건 조회, 주요 항목):
  - **Major**: 코르티코스테로이드류(Hydrocortisone, Triamcinolone, Dexamethasone, Betamethasone, Budesonide, Prednisolone, Prednisone), Deferiprone, 방사성의약품 및 방사성 면역치료제(Ibritumomab tiuxetan, Iobenguane I-131, Tositumomab, Samarium-153 lexidronam, Strontium-89 chloride)
  - **Moderate**: Palifermin, Dipyridamole, Cilostazol, Eltrombopag

허가사항의 경고 및 금기 정보는 이 데이터에 포함되어 있지 않으므로 허가사항 원문을 반드시 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
횡문근육종에 대한 예측은 모델 점수(0.9977)만 있고 임상시험과 문헌이 전혀 없어 근거 수준이 L5입니다. 횡문근육종 관련 예측들은 서로 상관된 하나의 군집이어서 독립된 근거로 볼 수 없으며, 고형 종양에서의 작용 기전도 입증되지 않았습니다.

**진행하려면 필요한 것:**
- 허가사항 원문(적응증, 경고, 금기)의 확보 및 분석
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 횡문근육종 세포주 및 동물 모델에서의 전임상 효능 근거
- 소아·청소년 횡문근육종에서 Cladribine 사용에 관한 문헌 및 임상시험 조사
- 골수억제, 신장애, 신경독성 등 안전성 위험에 대한 평가 계획

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Mavenclad (cladribine) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9c75e30a-a410-40f1-b653-04d532bd9144) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

