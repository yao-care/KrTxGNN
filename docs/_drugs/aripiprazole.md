---
layout: default
title: Aripiprazole
parent: 모델 예측만 (L5)
nav_order: 85
drugbank_id: DB01238
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-25
monitor_inn: "ARIPIPRAZOLE"
predicted_indications: ["gaze palsy, familial horizontal, with progressive scoliosis", "Phelan-McDermid syndrome", "amelocerebrohypohidrotic syndrome", "distal 17p13.3 microdeletion syndrome", "trichotillomania", "Malan overgrowth syndrome", "retinal dystrophy with or without extraocular anomalies", "hydranencephaly (disease)"]
description: "Aripiprazole: 예측 신규 적응증 Gaze palsy, familial horizontal, with progressive scoliosis (근거 수준 L5). 기존 적응증: 1. 조현병 2. 양극성 장애와 관련된 급성 조증 및 혼재 삽화의 치료 3. 주요우울장애 치료의 부가요법제…"
---

# Aripiprazole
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

## Aripiprazole: Gaze palsy, familial horizontal, with progressive scoliosis
{: .text-alpha }

## 한 문장 요약

Aripiprazole은 D2/5-HT1A 부분 작용제이자 5-HT2A 길항제로, 한국에서 여러 허가증이 유효하게 시판되고 있는 비정형 항정신병약입니다. 특히 항우울제 보조요법(치료저항성 우울증)에서 근거가 가장 강합니다.

<!-- review:begin kr-lic-20261125c-aripiprazole-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “한국에서 20건의 허가증이 유효하게 시판되고 있는” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-aripiprazole-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 조현병 2. 양극성 장애와 관련된 급성 조증 및 혼재 삽화의 치료 3. 주요우울장애 치료의 부가요법제 4. 자폐장애와 관련된 과민증 5. 뚜렛장애 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200202888/EE)) |
| 예측 신규 적응증 | Gaze palsy, familial horizontal, with progressive scoliosis |
| TxGNN 예측 점수 | 0.9960 |
| 근거 수준 | L5 (완료된 Phase 3 RCT 다수) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Proceed with Guardrails |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Aripiprazole 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “조현병 및 제1형 양극성 장애의 치료에서 아리피프라졸의 작용기전은 알려져 있지 않다. 아리피프라졸의 효능은 도파민 D 2 및 세로토닌 5-HT 1A 수용체에서의 부분 작용제 활성과 5-HT 2A 수용체에서의 길항제 활성의 조합을 통해 매개될 수 있다.” 영어 원문: "The mechanism of action of aripiprazole in the treatment of schizophrenia and bipolar I disorder is unknown. The efficacy of aripiprazole could be mediated through a combination of partial agonist activity at dopamine D 2 and serotonin 5-HT 1A receptors and antagonist activity at 5-HT 2A receptors." ([DailyMed: Abilify Asimtufii (aripiprazole) prescribing information, Otsuka America Pharmaceutical, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=da4c07fd-1130-4341-bb44-63acfa4162be), 버전 2025-04-04; 확인일 2026-11-19). 알려진 약리 정보에 따르면 aripiprazole은 D2/5-HT1A 부분 작용제이자 5-HT2A 길항제입니다. 도파민과 세로토닌 신호 조절은 항우울제 보조 효과와 양극성 장애에서의 기분 안정화에 대한 타당한 근거가 됩니다.

근거는 항우울제에 불충분하게 반응한 주요 우울장애에 대한 보조요법에서 가장 강합니다. 위약 대조 Phase 3 시험이 여러 건 완료되었고, 대규모 비교 효과 시험(VAST-D)과 다수의 메타분석이 있습니다.

