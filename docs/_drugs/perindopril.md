---
layout: default
title: Perindopril
parent: 모델 예측만 (L5)
nav_order: 593
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-01
description: "Perindopril: 예측 신규 적응증 악성 고혈압성 신장질환 (Malignant hypertensive renal disease) (근거 수준 L5). 기존 적응증: 1. 고혈압 2. 울혈심부전 : 비칼륨보전이뇨제 및 디기탈리스 투여시의 보조치료제 3. 안정형 관상동맥…"
monitor_inn: "perindopril"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
---

# Perindopril
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Perindopril: 고혈압에서 악성 고혈압성 신장질환으로
{: .text-alpha }

## 한 문장 요약

Perindopril은 ACE 억제제로, 한국에서 고혈압 계열의 약물로 허가되어 시판되고 있습니다. 다만 허가 적응증 원문은 이번 데이터에 포함되어 있지 않습니다.
TxGNN 모델은 **악성 고혈압성 신장질환(Malignant hypertensive renal disease)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험은 0건**이며 직접 관련된 문헌도 거의 없어 근거는 모델 예측과 기전적 추론에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 고혈압 2. 울혈심부전 : 비칼륨보전이뇨제 및 디기탈리스 투여시의 보조치료제 3. 안정형 관상동맥 질환 : 심근경색 및/또는 혈관 재생술의 병력이 있는 안정형 관상동맥질환 환자에서 심혈관 질환으로 인한 사망 또는 비치명적 심근경색에 대한 위험성 감소 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200710635/EE)) |
| 예측 신규 적응증 | 악성 고혈압성 신장질환 (Malignant hypertensive renal disease) |
| TxGNN 예측 점수 | 0.9977 |
| 근거 수준 | L5 (임상시험 없음, 직접 관련 문헌 없음, 모델 예측과 기전적 추론 위주) |
| 한국 시판 현황 | 시판 중 (유효 허가 6건 / 전체 6건) |
| 허가증 수 | 6건 (유효 6건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Perindopril 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “페린도프릴 에르부민은 페린도프릴라트의 전구약물로서, 페린도프릴라트는 사람과 동물에서 ACE를 억제한다. 페린도프릴라트가 혈압을 낮추는 기전은 주로 ACE 활성 억제에 의한 것으로 여겨진다.” 영어 원문: "Perindopril erbumine is a pro-drug for perindoprilat, which inhibits ACE in human subjects and animals. The mechanism through which perindoprilat lowers blood pressure is believed to be primarily inhibition of ACE activity." ([DailyMed: perindopril erbumine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef), 버전 2024-03-13; 확인일 2026-12-01). 알려진 정보에 따르면 perindopril은 ACE 억제제 계열 약물이며, 레닌-안지오텐신계(RAS)를 차단하여 혈압을 낮추고 사구체 내압을 감소시킵니다.

ACE 억제제는 고혈압성 신장질환과 단백뇨성 신장질환에서 신장 보호 효과가 확립된 약물군입니다. 이 점이 악성 고혈압성 신병증에 대한 간접적인 근거가 될 수 있습니다.

다만 이 적응증에 대한 임상시험 자료는 없습니다. 악성 고혈압에서 ACE 억제제를 사용할 때는 급성 신손상, 고칼륨혈증, 신동맥 협착 위험을 신중히 모니터링해야 합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

예측 1순위 적응증(악성 고혈압성 신장질환)과 관련된 문헌은 아래 1편뿐이며, 이 적응증을 직접 다룬 연구는 아닙니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [36382821](https://pubmed.ncbi.nlm.nih.gov/36382821/) | 2022 | 코호트 | Urologiia | 신세포암 신절제술 후 단일 신장의 기능 상태를 다룬 연구로, 간접적 관련성만 있음 |

<!-- review:begin kr-lt-20261225-perindopril-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Perindopril을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05535595](https://clinicaltrials.gov/study/NCT05535595) | Precision Treatment With Angiotensin Converting Enzyme Inhibitor | Phase 4 | Completed | 77 | Yonsei University Health System, Severance Hospital | 2019-11-06 – 2021-08-02 |
| [NCT03246555](https://clinicaltrials.gov/study/NCT03246555) | Fimasartan in the Senior Subjects | Phase 3 | Completed | 241 | Seoul National University Bundang | 2016-07-15 – 2019-12-09 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-perindopril-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200710635 | 아서틸아르기닌정5밀리그램(페린도프릴아르기닌) | 한면에 회사로고 모양이 새겨진 밝은 녹색의 장방형 필름코팅정 | 한국세르비에(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200710635/EE) | 유효 |
| 200710634 | 아서틸아르기닌정10밀리그램(페린도프릴아르기닌) | 한면에10, 다른면에 회사로고 모양이 새겨진 녹색의 양면이 볼록한 원형… | 한국세르비에(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200710634/EE) | 유효 |
| 200805159 | 아서틸정4밀리그람(페린도프릴-t-부틸아민) | 장방형의 흰색정제 | 한국세르비에(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200805159/EE) | 유효 |
| 200805988 | 아서틸정8밀리그람(페린도프릴-t-부틸아민) | 한면에 ♡ 모양, 다른면에 회사로고 모양이 새겨진 양면이 볼록한 녹색의… | 한국세르비에(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200805988/EE) | 유효 |
| 200400322 | 아서프릴정4밀리그램(페린도프릴-t-부틸아민) | 장방형의 백색 정제 | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200400322/EE) | 유효 |

위 표는 허가 6건 중 5건입니다.

<!-- licenses:end -->

이 밖에 아서틸플러스아르기닌정(허가번호 200804089)도 허가되어 있습니다.

<!-- review:begin kr-lf-20261225-perindopril-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Perindopril의 자료에는 허가 6건이 있고, 그중 6건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M258860]페린도프릴-t-부틸아민 | 3 |
| 주성분 (MFDS 원문) | [M217183]페린도프릴아르기닌 | 2 |
| 주성분 (MFDS 원문) | [M051280]인다파미드\|[M217183]페린도프릴아르기닌 | 1 |
| 업체 | 한국세르비에(주) | 5 |
| 업체 | 일동제약(주) | 1 |
| 제형 구성 | 단일제 | 5 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 6건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-perindopril-1 -->

## 안전성 고려사항

- **약물 상호작용**: 데이터상 총 213건의 상호작용이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - **Major**: 시트르산칼륨(Potassium citrate), 탄산수소칼륨(Potassium bicarbonate). 고칼륨혈증 위험과 관련됩니다.
  - **Moderate**: 코르티코스테로이드(hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), 당뇨병 치료제(metformin, alogliptin, saxagliptin, canagliflozin, dapagliflozin, empagliflozin, chlorpropamide), acetylsalicylic acid, bupropion, morphine, dronabinol, 장정결제(picosulfuric acid, polyethylene glycol) 등
- **지식 그래프상 금기 관련 질환** (허가 문구가 아닌 모델 지식 그래프 기반): 신장질환, 간질환, 담낭질환, 혈관부종(후천성·유전성·RAS 차단제 유발 포함), 호중구감소증, 무과립구증, 저혈압성 장애, 결합조직질환, 신동맥 폐쇄 등
- 문헌에서는 perindopril 등 ACE 억제제와 관련된 혈관부종 증례(PMID 37678466, 40365500)가 보고되었습니다.
- 특히 양측성 신동맥 협착이나 단일 신장 환자에서는 ACE 억제제가 급성 신부전을 유발할 수 있어, 신혈관성 고혈압 계열 적응증에서 중요한 안전성 우려입니다.

허가사항의 경고·금기 원문은 이번 데이터에 포함되지 않았으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수(0.9977)는 높지만 해당 적응증에 대한 임상시험이 없고 직접 관련된 문헌도 없습니다. 안전성 측면에서도 신장 관련 위험(급성 신손상, 고칼륨혈증, 신동맥 협착)이 있어 현 단계에서는 연구 질문 수준으로 보는 것이 적절합니다.

**진행하려면 필요한 것:**
- 한국 허가사항(첨부문서)의 적응증, 경고, 금기 확인 (MFDS 허가 PDF 확보 및 분석)
- 작용 기전(MOA) 데이터 보완 (DrugBank 조회)
- 악성 고혈압성 신병증에서 ACE 억제제의 효능과 안전성에 대한 임상 문헌 검토
- 신기능, 칼륨 수치, 신동맥 협착 여부를 포함한 환자 선별 및 모니터링 계획 수립

**참고: 다른 예측 적응증**
- 악성 신혈관성 고혈압, 다양한 원인의 폐고혈압, Braddock 증후군은 임상시험과 직접 관련 문헌이 없어 근거 수준 L5이며 보류(Hold)가 적절합니다.
- 저산소증·폐질환에 의한 폐고혈압은 저산소 쥐 모델에서 perindopril이 폐혈관 리모델링을 완화했다는 전임상 근거(PMID 11282121, 10602319)가 있어 L4 수준의 연구 질문으로 볼 수 있으나, 사람에게 적용 가능한지는 입증되지 않았습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: perindopril erbumine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 6건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

