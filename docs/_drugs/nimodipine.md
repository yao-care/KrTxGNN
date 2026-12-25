---
layout: default
title: Nimodipine
parent: 모델 예측만 (L5)
nav_order: 545
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Nimodipine: 예측 신규 적응증 동형접합 가족성 고콜레스테롤혈증 (Homozygous Familial Hypercholesterolemia) (근거 수준 L5). 기존 적응증: 1. 동맥류에 기인한 지주막하출혈후의 뇌혈관경련에 의한 허혈성 신경장애의 예방 및 치료 2. 뇌혈관에…"
monitor_inn: "NIMODIPINE"
predicted_indications: ["homozygous familial hypercholesterolemia", "nephrogenic syndrome of inappropriate antidiuresis"]
---

# Nimodipine
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Nimodipine: 뇌혈관 질환용 칼슘채널 차단제에서 동형접합 가족성 고콜레스테롤혈증으로
{: .text-alpha }

## 한 문장 요약

Nimodipine은 디히드로피리딘계 L형 칼슘채널 차단제로, 한국에서는 정제와 주사제 형태로 시판되고 있습니다. TxGNN 모델은 **동형접합 가족성 고콜레스테롤혈증(Homozygous Familial Hypercholesterolemia)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 지지하는 **임상시험은 0건**, **문헌도 0건**으로 모델 예측만 존재합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 동맥류에 기인한 지주막하출혈후의 뇌혈관경련에 의한 허혈성 신경장애의 예방 및 치료 2. 뇌혈관에 기인한 뇌기능장애에 의한 여러 증상(집중력결핍, 기억력감퇴, 우울, 불안)의 개선 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199301653/EE)) |
| 예측 신규 적응증 | 동형접합 가족성 고콜레스테롤혈증 (Homozygous Familial Hypercholesterolemia) |
| TxGNN 예측 점수 | 0.9929 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 7건) |
| 허가증 수 | 7건 (유효 7건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Nimodipine 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “니모디핀은 디하이드로피리딘계 칼슘 채널 차단제이다. 평활근 세포의 수축 과정은 칼슘 이온에 의존하며, 칼슘 이온은 탈분극 동안 느린 이온성 막횡단 전류의 형태로 이들 세포 내로 유입된다.” 영어 원문: "Nimodipine is a dihydropyridine calcium channel blocker. The contractile processes of smooth muscle cells are dependent upon calcium ions, which enter these cells during depolarization as slow ionic transmembrane currents." ([DailyMed: Nymalize (nimodipine) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e660fa26-b5c4-4d6d-8887-9e22b6666a10), 버전 2024-08-30; 확인일 2026-11-19). 알려진 정보에 따르면 Nimodipine은 뇌혈관에 선택성이 높은 디히드로피리딘계 L형 칼슘채널 차단제입니다.

반면 동형접합 가족성 고콜레스테롤혈증은 LDL 수용체 경로(LDLR, APOB, PCSK9, LDLRAP1)의 기능 이상으로 발생합니다. 칼슘채널 차단과 LDL 수용체 기능 사이에 확립된 연결고리는 없습니다.

따라서 이번 예측 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 심혈관계나 동맥경화 등 관련 질환 사이에서 모델이 학습한 유사성을 반영했을 가능성이 큽니다. 이는 생물학적 근거가 아닙니다. 칼슘채널 차단제의 항동맥경화 효과를 시사하는 전임상 연구가 일부 있으나, 이는 이번 데이터에 포함되지 않았고 LDL 청소 결함이라는 근본 원인을 해결하지도 못합니다.

<!-- review:begin kr-lt-20261225-nimodipine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Nimodipine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06615882](https://clinicaltrials.gov/study/NCT06615882) | Mechanical Intracranial Artery DilAtation Using Stent-retriever for Cerebral Vasospasm | N/A | Not Yet Recruiting | 10 | Yonsei university college of medicine | 2024-09 – 2027-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-nimodipine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199301653 | 삼진니모디핀정 | 백색내지 미황색의 원형제피정제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199301653/EE) | 유효 |
| 200403910 | 모디핀주(니모디핀)(수출용)[수출명:DAEHANMODIFINInj.] | - [수출용1] : 미황색의 등명한 용액을 충전한 갈색 바이알 주사제 -… | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200403910/EE) | 유효 |
| 199301655 | 삼진니모디핀주10밀리그람(수출명:Moditoplnjection) | 미황색의 등명한 용액을 갈색 바이알에 충전한 주사제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199301655/EE) | 유효 |
| 200401662 | 니모딘정(니모디핀)(수출용) | 흰색-미황색 원형의 필름코팅정 | 한국유니온제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200401662/EE) | 유효 |
| 199100165 | 이연니모디핀주 | [내수용] 갈색바이알에 충진된 미황색의 주사액 [수출용] 미황색의 등명한… | 이연제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199100165/EE) | 유효 |

