---
layout: default
title: Digoxin
parent: 모델 예측만 (L5)
nav_order: 279
evidence_level: L5
indication_count: 4
monitor_inn: "DIGOXIN"
predicted_indications: ["duodenal obstruction", "duodenal ulcer (disease)", "duodenogastric reflux", "hypoalphalipoproteinemia"]
last_modified_at: 2026-11-24
description: "Digoxin: 예측 신규 적응증 십이지장 폐쇄 (근거 수준 L5). 기존 적응증: 1. 울혈성심부전(폐부종, 심장천식 등 포함) : 판막질환, 고혈압, 허혈성심질환(심근경색, 협심증 등)…"
---

# Digoxin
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

## Digoxin: 심부전·심방세동에서 십이지장 폐쇄로
{: .text-alpha }

## 한 문장 요약

이 보고서에 사용된 데이터에는 디곡신의 기존 허가 적응증 문구가 담겨 있지 않고, 허가 문서 링크만 확인됩니다. TxGNN 모델은 **십이지장 폐쇄(Duodenal Obstruction)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험과 문헌은 **0건**입니다. 모델 예측만 있는 단계(L5)입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 울혈성심부전(폐부종, 심장천식 등 포함) : 판막질환, 고혈압, 허혈성심질환(심근경색, 협심증 등), 선천성심질환, 폐성심(폐혈전, 색전증, 폐기종, 폐섬유증)에 의한 것. 2. 심방세동·조동에 의한 빈맥, 발작성심방성빈맥 3. 기타 심질환(심막염, 심근질환 등)… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199200648/EE)) |
| 예측 신규 적응증 | 십이지장 폐쇄 |
| TxGNN 예측 점수 | 0.9970 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 4건) |
| 허가증 수 | 4건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Digoxin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “디곡신의 모든 작용은 Na-K ATPase에 대한 효과를 통해 매개된다. '나트륨 펌프'라고 불리는 이 효소는 나트륨 이온을 세포 밖으로, 칼륨 이온을 세포 안으로 이동시킴으로써 전신에 걸쳐 세포 내 환경을 유지하는 역할을 한다.” 영어 원문: "All of digoxin’s actions are mediated through its effects on Na-K ATPase. This enzyme, the “sodium pump,” is responsible for maintaining the intracellular milieu throughout the body by moving sodium ions out of and potassium ions into cells." ([DailyMed: Lanoxin (digoxin) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ec84cac-6ecc-43dc-8006-6ccc029e2707), 버전 2025-10-17; 확인일 2026-11-19). 일반적으로 디곡신은 Na+/K+-ATPase를 억제하여 심근 수축력을 높이고 미주신경 작용을 나타내는 강심배당체로 알려져 있습니다. 다만 이는 이번에 정리된 데이터로 확인된 내용이 아니며, 이 작용이 기계적 십이지장 폐쇄의 완화와 연결된다는 근거는 어디에도 없습니다.

오히려 디곡신은 오심, 구토, 식욕부진 같은 위장관 이상반응을 일으킬 수 있어 증상을 악화시킬 가능성이 있습니다. 0.997이라는 높은 예측 점수는 모델 계산값일 뿐, 이를 뒷받침하는 임상시험이나 문헌이 없습니다.

참고로 TxGNN이 제시한 다른 후보(십이지장 궤양 0.9959, 십이지장위 역류 0.9953, 저알파지단백혈증 0.9920)도 모두 L5이며 기전적 연결 근거가 없습니다. 십이지장 궤양에서 검색된 문헌 1편(PMID 14664653)은 프로톤펌프억제제의 약리를 다룬 리뷰로, 디곡신과 무관해 근거로 인정하지 않습니다.

