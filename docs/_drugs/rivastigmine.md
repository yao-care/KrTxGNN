---
layout: default
title: Rivastigmine
parent: 모델 예측만 (L5)
nav_order: 662
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Rivastigmine: 예측 신규 적응증 녹내장 (Glaucoma) (근거 수준 L5). 기존 적응증: 경도 내지 중등도의 알츠하이머형 치매 또는 파킨슨병과 관련된 치매의 대증적 치료 중증 알츠하이머형 치매의…"
monitor_inn: "RIVASTIGMINE"
predicted_indications: ["glaucoma"]
---

# Rivastigmine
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

## Rivastigmine: 알츠하이머형 치매에서 녹내장으로
{: .text-alpha }

## 한 문장 요약

Rivastigmine은 콜린에스테라제 억제제 계열 약물로, 한국에서 패취제와 캡슐제 형태로 허가되어 시판되고 있습니다. TxGNN 모델은 **녹내장(Glaucoma)**에 효과가 있을 수 있다고 예측하며, 현재 등록된 임상시험은 없고 **3편의 문헌**(토끼 전임상 연구 1편 포함)이 이 방향을 간접적으로 지지합니다.

<!-- review:begin kr-lic-20261201f-rivastigmine-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “한국에서 패취제 형태로 허가되어 시판되고 있습니다.” 정정: 원래 문장은 일부 허가 품목만 보고 제형을 단정하거나 일부 제형만 적었습니다. 같은 성분의 허가 품목 전체(원래 수집 규칙으로 집계된 품목; 식품의약품안전처 품목허가 상세 자료 2026-03과 현행 nedrug 허가 목록)의 제형으로 확인해 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201f-rivastigmine-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 경도 내지 중등도의 알츠하이머형 치매 또는 파킨슨병과 관련된 치매의 대증적 치료 중증 알츠하이머형 치매의 대증적 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201401412/EE)) |
| 예측 신규 적응증 | 녹내장 (Glaucoma) |
| TxGNN 예측 점수 | 0.9927 |
| 근거 수준 | L5 (전임상·기전 연구 수준) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

Rivastigmine은 아세틸콜린에스테라제와 부티릴콜린에스테라제를 억제하는 콜린에스테라제 억제제입니다. 미국 FDA가 승인한 Rivastigmine 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “리바스티그민의 정확한 작용기전은 알려져 있지 않으나, 콜린성 기능을 증강시킴으로써 치료 효과를 나타내는 것으로 생각된다. 이는 콜린에스테라제에 의한 아세틸콜린의 가수분해를 가역적으로 억제하여 아세틸콜린의 농도를 증가시킴으로써 이루어진다.” 영어 원문: "Although the precise mechanism of action of rivastigmine is unknown, it is thought to exert its therapeutic effect by enhancing cholinergic function. This is accomplished by increasing the concentration of acetylcholine through reversible inhibition of its hydrolysis by cholinesterase." ([DailyMed: rivastigmine tartrate prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=52781229-ee82-43f9-a113-4419a611978d), 버전 2025-11-11; 확인일 2026-11-19).

눈에서 콜린 작용이 강화되면 섬유주(trabecular meshwork)와 섬모체근 수축을 통해 방수 배출이 늘어날 수 있습니다. 이는 pilocarpine 같은 부교감신경 작용제가 안압을 낮추는 방식과 유사합니다. 토끼에서 rivastigmine을 점안했을 때 안압이 감소했다는 연구가 있어 생물학적 개연성을 뒷받침합니다. 2024년 콜린 작용제와 안압 감소에 관한 계통 유전학·분자 수준 리뷰도 간접적인 근거를 제공합니다.

