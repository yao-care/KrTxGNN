---
layout: default
title: Febuxostat
parent: 중등도 근거 (L3-L4)
nav_order: 339
evidence_level: L4
indication_count: 3
last_modified_at: 2026-11-24
description: "Febuxostat: 예측 신규 적응증 신성 저요산혈증 (Hypouricemia, renal) (근거 수준 L4). 기존 적응증: 통풍환자에서의 만성적 고요산혈증의 치료"
monitor_inn: "FEBUXOSTAT"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "Lesch-Nyhan syndrome"]
---

# Febuxostat
{: .fs-9 }

근거 수준: **L4** | 예측 적응증: **3** 건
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

## Febuxostat: 통풍·고요산혈증에서 신성 저요산혈증으로
{: .text-alpha }

## 한 문장 요약

Febuxostat은 비퓨린계 선택적 잔틴 산화효소(xanthine oxidase) 억제제로, 혈중 요산을 낮추는 약물로 한국에서 시판되고 있습니다.
TxGNN 모델은 **신성 저요산혈증(Hypouricemia, renal)**에 효과가 있을 수 있다고 예측하지만, 이미 요산이 낮은 질환이라 치료적 근거가 불명확합니다. 현재 **1건의 임상시험**(관련성 낮음)과 **2편의 문헌**(리뷰 및 증례)이 있을 뿐입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 통풍환자에서의 만성적 고요산혈증의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201601898/EE)) |
| 예측 신규 적응증 | 신성 저요산혈증 (Hypouricemia, renal) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L4 (기전 연구·증례 수준, 근거 약함) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Febuxostat 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “잔틴 산화효소 억제제인 ULORIC은 혈청 요산을 감소시킴으로써 치료 효과를 나타낸다. ULORIC은 치료 농도에서 퓨린 및 피리미딘의 합성과 대사에 관여하는 다른 효소들은 억제하지 않을 것으로 예상된다.” 영어 원문: "ULORIC, a xanthine oxidase inhibitor, achieves its therapeutic effect by decreasing serum uric acid. ULORIC is not expected to inhibit other enzymes involved in purine and pyrimidine synthesis and metabolism at therapeutic concentrations." ([DailyMed: Uloric (febuxostat) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=54de10ef-fe5f-4930-b91d-6bbb04c664bd), 버전 2025-12-24; 확인일 2026-11-19). 알려진 정보에 따르면 febuxostat은 비퓨린계 선택적 잔틴 산화효소 억제제로, 요산 생성을 줄여 혈중 요산을 낮춥니다.

신성 저요산혈증은 URAT1, GLUT9 등 신장 요산 재흡수 기능 이상으로 혈중 요산이 이미 낮은 상태입니다. 요산을 더 낮추는 것은 치료 목적에 맞지 않고 오히려 해로울 수 있습니다.

