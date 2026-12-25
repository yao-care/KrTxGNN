---
layout: default
title: Fulvestrant
parent: 모델 예측만 (L5)
nav_order: 367
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Fulvestrant: 예측 신규 적응증 HIV 감염증 (HIV infectious disease) (근거 수준 L5). 기존 적응증: 단독요법 호르몬 수용체(HR)-양성, 및 사람상피세포성장인자수용체2(HER2)-음성, 폐경기 이후 여성의…"
monitor_inn: "FULVESTRANT"
predicted_indications: ["HIV infectious disease", "multiple endocrine neoplasia", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "rheumatoid arthritis", "acne (disease)", "brachydactyly-syndactyly syndrome", "hemoglobinopathy", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
---

# Fulvestrant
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

## Fulvestrant: 유방암에서 HIV 감염증으로
{: .text-alpha }

## 한 문장 요약

Fulvestrant는 선택적 에스트로겐 수용체 분해제(SERD)로, 원래 호르몬 수용체 양성 유방암 치료에 사용되었습니다.
TxGNN 모델은 **HIV 감염증(HIV infectious disease)**에 효과가 있을 수 있다고 예측하지만, 현재 임상시험은 없고 **2편의 문헌**(전임상·기전 연구 및 타 바이러스 연구)만 있어 근거가 매우 제한적입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 단독요법 호르몬 수용체(HR)-양성, 및 사람상피세포성장인자수용체2(HER2)-음성, 폐경기 이후 여성의 진행성 또는전이성 유방암 병용요법 호르몬 수용체(HR)-양성 및 사람상피세포성장인자수용체2(HER2)-음성, 내분비요법 후 진행한 여성의 진행성 또는 전이성 유방암에 팔보시클립과… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402798/EE)) |
| 예측 신규 적응증 | HIV 감염증 (HIV infectious disease) |
| TxGNN 예측 점수 | 0.9991 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 5건 / 전체 5건) |
| 허가증 수 | 5건 (유효 5건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 데이터에는 상세한 작용 기전 항목이 비어 있습니다. 다만 Fulvestrant는 에스트로겐 수용체(ER)를 분해하는 SERD로 알려져 있으며, 이 약리 특성이 HIV 가설의 출발점입니다.

2026년 연구(PMID 42430506)는 ER이 HIV 전사와 잠복기(latency)에 영향을 줄 수 있다는 가설 아래, CD4+ T세포에서 ER 리간드와 HIV 잠복 해제제(LRA)가 ERα에 미치는 영향을 평가했고 Fulvestrant도 사용했습니다. 이는 ER 경로를 통한 조절 가능성을 시사하지만, 시험관 내 기전 연구에 그치며 Fulvestrant의 항바이러스 또는 잠복 해제 효과가 직접 입증된 것은 아닙니다.

유방암과 HIV 감염증은 질환 특성이 크게 다르므로, 이 예측 점수는 TxGNN 모델(딥러닝)에서 나온 것이며 생물학적 근거가 아니라 모델이 학습한 관련 질환 간 유사성을 반영했을 가능성이 높습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [42430506](https://pubmed.ncbi.nlm.nih.gov/42430506/) | 2026 | 전임상/시험관 내 기전 연구 | JCI Insight | CD4+ T세포에서 에스트로겐과 Fulvestrant, HIV 잠복 해제제가 ERα에 미치는 영향 평가. ER이 HIV 전사와 잠복에 관여할 가능성 제시 |
| [40343334](https://pubmed.ncbi.nlm.nih.gov/40343334/) | 2025 | 다중 코호트 오믹스 분석 | Research Square | HTLV-1 연관 척수병증(HIV와 다른 바이러스)의 질병 기전 분석. 간접적 관련성만 있음 |

<!-- review:begin kr-lt-20261225-fulvestrant-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Fulvestrant을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05161195](https://clinicaltrials.gov/study/NCT05161195) | Roll-over Study to Allow Continued Access to Ribociclib | Phase 4 | Active Not Recruiting | 134 | Novartis Investigative Site | 2022-07-07 – 2030-08-14 |
| [NCT02447328](https://clinicaltrials.gov/study/NCT02447328) | A Single Arm, Tolerability and Safety Phase IV Study of Fulvestrant(Faslodex® ) as 2nd Line and Later Therapy in Postmenopausal Women With Locally Adv… | Phase 4 | Completed | 83 | Research Site | 2015-05-29 – 2020-09-16 |
| [NCT06757634](https://clinicaltrials.gov/study/NCT06757634) | Phase 3 Study of Gedatolisib as First-Line Treatment for Patients With HR-Positive, HER2-Negative Advanced Breast Cancer (VIKTORIA-2) | Phase 3 | Recruiting | 1180 | National Cancer Center - Breast Cancer · Gachon University Gil Medical Center - Oncology · CHA Bundang Medical Center - Oncology 외 10곳 | 2025-07-24 – 2033-07-30 |
| [NCT01610284](https://clinicaltrials.gov/study/NCT01610284) | Phase III Study of BKM120/Placebo With Fulvestrant in Postmenopausal Patients With Hormone Receptor Positive HER2-negative Locally Advanced or Metasta… | Phase 3 | Completed | 1147 | Novartis Investigative Site | 2012-08-07 – 2019-04-19 |
| [NCT06065748](https://clinicaltrials.gov/study/NCT06065748) | A Study to Evaluate Efficacy and Safety of Giredestrant Compared With Fulvestrant (Plus a CDK4/6 Inhibitor), in Participants With ER-Positive, HER2-Ne… | Phase 3 | Active Not Recruiting | 1050 | Kyungpook National University Chilgok Hospital · Seoul National University Bundang Hospital · Korea University Anam Hospital 외 7곳 | 2023-12-11 – 2029-02-12 |
| [NCT04862663](https://clinicaltrials.gov/study/NCT04862663) | Capivasertib + CDK4/6i + Fulvestrant for Advanced/Metastatic HR+/HER2- Breast Cancer (CAPItello-292) | Phase 3 | Active Not Recruiting | 893 | Research Site | 2021-05-10 – 2029-08-14 |
| [NCT04975308](https://clinicaltrials.gov/study/NCT04975308) | A Study of Imlunestrant, Investigator's Choice of Endocrine Therapy, and Imlunestrant Plus Abemaciclib in Participants With ER+, HER2- Advanced Breast… | Phase 3 | Active Not Recruiting | 874 | Soon Chun Hyang University Cheonan Hospital · Gachon University Gil Medical Center · Ajou University Hospital 외 9곳 | 2021-10-04 – 2027-08 |
| [NCT04305496](https://clinicaltrials.gov/study/NCT04305496) | Capivasertib+Fulvestrant vs Placebo+Fulvestrant as Treatment for Locally Advanced (Inoperable) or Metastatic HR+/HER2- Breast Cancer | Phase 3 | Active Not Recruiting | 818 | Research Site | 2020-04-16 – 2026-06-22 |
| [NCT07174336](https://clinicaltrials.gov/study/NCT07174336) | A Study of Tersolisib (LY4064809/STX-478) With Other Anti-Cancer Treatments in Participants With Advanced Breast Cancer With a Genetic Change (PIK3CA) | Phase 3 | Recruiting | 800 | Soon Chun Hyang University Cheonan Hospital · Kyungpook National University Chilgok Hospital · Gangnam Severance Hospital, Yonsei University Health System 외 7곳 | 2025-12-22 – 2033-05 |
| [NCT06380751](https://clinicaltrials.gov/study/NCT06380751) | Saruparib (AZD5305) Plus Camizestrant or Plus Endocrine Therapy, Compared With CDK4/6 Inhibitor Plus Endocrine Therapy or Plus Camizestrant in HR-Posi… | Phase 3 | Recruiting | 788 | Research Site | 2024-08-01 – 2031-12-30 |
| [NCT02422615](https://clinicaltrials.gov/study/NCT02422615) | Study of Efficacy and Safety of LEE011 in Men and Postmenopausal Women With Advanced Breast Cancer. | Phase 3 | Completed | 726 | Novartis Investigative Site | 2015-06-09 – 2023-01-11 |
| [NCT05501886](https://clinicaltrials.gov/study/NCT05501886) | Gedatolisib Plus Fulvestrant With or Without Palbociclib vs Standard-of-Care for the Treatment of Patients With Advanced or Metastatic HR+/HER2- Breas… | Phase 3 | Active Not Recruiting | 701 | Asan Medical Center · Gangnam Severance Hospital · Korea University Anam Hospital 외 3곳 | 2022-12-08 – 2026-12-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 62건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-fulvestrant-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202402798 | 엘브라칸주(풀베스트란트) | 무색에서 노란색의 맑은 점성 액이 무색투명한 프리필드시린지에 든 주사제로… | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402798/EE) | 유효 |
| 202200522 | 풀베트주(풀베스트란트) | 무색에서 노란색의 맑은 점성 액이 무색투명한 프리필드시린지에 든 주사제 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202200522/EE) | 유효 |
| 200711211 | 파슬로덱스주(풀베스트란트) | 무색에서 노란색의 맑은 점성 액이 들어있는 프리필드시린지 | 한국아스트라제네카(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200711211/EE) | 유효 |
| 202503198 | 풀베란트프리필드주사(풀베스트란트) | 무색에서 노란색의 맑은 점성 액이 들어있는 프리필드시린지 | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202503198/EE) | 유효 |
| 202600431 | 풀베서드주(풀베스트란트) | 무색에서 노란색의 맑은 점성 액이 들어있는 프리필드시린지 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600431/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 호르몬 표적 치료제 (선택적 에스트로겐 수용체 분해제, 기존 세포독성 화학요법 아님) |

세포독성 관련 상세 데이터(골수억제, 구토 유발성, 모니터링, 취급 방호)는 없으므로 허가사항의 경고 및 주의사항을 참조하세요.

<!-- review:begin kr-lf-20261225-fulvestrant-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Fulvestrant의 자료에는 허가 5건이 있고, 그중 5건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M217916]풀베스트란트 | 5 |
| 업체 | 한국코러스(주) | 1 |
| 업체 | (주)보령 | 1 |
| 업체 | 한국아스트라제네카(주) | 1 |
| 업체 | 동국제약(주) | 1 |
| 업체 | 삼진제약(주) | 1 |
| 제형 구성 | 단일제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 5건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-fulvestrant-1 -->

## 안전성 고려사항

- **금기 관련 참고 (지식 그래프 기반, 허가사항 문구 아님)**: 간 질환, 담낭 질환, 혈소판감소증, 혈액응고 질환이 약물-질환 금기 관계로 연결되어 있습니다.
- **약물 상호작용**: 총 92건이 확인되었으나 대부분 위험 등급이 분류되지 않았습니다(Unknown). 확인된 상대 약물에는 와파린, 아스피린, 메트포르민, 덱사메타손, 프레드니손, 심바스타틴, 모르핀, 프로톤펌프억제제(판토프라졸, 오메프라졸, 란소프라졸), H2 차단제(라니티딘, 파모티딘) 등이 있습니다. 특히 와파린 병용 시 주의가 필요합니다.

허가사항의 경고·금기 원문은 확보되지 않았으므로 허가 문서를 반드시 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
HIV 감염증 예측은 TxGNN 점수만 높을 뿐(0.9991) 임상시험이 없고, 근거는 전임상 기전 연구 1편과 타 바이러스 연구 1편이 전부입니다(근거 수준 L5). Fulvestrant의 항바이러스 또는 잠복 해제 효과는 직접 입증되지 않았습니다.

**진행하려면 필요한 것:**
- Fulvestrant의 HIV 잠복·전사에 대한 직접적 시험관 내 및 동물 실험 데이터
- 상세 작용 기전(MOA) 데이터 확보
- 허가 문서(MFDS)의 경고·금기·적응증 원문 확보 및 안전성 검토
- 근육주사 제형, 장기 투여 시 안전성 등 HIV 환자군 적용 가능성 평가

*참고: 다른 예측 순위(다발성 내분비 종양, 류마티스 관절염 등) 중에도 신뢰할 만한 근거는 확인되지 않았습니다. 다발성 내분비 종양은 관련 임상시험이 모두 기존 적응증인 유방암 연구여서 질환 매핑 오류로 보이며, 류마티스 관절염은 에스트로겐 차단이 오히려 염증을 악화시킬 수 있음을 시사하는 동물 연구가 있습니다.*

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 5건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