<!-- review:begin kr-lt-20261225-digoxin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Digoxin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01775839](https://clinicaltrials.gov/study/NCT01775839) | Clinical Trial to Evaluate the Influence of Genotype and DDIs of Aspirin on the PK/PD of Clopidogrel and PK of Digoxin | Phase 4 | Completed | 24 | Seoul National University Hospital Clinical Trials Center | 2013-01 – 2014-04 |
| [NCT05614739](https://clinicaltrials.gov/study/NCT05614739) | FORAGER-1: A Study of Vepugratinib (LY3866288; LOXO-435) in Participants With Cancer With a Change in a Gene Called FGFR3 | Phase 1 | Recruiting | 677 | Seoul National University Hospital · Severance Hospital, Yonsei University Health System · Asan Medical Center 외 1곳 | 2023-01-12 – 2027-06 |
| [NCT01765569](https://clinicaltrials.gov/study/NCT01765569) | A Pharmacokinetics Study to Investigate the Effect of Vemurafenib on Digoxin in Patients With BRAFV600 Mutation-Positive Metastatic Melanoma | Phase 1 | Completed | 29 | Daegu · Seoul | 2013-07 – 2014-06 |
| [NCT00650910](https://clinicaltrials.gov/study/NCT00650910) | Study To Examine The Effects Of Lapatinib On The Pharmacokinetics Of Digoxin In Subjects w/ ErbB2 Positive Breast Cancer | Phase 1 | Completed | 17 | GSK Investigational Site | 2008-04-23 – 2009-07-10 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 4건이 확인되었고 그중 4건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-digoxin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199200648 | 제일제약디곡신주사액(수출용) | 무색 투명한 액이 든 갈색 투명한 앰플주사제 | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199200648/EE) | 유효 |
| 196300001 | 디고신정(디곡신) | 흰색의 원형정제이다. | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196300001/EE) | 유효 |
| 196300035 | 아주디곡신주사액 | 약간 점조한 무색 액체가 충진된 무색투명 앰플제 | 아주약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196300035/EE) | 유효 |
| 199102792 | 카데프엘릭서(디곡신) | 미황색의 엘릭서제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199102792/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-digoxin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Digoxin의 자료에는 허가 4건이 있고, 그중 4건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040091]디곡신 | 4 |
| 업체 | (주)제일제약 | 1 |
| 업체 | 에이치케이이노엔(주) | 1 |
| 업체 | 아주약품(주) | 1 |
| 업체 | 한림제약(주) | 1 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 4건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-digoxin-1 -->

## 안전성 고려사항

허가사항의 경고·금기 정보는 이번 데이터에 포함되어 있지 않으므로 허가사항을 참조하세요.

- **지식 그래프상 금기 관계**: 지식 그래프(PrimeKG)에 금기로 기록된 질환은 신장 질환, 저칼륨증, 고칼슘혈증, 심근경색, 방실차단, 동기능부전증후군, 심실세동, 비대심근병증, 울프-파킨슨-화이트 증후군, 심근염, 갑상선기능저하증 등입니다. 이는 허가 문서의 금기 문구가 아닌 지식 그래프의 관계입니다.
- **약물 상호작용**: 100건이 조회되었습니다. 주요 항목은 다음과 같습니다.
  - 중등도: 아카보오스, 라베프라졸, 독시사이클린, 에피네프린, 하이드로코르티손, 메트포르민, 암포테리신 B, 부프로피온, 덱사메타손, 아스피린 등
  - 경미: 알비글루타이드, 아트로핀, 히오시아민, 글리코피로늄
- 치료역이 좁은 약물이므로 병용약 검토가 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
십이지장 폐쇄를 직접 다룬 임상시험과 문헌이 없고 기전적 연결도 확인되지 않아 모델 예측 단계(L5)에 머뭅니다. 위장관 이상반응 가능성과 좁은 치료역을 고려하면 현재로서는 진행 근거가 부족합니다.

**진행하려면 필요한 것:**
- 한국 허가 문서에서 허가 적응증, 경고, 금기 확인
- 디곡신의 작용 기전 데이터 확보 및 십이지장 폐쇄와의 기전 연결 분석
- 십이지장 폐쇄를 직접 다룬 전임상·임상 연구 탐색
- 시판 현황(취소 여부) 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Lanoxin (digoxin) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ec84cac-6ecc-43dc-8006-6ccc029e2707) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 4건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 4건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

