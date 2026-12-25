---
layout: default
title: Irbesartan
parent: 모델 예측만 (L5)
nav_order: 436
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Irbesartan: 예측 신규 적응증 악성 고혈압성 신질환 (Malignant Hypertensive Renal Disease) (근거 수준 L5). 기존 적응증: 본태고혈압 1. 단일요법으로 혈압이 적절히 조절되지 않는 환자 2. 중등도 또는 중증 고혈압(stage…"
monitor_inn: "IRBESARTAN"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia"]
---

# Irbesartan
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Irbesartan: 고혈압에서 악성 고혈압성 신질환으로
{: .text-alpha }

## 한 문장 요약

Irbesartan은 안지오텐신 II 수용체(AT1) 차단제로, 원래 고혈압 치료에 사용되는 약물입니다.
TxGNN 모델은 **악성 고혈압성 신질환(Malignant Hypertensive Renal Disease)**에 효과가 있을 수 있다고 예측하지만, 이 적응증을 직접 뒷받침하는 **임상시험과 문헌은 없습니다**(근거는 모델 예측뿐).
참고로 차순위 예측인 저산소증 관련 폐고혈압에서는 전임상 문헌이 확인됩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 본태고혈압 1. 단일요법으로 혈압이 적절히 조절되지 않는 환자 2. 중등도 또는 중증 고혈압(stage 2) 환자와 같이 치료 목표 혈압에 도달하기 위해 복합제 투여가 필요한 경우의 초기요법 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201307384/EE)) |
| 예측 신규 적응증 | 악성 고혈압성 신질환 (Malignant Hypertensive Renal Disease) |
| TxGNN 예측 점수 | 0.9931 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 Irbesartan은 AT1 수용체 길항제로, 고혈압과 당뇨병성 신병증에 사용됩니다. 레닌-안지오텐신계(RAS)를 차단하면 사구체 내압과 신장 손상을 줄일 수 있어, 악성 고혈압에 따른 신장 손상에도 기전상 적용 가능할 수 있습니다.

다만 악성 고혈압은 응급 상황으로 보통 정맥 투여 약물로 관리하며, ARB는 일반적으로 1차 치료제가 아닙니다. 이 예측 점수(0.9931)는 모델 예측일 뿐 임상 근거가 아닙니다.

같은 점수대의 다른 예측도 있습니다.
- **악성 신혈관성 고혈압**: RAS 활성화가 원인이므로 기전상 관련이 있습니다. 그러나 양측 신동맥 협착이나 단일 신장의 협착에서는 ARB가 사구체 여과율을 급격히 떨어뜨릴 수 있어 주의가 필요합니다.
- **저산소증 관련 폐고혈압**: 전임상 연구가 있어 근거 수준 L4로 평가됩니다(아래 참고).
- **원인 불명 다인성 폐고혈압**: 근거가 없으며, 저산소증 관련 폐고혈압과 점수가 동일해 독립적 근거라기보다 온톨로지 기반의 공유 신호로 보입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

