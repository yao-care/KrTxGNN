---
layout: default
title: Aprepitant
parent: 모델 예측만 (L5)
nav_order: 81
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Aprepitant: 예측 신규 적응증 신장성 항이뇨 부적절 증후군 (nephrogenic syndrome of inappropriate antidiuresis) (근거 수준 L5). 기존 적응증: 1. 항암 화학요법에 의한 구역과 구토 (CINV) 의 예방 다른 항구토제와 병용하여 다음과 같은 경우에…"
monitor_inn: "Aprepitant"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "hypertrichosis (disease)", "pulmonary hypertension", "leprosy", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "kyphoscoliotic heart disease", "syndrome with a Dandy-Walker malformation as major feature", "subarachnoid hemorrhage (disease)", "isolated genetic hair shaft abnormality"]
---

# Aprepitant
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

## Aprepitant: 항구토 적응증에서 신장성 항이뇨호르몬 부적절 분비 증후군으로
{: .text-alpha }

## 한 문장 요약

Aprepitant는 NK1 수용체 길항제로, 한국에서 단일제 캡슐로 허가되어 시판 중입니다. 다만 허가 적응증 원문은 이번에 확보한 자료에 텍스트로 포함되어 있지 않습니다.
TxGNN 모델은 **신장성 항이뇨 부적절 증후군(nephrogenic syndrome of inappropriate antidiuresis)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건, 직접 관련 문헌도 0편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 항암 화학요법에 의한 구역과 구토 (CINV) 의 예방 다른 항구토제와 병용하여 다음과 같은 경우에 투여한다. - 심한 구토유발성 항암화학요법 (HEC, Highly Emetogenic Chemotherapy) (예, 고용량의 시스플라틴) 의 초기 및 반복 치료에 의한 급성 및… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202200038/EE)) |
| 예측 신규 적응증 | 신장성 항이뇨 부적절 증후군 (nephrogenic syndrome of inappropriate antidiuresis) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 4건) |
| 허가증 수 | 4건 (유효 4건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Aprepitant 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “아프레피탄트는 사람 substance P/뉴로키닌 1(NK 1 ) 수용체의 선택적 고친화도 길항제이다. 아프레피탄트는 세로토닌(5-HT 3 ), 도파민 및 코르티코스테로이드 수용체에 대한 친화도가 거의 또는 전혀 없다. 동물 모델에서 아프레피탄트는 중추 작용을 통해 시스플라틴과 같은 세포독성 화학요법제에 의해 유발되는 구토를 억제하는 것으로 나타났다.” 영어 원문: "Aprepitant is a selective high-affinity antagonist of human substance P/neurokinin 1 (NK 1 ) receptors. Aprepitant has little or no affinity for serotonin (5-HT 3 ), dopamine, and corticosteroid receptors. Aprepitant has been shown in animal models to inhibit emesis induced by cytotoxic chemotherapeutic agents, such as cisplatin, via central actions." ([DailyMed: Cinvanti (aprepitant) prescribing information, Heron Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4c218d3a-a508-4abc-9ed8-a6e8e191d1b4), 버전 2026-04-01; 확인일 2026-11-19). 알려진 정보에 따르면 Aprepitant는 NK1(substance P) 수용체 길항제입니다. substance P/NK1 신호가 바소프레신 관련 경로를 통해 수분 균형에 관여할 가능성은 있으나, 가설 수준입니다.

신장성 항이뇨 부적절 증후군(nephrogenic SIAD)은 바소프레신 V2 수용체(AVPR2)의 활성화 돌연변이로 발생합니다. 이는 중추 NK1 차단 효과보다 하류에서 일어나는 변화이므로, 기전상 연결고리는 약합니다. 높은 TxGNN 점수는 계산상 예측일 뿐입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 이 적응증과 직접 관련된 문헌이 없습니다.

참고로 3순위 예측 질환인 폐고혈압에서 검색된 1편(PMID 28261651)은 Aprepitant와 무관한 pazopanib+cisplatin 1상 시험으로, 잘못 연결된 결과로 판단됩니다.

<!-- review:begin kr-lt-20261225-aprepitant-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Aprepitant을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02532634](https://clinicaltrials.gov/study/NCT02532634) | Ramosetron, Aprepitant, and Dexamethasone Versus Palonosetron, Aprepitant, and Dexamethasone | Phase 4 | Completed | 292 | St. Vincent'S Hospital · Keimyung University Dongsan Medical Center · Chungnam National University Hospita 외 7곳 | 2015-08-19 – 2018-05-08 |
| [NCT01897337](https://clinicaltrials.gov/study/NCT01897337) | The Effect of Combining Aprepitant With Ondansetron in High-risk Patients for Postoperative Nausea and Vomiting | Phase 4 | Completed | 125 | Gangnam severance hospital | 2012-06 – 2013-06 |
| [NCT01012336](https://clinicaltrials.gov/study/NCT01012336) | Safety and Efficacy of Aprepitant, Ramosetron, and Dexamethasone for Chemotherapy-Induced Nausea and Vomiting in Patients With Ovarian Cancer Treated… | Phase 2 | Completed | 89 | Samsung Medical Center | 2010-05 – 2012-04 |
| [NCT01046461](https://clinicaltrials.gov/study/NCT01046461) | Ramosetron, Aprepitant and Dexamethasone (RAD) in Solid Cancer | Phase 2 | Unknown | 41 | Hallym University Sacred Heart Hospital | 2010-01 – 2012-06 |
| [NCT01440673](https://clinicaltrials.gov/study/NCT01440673) | Aprepitant for Postoperative Nausea and Vomiting in Laparoscopic Hysterectomy | N/A | Completed | 150 | Gil Medical Center Gachon University | 2010-03 – 2010-09 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 5건이 확인되었고 그중 5건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-aprepitant-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202200038 | 아탄트캡슐125밀리그램(아프레피탄트) | 흰색 내지 미백색의 과립이 든 상부 분홍색 하부 흰색의 경질캡슐 | (주)에이스파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202200038/EE) | 유효 |
| 202200037 | 아탄트캡슐80밀리그램(아프레피탄트) | 흰색 내지 미백색의 과립이 든 상부 흰색 하부 흰색의 경질캡슐 | (주)에이스파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202200037/EE) | 유효 |
| 200610725 | 에멘드캡슐80밀리그램(아프레피탄트) | 하부에 검은색으로 "461"과 "80mg"이 새겨진 상하 흰색의 불투명한… | 한국엠에스디(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200610725/EE) | 유효 |
| 200610726 | 에멘드캡슐125밀리그램(아프레피탄트) | 하부에 검은색으로 "462"와 "125mg"이 새겨진 상부 분홍색, 하부… | 한국엠에스디(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200610726/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-aprepitant-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Aprepitant의 자료에는 허가 4건이 있고, 그중 4건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M211076]아프레피탄트 | 4 |
| 업체 | (주)에이스파마 | 2 |
| 업체 | 한국엠에스디(주) | 2 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 4건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-aprepitant-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건이 조회되었으며, 일부 주요 항목은 다음과 같습니다.
  - **Major**: Fentanyl, Alfentanil, Acalabrutinib
  - **Moderate**: Paclitaxel, Abemaciclib, Nifedipine, Ibuprofen, Hydrocortisone, Levonorgestrel, Fluvoxamine, Gefitinib 등
  - **Minor**: Dolutegravir

그 외 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 매우 높지만 임상시험과 문헌 근거가 전혀 없고(L5), 질환의 원인인 V2 수용체 활성화 돌연변이는 NK1 차단으로 설명하기 어렵습니다. 현 단계에서 진행하기에는 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기 포함) 확보 및 분석
- 상세한 작용 기전 데이터(MOA) 확보
- substance P/NK1과 바소프레신 경로의 연관성을 보여주는 전임상 또는 기전 연구
- 참고: 예측 목록 중 지주막하출혈은 기전상 가장 개연성이 있으나, 이 역시 현재 근거는 없으며 우선 검토 대상으로 고려할 수 있음

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Cinvanti (aprepitant) prescribing information, Heron Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4c218d3a-a508-4abc-9ed8-a6e8e191d1b4) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 4건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 5건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

