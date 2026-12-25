---
layout: default
title: Chlorthalidone
parent: 모델 예측만 (L5)
nav_order: 207
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Chlorthalidone: 예측 신규 적응증 원발성 유전성 녹내장 (Primary hereditary glaucoma) (근거 수준 L5). 기존 적응증: 1. 본태고혈압, 신장성고혈압, 수축기고혈압 2. 경증 ∼ 중등도 만성 안정심부전(NYHA…"
monitor_inn: "CHLORTHALIDONE"
predicted_indications: ["primary hereditary glaucoma", "open-angle glaucoma", "malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease", "acute pulmonary heart disease", "congenital hypotrichosis milia"]
---

# Chlorthalidone
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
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

## Chlorthalidone: 고혈압에서 원발성 유전성 녹내장으로
{: .text-alpha }

## 한 문장 요약

Chlorthalidone은 티아지드계 이뇨제로, 한국에서 단일제 및 로사르탄 복합제로 시판 중입니다. 허가 적응증 원문은 이번 데이터에 파싱되어 있지 않아, 고혈압 계열 약물이라는 일반적 지식에 근거해 해석했습니다.
TxGNN 모델은 **원발성 유전성 녹내장(Primary hereditary glaucoma)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 모델 예측만 존재하는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 본태고혈압, 신장성고혈압, 수축기고혈압 2. 경증 ∼ 중등도 만성 안정심부전(NYHA functional class II or III) 3. 부종(간경변, 신질환) ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500118/EE)) |
| 예측 신규 적응증 | 원발성 유전성 녹내장 (Primary hereditary glaucoma) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Chlorthalidone 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “클로르탈리돈은 항고혈압 활성을 갖는 장시간 작용형 경구 이뇨제이다. 클로르탈리돈과 벤조티아디아진(티아지드)계 이뇨제의 이뇨 효과는 유사한 기전에서 비롯되는 것으로 보이며, 클로르탈리돈과 티아지드계 약물의 최대 효과도 유사한 것으로 보인다.” 영어 원문: "Chlorthalidone is a long-acting oral diuretic with antihypertensive activity. The diuretic effects of chlorthalidone and the benzothiadiazine (thiazide) diuretics appear to arise from similar mechanisms and the maximal effect of chlorthalidone and the thiazides appear to be similar." ([DailyMed: Thalitone (chlorthalidone) prescribing information, Casper Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc5a0299-115b-4e60-bb3f-c75a95c51c15), 버전 2026-06-25; 확인일 2026-11-19). Chlorthalidone은 티아지드 유사 이뇨제로 알려져 있으며, 신장에서 나트륨과 수분 재흡수를 줄여 혈압과 체액량을 낮춥니다.

녹내장과의 연관성은 안압 조절에 관여하는 방수 역학이나 이온·체액 수송을 통한 간접 영향 정도로만 추정할 수 있습니다. 이는 가설 수준이며, 티아지드 유사 이뇨제는 확립된 녹내장 치료제가 아닙니다. 점수가 높더라도 이는 모델 예측일 뿐, 실제 근거로 이어지지 않았습니다.

