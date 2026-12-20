---
layout: default
title: Fluoxetine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 472
evidence_level: L5
indication_count: 8
drugbank_id: DB00472
monitor_inn: "Fluoxetine"
predicted_indications: ["paranoid personality disorder", "histrionic personality disorder (disease)", "schizotypal personality disorder", "schizoid personality disorder", "benign paroxysmal torticollis of infancy", "manic bipolar affective disorder", "phobic disorder", "Ohdo syndrome and variants"]
last_modified_at: 2026-12-20
description: "Fluoxetine Hydrochloride: 예측 신규 적응증 편집성 인격장애 (paranoid personality disorder) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Fluoxetine Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## Fluoxetine Hydrochloride: 편집성 인격장애 (paranoid personality disorder)
{: .text-alpha }

## 한 문장 요약

Fluoxetine hydrochloride는 선택적 세로토닌 재흡수 억제제(SSRI) 계열 약물입니다.
TxGNN 모델은 **편집성 인격장애(paranoid personality disorder)**에 효과가 있을 수 있다고 예측합니다. 다만 이 질환을 직접 다룬 임상시험은 **0건**이고, 검색된 **7편의 문헌**은 대부분 경계성 인격장애나 우울증 동반 질환 등 간접 관련 연구입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201907013/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201500735/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201805198/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199801099/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200700022/EE);  |
| 예측 신규 적응증 | 편집성 인격장애 (paranoid personality disorder) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 최소 20건 (단일제 기준이며, 목록은 일부일 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Fluoxetine Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “플루옥세틴의 정확한 기전은 알려져 있지 않지만, CNS 뉴런의 세로토닌 흡수 억제와 관련이 있는 것으로 추정된다.” 영어 원문: "Although the exact mechanism of fluoxetine is unknown, it is presumed to be linked to its inhibition of CNS neuronal uptake of serotonin." ([DailyMed: fluoxetine prescribing information, Unit Dose Solutions, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6239d247-c1f6-0a6f-e063-6394a90a4b91), 버전 2026-12-09; 확인일 2026-12-20). 알려진 정보에 따르면 fluoxetine은 SSRI 계열 약물로 세로토닌 신경전달을 조절합니다. 이 작용이 군집 A 인격장애에서 흔한 불안, 과민성, 우울 증상을 일부 완화할 가능성은 있습니다.

그러나 편집성 인격장애의 핵심 증상인 불신과 의심에 fluoxetine이 작용한다는 근거는 없습니다. 예측 점수가 높은 것은 관련 정신질환과의 네트워크상 근접성을 반영했을 가능성이 큽니다. 따라서 이 예측은 가설 수준으로 보아야 합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [29955451](https://pubmed.ncbi.nlm.nih.gov/29955451/) | 2016 | Review | The Mental Health Clinician | 편집성·분열성·분열형을 포함한 군집 A 인격장애의 약물치료를 검토한 문헌입니다. 초록에는 fluoxetine 관련 결과가 나와 있지 않습니다. |
| [36853245](https://pubmed.ncbi.nlm.nih.gov/36853245/) | 2023 | Review | JAMA | 경계성 인격장애 종설입니다. 편집성 인격장애와는 간접적으로만 관련됩니다. |
| [12524634](https://pubmed.ncbi.nlm.nih.gov/12524634/) | 2003 | Cohort | Comprehensive Psychiatry | fluoxetine 또는 nortriptyline을 투여한 우울증 환자 183명을 분석했습니다. 인격장애 동반 여부에 따른 증상과 약물 반응을 비교했으며, 편집성 인격장애에 대한 직접 결과는 아닙니다. |
| [12214786](https://pubmed.ncbi.nlm.nih.gov/12214786/) | 2002 | Review | Psychological Medicine | 우울증 외래환자에서 fluoxetine 치료 전후 인격장애 진단의 안정성과 우울 증상 호전의 관계를 평가했습니다. |
| [17637578](https://pubmed.ncbi.nlm.nih.gov/17637578/) | 2000 | Cohort | CNS Spectrums | clozapine으로 치료받은 편집형 조현병 환자의 사회불안과 병전 인격장애를 다뤘습니다. 질환이 다릅니다. |
| [21371699](https://pubmed.ncbi.nlm.nih.gov/21371699/) | 2011 | Cohort | Comprehensive Psychiatry | 소아기·청소년기·성인기 발병 우울증의 특성을 비교했습니다. 간접 관련 연구입니다. |

## 한국 시판 정보

단일제 허가증 20건이 현재 유효합니다. 허가증 수는 최소 20건이며 아래 목록은 일부입니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199801099 | 푸로세틴캡슐(플루옥세틴염산염) | 백색 ~ 회백색의 분말이 충진된 상부 녹색 하부 미황색의 경질캅셀제 | 안국약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199801099/EE) | 유효 |
| 200202781 | 푸로핀캡슐(플루옥세틴염산염) | 백색-회백색의 분말이 충진된 상부 녹색, 하부 미황색의 경질캅셀제 | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200202781/EE) | 유효 |
| 200301251 | 플루틴캡슐10밀리그람(플루옥세틴염산염) | 흰색 또는 회백색의 가루가 든 상하부 녹색의 경질캡슐 | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200301251/EE) | 유효 |
| 200403185 | 푸세틴캡슐(플루옥세틴염산염) | 흰색-회백색의 분말이 충진된 상부 녹색,하부 미황색의 경질캡슐제 | (주)휴온스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200403185/EE) | 유효 |
| 200500416 | 국제플루옥세틴캡슐(플루옥세틴염산염) | 백색 ~ 회백색의 분말이 충진된 상부 녹색 하부 미황색의 경질캡슐제 | 국제약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200500416/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 이 질환을 직접 연구한 임상시험이나 문헌이 없어 근거 수준은 L5입니다.
- 기전상 연관성도 간접적인 추정에 그칩니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기)과 작용 기전 데이터 확보
- 편집성 인격장애에서 fluoxetine의 효과를 직접 평가한 대조 연구 또는 체계적 문헌고찰
- 불안이나 우울 증상 등 표적 증상을 정한 탐색적 임상 설계 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: fluoxetine prescribing information, Unit Dose Solutions, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6239d247-c1f6-0a6f-e063-6394a90a4b91) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

