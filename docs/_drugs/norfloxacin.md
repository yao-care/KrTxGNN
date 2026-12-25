---
layout: default
title: Norfloxacin
parent: 모델 예측만 (L5)
nav_order: 554
evidence_level: L5
indication_count: 10
monitor_inn: "NORFLOXACIN"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "punctate epithelial keratoconjunctivitis", "premalignant hematological system disease", "diffuse scleroderma", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague"]
last_modified_at: 2026-11-24
description: "Norfloxacin: 예측 신규 적응증 고아밀라아제혈증 (근거 수준 L5). 기존 적응증: ○ 유효균종 포도구균, 연쇄구균, 장내구균, 폐렴구균, 임균, 대장균, 시트로박터, 살모넬라(티푸스균…"
---

# Norfloxacin
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **10** 건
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

## Norfloxacin: 세균 감염에서 고아밀라아제혈증으로
{: .text-alpha }

## 한 문장 요약

Norfloxacin은 플루오로퀴놀론 계열 항균제로, 한국에서 단일 성분 제품으로 허가되어 있습니다. TxGNN 모델은 **고아밀라아제혈증(hyperamylasemia)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 뒷받침하는 임상시험과 문헌은 **0건**입니다. 따라서 현재로서는 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 유효균종 포도구균, 연쇄구균, 장내구균, 폐렴구균, 임균, 대장균, 시트로박터, 살모넬라(티푸스균, 파라티푸스균 제외), 시겔라, 클레브시엘라, 엔테로박터, 세라티아, 프로테우스, 모르가넬라 모르가니, 콜레라균, 장염비브리오, 녹농균, 헤모필루스 인플루엔자, 캄필로박터 ○ 적응증… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701631/EE)) |
| 예측 신규 적응증 | 고아밀라아제혈증 |
| TxGNN 예측 점수 | 0.9970 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 9건 / 전체 9건) |
| 허가증 수 | 9건 (국내 0건 · 유효 0건 / 수출용 9건 · 유효 9건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Norfloxacin의 작용 기전(비공식 번역): “토포이소머라제 IV 억제제; 세균 DNA 자이레이스 억제제”. 영어 원문: "Topoisomerase IV inhibitor; Bacterial DNA gyrase inhibitor" ([ChEMBL CHEMBL9 (norfloxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL9), CC BY-SA 3.0; 확인일 2026-11-19). 일반적으로 norfloxacin은 세균의 DNA gyrase와 topoisomerase IV를 억제하는 항균제로 알려져 있습니다.

고아밀라제혈증은 췌장, 침샘, 신장 등 여러 원인으로 나타나는 검사실 소견이며, 감염 자체를 적응증으로 하는 질환이 아닙니다. 항균제의 작용 기전과 이 질환 사이에서 뚜렷한 연결고리는 확인되지 않습니다. 높은 TxGNN 점수는 TxGNN 모델(딥러닝)에서 나온 예측일 뿐이며, 관련 질환 사이에서 모델이 학습한 유사성을 반영할 수 있으나 생물학적 근거는 아닙니다. 이를 지지하는 데이터는 없습니다.

참고로 순위 2~10위의 다른 예측(다클론성 과점성 증후군, 선천성 무알부민혈증, 확산형 피부경화증, 단클론감마병증 등)도 기전적 근거가 없거나 약합니다. 패혈성 페스트는 플루오로퀴놀론 계열의 항균 근거가 일부 있으나, norfloxacin은 전신 노출이 낮아 부적합할 가능성이 큽니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-norfloxacin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Norfloxacin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01542801](https://clinicaltrials.gov/study/NCT01542801) | Norfloxacin Versus Ciprofloxacin for Spontaneous Bacterial Peritonitis (SBP) Prevention | Phase 4 | Completed | 124 | Korea University Ansan Hospital · Soonchunhyang University College of Medicine, Bucheon Hospital · Soonchunhyang University College of Medicine, Cheonan Hospital 외 4곳 | 2011-08 – 2016-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-norfloxacin-1 -->

## 한국 시판 정보

허가 적응증 본문은 확인되지 않았고 허가 문서 링크만 제공되어, 적응증 칸에는 "허가 문서 참조"로 표기합니다. 모든 허가는 수출용입니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199701631 | 파마노르플록사신캡슐200밀리그람(수출용) | 백색 분말이 든 상.하-주황색의 캅셀제이다. | (주)한국파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701631/EE) | 유효 |
| 199703360 | 노플록신정400밀리그람(노르플록사신)(수출명 : Nofexin)(수출용) | 백색의 장방형 필름코팅정제 | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199703360/EE) | 유효 |
| 199702940 | 휴온스노르플록사신정400mg(수출명 : UNINOX Tab., NORBEK Tablet.)(수출용) | (수출용1) 회색의 장방형 필름 코팅정 (수출용2) 흰색의 장방형 필름… | (주)휴온스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199702940/EE) | 유효 |
| 198601049 | 유리스코정400밀리그람(노르플록사신)(수출용)(수출명:DAE HWA NORFLOXACIN 400mg) | 백색의 막대상 제피정 | 대화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198601049/EE) | 유효 |
| 199701632 | 파마노르플록사신캡슐400밀리그람(수출명: 노르플록스캡슐400, 노르신캡슐400밀리그람. 유로사신캡슐)(수출용) | 백색 분말이 든 상-청남색, 하-백색의 캅셀제이다. | (주)한국파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701632/EE) | 유효 |