유일하게 가능한 연결고리는 간접적입니다. 신성 저요산혈증에 흔히 동반되는 운동 유발 급성 신손상(EIAKI)을 잔틴 산화효소 억제가 산화 스트레스와 요중 요산 부하를 줄여 예방할 수 있다는 가설입니다. 이는 리뷰·증례 수준의 가설이며, 높은 TxGNN 점수는 요산 대사 경로의 네트워크 근접성을 반영했을 가능성이 큽니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT04398251](https://clinicaltrials.gov/study/NCT04398251) | Phase 4 | 불명 | 100 | 고요산혈증 동반 결석 환자에서 요산 조절이 결석 재발과 신기능에 미치는 영향 탐색. 신성 저요산혈증과의 직접 연관은 확인되지 않음 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [31650389](https://pubmed.ncbi.nlm.nih.gov/31650389/) | 2020 | Review | Clinical Rheumatology | 저요산혈증(혈청 요산 2 mg/dL 미만)의 원인과 임상 양상을 정리한 서술적 리뷰 |
| [36754409](https://pubmed.ncbi.nlm.nih.gov/36754409/) | 2023 | Case report | Internal Medicine | URAT1 변이를 가진 신성 저요산혈증 청소년 축구선수의 반복적 EIAKI에서, 수분 공급만으로 예방이 안 되어 비퓨린계 잔틴 산화효소 억제제 사용을 보고 |

<!-- review:begin kr-lt-20261225-febuxostat-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Febuxostat을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06622603](https://clinicaltrials.gov/study/NCT06622603) | the Effects of Febuxostat Dose Tapering in Gout Patients Optimally Controlled for 5 Years or More | Phase 4 | Recruiting | 59 | Seoul National University Bundang Hospital | 2025-09-10 – 2027-08-19 |
| [NCT05815901](https://clinicaltrials.gov/study/NCT05815901) | A Therapeutic Confirmatory Study of Epaminurad Versus Febuxostat in Gout Patients | Phase 3 | Completed | 612 | Inha University Hospital | 2023-03-21 – 2026-04-23 |
| [NCT05575297](https://clinicaltrials.gov/study/NCT05575297) | A Drug-drug Interaction Study to Evaluate the Effect of Rifampicin and Febuxostat on the Pharmacokinetics of Methotrexate in Healthy Subjects | Phase 1 | Completed | 12 | Seoul National University Bundang Hospital | 2021-12-20 – 2022-05-09 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-febuxostat-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201601898 | 패북소정80밀리그램(페북소스타트) | 연한 황색~황색의 장방형 필름코팅정 | 알리코제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201601898/EE) | 유효 |
| 201705174 | 페북센정40밀리그램(페북소스타트) | 흰색 내지 미황색의 원형 필름코팅정 | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201705174/EE) | 유효 |
| 201603150 | 페북손정40밀리그램(페북소스타트) | 흰색 내지 미황색의 원형 필름코팅정 | (주)킴스제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201603150/EE) | 유효 |
| 202001230 | 페북엠정80밀리그램(페북소스타트) | 연한 황색~황색의 장방형 필름코팅정 | (주)마더스제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202001230/EE) | 유효 |
| 201507074 | 페북틴정80밀리그램(페북소스타트) | 한면에 분할선이 있는 연한 노란색∼노란색의 장방형 필름코팅정제 | (주)비보존제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201507074/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-febuxostat-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Febuxostat의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M245186]페북소스타트 | 10 |
| 주성분 (MFDS 원문) | [M245171]페북소스타트 | 9 |
| 주성분 (MFDS 원문) | [M245172]페북소스타트 | 1 |
| 업체 | 알리코제약(주) | 2 |
| 업체 | 한국코러스(주) | 2 |
| 업체 | (주)비보존제약 | 2 |
| 업체 | (주)서울제약 | 2 |
| 업체 | 한림제약(주) | 2 |
| 업체 | 그 밖에 10종 | 10 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-febuxostat-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 22건이 조회되었습니다. 주요(Major) 상호작용은 다음과 같습니다.
  - Mercaptopurine
  - Azathioprine
  - Leflunomide
  - Teriflunomide

  이 외에 중등도(Moderate) 상호작용으로 theophylline 계열(dyphylline, aminophylline, oxtriphylline 포함), methotrexate, tioguanine, epirubicin, 인터페론 베타 제제 등이 있습니다.
- **지식그래프 기반 금기 시사 질환**: 뇌졸중, 뇌혈관 질환, 뇌경색, 심근경색, 관상동맥 혈전증, 혈색소병증. 이는 라벨 문구가 아니라 지식그래프 상의 연관이므로 허가사항 확인이 필요합니다.
- **신규 적응증 관련 주의**: 잔틴 산화효소를 강하게 억제하면 하이포잔틴·잔틴이 축적되어 잔틴 신병증이나 결석 위험이 있을 수 있습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
신성 저요산혈증은 이미 요산이 낮은 질환이라 요산 저하제의 치료 논리가 약하고, 근거는 증례 1건과 리뷰 1건뿐입니다. 임상시험 1건도 관련성이 낮습니다. 높은 TxGNN 점수는 실제 치료 적합성보다 네트워크 근접성을 반영한 것으로 보입니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 본문 확보: 현재 허가 문서가 링크로만 제공되어 안전성 선별을 진행할 수 없음
- 상세 작용 기전(MOA) 데이터 확보
- EIAKI 예방 가설을 검증할 수 있는 더 큰 규모의 임상 또는 전임상 근거
- 요산이 이미 낮은 환자에서의 추가 요산 저하 안전성 평가

### 참고: 다른 예측 적응증

TxGNN의 하위 예측(HPRT 부분 결핍, Lesch-Nyhan 증후군)은 요산 과생성에 따른 고요산혈증 관리라는 기전적 연관성이 더 뚜렷합니다. 다만 증례 보고 수준이고 소아 안전성 자료가 제한적이며, 신경·행동 증상에는 효과가 없다는 한계가 있습니다. 별도 연구 질문으로 검토할 가치가 있습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Uloric (febuxostat) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=54de10ef-fe5f-4930-b91d-6bbb04c664bd) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