다만 기존 적응증과 작용 기전 항목이 확인되지 않았으므로, 허가사항에서 실제 허가 적응증을 확인한 뒤에야 진정한 재창출인지 판단할 수 있습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00095823](https://clinicaltrials.gov/study/NCT00095823) | Phase 3 | 완료 | 1200 | 항우울제 보조요법 aripiprazole의 14주 이중맹검 위약대조 효능·안전성 시험 |
| [NCT00095758](https://clinicaltrials.gov/study/NCT00095758) | Phase 3 | 완료 | 1151 | 주요 우울장애에서 보조 aripiprazole의 14주 이중맹검 위약대조 시험 |
| [NCT00876343](https://clinicaltrials.gov/study/NCT00876343) | Phase 3 | 완료 | 586 | SSRI/SNRI 병용 보조 aripiprazole 대 위약 비교 시험 |
| [NCT00105196](https://clinicaltrials.gov/study/NCT00105196) | Phase 3 | 완료 | 349 | 항우울제 불완전 반응 환자에서 보조 aripiprazole의 14주 위약대조 시험 |
| [NCT00683852](https://clinicaltrials.gov/study/NCT00683852) | Phase 3 | 완료 | 225 | 감량된 용량의 aripiprazole 보조요법 위약대조 시험 |
| [NCT01421342](https://clinicaltrials.gov/study/NCT01421342) | Phase 3 | 완료 | 1522 | VAST-D: aripiprazole 보조 vs bupropion 보조 vs bupropion 전환 비교 |
| [NCT00095745](https://clinicaltrials.gov/study/NCT00095745) | Phase 3 | 완료 | 1002 | 보조 aripiprazole의 52주 장기 공개 안전성·내약성 시험 |
| [NCT01111539](https://clinicaltrials.gov/study/NCT01111539) | Phase 3 | 조기 종료 | 211 | Aripiprazole/escitalopram 병용요법 이중맹검 시험 (조기 종료로 근거 비중 제한) |
| [NCT00882362](https://clinicaltrials.gov/study/NCT00882362) | Phase 3 | 완료 | 155 | SSRI/SNRI 병용 보조 aripiprazole 장기 투여 안전성·효능 |
| [NCT00080314](https://clinicaltrials.gov/study/NCT00080314) | Phase 3 | 완료 | 400 | 양극성 우울 에피소드에서 aripiprazole 대 위약 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [42090141](https://pubmed.ncbi.nlm.nih.gov/42090141/) | 2026 | 체계적 문헌고찰/네트워크 메타분석 | JAMA Psychiatry | 주요 우울장애 보조 비정형 항정신병약의 효능·안전성 비교 (FDA는 5종 승인) |
| [34986373](https://pubmed.ncbi.nlm.nih.gov/34986373/) | 2022 | 체계적 문헌고찰/네트워크 메타분석 | J Affect Disord | 치료저항성 우울증 보강 요법의 효능과 중단율 비교 |
| [35861202](https://pubmed.ncbi.nlm.nih.gov/35861202/) | 2023 | 체계적 문헌고찰/메타분석 | J Psychopharmacol | 초기 치료저항성 우울증의 보강·병용 치료 근거 평가 |
| [34238049](https://pubmed.ncbi.nlm.nih.gov/34238049/) | 2021 | 체계적 문헌고찰/메타분석 | J Psychopharmacol | 항우울제+SGA vs 에스케타민 vs 리튬 병용요법의 효능·내약성 비교 |
| [39739012](https://pubmed.ncbi.nlm.nih.gov/39739012/) | 2025 | 체계적 문헌고찰/네트워크 메타분석 | Neuropsychopharmacology | 치료저항성 우울증 치료법의 상대적 효과 비교 |
| [36855876](https://pubmed.ncbi.nlm.nih.gov/36855876/) | 2023 | Review | Am J Psychiatry | 치료저항성 우울증에서 항정신병약의 위치 |
| [37149344](https://pubmed.ncbi.nlm.nih.gov/37149344/) | 2023 | Review | Psychiatr Clin North Am | 비정형 항정신병약은 가장 많이 연구된 보강제이며 aripiprazole 등이 포함됨 |
| [37815563](https://pubmed.ncbi.nlm.nih.gov/37815563/) | 2023 | Review | JAMA | 양극성 장애의 진단과 치료 |
| [42283956](https://pubmed.ncbi.nlm.nih.gov/42283956/) | 2026 | 네트워크 메타분석 | Adv Ther | 우울장애 보조요법으로 승인된 비정형 항정신병약 간 비교 |
| [25963405](https://pubmed.ncbi.nlm.nih.gov/25963405/) | 2016 | 리뷰 | Asia Pac Psychiatry | 비정형 항정신병약은 항정신병 용량 이하에서 항우울 효과를 보임 |

참고: PMID 38669232(aripiprazole/bupropion 메타분석)는 철회된 논문이므로 근거로 사용하지 않았습니다.

<!-- review:begin kr-lt-20261225-aripiprazole-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Aripiprazole을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00926835](https://clinicaltrials.gov/study/NCT00926835) | Effect of Antidepressants on the Treatment for Korean Major Depressive Disorder Patients | Phase 4 | Terminated | 692 | Clinical research center for depression | 2009-05 – 2015-07 |
| [NCT00304616](https://clinicaltrials.gov/study/NCT00304616) | SWitching to Abilify Trial (SWAT) | Phase 4 | Completed | 500 | Asan Medical Center | 2004-10 – 2007-10 |
| [NCT00304655](https://clinicaltrials.gov/study/NCT00304655) | Acute Psychosis Treatment in the Long Term, Unitary Group Study (APLUS) | Phase 4 | Completed | 300 | Seoul National University Hospital | 2004-07 – 2007-10 |
| [NCT00545142](https://clinicaltrials.gov/study/NCT00545142) | Abilify in Bipolar Disorder for 6 Weeks Treatment Effectiveness | Phase 4 | Completed | 280 | St. Mary's hospital | 2007-10 – 2010-06 |
| [NCT03376763](https://clinicaltrials.gov/study/NCT03376763) | MAintain the Efficacy and Safety in Treatment of Schizophrenia After Switching to Long-acTing Injectable aRipiprazole From Oral Atypical Antipsychotic… | Phase 4 | Completed | 201 | Gongju National Hospital · Hanyang University Guri Hospital · Cha Bundang Medical Center 외 24곳 | 2017-11-21 – 2021-11-19 |
| [NCT00545675](https://clinicaltrials.gov/study/NCT00545675) | Abilify in Bipolar Disorder for 24 Weeks Treatment Effectiveness | Phase 4 | Completed | 146 | St. Mary's Hospital | 2007-12 – 2010-07 |
| [NCT00352339](https://clinicaltrials.gov/study/NCT00352339) | The New Strategy for Pharmacological Treatment in People With Schizophrenia | Phase 4 | Unknown | 90 | Dongrae Hospital · Dongseo Hospital | 2006-08 – 2010-12 |
| [NCT03839251](https://clinicaltrials.gov/study/NCT03839251) | Effectiveness of Aripiprazole Long-acting Injection in Recent Onset and Chronic Schizophrenia Patients | Phase 4 | Completed | 82 | Department of Psychiatry, Inje University Haeundae Paik Hospital · Department of Psychiatry, Kyungpook National University Hospital · Department of Psychiatry, Yeungnam University Medical Center 외 2곳 | 2018-06-01 – 2020-09-30 |
| [NCT02069977](https://clinicaltrials.gov/study/NCT02069977) | Study to Evaluate the Efficacy and Safety of Aripiprazole | Phase 4 | Unknown | 79 | Inje University Ilsan Paik Hospital · Samsung Medical Center · Asan Medical Center | 2014-02 – 2016-02 |
| [NCT00328367](https://clinicaltrials.gov/study/NCT00328367) | Aripiprazole Augmentation for Clozapine-Treated Patients With Refractory Schizophrenia | Phase 4 | Completed | 61 | Seoul National University Hospital | 2005-12 – 2008-02 |
| [NCT01026584](https://clinicaltrials.gov/study/NCT01026584) | Efficacy and Safety of Aripiprazole in First Episode Psychosis | Phase 4 | Completed | 55 | Department of Psychiatry, Kangwon National University College of Medicine · Department of Psychiatry, Kyungpook national University School of Medicine · Department of Psychiatry, Eulji University, School of Medicine 외 10곳 | 2009-10 – 2012-02 |
| [NCT01696617](https://clinicaltrials.gov/study/NCT01696617) | Aripiprazole (Abilify®) as an Adjunctive Treatment for Inadequate Response in Major Depressive Disorder | Phase 4 | Completed | 46 | Seoul National University Hospital | 2012-02-10 – 2019-02 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 31건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-aripiprazole-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200202888 | 아빌리파이정5밀리그램(아리피프라졸) | 청색의 장방형 정제(각인 A-007 5) | 한국오츠카제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200202888/EE) | 유효 |
| 200202889 | 아빌리파이정10밀리그램(아리피프라졸) | 분홍색의 장방형 정제(각인 A-008 10) | 한국오츠카제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200202889/EE) | 유효 |
| 201309520 | 아빌리파이오디정10밀리그램(아리피프라졸) | 분홍색의 반점이 있는 원형정제(각인 A640, 10) | 한국오츠카제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201309520/EE) | 유효 |
| 202500429 | 아빌리파이아심투파이주사960밀리그램(아리피프라졸일수화물) | 흰색의 현탁액이 무색 반투명한 플라스틱 프리필드시린지에 든 서방형 주사제… | 한국오츠카제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500429/EE) | 유효 |
| 201102477 | 아리피졸정10밀리그램(아리피프라졸) | 분홍색의 장방형 정제 | 환인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201102477/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

주요 허가 5건만 표시했습니다(허가 건수와 상태는 빠른 개요 참조). 수출용 허가(종근당, 신풍제약)도 포함되어 있습니다.

<!-- review:begin kr-lic-20261125c-aripiprazole-2 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “전체 20건 중 주요 허가 5건만 표시했습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-aripiprazole-2 -->

<!-- review:begin kr-lf-20261225-aripiprazole-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Aripiprazole의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M096829]아리피프라졸 | 17 |
| 주성분 (MFDS 원문) | [M263313]아리피프라졸일수화물 | 2 |
| 업체 | 한국오츠카제약(주) | 7 |
| 업체 | 현대약품(주) | 3 |
| 업체 | 환인제약(주) | 2 |
| 업체 | 명인제약(주) | 2 |
| 업체 | (주)종근당 | 2 |
| 업체 | 그 밖에 3종 | 3 |
| 제형 구성 | 단일제 | 19 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-aripiprazole-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 일부를 아래에 정리했습니다.
  - **Major**: Bupropion
  - **Moderate**: 혈당강하제(Acarbose, Metformin, Pioglitazone, Canagliflozin, Alogliptin, Albiglutide, Acetohexamide, Chlorpropamide), Epinephrine, 항콜린제(Atropine, Hyoscyamine, Clidinium), Clarithromycin, Cimetidine, Famotidine, Cisapride, Aprepitant, Loperamide, Clotrimazole
- **지식그래프 기반 금기 관련 질환**(허가문서가 아닌 TxGNN 지식그래프 기준): 기립저혈압, 간질, 고혈당·당뇨병·당뇨병성 케톤산증, 호중구감소증·무과립구증·백혈구감소증, 고지혈증, 비만, 심근경색·관상동맥질환, 심장 전도 질환, 급성 심정지, 신경이완제 악성 증후군, 뇌혈관 질환 등
- 이 약은 병용 시 충동·강박 행동(예: 발모광 사례 보고)을 유발할 수 있다는 보고가 있습니다.

허가사항의 경고·금기 항목은 이번 데이터에서 확인되지 않았으므로, 허가사항 원문을 반드시 참조하세요.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
항우울제 보조요법으로서 완료된 위약대조 Phase 3 시험이 다수 있고 대규모 비교 시험과 여러 메타분석이 뒷받침하여 근거 수준은 L1입니다. 다만 허가 적응증과 작용 기전 데이터가 확인되지 않았고, 안전성 관련 허가 정보가 없어 조건부 진행이 적절합니다.

**진행하려면 필요한 것:**
- MFDS 허가사항 PDF를 내려받아 허가 적응증, 경고, 금기 확인 (현재 차단성 데이터 공백)
- DrugBank에서 작용 기전(MOA) 데이터 확보
- 허가 적응증에 우울증 보조요법이 이미 포함되는지 확인하여 진정한 재창출 여부 판정
- 대사·심혈관 위험, 호중구감소증, 기립저혈압 등 지식그래프 금기 질환에 대한 모니터링 계획 수립
- Bupropion 등 주요 상호작용 약물의 병용 관리 지침 마련

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Abilify Asimtufii (aripiprazole) prescribing information, Otsuka America Pharmaceutical, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=da4c07fd-1130-4341-bb44-63acfa4162be) |
| 2026-11-25 | 허가 건수: “한국에서 20건의 허가증이 유효하게 시판되고 있는” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-25 | 허가 건수: “전체 20건 중 주요 허가 5건만 표시했습니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