위 표는 허가 9건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-norfloxacin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Norfloxacin의 자료에는 허가 9건이 있고, 그중 9건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M081284]노르플록사신 | 9 |
| 업체 | (주)한국파마 | 2 |
| 업체 | 한국코러스(주) | 2 |
| 업체 | 대한뉴팜(주) | 2 |
| 업체 | (주)휴온스 | 1 |
| 업체 | 대화제약(주) | 1 |
| 업체 | 그 밖에 1종 | 1 |
| 제형 구성 | 단일제 | 9 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 9건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-norfloxacin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 주요(Major) 상호작용으로 다음 약물이 확인되었습니다.
  - 스테로이드: hydrocortisone, triamcinolone, dexamethasone, betamethasone
  - 기타: bupropion, chlorpropamide
- 중등도(Moderate) 상호작용으로는 혈당강하제(acarbose, metformin, pioglitazone, alogliptin, albiglutide, canagliflozin), famotidine, loperamide, 아스피린, 칼슘 제제 등이 있습니다.
- **지식 그래프상 금기 관계**: 허가사항이 아닌 지식 그래프에 기록된 관계입니다. QT 연장 증후군, torsades de pointes, 간부전·간질환, 신장질환, 간질(epilepsy), 정신질환, 말초신경병증, 힘줄염, 당뇨병, 횡문근융해증, 혈소판감소증, 빈혈 등이 포함됩니다.

허가사항의 경고 및 금기 정보는 확보되지 않았으므로 허가 문서를 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
고아밀라아제혈증에 대한 임상시험과 문헌이 전혀 없고 기전적 연결고리도 확인되지 않아, 근거 수준은 L5(모델 예측만 존재)입니다. 안전성 면에서도 지식 그래프상 금기 관계가 많아 신중한 검토가 필요합니다.

**진행하려면 필요한 것:**
- 한국 허가 문서(PDF)에서 적응증, 경고, 금기 정보 확보
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 고아밀라아제혈증과 norfloxacin의 연관성을 직접 다룬 연구 탐색
- 시판 및 취소 상태 확인
- 대안으로 근거가 상대적으로 있는 순위 10위(패혈성 페스트)는 연구 질문 수준에서 검토 가능하나, norfloxacin의 낮은 전신 노출이 한계임

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL9 (norfloxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL9) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 9건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