1순위 예측(악성 고혈압성 신질환)에 대한 문헌은 없습니다. 아래는 참고용으로, 3순위 예측인 저산소증 관련 폐고혈압에 대해 수집된 문헌 중 관련성 높은 것입니다. 대부분 동물 또는 세포 수준의 간접 근거이며, 인체 폐고혈압 데이터는 없습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [35288835](https://pubmed.ncbi.nlm.nih.gov/35288835/) | 2022 | Review | Inflammopharmacology | 심장 허혈로 인한 저산소 상태에서 AT1 수용체 길항제의 다면적 효과 |
| [30356256](https://pubmed.ncbi.nlm.nih.gov/30356256/) | 2018 | 전임상(세포) | PLoS One | 저산소 스트레스 하 심근세포에서 Irbesartan의 보호 효과 |
| [34147903](https://pubmed.ncbi.nlm.nih.gov/34147903/) | 2021 | 전임상(동물) | Biomed Pharmacother | 만성 고산병 쥐 모델에서 콜레스테롤 대사를 통해 폐동맥 병변 개선 |
| [34286497](https://pubmed.ncbi.nlm.nih.gov/34286497/) | 2021 | 전임상(동물) | Eur Rev Med Pharmacol Sci | 고지대 폐고혈압 쥐에서 장내 세균총 조절을 통한 산화 스트레스 개선 |
| [17142340](https://pubmed.ncbi.nlm.nih.gov/17142340/) | 2007 | 전임상(동물) | Am J Physiol Heart Circ Physiol | 신생 쥐에서 만성 간헐적 저산소증이 유도하는 관상동맥 신생혈관 형성 억제 |
| [34626328](https://pubmed.ncbi.nlm.nih.gov/34626328/) | 2022 | 전임상(동물) | Sleep Breath | 수면무호흡 유발 심장 세포자멸사 감소 및 Sirtuin 1 상향 조절 |

<!-- review:begin kr-lt-20261225-irbesartan-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Irbesartan을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00500604](https://clinicaltrials.gov/study/NCT00500604) | Efficacy of Irbesartan/Hydrochlorothiazide Versus Valsartan/Hydrochlorothiazide in Mild to Moderate Hypertension | Phase 4 | Completed | 1617 | Sanofi-Aventis Administrative Office | 2007-07 – 2010-01 |
| [NCT00264212](https://clinicaltrials.gov/study/NCT00264212) | AMISH : Aprovel for Management of Isolated Systolic Hypertension | Phase 4 | Completed | 436 | Sanofi-Aventis | 2004-08 |
| [NCT02842359](https://clinicaltrials.gov/study/NCT02842359) | Evaluation of the Fixed-dose Combination of Irbesartan/Atorvastatin in Type 2 Diabetic Patients Diagnosed With Hyperlipidemia and Hypertension | Phase 4 | Completed | 11 | Korea | 2016-08-23 – 2018-04-19 |
| [NCT03762850](https://clinicaltrials.gov/study/NCT03762850) | A Study of the Effect and Safety of Sparsentan in the Treatment of Patients With IgA Nephropathy | Phase 3 | Completed | 406 | Travere Investigational Site | 2018-12-11 – 2026-08-19 |
| [NCT03493685](https://clinicaltrials.gov/study/NCT03493685) | Study of Sparsentan in Patients With Primary Focal Segmental Glomerulosclerosis (FSGS) | Phase 3 | Completed | 371 | Travere Investigational Site | 2018-04-17 – 2026-03-19 |
| [NCT05476354](https://clinicaltrials.gov/study/NCT05476354) | Clinical Efficacy and Safety Evaluation of Irbesartan and Amlodipine Combined Therapy in Essential Hypertension Patients | Phase 3 | Completed | 271 | Severance Hospital | 2022-07-05 – 2023-06-13 |
| [NCT01442987](https://clinicaltrials.gov/study/NCT01442987) | Efficacy and Safety of Irbesartan and Atorvastatin in Hypertension and Hyperlipidemia | Phase 3 | Completed | 230 | 16 institutions including Seoul National University Hospital | 2011-05 – 2013-05 |
| [NCT05475665](https://clinicaltrials.gov/study/NCT05475665) | Clinical Efficacy and Safety Evaluation of Irbesartan High and Amlodipine Combined Therapy in Essential Hypertension Patients | Phase 3 | Completed | 157 | Hanyang University Seoul Hospital | 2022-07-14 – 2023-06-13 |
| [NCT04488978](https://clinicaltrials.gov/study/NCT04488978) | Phase 2 Study to Evaluate the Efficacy and Safety of Irbesartan and Amlodipine Combined or Alone in Patients With Essential Hypetension | Phase 2 | Completed | 440 | Yonsei University Health System, Severance Hospital | 2020-05-21 – 2021-11-09 |
| [NCT00950066](https://clinicaltrials.gov/study/NCT00950066) | Irbesartan and Amlodipine Combination in Controlling Blood Pressure | Phase 2 | Completed | 270 | Sanofi-Aventis Administrative Office | 2009-07 – 2010-01 |
| [NCT01447797](https://clinicaltrials.gov/study/NCT01447797) | A Bioequivalence Study Comparing Irbesartan/Atorvastatin Combination Tablet With Coadministration of Irbesartan and Atorvastatin | Phase 1 | Completed | 52 | Korea University Anam Hospital | 2011-09 – 2011-12 |
| [NCT05663073](https://clinicaltrials.gov/study/NCT05663073) | Pharmacokinetics of Irbesartan/Amlodipine FDC and Co-administration of Irbesartan and Amlodipine in Healthy Volunteers | Phase 1 | Completed | 46 | H Plus Yangji Hospital | 2022-09-13 – 2023-04-21 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 15건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-irbesartan-1 -->

## 한국 시판 정보

주요 허가 5건입니다. 허가 적응증은 원문 텍스트가 아닌 허가 문서 링크로만 제공되어 요약할 수 없습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200701738 | 아프로벨정300밀리그램(이르베사르탄) | 흰색 또는 거의 흰색의 양면이 볼록하고 한 면에는 심장모양이 새겨져 있고… | (주)한독 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200701738/EE) | 유효 |
| 200702136 | 코아프로벨정300/12.5밀리그램 | 분홍색의 양면이 볼록하고 한 면에는 심장모양이 새겨져 있고 다른 한 면에… | (주)한독 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200702136/EE) | 유효 |
| 202303235 | 아프로바스크정300/5밀리그램(이르베사르탄,암로디핀베실산염) | 노란색의 달걀형 필름코팅정 | (주)한독 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202303235/EE) | 유효 |
| 200703852 | 이베스딜정150밀리그램(이르베사르탄) | 흰색의 타원형 필름코팅정제 | 안국약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200703852/EE) | 유효 |
| 201707500 | 셀프로벨플러스정150/12.5밀리그램 | 분홍색의 양면이 볼록한 장방형의 필름코팅정제 | (주)셀트리온제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201707500/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-irbesartan-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Irbesartan의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M251853]이르베사르탄 | 10 |
| 주성분 (MFDS 원문) | [M223356]히드로클로로티아지드\|[M251853]이르베사르탄 | 8 |
| 주성분 (MFDS 원문) | [M255988]이르베사탄\|[M223356]히드로클로로티아지드 | 1 |
| 주성분 (MFDS 원문) | [M222875]암로디핀베실산염\|[M251853]이르베사르탄 | 1 |
| 업체 | (주)한독 | 3 |
| 업체 | 대한약품공업(주) | 2 |
| 업체 | (주)한국파마 | 2 |
| 업체 | 안국약품(주) | 2 |
| 업체 | (주)셀트리온제약 | 2 |
| 업체 | 그 밖에 7종 | 9 |
| 제형 구성 | 복합제 | 10 |
| 제형 구성 | 단일제 | 10 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-irbesartan-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 수집되지 않았습니다. 안전성 정보는 허가사항을 참조하세요.

- **약물 상호작용**: 100건이 조회되었으며, 주요 항목은 다음과 같습니다.
  - **Major**: Potassium citrate, Potassium bicarbonate (고칼륨혈증 위험)
  - **Moderate**: Hydrocortisone, Dexamethasone, Betamethasone, Triamcinolone, Budesonide 등 코르티코스테로이드; Acetylsalicylic acid; Morphine; Bupropion; Aprepitant; Canagliflozin, Dapagliflozin, Empagliflozin; Insulin aspart, Insulin degludec 등
- **지식그래프상 금기 관련 질환** (허가 문구가 아닌 모델 지식그래프 기반): 혈관부종(ARB 유발 혈관부종 포함), 췌장염, 전신홍반루푸스, 근병증, 횡문근융해, 당뇨병/당뇨병성 케톤산증, 저혈압성 장애, 무뇨증, 통풍, 고칼슘혈증, 신석회화증, 간성 혼수/간성뇌병증, 신동맥 폐쇄 등
- **예측 적응증 관련 주의**: 양측 신동맥 협착 또는 단일 신장의 협착에서는 사구체 여과율이 급감할 수 있으며, 폐고혈압 환자에서는 전신 혈관 확장과 저혈압이 우려됩니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
악성 고혈압성 신질환에 대한 임상시험과 문헌이 전혀 없고 근거는 모델 점수(0.9931)뿐입니다. 악성 고혈압은 정맥 투여 약물로 관리하는 응급 질환이어서 경구 ARB의 역할도 불분명합니다. 저산소증 관련 폐고혈압은 전임상 근거(L4)가 있어 연구 과제로 검토할 수 있으나, 인체 데이터는 없습니다.

**진행하려면 필요한 것:**
- 허가사항(MFDS 첨부문서)의 경고·금기·적응증 원문 확보 (현재 안전성 심사 진행이 불가능한 차단 수준의 데이터 공백)
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 악성 고혈압성 신질환 및 신혈관성 고혈압에 대한 임상시험·관찰 연구 문헌 검색
- 폐고혈압에 대해 인체 대상 연구 여부 확인과 저혈압 위험을 고려한 안전성 평가
- 투여 경로 적합성 및 기존 적응증과의 유사성 평가 (현재 미평가 상태)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

