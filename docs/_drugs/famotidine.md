---
layout: default
title: Famotidine
parent: 모델 예측만 (L5)
nav_order: 338
evidence_level: L5
indication_count: 4
monitor_inn: "FAMOTIDINE"
predicted_indications: ["duodenal obstruction", "abnormality of glucagon secretion", "multiple endocrine neoplasia", "acne (disease)"]
last_modified_at: 2026-11-24
description: "Famotidine: 예측 신규 적응증 십이지장 폐색 (duodenal obstruction) (근거 수준 L5). 기존 적응증: (경구) 1. 주효능 효과 . 위 십이지장궤양, 문합부궤양, 상부소화관출혈(소화성궤양, 급성스트레스궤양…"
---

# Famotidine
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

## Famotidine: H2 수용체 길항제 → 십이지장 폐색 (duodenal obstruction)
{: .text-alpha }

## 한 문장 요약

Famotidine은 위산 분비를 억제하는 H2 수용체 길항제 계열의 약물입니다.
TxGNN 모델은 **십이지장 폐색(duodenal obstruction)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험은 **0건**이며 관련 문헌 **2편**도 수술 증례 보고에 그칩니다.
따라서 현재는 모델 예측 단계의 가설로 보는 것이 적절합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198700535/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202105231/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201401404/EE); 이 약은 위산과다, 속쓰림, 신트림에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202002958/EE); 이 약은 위산과다 및 속쓰림과 관련된 가슴앓이의 경감에  |
| 예측 신규 적응증 | 십이지장 폐색 (duodenal obstruction) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 18건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Famotidine 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “파모티딘은 히스타민-2 (H2) 수용체의 경쟁적 억제제이다. 파모티딘의 임상적으로 중요한 주된 약리 작용은 위액 분비의 억제이다. 파모티딘에 의해 위액 분비의 산 농도와 분비량이 모두 억제되며, 펩신 분비의 변화는 분비량에 비례한다.” 영어 원문: "Famotidine is a competitive inhibitor of histamine-2 (H2) receptors. The primary clinically important pharmacologic activity of famotidine is inhibition of gastric secretion. Both the acid concentration and volume of gastric secretion are suppressed by famotidine, while changes in pepsin secretion are proportional to volume output." ([DailyMed: Pepcid (famotidine) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a06502d9-7903-4f37-833e-e5763d502def), 버전 2024-06-01; 확인일 2026-11-19). 알려진 정보로는 famotidine은 H2 수용체 길항제로 위산 분비를 줄이는 약물이며, 이 때문에 위·십이지장 궤양 관련 질환과 연관되어 예측 점수가 높게 나온 것으로 보입니다.

그러나 십이지장 폐색은 대개 구조적·기계적 원인(궤양 흉터, 크론병, 종양 등)으로 생기며, 산 억제만으로 폐색 자체가 해결된다는 근거는 없습니다. 검색된 문헌은 famotidine을 이 질환에 평가한 것이 아니라, 문합부 궤양과 십이지장 크론병의 수술 사례입니다. 따라서 뚜렷한 기전적 연결 고리는 확인되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [8165479](https://pubmed.ncbi.nlm.nih.gov/8165479/) | 1994 | 증례 보고 | Surgical Endoscopy | 위공장문합술 후 발생한 거대 문합부 궤양. 폐색 등 합병증 가능성을 기술하며 famotidine 평가는 아님 |
| [9306611](https://pubmed.ncbi.nlm.nih.gov/9306611/) | 1997 | 증례 보고(수술) | Surgery Today | 십이지장 크론병으로 인한 위 출구 폐색의 수술 치료 1례. famotidine 평가는 아님 |

<!-- review:begin kr-lt-20261225-famotidine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Famotidine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06743243](https://clinicaltrials.gov/study/NCT06743243) | Effect of Tegoprazan for Elective Surgery Patients Under General Anesthesia | Phase 4 | Enrolling By Invitation | 174 | Korea University Medical Center, Guro Hospital | 2025-07-23 – 2026-12-30 |
| [NCT06332638](https://clinicaltrials.gov/study/NCT06332638) | PK, PD and Safety of Tegoprazan 12.5 mg After Oral Administration in Healthy Subjects | Phase 1 | Unknown | 36 | Inje University Busan Paik Hospital | 2024-03-19 – 2024-07-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-famotidine-1 -->

## 한국 시판 정보

허가 자료는 최소 20건이며 목록은 일부일 수 있습니다. 대부분의 적응증 항목은 문서 링크로만 기재되어 있어, 텍스트가 확인되는 주요 허가만 표시합니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202001760 | 파모텍스정10밀리그램(파모티딘) | 녹색의 원형 필름코팅정 | (주)테라젠이텍스 | — | 유효 |
| 202105229 | 듀얼파모정 | 연두색의 장방형 필름코팅정 | 광동제약(주) | — | 유효 |
| 202000704 | 티파딘정10mg(파모티딘) | 연녹색의 원형 필름코팅정 | 경방신약(주) | — | 유효 |
| 202002541 | 파모타제정10밀리그램(파모티딘) | 연녹색의 원형 필름코팅정제 | 한국휴텍스제약(주) | — | 취하 |
| 202502157 | 모틴주사액(파모티딘) | 무색 내지 연한 노란색의 투명한 액이 무색투명한 바이알에 든 주사제 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202502157/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-famotidine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Famotidine의 자료에는 허가 20건이 있고, 그중 18건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M081653]파모티딘 | 17 |
| 주성분 (MFDS 원문) | [M081653]파모티딘\|[M040634]침강탄산칼슘\|[M040306]수산화마그네슘 | 1 |
| 업체 | (주)테라젠이텍스 | 2 |
| 업체 | (주)한국팜비오 | 2 |
| 업체 | (주)일화 | 1 |
| 업체 | 한국휴텍스제약(주) | 1 |
| 업체 | 동방에프티엘(주) | 1 |
| 업체 | 그 밖에 11종 | 11 |
| 제형 구성 | 단일제 | 17 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 18건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-famotidine-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 대부분 중등도(Moderate) 수준입니다. 예: abiraterone, acalabrutinib, tramadol, amiodarone, amitriptyline, aripiprazole 등. 알루미늄 수산화물, alendronic acid는 경미(Minor) 수준입니다.

그 외 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
십이지장 폐색을 직접 연구한 임상시험이나 문헌이 없고, 확인된 문헌은 famotidine과 무관한 수술 증례 2건뿐입니다. 높은 TxGNN 점수(0.9999)만으로는 근거가 부족하며 뚜렷한 기전적 연결도 없습니다.

**진행하려면 필요한 것:**
- famotidine의 상세 작용 기전 데이터 보완
- 십이지장 폐색에서 famotidine을 평가한 임상 또는 전임상 연구 확인
- 한국 허가 문서(PDF)에서 경고·금기 및 적응증 텍스트 확보
- 시판 상태(취소 여부) 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Pepcid (famotidine) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a06502d9-7903-4f37-833e-e5763d502def) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 18건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

