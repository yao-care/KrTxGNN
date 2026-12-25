---
layout: default
title: Capecitabine
parent: 모델 예측만 (L5)
nav_order: 177
evidence_level: L5
indication_count: 1
monitor_inn: "Capecitabine"
predicted_indications: ["gastric adenocarcinoma and proximal polyposis of the stomach"]
last_modified_at: 2026-11-24
description: "Capecitabine: 예측 신규 적응증 위 선암 및 위 근위부 용종증 (근거 수준 L5). 기존 적응증: ○ 결장 직장암 · - 전이성 결장직장암의 1차요법 · - stage III(Dukes'C)의 결장암의…"
---

# Capecitabine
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

## Capecitabine: 기존 적응증에서 위 선암 및 위 근위부 용종증으로
{: .text-alpha }

## 한 문장 요약

Capecitabine은 한국에서 허가된 항암제입니다(허가 건수와 상태는 빠른 개요 참조). 다만 이번 데이터에는 허가 적응증의 본문이 담겨 있지 않고 허가문서 링크만 있어 구체적인 기존 적응증은 확인되지 않습니다.
TxGNN 모델은 **위 선암 및 위 근위부 용종증(gastric adenocarcinoma and proximal polyposis of the stomach)**에 효과가 있을 수 있다고 예측하지만, 현재 이 질환을 직접 다룬 **임상시험과 문헌은 확인되지 않았습니다**.