위 표는 허가 7건 중 5건입니다.

<!-- licenses:end -->

위 외에 이연니모디핀정(199100164), 세레보날정(199502137) 등이 더 허가되어 있습니다(허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261124c-nimodipine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “위 외에 이연니모디핀정(199100164), 세레보날정(199502137) 등 2건이 더 허가되어 있습니다(총 7건, 모두 단일제·유효).” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-nimodipine-1 -->

<!-- review:begin kr-lf-20261225-nimodipine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Nimodipine의 자료에는 허가 7건이 있고, 그중 7건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M081634]니모디핀 | 7 |
| 업체 | 삼진제약(주) | 2 |
| 업체 | 이연제약(주) | 2 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | 한국유니온제약(주) | 1 |
| 업체 | 영풍제약(주) | 1 |
| 제형 구성 | 단일제 | 7 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 7건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-nimodipine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 조회된 상호작용은 총 100건이며, 이 중 주요 항목은 다음과 같습니다.
  - **Major(중대)**: Clarithromycin, Dolasetron
  - **Moderate(중등도)**: Bupropion, Aprepitant, Morphine, Acetylsalicylic acid, Cimetidine, Miconazole, Magnesium sulfate, Canagliflozin, Dapagliflozin, Empagliflozin, 칼슘 제제(Calcium carbonate, Calcium chloride 등) 등
- **지식그래프 기반 금기 관련 질환**: 간 질환, 담낭 질환, 저혈압성 질환. 허가사항 문구가 아니라 지식그래프에서 도출된 정보이므로 허가사항에서 반드시 확인해야 합니다.
- **추가 우려**: Nimodipine은 저혈압을 유발할 수 있어 심혈관 환자에서 주의가 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 매우 높지만(0.9929) 임상시험과 문헌이 전혀 없는 모델 예측일 뿐입니다. 칼슘채널 차단과 LDL 수용체 경로 사이에 알려진 기전적 연결도 없습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(경고·금기·적응증) 확보 및 분석
- Nimodipine의 상세 작용 기전(MOA) 데이터
- 칼슘채널 차단제와 지질 대사·LDL 청소 간의 관련성에 대한 전임상 및 문헌 근거
- 동형접합 가족성 고콜레스테롤혈증 환자에서의 저혈압 등 안전성 평가 계획

**참고:** 두 번째 예측 질환인 신장성 항이뇨호르몬 부적절 분비 증후군(NSIAD, 점수 0.9905)도 임상시험과 문헌이 없는 L5 단계입니다. 이 질환은 V2 수용체(AVPR2) 기능획득 변이로 발생하며, Nimodipine이 이를 억제한다는 기전은 확인되지 않아 같은 Hold 판단이 적용됩니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Nymalize (nimodipine) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e660fa26-b5c4-4d6d-8887-9e22b6666a10) |
| 2026-11-24 | 단일·복합 표기: “위 외에 이연니모디핀정(199100164), 세레보날정(199502137…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 7건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

