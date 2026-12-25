---
layout: default
title: Colistin
parent: 모델 예측만 (L5)
nav_order: 234
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Colistin: 예측 신규 적응증 감염 후 혈관염 (postinfectious vasculitis) (근거 수준 L5). 기존 적응증: ○ 유효균종 엔테로박터 에로제니즈, 폐렴간균, 다른 항생물질에 내성인 대장균, 녹농균 ○ 적응증 방광염…"
monitor_inn: "colistin"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "infective urethral stricture", "paratyphoid fever", "sinusitis", "chronic rhinosinusitis", "chronic ethmoidal sinusitis"]
---

# Colistin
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

## Colistin: 감염 치료제에서 감염 후 혈관염으로
{: .text-alpha }

## 한 문장 요약

Colistin은 폴리믹신계 항생제로, 한국에서 주사제(콜리스틴메탄설포네이트나트륨)로 허가되어 시판 중입니다.
TxGNN 모델은 **감염 후 혈관염(postinfectious vasculitis)**에 효과가 있을 수 있다고 예측하지만, 현재 이 예측을 직접 지지하는 **임상시험은 0건**, **문헌도 0편**입니다.
참고로 예측 순위 8~9위인 부비동염과 만성 비부비동염에서는 간접적인 문헌 근거가 있어, 후속 검토 대상으로 볼 수 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 유효균종 엔테로박터 에로제니즈, 폐렴간균, 다른 항생물질에 내성인 대장균, 녹농균 ○ 적응증 방광염, 신우신염 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201200983/EE)) |
| 예측 신규 적응증 | 감염 후 혈관염 (postinfectious vasculitis) |
| TxGNN 예측 점수 | 0.9991 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Colistin의 작용 기전(비공식 번역): “세포 외막 억제제”. 영어 원문: "Cell outer membrane inhibitor" ([ChEMBL CHEMBL6067482 (colistin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL6067482), CC BY-SA 3.0; 확인일 2026-12-01). 알려진 정보에 따르면 colistin은 그람음성균의 외막을 파괴하는 폴리믹신계 항생제로, 다제내성 그람음성균 감염에 쓰입니다.

그러나 감염 후 혈관염은 감염 자체보다 감염 이후의 면역 매개 반응이 원인입니다. 따라서 항균 작용과의 기전적 연결 고리가 뚜렷하지 않습니다. 이 예측 점수는 TxGNN 모델(딥러닝)의 산출물이며, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있으나 생물학적 근거는 아닙니다. 이를 뒷받침하는 임상시험이나 문헌은 확인되지 않았습니다.

같은 방식으로 상위 예측인 감염 후 질환, 감염 후 증후군, 샤가스 심근병증(원충 감염), 감염 관련 용혈성 요독 증후군, 감염성 요도 협착도 기전상 근거가 약합니다. 특히 용혈성 요독 증후군은 colistin의 신독성이 우려됩니다.

반면 **부비동염(9위권 내 8위)**과 **만성 비부비동염(9위)**은 상대적으로 기전상 설명이 가능합니다. 녹농균 등 내성 그람음성균이 낭성 섬유증이나 면역저하 환자의 부비동 감염 원인이 되기 때문입니다. 다만 이 근거는 증례 보고, 약동학 연구, 리뷰 수준의 간접 근거입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

1위 예측(감염 후 혈관염)에 대한 문헌은 없습니다. 아래는 근거가 확인된 차순위 예측인 **부비동염**의 주요 문헌입니다. 참고용이며 1위 예측의 근거가 아닙니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [34296343](https://pubmed.ncbi.nlm.nih.gov/34296343/) | 2022 | Review | Eur Arch Otorhinolaryngol | 낭성 섬유증 동반 만성 비부비동염의 치료 옵션 검토 |
| [25016384](https://pubmed.ncbi.nlm.nih.gov/25016384/) | 2014 | 약동학 연구 | J Antimicrob Chemother | 낭성 섬유증 환자에서 비강 투여 tobramycin·colistin의 전신 흡수를 안전성 지표로 평가 |
| [19308657](https://pubmed.ncbi.nlm.nih.gov/19308657/) | 2009 | Case report | Int J Hematol | 급성 골수성 백혈병 환자의 다제내성 녹농균에 의한 부비동염·안와 연조직염·폐렴을 정맥 colistin으로 치료 성공 |
| [24315789](https://pubmed.ncbi.nlm.nih.gov/24315789/) | 2014 | In vitro | Int J Antimicrob Agents | colistin의 녹농균 살균 효과는 hydroxyl radical 형성과 무관함 |
| [27879058](https://pubmed.ncbi.nlm.nih.gov/27879058/) | 2017 | Cohort | Int Forum Allergy Rhinol | 일차 섬모운동이상증 환자에서 부비동 수술이 삶의 질과 폐 감염·기능을 개선 |
| [33155505](https://pubmed.ncbi.nlm.nih.gov/33155505/) | 2021 | 전임상 | Acta Otolaryngol | 부비동 수술 후 자가 피브린 실란트와 항생제 병용 국소 투여 |
| [41599109](https://pubmed.ncbi.nlm.nih.gov/41599109/) | 2025 | In vitro | Pharmaceutics | Ceragenin과 ivacaftor 병용이 비부비동염 유발 세균의 바이오필름 형성을 억제 |

대부분 colistin 자체의 효능을 직접 검증한 연구가 아니며, 무작위 대조시험은 없습니다.

<!-- review:begin kr-lt-20261225-colistin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Colistin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03894046](https://clinicaltrials.gov/study/NCT03894046) | Study to Evaluate the Efficacy and Safety of Intravenous Sulbactam-ETX2514 in the Treatment of Patients With Infections Caused by Acinetobacter Bauman… | Phase 3 | Completed | 207 | Entasis Research Site · Entasis Research Site 1 · Entasis Research Site 2 | 2019-09-05 – 2021-07-26 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-colistin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201200983 | 콜리스주(콜리스틴메탄설포네이트나트륨) | 흰색-미황색의 분말이 무색투명한 바이알에 든 주사제 | 삼천당제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201200983/EE) | 유효 |
| 200607412 | 후콜리스티메테이트주(콜리스틴메탄설폰나트륨) | 백색~미황색으 분말을 함유한 바이알 | (주)서울메디칼 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200607412/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-colistin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Colistin의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M254013]콜리스틴메탄설포네이트나트륨 | 1 |
| 주성분 (MFDS 원문) | [M040598]콜리스틴메탄설폰산나트륨 | 1 |
| 업체 | 삼천당제약(주) | 1 |
| 업체 | (주)서울메디칼 | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-colistin-1 -->

## 안전성 고려사항

- **금기 관련 참고(지식 그래프 기반, 허가사항 문구 아님)**: 신장 질환, 중증 근무력증, 신경근접합부 질환, *Clostridium difficile* 대장염, 신생아 괴사성 장염, 단순 헤르페스 감염 등이 연관 질환으로 나타났습니다.
- **임상적 우려**: colistin은 신독성이 있어 용혈성 요독 증후군과 같은 신장 침범 질환에서는 특히 주의가 필요합니다.

정확한 경고, 금기, 약물 상호작용은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
1위 예측인 감염 후 혈관염은 TxGNN 점수가 높지만 임상시험과 문헌이 없고, 면역 매개 질환이라 항균제와의 기전적 연결도 불분명합니다. 근거 수준은 L5입니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증) 확인 및 안전성 검토
- 상세한 작용 기전(MOA) 데이터 보완
- 1위 예측의 면역학적 병태와 colistin 사이의 기전적 가설 검증, 또는 근거가 있는 대안 후보(부비동염·만성 비부비동염, 특히 낭성 섬유증 동반 사례의 비강 국소 투여)로 평가 대상 전환
- 부비동염 방향을 추진할 경우, 국소 투여 경로의 적합성 평가 및 통제된 임상 연구 설계

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL6067482 (colistin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL6067482) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