<!-- review:begin kr-lic-20261124c-capecitabine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Capecitabine은 한국에서 단일 성분 제제 7건으로 허가된 항암제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-capecitabine-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 결장 직장암 · - 전이성 결장직장암의 1차요법 · - stage III(Dukes'C)의 결장암의 수술 후 보조요법(adjuvant treatment) ㆍstage III(Dukes'C)의 결장암 환자에서 원발 종양을 수술로 완전히 절제(complete resection)하고… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201200727/EE)) |
| 예측 신규 적응증 | 위 선암 및 위 근위부 용종증 |
| TxGNN 예측 점수 | 0.9994 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 7건 / 전체 11건) |
| 허가증 수 | 11건 (유효 7건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Capecitabine 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “카페시타빈은 생체 내에서 플루오로우라실로 대사된다. 정상 세포와 종양 세포 모두 플루오로우라실을 5-플루오로-2'-디옥시우리딘 일인산(FdUMP) 및 5-플루오로우리딘 삼인산(FUTP)으로 대사한다. 이들 대사체는 두 가지 서로 다른 기전에 의해 세포 손상을 일으킨다.” 영어 원문: "Capecitabine is metabolized to fluorouracil in vivo. Both normal and tumor cells metabolize fluorouracil to 5-fluoro-2'-deoxyuridine monophosphate (FdUMP) and 5-fluorouridine triphosphate (FUTP). These metabolites cause cell injury by two different mechanisms." ([DailyMed: Xeloda (capecitabine) prescribing information, H2-Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e702d84d-7162-4751-bf37-d724cc7e45a5), 버전 2026-02-05; 확인일 2026-11-19). Capecitabine은 단일 성분 항암제로 한국에서 허가·유통되고 있으며, 이 보고서에 사용된 데이터만으로는 기전상 위 선암에 적용될 수 있는 이유를 구체적으로 설명할 수 없습니다.

이번 예측 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 생물학적 근거가 아니라 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있습니다. 기존 허가 적응증의 내용이 확인되지 않았으므로, 기존 적응증과 예측 질환 사이의 연관성도 평가할 수 없습니다.

<!-- review:begin kr-lt-20261225-capecitabine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Capecitabine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05203172](https://clinicaltrials.gov/study/NCT05203172) | The FLOTILLA Study: Providing Continued Access to The Study Medicines Encorafenib and Binimetinib for Participants in Prior Clinical Trials | Phase 4 | Recruiting | 210 | Seoul National University Hospital · Severance Hospital, Yonsei University Health System · Samsung Medical Center | 2022-07-05 – 2032-06-30 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | National Cancer Center ( Site 1800) · Seoul National University Bundang Hospital ( Site 1801) · Kyungpook National University Chilgok Hospital ( Site 1805) 외 5곳 | 2025-06-30 – 2034-12-29 |
| [NCT07431281](https://clinicaltrials.gov/study/NCT07431281) | Sonesitatug Vedotin in Combination With Capecitabine With or Without Rilvegostomig in Participants With Advanced or Metastatic Gastric, Gastroesophage… | Phase 3 | Recruiting | 2130 | Research Site | 2026-02-03 – 2031-10-27 |
| [NCT00069095](https://clinicaltrials.gov/study/NCT00069095) | A Study of Capecitabine (Xeloda) and Bevacizumab as a First-line Therapy in Patients With Metastatic Colorectal Cancer | Phase 3 | Completed | 2035 | Seoul | 2003-07 – 2009-04 |
| [NCT02872116](https://clinicaltrials.gov/study/NCT02872116) | Efficacy Study of Nivolumab Plus Ipilimumab or Nivolumab Plus Chemotherapy Against Chemotherapy in Stomach Cancer or Stomach/Esophagus Junction Cancer | Phase 3 | Completed | 2031 | Local Institution - 0132 · Local Institution - 0131 | 2016-10-12 – 2024-06-06 |
| [NCT06112379](https://clinicaltrials.gov/study/NCT06112379) | A Phase III Randomised Study to Evaluate Dato-DXd and Durvalumab for Neoadjuvant/Adjuvant Treatment of Triple-Negative or Hormone Receptor-low/HER2-ne… | Phase 3 | Active Not Recruiting | 1902 | Research Site | 2023-11-14 – 2032-09-23 |
| [NCT00069121](https://clinicaltrials.gov/study/NCT00069121) | A Study of Xeloda (Capecitabine) Plus Oxaliplatin in Patients With Colon Cancer | Phase 3 | Completed | 1886 | Seoul National Uni Hospital; Dept. of Internal Medicine/Hematology/Oncology · Yonsei Medical Center; Dept. of Medicine , Division of Hemato-Oncology · Hanyang Uni Hospital; Dept. of Internal Medicine , Section of Hemato-Oncology 외 2곳 | 2003-04-18 – 2011-04-21 |
| [NCT03675737](https://clinicaltrials.gov/study/NCT03675737) | Pembrolizumab (MK-3475) Plus Chemotherapy Versus Placebo Plus Chemotherapy in Participants Gastric or Gastroesophageal Junction (GEJ) Adenocarcinoma (… | Phase 3 | Completed | 1579 | Seoul National University Hospital ( Site 2803) · Severance Hospital Yonsei University Health System ( Site 2800) · Asan Medical Center ( Site 2802) 외 1곳 | 2018-11-08 – 2025-03-03 |
| [NCT06393374](https://clinicaltrials.gov/study/NCT06393374) | Sacituzumab Tirumotecan (MK-2870) Plus Pembrolizumab Versus TPC in TNBC Who Did Not Achieve pCR (MK-2870-012) | Phase 3 | Recruiting | 1530 | Seoul National University Hospital-Internal Medicine ( Site 3102) · Severance Hospital, Yonsei University Health System-Medical oncology ( Site 3100) · Asan Medical Center-Department of Oncology ( Site 3103) 외 2곳 | 2024-06-24 – 2037-12-14 |
| [NCT05633654](https://clinicaltrials.gov/study/NCT05633654) | Study of Sacituzumab Govitecan-hziy and Pembrolizumab Versus Treatment of Physician's Choice in Patients With Triple Negative Breast Cancer Who Have R… | Phase 3 | Recruiting | 1514 | Soonchunhyang University Cheonan Hospital · Kyungpook National University Chilgok Hospital · Seoul National University Bundang Hospital 외 7곳 | 2022-12-12 – 2031-08 |
| [NCT06312176](https://clinicaltrials.gov/study/NCT06312176) | A Study of Sacituzumab Tirumotecan (MK-2870) as a Single Agent and in Combination With Pembrolizumab (MK-3475) Versus Treatment of Physician's Choice… | Phase 3 | Active Not Recruiting | 1320 | Seoul National University Hospital-Internal Medicine ( Site 2353) · Severance Hospital, Yonsei University Health System-Medical oncology ( Site 2350) · Asan Medical Center-Department of Oncology ( Site 2352) 외 1곳 | 2024-04-14 – 2032-06-11 |
| [NCT00399035](https://clinicaltrials.gov/study/NCT00399035) | Cediranib (AZD2171, RECENTIN™) in Addition to Chemotherapy in Patients With Untreated Metastatic Colorectal Cancer | Phase 3 | Completed | 1254 | Research Site | 2006-11 – 2016-08 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 168건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-capecitabine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201200727 | 젤타빈정(카페시타빈)(수출용) | 미홍색의 타원형 필름코팅정 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201200727/EE) | 유효 |
| 201309043 | 젤로빅정500밀리그램(카페시타빈) | 미홍색의 타원형 필름코팅정 | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201309043/EE) | 유효 |
| 200008797 | 젤로다정500밀리그램(카페시타빈) | 미홍색의 타원형 필름코팅정 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200008797/EE) | 유효 |
| 200008796 | 젤로다정150밀리그램(카페시타빈) | 미홍색의 타원형 필름코팅정 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200008796/EE) | 유효 |
| 201309978 | 젤로빅정150밀리그램(카페시타빈) | 미홍색의 타원형 필름코팅정 | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201309978/EE) | 유효 |

위 표는 허가 11건 중 5건입니다.

<!-- licenses:end -->

이 외에 알보젠코리아의 잘보빈정 150mg(201602786)과 500mg(201507291)도 허가되어 있어, 전체 허가는 7건입니다.

## 세포독성

Capecitabine은 항종양약(fluoropyrimidine 계열)입니다. 다만 이번 데이터에는 세포독성 관련 상세 정보가 없으므로 허가사항의 경고 및 주의사항을 참조하세요.

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (fluoropyrimidine 계열) |
| 모니터링 항목 | 지식 그래프에 호중구감소증, 혈소판감소증, 빈혈, 간·신기능 장애 관련 금기 관계가 기록되어 있어 CBC, 간기능, 신기능 확인이 필요합니다 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-capecitabine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Capecitabine의 자료에는 허가 11건이 있고, 그중 7건이 유효하며 4건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M089886]카페시타빈 | 7 |
| 업체 | 일동제약(주) | 2 |
| 업체 | (주)보령 | 2 |
| 업체 | 알보젠코리아(주) | 2 |
| 업체 | 한국유나이티드제약(주) | 1 |
| 제형 구성 | 단일제 | 7 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 7건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-capecitabine-1 -->

## 안전성 고려사항

허가사항상의 경고·금기 정보는 이번 데이터에 포함되어 있지 않아, 안전성 정보는 허가사항을 참조하세요.

- **지식 그래프상 금기 관계** (허가문서 내용이 아닌 지식 그래프 기록): 간 질환, 담낭 질환, 혈소판감소증, 감염성 질환, 호중구감소증, 무과립구증, 관상동맥 질환, 빈혈, 거대적혈구성 빈혈, 고빌리루빈혈증, 유전성 고빌리루빈혈증, 길버트 증후군, 신기능 장애, 심정지, 심장 전도 질환, 괴사성 장염, 구내염, 디하이드로피리미딘 탈수소효소(DPD) 결핍증
- **약물 상호작용**: 총 100건이 조회되었습니다. 주요 항목은 다음과 같습니다.
  - 중등도: Metronidazole, Tinidazole
  - 경미: Aluminum hydroxide, Levofloxacin, Magaldrate, Magnesium carbonate, Magnesium hydroxide, Magnesium oxide
  - 등급 미상: Pantoprazole, Omeprazole, Lansoprazole, Metformin, Glimepiride 등

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 질환을 직접 다룬 임상시험과 문헌이 없어 근거 수준은 모델 예측만 있는 L5입니다. 또한 허가 적응증 본문과 허가사항상 경고·금기 정보가 확보되지 않아 안전성 검토도 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처(MFDS) 허가문서에서 적응증, 경고, 금기 정보 확보
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 위 선암 및 위 근위부 용종증을 직접 다룬 임상시험과 문헌 탐색
- 기존 허가 적응증과 예측 질환의 관계 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Xeloda (capecitabine) prescribing information, H2-Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e702d84d-7162-4751-bf37-d724cc7e45a5) |
| 2026-11-24 | 단일·복합 표기: “Capecitabine은 한국에서 단일 성분 제제 7건으로 허가된 항암제…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 7건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

