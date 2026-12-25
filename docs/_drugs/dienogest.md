---
layout: default
title: Dienogest
parent: 모델 예측만 (L5)
nav_order: 277
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Dienogest: 예측 신규 적응증 무월경 (Amenorrhea) (근거 수준 L5). 기존 적응증: 확인 불가 (허가 정보가 문서 링크로만 제공되어 적응증 본문을 확인하지 못함)"
monitor_inn: "Dienogest"
predicted_indications: ["amenorrhea (disease)", "primary ovarian failure", "breast fibrocystic disease", "isolated growth hormone deficiency", "symptomatic form of fragile X syndrome in female carrier", "blepharophimosis-epicanthus inversus-ptosis", "hypogonadotropic hypogonadism with or without anosmia", "partial trisomy/tetrasomy of the short arm of chromosome 5", "blepharophimosis-epicanthus inversus-ptosis due to 3q23 rearrangement syndrome", "partial trisomy/tetrasomy of the short arm of chromosome 18"]
---

# Dienogest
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

## Dienogest: 기존 적응증에서 무월경으로
{: .text-alpha }

## 한 문장 요약

Dienogest는 한국에서 단일제 정제로 허가되어 시판 중인 프로게스틴 성분입니다. 다만 이번 데이터에는 허가 적응증 본문이 포함되어 있지 않습니다.
TxGNN 모델은 **무월경(amenorrhea)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 뒷받침하는 임상시험은 **0건**이며 관련 문헌 **7편**도 대부분 자궁내막증 등 다른 주제를 다룹니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 확인 불가 (허가 정보가 문서 링크로만 제공되어 적응증 본문을 확인하지 못함) |
| 예측 신규 적응증 | 무월경 (Amenorrhea) |
| TxGNN 예측 점수 | 0.9971 |
| 근거 수준 | L5 (기전 수준의 근거만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 7건) |
| 허가증 수 | 7건 (유효 7건) |
| 권장 결정 | Hold (연구 질문 단계) |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Dienogest의 작용 기전(비공식 번역): “알려지지 않음”. 영어 원문: "Unknown" ([ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면 Dienogest는 19-노르테스토스테론 유래 프로게스틴으로, 자궁내막에 강한 프로게스토겐 및 항증식 작용을 나타냅니다. 배란을 부분적으로 억제하고 자궁내막 위축을 유도합니다.

무월경은 Dienogest 사용 시 흔히 나타나는 약리학적 효과입니다(예: 자궁내막증 치료 중). 따라서 약물과 월경 변화 사이의 생물학적 연관성은 있습니다. 그러나 무월경은 치료 대상이라기보다 **예상되는 작용 또는 이상반응**에 가깝습니다. 에스트로겐 결핍으로 인한 이차성 무월경에 프로게스틴을 단독으로 쓰는 것은 근거가 없으며, 저에스트로겐 상태를 악화시킬 수도 있습니다. 높은 예측 점수는 치료 효과보다 약물과 월경 변화의 연관성을 반영했을 가능성이 큽니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [39090694](https://pubmed.ncbi.nlm.nih.gov/39090694/) | 2024 | 체계적 문헌고찰/메타분석 | BMC Pharmacol Toxicol | 자궁내막증·자궁선근증에서 Dienogest 이상반응과 발생률을 베이지안 분석으로 요약 |
| [29161960](https://pubmed.ncbi.nlm.nih.gov/29161960/) | 2018 | 코호트 | Reprod Sci | 난소 자궁내막종 여성 514명에서 12개월 이상 장기 사용 시 효능·안전성·재발률 평가 |
| [34405378](https://pubmed.ncbi.nlm.nih.gov/34405378/) | 2022 | Review | Rev Endocr Metab Disord | 자궁내막증 호르몬 치료의 내분비학적 배경 정리 |
| [41329046](https://pubmed.ncbi.nlm.nih.gov/41329046/) | 2026 | 임상/약력학 연구 | Eur J Contracept Reprod Health Care | 2 mg Dienogest의 높은 억제율과 전환 지수 제시, 자궁내막증 치료 근거 보강 |
| [40543564](https://pubmed.ncbi.nlm.nih.gov/40543564/) | 2025 | Review | J Pediatr Adolesc Gynecol | 뮐러관 기형의 3D 시각화와 수술 계획 |
| [34918698](https://pubmed.ncbi.nlm.nih.gov/34918698/) | 2021 | 증례 보고 | Medicine | 다낭성 난소 증후군 환자의 난소 과립막세포종 |
| [42438810](https://pubmed.ncbi.nlm.nih.gov/42438810/) | 2026 | 증례 보고 | JCEM Case Rep | 월경과다로 Dienogest 시작 약 6개월 후 원발성 부갑상선기능항진증이 드러난 사례 |

위 문헌 중 무월경 치료 효능을 직접 평가한 연구는 없습니다. 대부분 자궁내막증 맥락에서 무월경이 부수적 효과로 언급될 뿐입니다.

<!-- review:begin kr-lt-20261225-dienogest-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Dienogest을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02728245](https://clinicaltrials.gov/study/NCT02728245) | Trial Comparing Preoperative Dienogest Therapy Followed by Surgery vs. Upfront Surgery to Save Ovarian Reserve in Young Women With Ovarian Endometriom… | Phase 2 | Withdrawn | 0 | Seoul National University Bundang Hospital | 2017-10 – 2018-03 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-dienogest-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202203557 | 디라엔정(디에노게스트) | 흰색 내지 미백색의 원형 정제 | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203557/EE) | 유효 |
| 202203526 | 트로잔정2밀리그램(디에노게스트) | 흰색 내지 미백색의 원형의 정제 | 한국휴텍스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203526/EE) | 유효 |
| 202203436 | 지엘디에노게스트정2밀리그램 | 흰색 내지 미백색의 원형의 정제 | 지엘파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203436/EE) | 유효 |
| 202203487 | 디에논정(디에노게스트) | 흰색 내지 미백색의 원형 정제 | 주식회사더유제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203487/EE) | 유효 |
| 202203555 | 비디엠정(디에노게스트) | 흰색 내지 미백색의 원형의 정제 | (주)마더스제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203555/EE) | 유효 |

위 표는 허가 7건 중 5건입니다.

<!-- licenses:end -->

이 외에 한림디스트정(202203508), 알보젠디에노게스트정(202203468)도 허가되어 있습니다(허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261124c-dienogest-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “이 외에 한림디스트정(202203508), 알보젠디에노게스트정(202203468)이 있어 총 7건이 모두 유효한 단일제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-dienogest-1 -->

<!-- review:begin kr-lf-20261225-dienogest-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Dienogest의 자료에는 허가 7건이 있고, 그중 7건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M254421]디에노게스트 | 7 |
| 업체 | 동국제약(주) | 1 |
| 업체 | 한국휴텍스제약(주) | 1 |
| 업체 | 지엘파마(주) | 1 |
| 업체 | 주식회사더유제약 | 1 |
| 업체 | (주)마더스제약 | 1 |
| 업체 | 그 밖에 2종 | 2 |
| 제형 구성 | 단일제 | 7 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 7건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-dienogest-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 37건이 확인되었으며, 이 중 일부를 아래에 정리합니다.
  - 주의 수준 높음(Major): Sugammadex, Griseofulvin, Bexarotene, Brigatinib, Dabrafenib, Encorafenib
  - 중등도(Moderate): Linaclotide, Metreleptin, Prucalopride, Miltefosine, Adalimumab, Alefacept, Anakinra, Asparaginase, Canakinumab, Certolizumab pegol, Cladribine, Emapalumab, Enasidenib
  - 경미(Minor): Ethanol
- **이상반응 관련 문헌**: 2024년 체계적 문헌고찰이 Dienogest의 이상반응을 정리하였으며, 2026년 증례에서는 사용 후 칼슘 대사 변화가 보고되었습니다.

주요 경고와 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold (연구 질문 단계)**

**사유:**
무월경은 Dienogest의 약리학적 부작용에 가까워 치료 목표로 보기 어렵고, 직접 근거도 없습니다. 에스트로겐 결핍성 무월경에서는 오히려 해로울 수 있습니다. 상위 10개 예측 중 나머지 대부분(원발성 난소부전, 저성선자극호르몬 성선기능저하증, 염색체 이상 질환 등)도 근거가 없거나 기전상 부적합하여 Hold가 적절합니다.

**진행하려면 필요한 것:**
- 허가 적응증 본문과 경고·금기 확인 (식약처 허가사항 문서)
- 작용 기전 데이터 보완 (DrugBank 등)
- 무월경의 유형(원인)별로 치료 목적이 성립하는지 임상적 검토
- 유방 섬유낭성 질환 등 비교적 기전이 타당한 후보에 대한 별도 근거 확보 (현재는 소규모 예비 연구 1건뿐)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864) |
| 2026-11-24 | 단일·복합 표기: “이 외에 한림디스트정(202203508), 알보젠디에노게스트정(20220…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 7건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