다만 TxGNN 점수(0.9927)는 컴퓨터 예측값일 뿐이며, 사람 대상 데이터는 없습니다. 따라서 기전 연결은 검증된 것이 아니라 추정 단계입니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [10673128](https://pubmed.ncbi.nlm.nih.gov/10673128/) | 2000 | 전임상 (토끼, 점안) | J Ocul Pharmacol Ther | 선택적 아세틸콜린에스테라제 억제제인 rivastigmine 점안이 정상 안압 토끼에서 안압을 낮추는지 평가한 연구 |
| [39130374](https://pubmed.ncbi.nlm.nih.gov/39130374/) | 2024 | 리뷰 (계통 유전학·기전) | Front Mol Biosci | 콜린 작용제의 안압 감소 효과와 전안부 콜린계를 다룬 리뷰. M3 수용체 작용제의 전신 콜린성 부작용이 한계로 제시됨 |
| [27967267](https://pubmed.ncbi.nlm.nih.gov/27967267/) | 2017 | 리뷰 (특허 문헌) | Expert Opin Ther Pat | 아세틸콜린에스테라제 억제제와 재활성화제의 특허 동향. 경미한 억제가 알츠하이머병, 중증근무력증, 녹내장 등에서 치료적 의미가 있다고 언급 |

임상시험 등록은 현재 없습니다.

<!-- review:begin kr-lt-20261225-rivastigmine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Rivastigmine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00731224](https://clinicaltrials.gov/study/NCT00731224) | Compliance and Tolerability of Rivastigmine Transdermal Patch 10 cm² in Patients With Probable Alzheimer's Disease. | Phase 4 | Completed | 380 | Novartis Investigative Site | 2008-07 – 2011-10 |
| [NCT01025466](https://clinicaltrials.gov/study/NCT01025466) | Exelon Patch and Combination With Memantine Comparative Trial | Phase 4 | Completed | 206 | Soonchunhyang University Hospital · The Catholic University of Korea Hospital · Donga University Hospital 외 23곳 | 2008-12 – 2010-04 |
| [NCT00099242](https://clinicaltrials.gov/study/NCT00099242) | Efficacy and Safety of the Rivastigmine Transdermal Patch in Patients With Probable Alzheimer's Disease | Phase 3 | Completed | 1040 | Jungbuk · KyungKi-province · Seoul | 2003-11 – 2006-01 |
| [NCT01677754](https://clinicaltrials.gov/study/NCT01677754) | A Study of RO4602522 in Participants With Moderate Severity Alzheimer Disease on Background Alzheimer Disease Therapy | Phase 2 | Completed | 542 | Dong-A University Hospital · Seoul National University Bundang Hospital · Ajou University Hospital 외 6곳 | 2012-10-24 – 2015-06-12 |
| [NCT06537076](https://clinicaltrials.gov/study/NCT06537076) | Safety and Efficacy of AR1005 in Patients with Lewy Body Disease | Phase 2 | Unknown | 60 | Severance Hospital | 2024-01-01 – 2025-12 |
| [NCT01380288](https://clinicaltrials.gov/study/NCT01380288) | Cognitive Changes in Alzheimer's Disease Patients Associated With or Without White Matter Changes After Rivastigmine | N/A | Completed | 300 | Holy Family Hospital, The Catholic Univerisy of Korea, School of Medicine · Busan National University Hospital · Busan Paik Hospital, Inje University College of Medicine 외 13곳 | 2011-06 – 2017-12-31 |
| [NCT02063269](https://clinicaltrials.gov/study/NCT02063269) | Brain Changes by Rivastigmine According to Butyrylcholinesterase Alleles | N/A | Terminated | 57 | Seoul Metropolitan Government Seoul National University Boramae Medical Center | 2014-02 – 2018-12-14 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 7건이 확인되었고 그중 7건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-rivastigmine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201401412 | 리바덤패취10(리바스티그민) | 점착층에 사각형 베이지색 보호 필름과 피복체가 부착된 10 ㎠ 크기의 패… | 아이큐어(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201401412/EE) | 유효 |
| 200712637 | 엑셀론패취5(리바스티그민) | 이중 점착층에 원형 베이지색 보호필름과 직사각형의 박리지가 부착된 5㎠… | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200712637/EE) | 유효 |
| 202502150 | 리셀톤멀티데이패취51.84밀리그램(리바스티그민) | RID-TDS 9.5mg/24h이 파란색 글씨로 인쇄되어 있는 가로x세로… | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502150/EE) | 유효 |
| 201307729 | 디누보패취5(리바스티그민) | 약물을 함유한 점착층에 연한 노랑색의 보호필름과 투명한 박리지가 부착된… | 신일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307729/EE) | 유효 |
| 201803070 | 엑셀리바패취15(리바스티그민) | 이중 점착층에 흰색 반투명한 원형 보호필름과 엠보싱 처리된 사각형의 이형… | 대웅바이오(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201803070/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

허가 건수와 상태는 빠른 개요와 위 표에 있습니다. 이 중 일부는 수출용입니다. 이 페이지의 허가 자료는 경피 패취제이며(리바스티그민타르타르산염 캡슐제도 별도로 허가되어 있음), 안과용 제형은 없습니다.

<!-- review:begin kr-lic-20261124c-rivastigmine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “전체 20건 모두 단일제이며 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-rivastigmine-1 -->

<!-- review:begin kr-lic-20261201f-rivastigmine-2 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “모든 제형이 경피 패취제이며, 안과용 제형은 없습니다.” 정정: 원래 문장은 일부 허가 품목만 보고 제형을 단정하거나 일부 제형만 적었습니다. 같은 성분의 허가 품목 전체(원래 수집 규칙으로 집계된 품목; 식품의약품안전처 품목허가 상세 자료 2026-03과 현행 nedrug 허가 목록)의 제형으로 확인해 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201f-rivastigmine-2 -->

<!-- review:begin kr-lf-20261225-rivastigmine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Rivastigmine의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M220029]리바스티그민 | 20 |
| 업체 | 신신제약(주) | 5 |
| 업체 | 명인제약(주) | 4 |
| 업체 | 아이큐어(주) | 2 |
| 업체 | 신일제약(주) | 1 |
| 업체 | 환인제약(주) | 1 |
| 업체 | 그 밖에 7종 | 7 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-rivastigmine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 그중 주요 항목은 다음과 같습니다.
  - **Major**: Bupropion
  - **Moderate**: Famotidine, Ranitidine, Cimetidine, Atropine, Hyoscyamine, Glycopyrronium, Dicyclomine, Trospium(항콜린제 다수), Loperamide, Metronidazole, Clarithromycin, Levofloxacin, Dolasetron, Palonosetron 등
  - 항콜린제와는 약리학적으로 작용이 상쇄될 수 있습니다.
- **지식 그래프 기반 금기 관련 질환** (허가사항이 아닌 모델의 지식 그래프에서 추출): 간질, 기저핵 질환, 천식, 만성폐쇄성폐질환, 활동성 소화성 궤양, 요로 폐쇄, 동기능부전증후군, 방실차단, 심장 전도 질환, 급성 심정지, 파킨슨병, 설사성 질환, 신경성 식욕부진증, 안검경련, 국소 손 근긴장이상 등
- 허가사항 기준의 경고 및 금기 정보는 이번 자료에 포함되어 있지 않으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
녹내장에 대한 근거는 토끼 점안 연구와 기전 리뷰 등 전임상·간접 근거에 그치며, 사람 대상 임상시험은 없습니다. 또한 한국 허가 제형은 경피 패취제와 캡슐제여서 안과 국소 투여를 위한 별도 제형 개발이 필요하고, 허가사항 기반 안전성 정보도 확보되지 않았습니다.

<!-- review:begin kr-lic-20261201f-rivastigmine-3 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “또한 한국 허가 제형이 모두 경피 패취제여서” 정정: 원래 문장은 일부 허가 품목만 보고 제형을 단정하거나 일부 제형만 적었습니다. 같은 성분의 허가 품목 전체(원래 수집 규칙으로 집계된 품목; 식품의약품안전처 품목허가 상세 자료 2026-03과 현행 nedrug 허가 목록)의 제형으로 확인해 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201f-rivastigmine-3 -->

**진행하려면 필요한 것:**
- 허가사항(첨부문서)에서 경고·금기 정보 확보 (안전성 선별의 필수 선행 조건)
- DrugBank 등에서 상세 작용 기전(MOA) 데이터 확보
- 녹내장 모델에서의 추가 전임상 연구 및 점안 제형의 안전성·안구 투과성 평가
- 사람 대상 임상시험 설계 가능성 검토
- 기존 허가 적응증의 구체적 내용 확인 (허가 문서 파싱)
- 서맥·방실차단 등 심혈관계 위험과 항콜린제 병용 등 약물 상호작용에 대한 고려

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: rivastigmine tartrate prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=52781229-ee82-43f9-a113-4419a611978d) |
| 2026-11-24 | 단일·복합 표기: “전체 20건 모두 단일제이며 유효 상태입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | 제형: 패취제 외에 캡슐제 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | 「모든 제형이 패취제」→ 패취제, 캡슐제도 별도 허가 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | 「모두 경피 패취제」→ 패취제와 캡슐제 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 7건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

