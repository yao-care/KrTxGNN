---
layout: default
title: Dabigatran Etexilate
parent: 모델 예측만 (L5)
nav_order: 245
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Dabigatran Etexilate: 예측 신규 적응증 경화성 담관염 (Sclerosing Cholangitis) (근거 수준 L5). 기존 적응증: 1. 비판막성 심방세동 환자에서 뇌졸중 및 전신색전증의 위험 감소 2. 심재성 정맥혈전증 및 폐색전증의…"
monitor_inn: "DABIGATRAN ETEXILATE"
predicted_indications: ["sclerosing cholangitis", "obsolete familial combined hyperlipidemia", "hypoalphalipoproteinemia", "homozygous familial hypercholesterolemia", "primary release disorder of platelets"]
---

# Dabigatran Etexilate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Dabigatran etexilate: 항응고 치료에서 경화성 담관염으로
{: .text-alpha }

## 한 문장 요약

Dabigatran etexilate는 직접 트롬빈 억제제 계열의 경구 항응고제로, 한국에서 시판 중입니다. TxGNN 모델은 **경화성 담관염(sclerosing cholangitis)**에 효과가 있을 수 있다고 예측하지만, 이 약을 직접 평가한 임상시험은 **0건**이고 직접 관련된 문헌도 **없습니다**. 현재로서는 모델 예측 수준의 근거만 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 비판막성 심방세동 환자에서 뇌졸중 및 전신색전증의 위험 감소 2. 심재성 정맥혈전증 및 폐색전증의 치료 3. 심재성 정맥혈전증 및 폐색전증의 재발 위험 감소 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804541/EE)) |
| 예측 신규 적응증 | 경화성 담관염 (Sclerosing Cholangitis) |
| TxGNN 예측 점수 | 0.9982 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 6건 / 전체 14건) |
| 허가증 수 | 14건 (유효 6건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Dabigatran Etexilate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “다비가트란 및 그 아실 글루쿠로나이드는 경쟁적 직접 트롬빈 억제제이다. 트롬빈(세린 프로테아제)은 응고 연쇄반응 중 피브리노겐이 피브린으로 전환되도록 하므로, 트롬빈의 억제는 혈전의 생성을 방지한다.” 영어 원문: "Dabigatran and its acyl glucuronides are competitive, direct thrombin inhibitors. Because thrombin (serine protease) enables the conversion of fibrinogen into fibrin during the coagulation cascade, its inhibition prevents the development of a thrombus." ([DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901), 버전 2026-11-02; 확인일 2026-11-19). 알려진 정보에 따르면 dabigatran etexilate는 활성 대사체인 dabigatran으로 전환되어 트롬빈을 직접 억제하는 경구 항응고제입니다.

경화성 담관염과의 연관성은 간접적이며 추측 수준입니다. 트롬빈/PAR 신호 전달이 간 섬유화와 염증에 관여한다는 점에서 이론적 연결 고리가 있을 수 있습니다. 그러나 이를 뒷받침하는 직접 연구는 확인되지 않았습니다.

TxGNN 점수가 매우 높더라도 이는 계산상의 예측일 뿐, 실제 효능을 입증하는 것이 아닙니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [36906733](https://pubmed.ncbi.nlm.nih.gov/36906733/) | 2023 | DDI/시험관 약리 연구 | Clinical Pharmacokinetics | FXR 작용제 cilofexor(원발성 경화성 담관염 등 개발 중)의 CYP 및 수송체 매개 약물 상호작용 평가. dabigatran과 무관하여 효능 근거가 되지 않음 |

임상시험 근거로 제시할 수 있는 등록 시험은 없습니다. 현재 관련 임상시험 등록이 없습니다.

<!-- review:begin kr-lt-20261225-dabigatran_etexilate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Dabigatran Etexilate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02982850](https://clinicaltrials.gov/study/NCT02982850) | Dabigatran Versus Conventional Treatment for Prevention of Silent Cerebral Infarct in Atrial Fibrillation Associated With Valvular Disease | Phase 4 | Completed | 120 | Asan Medical Center | 2016-12 – 2020-10 |
| [NCT00262600](https://clinicaltrials.gov/study/NCT00262600) | Randomized Evaluation of Long Term Anticoagulant Therapy (RE-LY) With Dabigatran Etexilate | Phase 3 | Completed | 18113 | 1160.26.1585 Boehringer Ingelheim Investigational Site · 1160.26.1586 Boehringer Ingelheim Investigational Site · 1160.26.1584 Boehringer Ingelheim Investigational Site 외 9곳 | 2005-12 |
| [NCT00808067](https://clinicaltrials.gov/study/NCT00808067) | RELY-ABLE Long Term Multi-center Extension of Dabigatran Treatment in Patients With Atrial Fibrillation Who Completed RE-LY Trial | Phase 3 | Completed | 5897 | 1160.71.1585 Boehringer Ingelheim Investigational Site · 1160.71.1586 Boehringer Ingelheim Investigational Site · 1160.71.1584 Boehringer Ingelheim Investigational Site 외 8곳 | 2008-11 – 2012-12 |
| [NCT02239120](https://clinicaltrials.gov/study/NCT02239120) | Dabigatran Etexilate for Secondary Stroke Prevention in Patients With Embolic Stroke of Undetermined Source (RE-SPECT ESUS) | Phase 3 | Completed | 5390 | Hallym University Sacred Heart Hospital · Dong-A University Hospital · Kyungpook National Univ. Hosp 외 14곳 | 2014-11-27 – 2018-08-14 |
| [NCT02164864](https://clinicaltrials.gov/study/NCT02164864) | Evaluation of Dual Therapy With Dabigatran vs. Triple Therapy With Warfarin in Patients With AF That Undergo a PCI With Stenting (REDUAL-PCI) | Phase 3 | Completed | 2725 | Inje University Haeundae Paik Hospital · Kyungpook National Univ. Hosp · Yeungnam University Medical Center 외 10곳 | 2014-07-22 – 2017-06-05 |
| [NCT00680186](https://clinicaltrials.gov/study/NCT00680186) | Phase III Study Testing Efficacy & Safety of Oral Dabigatran Etexilate vs Warfarin for 6 m Treatment for Acute Symp Venous Thromboembolism (VTE) | Phase 3 | Completed | 2589 | 1160.46.82007 Boehringer Ingelheim Investigational Site · 1160.46.82003 Boehringer Ingelheim Investigational Site · 1160.46.82008 Boehringer Ingelheim Investigational Site 외 6곳 | 2008-04 |
| [NCT00558259](https://clinicaltrials.gov/study/NCT00558259) | Twice-daily Oral Direct Thrombin Inhibitor Dabigatran Etexilate in the Long Term Prevention of Recurrent Symptomatic VTE | Phase 3 | Completed | 1353 | 1160.63.82010 Boehringer Ingelheim Investigational Site · 1160.63.82003 Boehringer Ingelheim Investigational Site · 1160.63.82005 Boehringer Ingelheim Investigational Site 외 6곳 | 2007-11 |
| [NCT02544932](https://clinicaltrials.gov/study/NCT02544932) | Pleotropic Effect of New Oral Anticoagulants | Phase 3 | Unknown | 55 | Kyung Hee University | 2015-10 – 2017-09 |
| [NCT00621855](https://clinicaltrials.gov/study/NCT00621855) | RE-DEEM Dose Finding Study for Dabigatran Etexilate in Patients With Acute Coronary Syndrome | Phase 2 | Completed | 1878 | 1160.67.82010 Boehringer Ingelheim Investigational Site · 1160.67.82008 Boehringer Ingelheim Investigational Site · 1160.67.82009 Boehringer Ingelheim Investigational Site 외 10곳 | 2008-03 |
| [NCT03495739](https://clinicaltrials.gov/study/NCT03495739) | Clinical Trial to Assess the Safety and Pharmacokinetics of RDG-17012 Capsule and Pradaxa® Capsule in Healthy Male Volunteers | Phase 1 | Unknown | 64 | Huons | 2018-02-01 – 2018-12-01 |
| [NCT03728101](https://clinicaltrials.gov/study/NCT03728101) | Drug Interaction Study of Simvastatin and Dabigatran | Phase 1 | Completed | 12 | Korea University Guro Hospital | 2018-11-16 – 2018-12-15 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 11건이 확인되었고 그중 11건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-dabigatran_etexilate-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201804541 | 다비란캡슐150mg(다비가트란에텍실레이트) | 미황색의 펠렛이 충진된 상부 밝은 파란색, 하부 흰색의 경질 캡슐제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804541/EE) | 유효 |
| 201804539 | 다비올캡슐110밀리그램(다비가트란에텍실레이트) | 미황색의 펠렛이 충진된 상부 밝은 파란색, 하부 밝은 파란색의 경질 캡슐… | (주)다산제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804539/EE) | 유효 |
| 201100747 | 프라닥사캡슐150밀리그램(다비가트란에텍실레이트메실산염) | 황색 펠렛이 든 상부 밝은 파란색, 하부 흰색의 경질 캡슐제 | 한국베링거인겔하임(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201100747/EE) | 유효 |
| 201804538 | 다비올캡슐150밀리그램(다비가트란에텍실레이트) | 미황색의 펠렛이 충진된 상부 밝은 파란색, 하부 흰색의 경질 캡슐제 | (주)다산제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804538/EE) | 유효 |
| 201100749 | 프라닥사캡슐110밀리그램(다비가트란에텍실레이트메실산염) | 황색 펠렛이 든 상부 밝은 파란색, 하부 밝은 파란색의 경질 캡슐제 | 한국베링거인겔하임(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201100749/EE) | 유효 |

위 표는 허가 14건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-dabigatran_etexilate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Dabigatran Etexilate의 자료에는 허가 14건이 있고, 그중 6건이 유효하며 8건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M265645]다비가트란에텍실레이트 | 4 |
| 주성분 (MFDS 원문) | [M251630]다비가트란에텍실레이트메실산염 | 2 |
| 업체 | 삼진제약(주) | 2 |
| 업체 | (주)다산제약 | 2 |
| 업체 | 한국베링거인겔하임(주) | 2 |
| 제형 구성 | 단일제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 6건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-dabigatran_etexilate-1 -->

## 안전성 고려사항

- **지식그래프상 금기 질환** (허가사항이 아닌 TxGNN 지식그래프 기반): 혈액응고 질환, 빈혈, 대적혈구성 빈혈, 뇌내출혈

허가사항의 경고 및 금기는 허가사항 원문을 참조하세요. 항응고제 특성상 출혈 위험에 대한 별도 평가가 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
경화성 담관염에 대한 근거는 모델 예측(L5)뿐이며, 검색된 문헌 1편은 다른 약물(cilofexor)에 관한 것이어서 효능 근거가 되지 않습니다. 기전 연결도 추측 수준이고, 항응고제의 출혈 위험이 담관염 환자에게 추가 부담이 될 수 있습니다.

**진행하려면 필요한 것:**
- 허가사항 원문의 경고·금기 확인 (안전성 선별의 차단 요소)
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 트롬빈/PAR 신호와 경화성 담관염·간 섬유화의 연관성에 대한 전임상 또는 기전 연구
- 간·담도 질환 환자에서의 출혈 위험 평가 및 간 기능 저하 시 약동학 자료
- 본 약물을 직접 평가하는 임상시험 또는 관찰 연구 자료

> 참고: 순위 2~5위 예측(가족성 복합 고지질혈증, 저알파지단백혈증, 동형접합 가족성 고콜레스테롤혈증, 혈소판 방출 장애)도 모두 근거 수준 L5 또는 L4이며 Hold 상태입니다. 특히 혈소판 방출 장애는 출혈성 결함이어서 항응고제가 오히려 악화시킬 우려가 있습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 6건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 11건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

