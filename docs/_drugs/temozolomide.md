---
layout: default
title: Temozolomide
parent: 모델 예측만 (L5)
nav_order: 722
evidence_level: L5
indication_count: 1
monitor_inn: "TEMOZOLOMIDE"
predicted_indications: ["cauda equina neoplasm"]
last_modified_at: 2026-12-08
description: "Temozolomide: 예측 신규 적응증 마미총 종양 (근거 수준 L5). 기존 적응증: 1) 새로이 진단된 다형성 교아종(Glioblastoma multiforme)의 치료 ; 초기에는 방사선…"
---

# Temozolomide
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

## Temozolomide: 기존 허가 적응증에서 마미총 종양(Cauda Equina Neoplasm)으로
{: .text-alpha }

## 한 문장 요약

Temozolomide는 한국에서 허가증이 있는 경구 알킬화제입니다(허가 건수와 상태는 빠른 개요 참조). 다만 이번 보고서에 정리된 데이터에는 허가 적응증의 본문이 포함되어 있지 않습니다.
TxGNN 모델은 **마미총 종양(Cauda Equina Neoplasm)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험은 없고 **증례 보고 1건**만 확인됩니다.
따라서 현재 근거는 모델 예측 수준(L5)입니다.

<!-- review:begin kr-lic-20261124c-temozolomide-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Temozolomide는 한국에서 단일성분 제제로 9건의 허가증이 있는 경구 알킬화제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-temozolomide-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1) 새로이 진단된 다형성 교아종(Glioblastoma multiforme)의 치료 ; 초기에는 방사선 치료와 병용 하며,이후 단독으로 투여한다. 2) 표준요법에 실패한 재발성, 진행성 다형성 교아종(Glioblastoma multiforme) 및 미분화성상세포종… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503273/EE)) |
| 예측 신규 적응증 | 마미총 종양 |
| TxGNN 예측 점수 | 0.9930 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 6건 / 전체 11건) |
| 허가증 수 | 11건 (유효 6건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Temozolomide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Temozolomide는 직접적인 활성은 없으나 생리적 pH에서 빠른 비효소적 전환을 거쳐 반응성 화합물인 5-(3-methyltriazen-1-yl)-imidazole-4-carboxamide(MTIC)로 변환된다. MTIC의 세포독성은 주로 DNA 알킬화, 특히 구아닌의 O 6 및 N 7 위치에서의 알킬화에 기인하는 것으로 생각되며, 이는 DNA 이중가닥 절단을 일으켜 세포예정사(programmed cell death)를 초래한다.” 영어 원문: "Temozolomide is not directly active but undergoes rapid nonenzymatic conversion at physiologic pH to the reactive compound 5-(3-methyltriazen-1-yl)-imidazole-4-carboxamide (MTIC). The cytotoxicity of MTIC is thought to be primarily due to DNA alkylation, mainly at the O 6 and N 7 positions of guanine, which causes DNA double strand breaks and results in programmed cell death." ([DailyMed: Temodar (temozolomide) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046a9011-3911-4d3f-a15f-fbb56d5aad56), 버전 2026-02-20; 확인일 2026-11-19). 일반적으로 알려진 정보에 따르면 Temozolomide는 DNA를 메틸화(특히 O6-구아닌)하여 종양 세포에 세포독성 손상과 세포자멸사를 일으키는 경구 알킬화제입니다. 효과는 MGMT 발현이 낮거나 MGMT 프로모터가 메틸화된 경우에 크게 좌우됩니다.

마미총 종양은 대부분 점액유두상 상의세포종(myxopapillary ependymoma)이며, 그 밖의 상의세포·신경교 종양도 있습니다. Temozolomide는 혈액뇌장벽을 통과하고 교모세포종 같은 중추신경계 악성 종양에서 이미 사용되고 있어, 생물학적으로 그럴듯한 근거가 됩니다.

다만 마미총 종양의 MGMT 상태는 다양하고 충분히 규명되지 않아 기전적 연관성은 간접적입니다. 높은 TxGNN 점수는 계산상의 예측일 뿐 임상 근거를 대체하지 못합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [29270703](https://pubmed.ncbi.nlm.nih.gov/29270703/) | 2018 | 증례 보고 | European Spine Journal | 여러 차례 재발하고 뇌척수액으로 파종된 척수 점액유두상 상의세포종에서 Temozolomide가 뚜렷한 효과를 보인 1례와 문헌 고찰 |
| [42760727](https://pubmed.ncbi.nlm.nih.gov/42760727/) | 2026 | 증례 보고 | Medicine | 비강 NUT 암종의 방사선 포함 다학제 치료 증례. 마미총 종양과는 직접 관련이 없음 |
| [18706663](https://pubmed.ncbi.nlm.nih.gov/18706663/) | 2009 | 증례 보고 | Neuro-Chirurgie | 뇌교 신경교종 소아의 신경수막 크립토코쿠스증 증례. 마미총 종양과는 직접 관련이 없음 |

마미총 종양과 직접 관련된 문헌은 첫 번째 증례 보고(척수 점액유두상 상의세포종) 1건뿐이며, 이는 마미총 부위 종양에 대한 간접적 단일 증례 근거입니다. 나머지 두 편은 이 질환과 관련성이 낮습니다.

<!-- review:begin kr-lt-20261225-temozolomide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Temozolomide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00943826](https://clinicaltrials.gov/study/NCT00943826) | A Study of Bevacizumab (Avastin®) in Combination With Temozolomide and Radiotherapy in Participants With Newly Diagnosed Glioblastoma | Phase 3 | Completed | 921 | Pusan National University Hospital; Neuro Sugery · Kyungpook National University Hosital; Neuro Sugery · National Cancer Centre; Neurosurgery Dept 외 5곳 | 2009-06-29 – 2015-09-09 |
| [NCT00916409](https://clinicaltrials.gov/study/NCT00916409) | Effect of NovoTTF-100A Together With Temozolomide in Newly Diagnosed Glioblastoma Multiforme (GBM) | Phase 3 | Completed | 700 | Asan Medical Center · Yeungnam University Hospital · Chungnam National University Hospital (CNUH) 외 6곳 | 2009-06 – 2017-03 |
| [NCT02573324](https://clinicaltrials.gov/study/NCT02573324) | A Study of ABT-414 in Participants With Newly Diagnosed Glioblastoma (GBM) With Epidermal Growth Factor Receptor (EGFR) Amplification | Phase 3 | Completed | 691 | National Cancer Center /ID# 141845 · Duplicate_Yonsei University Health System, Severance hospital. /ID# 141846 · Seoul National University Hospital /ID# 143886 외 2곳 | 2015-01-04 – 2022-04-04 |
| [NCT04164199](https://clinicaltrials.gov/study/NCT04164199) | Study of Tislelizumab, Pamiparib, and Other Investigational Agents in Participants With Advanced Malignancies | Phase 3 | Completed | 404 | Cha Bundang Medical Center, Cha University · National Cancer Center (Korea) · The Catholic University of Korea, St Vincents Hospital 외 11곳 | 2019-12-19 – 2026-05-23 |
| [NCT02414165](https://clinicaltrials.gov/study/NCT02414165) | The Toca 5 Trial: Toca 511 & Toca FC Versus Standard of Care in Patients With Recurrent High Grade Glioma | Phase 2/3 | Terminated | 403 | Seoul National University Hospital · Severance Hospital · Samsung Medical Center 외 1곳 | 2015-11-30 – 2019-12-20 |
| [NCT02685605](https://clinicaltrials.gov/study/NCT02685605) | Intraoperative Radiotherapy in Newly Diagnosed Glioblastoma Multiforme | Phase 3 | Active Not Recruiting | 314 | Gangnam Severance Hospital, Yonsei University College of Medicine | 2016-12-09 – 2026-06 |
| [NCT05439278](https://clinicaltrials.gov/study/NCT05439278) | Conventional Versus Hypofractionated Radiotherapy With Temozolomide in Elderly Glioblastoma | Phase 3 | Recruiting | 178 | Severance hospital | 2025-02-01 – 2030-12-31 |
| [NCT00761280](https://clinicaltrials.gov/study/NCT00761280) | Efficacy and Safety of AP 12009 in Patients With Recurrent or Refractory Anaplastic Astrocytoma or Secondary Glioblastoma | Phase 3 | Terminated | 27 | Severance Hospital, Yonsei University College of Medicine · Kangnam St. Mary's Hospital · Asan Medical Center | 2008-12 – 2012-06 |
| [NCT03899155](https://clinicaltrials.gov/study/NCT03899155) | Pan Tumor Rollover Study | Phase 2 | Recruiting | 1500 | Local Institution - 0389 · Asan Medical Center · National Cancer Center 외 4곳 | 2019-08-09 – 2029-08-25 |
| [NCT05417594](https://clinicaltrials.gov/study/NCT05417594) | Study of AZD9574 as Monotherapy and in Combination With Anti-cancer Agents in Participants With Advanced Solid Malignancies | Phase 1/2 | Recruiting | 695 | Research Site | 2022-06-24 – 2028-07-12 |
| [NCT02343406](https://clinicaltrials.gov/study/NCT02343406) | Adult Study: ABT-414 Alone or ABT-414 Plus Temozolomide vs. Lomustine or Temozolomide for Recurrent Glioblastoma Pediatric Study: Evaluation of ABT-41… | Phase 2 | Completed | 266 | Seoul National Univ Bundang ho /ID# 136841 · Samsung Medical Center /ID# 136842 · Seoul National University Hospital /ID# 136840 | 2015-02-17 – 2019-06-24 |
| [NCT07492680](https://clinicaltrials.gov/study/NCT07492680) | A Study of Navlimetostat (BMS-986504) Monotherapy and in Combination With Other Agents in Participants With Advanced and/or Metastatic Solid Tumors Wi… | Phase 2 | Recruiting | 254 | Seoul National University Hospital · Severance Hospital, Yonsei University Health System · Asan Medical Center | 2026-07-27 – 2032-05-20 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 23건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-temozolomide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201503273 | 테모람캡슐20밀리그램(테모졸로미드) | 흰색 내지 엷은 분홍색 또는 엷은 주황색의 가루가 충진된 상부 노랑색,… | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503273/EE) | 유효 |
| 201503271 | 테모람캡슐250밀리그램(테모졸로미드) | 흰색 내지 엷은 분홍색 또는 엷은 주황색의 가루가 충진된 상부 흰색, 하… | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503271/EE) | 유효 |
| 201502604 | 테몰드캡슐100밀리그램(테모졸로미드) | 흰색 내지 연한 노란 분홍색의 분말이 든 상하부 연한 분홍색의 경질캡슐제 | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502604/EE) | 취하 |
| 200511107 | 테모달캡슐100밀리그램(테모졸로미드) | 흰색에서 엷은 홍색 또는 엷은 주황색의 가루가 든 상부 분홍색, 하부 흰… | 한국엠에스디(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200511107/EE) | 유효 |
| 201502602 | 테몰드캡슐250밀리그램(테모졸로미드) | 흰색 내지 연한 노란 분홍색의 분말이 든 상하부 연한 노란색의 경질캡슐제 | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502602/EE) | 취하 |

위 표는 허가 11건 중 5건입니다.

<!-- licenses:end -->

허가 건수와 상태는 빠른 개요와 위 표에 있습니다.

<!-- review:begin kr-lic-20261105-temozolomide-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “허가증은 모두 9건이며, 위 표에는 주요 5건만 나열했습니다. 9건 모두 유효한 단일성분 제제입니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-temozolomide-1 -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (알킬화제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요. 지식그래프에는 혈소판감소증, 호중구감소증, 범혈구감소증, 재생불량성 빈혈 등 혈액학적 금기 관계가 기록되어 있습니다. |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요. |
| 모니터링 항목 | 혈구 검사(CBC, 분류 포함), 간기능 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-temozolomide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Temozolomide의 자료에는 허가 11건이 있고, 그중 6건이 유효하며 5건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M212372]테모졸로미드 | 6 |
| 업체 | 일동제약(주) | 3 |
| 업체 | 한국엠에스디(주) | 3 |
| 제형 구성 | 단일제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 6건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-temozolomide-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 이번 데이터에 포함되어 있지 않으므로 허가사항을 참조하세요.

- **지식그래프 금기 관계(허가 문서 근거 아님)**: 간부전, 혈소판감소증, 호중구감소증, 무과립구증, 빈혈, 거대적아구성 빈혈, 뉴모시스티스증, 범혈구감소증, 림프구감소증, 골수이형성증후군, 특발성 재생불량성 빈혈, 재생불량성 빈혈
- **약물 상호작용**: 총 100건이 조회되었으며, 그중 주요 항목은 다음과 같습니다.
  - 중등도: Naltrexone
  - 경미: Levofloxacin
  - 등급 미상: Calcitriol, Pantoprazole, Doxycycline, Clotrimazole, Morphine, Metformin, Omeprazole, Lansoprazole, Prednisone 등

## 결론 및 다음 단계

**결정: Hold**

**사유:**
마미총 종양을 직접 연구한 임상시험은 없고 증례 보고 1건뿐이어서, 근거 수준은 모델 예측 단계(L5)입니다. 허가사항 기반의 안전성 정보도 확보되지 않아 현재로서는 진행을 보류하는 것이 적절합니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(적응증, 경고, 금기) 원문 확보 및 분석
- DrugBank 등에서 작용 기전(MOA) 데이터 보완
- 마미총 종양(점액유두상 상의세포종 등)에서의 MGMT 상태 및 반응 자료 조사
- 해당 질환에 대한 추가 증례 시리즈, 관찰 연구 또는 임상시험 근거 탐색

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “9건 모두 유효한 단일성분 제제입니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Temodar (temozolomide) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046a9011-3911-4d3f-a15f-fbb56d5aad56) |
| 2026-11-24 | 단일·복합 표기: “Temozolomide는 한국에서 단일성분 제제로 9건의 허가증이 있는 …” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 6건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