참고로 같은 예측 목록에서 상대적으로 가장 근거가 있는 항목은 **만성 폐성심(chronic pulmonary heart disease)**입니다(점수 0.9982, 근거 수준 L4). 울혈성 심부전에서 이뇨 효과를 보고한 1967년 문헌이 있으나, 간접적이고 오래된 자료입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-chlorthalidone-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Chlorthalidone을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06041529](https://clinicaltrials.gov/study/NCT06041529) | Study to Evaluate the Efficacy and Safety of TEL/AML/CTD in Elderly Patients With Essential Hypertension | Phase 4 | Active Not Recruiting | 198 | Wonju Severance Christian Hospital · The Catholic University of Korea Bucheon St.Mary's Hospital · Pusan National University Yangsan Hospital 외 12곳 | 2023-10-18 – 2026-02-28 |
| [NCT03226340](https://clinicaltrials.gov/study/NCT03226340) | S-amlodipine+Chlorthalidone vs S-amlodipine+Telmisartan in Hypertension | Phase 4 | Unknown | 170 | Hallym University Medical Center · Kyung Hee University Hospital · Samsung Medical Center 외 6곳 | 2015-12-02 – 2018-03-31 |
| [NCT03666351](https://clinicaltrials.gov/study/NCT03666351) | Study to Evaluate the Effect on Improvement of LVH by the Control of BP in Hypertension Patients With AV Disease | Phase 4 | Completed | 128 | 10 Institutions Including Asan Medical Center | 2018-10-18 – 2022-07-25 |
| [NCT02496910](https://clinicaltrials.gov/study/NCT02496910) | PK Study of YH22162 FDC Compared to Combination of Twynsta and Hygroton | Phase 1 | Completed | 180 | Chonbuk National University Hospital | 2015-06 – 2015-09 |
| [NCT03662620](https://clinicaltrials.gov/study/NCT03662620) | Clinical Trial to Compare the Safety and Pharmacokinetics of YH22162 in Healthy Volunteers | Phase 1 | Completed | 67 | Chonbuk National University Hospital | 2018-10-05 – 2018-12-22 |
| [NCT02152969](https://clinicaltrials.gov/study/NCT02152969) | Drug-drug Interaction Study (Telmisartan, Amlodipine, Chlorthalidone) | Phase 1 | Completed | 66 | The Catholic University of Korea Seoul St.Mary's Hospital | 2014-05 – 2014-11 |
| [NCT01806363](https://clinicaltrials.gov/study/NCT01806363) | Pharmacokinetic Interactions and Safety Study of Telmisartan and Chlorthalidone | Phase 1 | Completed | 60 | Kyungpook national university hospital Clionical center | 2012-11 – 2013-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 7건이 확인되었고 그중 7건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-chlorthalidone-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202500118 | 클로베네정25밀리그램(클로르탈리돈) | 분홍색의 장방형 정제 | (주)다림바이오텍 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500118/EE) | 유효 |
| 202202296 | 클로잘탄정100/12.5밀리그램(로사르탄,클로르탈리돈) | 노란색의 타원형 필름코팅정 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202202296/EE) | 유효 |
| 200302309 | 하이그로톤정25밀리그램(클로르탈리돈) | 연분홍색의 원형정제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200302309/EE) | 유효 |
| 202301412 | 클로잘탄정50/6.25밀리그램(로사르탄,클로르탈리돈) | 분홍색의 타원형 필름코팅정 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202301412/EE) | 유효 |
| 202202297 | 클로잘탄정50/12.5밀리그램(로사르탄,클로르탈리돈) | 흰색의 타원형 필름코팅정 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202202297/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-chlorthalidone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Chlorthalidone의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040615]클로르탈리돈\|[M090395]텔미사르탄\|[M222875]암로디핀베실산염 | 5 |
| 주성분 (MFDS 원문) | [M040615]클로르탈리돈\|[M249673]로사르탄칼륨 | 3 |
| 주성분 (MFDS 원문) | [M040615]클로르탈리돈\|[M249673]로사르탄칼륨\|[M246033]암로디핀캄실산염 | 3 |
| 주성분 (MFDS 원문) | [M040615]클로르탈리돈\|[M090395]텔미사르탄\|[M251686]에스암로디핀니코틴산염 | 3 |
| 주성분 (MFDS 원문) | [M040615]클로르탈리돈 | 2 |
| 주성분 (MFDS 원문) | [M040615]클로르탈리돈\|[M265937]아질사르탄메독소밀칼륨 | 2 |
| 주성분 (MFDS 원문) | 그 밖에 2종 | 2 |
| 업체 | 한미약품(주) | 7 |
| 업체 | 한림제약(주) | 4 |
| 업체 | (주)유한양행 | 4 |
| 업체 | (주)셀트리온제약 | 2 |
| 업체 | (주)다림바이오텍 | 1 |
| 업체 | 그 밖에 2종 | 2 |
| 제형 구성 | 복합제 | 18 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-chlorthalidone-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이번 데이터에서 총 100건의 상호작용이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - **주의 필요(Major)**: Cisapride, Dolasetron
  - **중등도(Moderate)**: Acarbose, Metformin, Alogliptin, Albiglutide 등 혈당강하제, Hydrocortisone, Dexamethasone, Triamcinolone 등 코르티코스테roid, Omeprazole, Rabeprazole, Amphotericin B, Bupropion, Morphine, Cholecalciferol
  - **경미(Minor)**: Doxycycline, Atropine, Hyoscyamine
- **지식그래프상 금기 관련 질환** (허가사항 문구가 아닌 모델 지식그래프 기준): 간부전, 신장 질환, 무뇨증, 통풍, 고요산혈증, 제2형 당뇨병, 고칼슘혈증, 칼륨 결핍, 천식, 전신홍반루푸스, 췌장염, 소화성 궤양, 건선, 심근경색 등.

허가사항의 경고 및 금기 문구는 이번 데이터에 포함되지 않았으므로, 허가사항을 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
녹내장 예측은 TxGNN 점수만 높을 뿐 임상시험과 문헌이 전혀 없고, 기전적 연결도 가설 수준입니다. 허가 적응증과 작용 기전 데이터도 비어 있어 안전성 검토를 진행할 수 없는 상태입니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(적응증, 경고, 금기)의 PDF 본문 확보 및 파싱
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 안압 및 방수 역학에 대한 전임상·기전 연구 검토 문헌 조사
- 근거가 상대적으로 나은 만성 폐성심 등 다른 예측 적응증을 우선 검토할지 판단

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Thalitone (chlorthalidone) prescribing information, Casper Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc5a0299-115b-4e60-bb3f-c75a95c51c15) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 7건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

