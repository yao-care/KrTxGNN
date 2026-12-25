---
layout: default
title: Simvastatin
parent: 모델 예측만 (L5)
nav_order: 693
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "SIMVASTATIN"
predicted_indications: ["brain stem infarction", "cholesterol-ester transfer protein deficiency", "HIV infectious disease", "ABri amyloidosis", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Simvastatin: 예측 신규 적응증 Brain stem infarction (근거 수준 L5). 기존 적응증: 1. 다음의 심장혈관 질환에 대한 위험성감소 관상동맥 심장 질환, 당뇨, 말초혈관질환, 뇌졸중 또는 기타…"
---

# Simvastatin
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

## Simvastatin: Brain stem infarction
{: .text-alpha }

## 한 문장 요약

Simvastatin은 HMG-CoA 환원효소를 억제하는 스타틴 계열 약물로, 한국에서 이상지질혈증 치료제로 널리 시판되고 있습니다.
다만 이 예측은 이미 확립된 지질 강하 용도에 가까워, 엄밀한 의미의 새로운 재창출은 아닙니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 다음의 심장혈관 질환에 대한 위험성감소 관상동맥 심장 질환, 당뇨, 말초혈관질환, 뇌졸중 또는 기타 뇌혈관질환 병력으로 인해 관상동맥 사고의 위험 성이 높은 성인 환자 1) 관상동맥 심장 질환 사망의 위험성 감소 2) 비치명적 심근경색 및 뇌졸중의 위험성 감소 3) 관상동맥 및… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200301131/EE)) |
| 예측 신규 적응증 | Brain stem infarction |
| TxGNN 예측 점수 | 0.9941 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Proceed with Guardrails |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 이 보고서에 수록되지 않았습니다. 다만 알려진 바에 따르면 simvastatin은 HMG-CoA 환원효소를 억제하여 간의 콜레스테롤 합성을 줄이고, LDL 수용체 발현을 높여 LDL-C 제거를 촉진합니다.

가족성 고콜레스테롤혈증은 LDL 수용체 기능 저하로 LDL-C가 높아지는 질환입니다. 이형접합성(heterozygous) 환자는 잔존 수용체 활성이 있어 스타틴에 반응하지만, 수용체가 전혀 없는 동형접합성 환자는 반응이 제한적입니다.

또한 이 질환은 이미 스타틴이 표준 치료의 중심에 있어, 예측이 타당한 만큼 신규성은 낮습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00552097](https://clinicaltrials.gov/study/NCT00552097) | Phase 3 | 완료 | 720 | 이형접합성 FH에서 ezetimibe+고용량 simvastatin vs simvastatin 단독의 경동맥 죽상경화 진행 비교 (ENHANCE) |
| [NCT00129402](https://clinicaltrials.gov/study/NCT00129402) | Phase 3 | 완료 | 248 | 10–17세 이형접합성 FH 청소년에서 ezetimibe+simvastatin 병용의 효능·안전성 |
| [NCT03884452](https://clinicaltrials.gov/study/NCT03884452) | Phase 3 | 완료 | 50 | 동형접합성 FH에서 atorvastatin 또는 simvastatin에 ezetimibe 추가 시 효능·안전성 |
| [NCT01709500](https://clinicaltrials.gov/study/NCT01709500) | Phase 3 | 완료 | 249 | 이형접합성 FH에서 alirocumab 위약대조 시험 (simvastatin은 배경요법으로 추정, 간접 근거) |
| [NCT00654446](https://clinicaltrials.gov/study/NCT00654446) | Phase 3 | 완료 | 442 | rosuvastatin과 simvastatin의 신장 영향 비교 (이형접합성 FH 포함 이상지질혈증) |
| [NCT03885921](https://clinicaltrials.gov/study/NCT03885921) | Phase 3 | 완료 | 44 | 동형접합성 FH에서 ezetimibe+atorvastatin/simvastatin의 장기 안전성 (최대 24개월) |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | Phase 3 | 완료 | 153 | 소아·청소년 이형접합성 FH에서 alirocumab 효능 (간접 근거) |
| [NCT03510715](https://clinicaltrials.gov/study/NCT03510715) | Phase 3 | 완료 | 18 | 소아 동형접합성 FH에서 alirocumab 효능 (간접 근거) |
| [NCT01890967](https://clinicaltrials.gov/study/NCT01890967) | Phase 2 | 완료 | 527 | 원발성 고콜레스테롤혈증에서 LY3015014 용량탐색 (간접 근거) |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [18376000](https://pubmed.ncbi.nlm.nih.gov/18376000/) | 2008 | RCT (ENHANCE) | N Engl J Med | 가족성 고콜레스테롤혈증에서 simvastatin 단독 또는 ezetimibe 병용 비교 |
| [18940534](https://pubmed.ncbi.nlm.nih.gov/18940534/) | 2008 | 임상시험 | J Am Coll Cardiol | 청소년 이형접합성 FH에서 ezetimibe+simvastatin 병용의 효능·안전성 |
| [28685504](https://pubmed.ncbi.nlm.nih.gov/28685504/) | 2017 | 체계적 문헌고찰 (Cochrane) | Cochrane Database Syst Rev | 가족성 고콜레스테롤혈증 소아에서의 스타틴 효과 |
| [27417002](https://pubmed.ncbi.nlm.nih.gov/27417002/) | 2016 | 코호트 분석 | J Am Coll Cardiol | 이형접합성 FH에서 스타틴과 관상동맥질환·전체 사망률 관계 |
| [12908847](https://pubmed.ncbi.nlm.nih.gov/12908847/) | 2003 | Review | Drug Saf | FH 환자에서 simvastatin의 이점과 위험 |
| [15794711](https://pubmed.ncbi.nlm.nih.gov/15794711/) | 2005 | Review | Expert Opin Drug Saf | FH에서 simvastatin의 이점·위험 평가 |
| [11383320](https://pubmed.ncbi.nlm.nih.gov/11383320/) | 2001 | 비교 연구 | Nutr Metab Cardiovasc Dis | 이형접합성 FH에서 atorvastatin과 simvastatin의 LDL-C 목표 달성 비교 |
| [41824590](https://pubmed.ncbi.nlm.nih.gov/41824590/) | 2026 | 가이드라인 | J Am Coll Cardiol | 2026 ACC/AHA 이상지질혈증 관리 가이드라인 |
| [28437620](https://pubmed.ncbi.nlm.nih.gov/28437620/) | 2017 | 가이드라인 | Endocr Pract | AACE/ACE 이상지질혈증 관리 가이드라인 |
| [35629051](https://pubmed.ncbi.nlm.nih.gov/35629051/) | 2022 | 단면연구 | J Clin Med | simvastatin 치료 FH 소아의 선천·획득 세포면역 평가 |

<!-- review:begin kr-lt-20261225-simvastatin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Simvastatin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00259441](https://clinicaltrials.gov/study/NCT00259441) | PROMISS: Simvastatin Prevents the Contrast Induced Acute Renal Failure in Patients With Renal Insufficiency Undergoing Coronary Angiography | Phase 4 | Completed | 320 | Seoul National University Hospital , Cardiovascular Center | 2005-02 – 2006-03 |
| [NCT01666067](https://clinicaltrials.gov/study/NCT01666067) | Vascular and Metabolic Effects of Vytorin vs Simvastatin | Phase 4 | Completed | 204 | Gil Medical Center | 2011-11 – 2012-11 |
| [NCT01857843](https://clinicaltrials.gov/study/NCT01857843) | Early Effects of Intensive Lipid Lowering Treatment With Ezetimibe/ Simvastatin (Vytorin®) Assessed by Virtual Histology-Intravascular Ultrasound (VH-… | Phase 4 | Completed | 160 | Severance Hospital | 2009-11 – 2014-01 |
| [NCT01185236](https://clinicaltrials.gov/study/NCT01185236) | Study to Compare the Effect of Vytorin (Simvastatin/Ezetimibe) 10/20mg Versus Atorvastatin 20mg on ApoB/ApoA1 Ratio in Subjects With Diabetes | Phase 4 | Unknown | 132 | Seoul national university hospital | 2010-09 – 2011-08 |
| [NCT02305355](https://clinicaltrials.gov/study/NCT02305355) | Efficacy and Safety of Prescription Omega-3 Fatty Acid Added to Stable Statin Therapy in Patients With Type 2 Diabetes and Hypertriglyceridemia | Phase 4 | Completed | 68 | Bucheon St. Mary's Hospital | 2009-02 – 2011-02 |
| [NCT01763866](https://clinicaltrials.gov/study/NCT01763866) | LDL-C Assessment With PCSK9 Monoclonal Antibody Inhibition Combined With Statin Therapy-2 | Phase 3 | Completed | 2067 | Research Site | 2013-01-15 – 2013-12-04 |
| [NCT00316095](https://clinicaltrials.gov/study/NCT00316095) | Combination of Telmisartan and Simvastatin in the Treatment of Hypertension and Hypercholesterolemia | Phase 3 | Completed | 1695 | Chonnam National University Hospital · Hallym University Sacred Heart Hospital · Seoul National University Hospital 외 3곳 | 2006-04 – 2007-08 |
| [NCT01238094](https://clinicaltrials.gov/study/NCT01238094) | Trial of XELIRI/FOLFIRI + Simvastatin Followed by Simvastatin Maintenance in Metastatic Colorectal Cancer | Phase 3 | Unknown | 258 | Samsung Medical Center | 2010-04 – 2014-05 |
| [NCT01099085](https://clinicaltrials.gov/study/NCT01099085) | Trial of XP (Capecitabine/CDDP) Simvastatin in Advanced Gastric Cancer Patients | Phase 3 | Completed | 207 | Samsung Cancer Center | 2009-02 – 2015-01 |
| [NCT00973115](https://clinicaltrials.gov/study/NCT00973115) | Efficacy and Safety of Morning Versus Evening Intake of Simvast Controlled Release (CR) Tablet in Patients With Hyperlipidemia | Phase 3 | Completed | 132 | 8 Sites | 2007-11 – 2009-08 |
| [NCT01441349](https://clinicaltrials.gov/study/NCT01441349) | Irinotecan/Cisplatin With or Without Simvastatin in Chemo-naive Patients With Extensive Disease-small Cell Lung Cancer | Phase 2 | Unknown | 192 | National Cancer Center , Korea | 2011-08 – 2022-12-31 |
| [NCT00452244](https://clinicaltrials.gov/study/NCT00452244) | Gefitinib With or Without Simvastatin in Non-Small Cell Lung Cancer (NSCLC) | Phase 2 | Completed | 110 | National Cancer Center, Korea | 2006-05 – 2011-03 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 27건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-simvastatin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200301131 | 심바스타정40밀리그램(심바스타틴) | 분홍색의 타원형 필름코팅정제 | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200301131/EE) | 유효 |
| 200308855 | 심콜정(심바스타틴) | 황갈색의 타원형 필름코팅정 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200308855/EE) | 유효 |
| 201800820 | 뉴심바드정(심바스타틴) | 황갈색의 타원형 필름코팅정 | 안국뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201800820/EE) | 유효 |
| 201707670 | 조코나정20밀리그램(심바스타틴) | 황갈색의 타원형 필름코팅정 | (주)넥스팜코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201707670/EE) | 유효 |
| 200807527 | 조코정20밀리그램(심바스타틴) | 황갈색으로 한면에 MSD 740이 새겨진 타원형의 필름코팅 정제 | 한국오가논(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200807527/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

위 표는 허가 중 5건만 표시한 것입니다(허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261124c-simvastatin-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “위 표는 전체 20건 중 5건만 표시한 것이며, 모두 단일 성분 제제로 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-simvastatin-1 -->

<!-- review:begin kr-lf-20261225-simvastatin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Simvastatin의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M089710]심바스타틴 | 19 |
| 업체 | 에이치케이이노엔(주) | 1 |
| 업체 | 하나제약(주) | 1 |
| 업체 | 안국뉴팜(주) | 1 |
| 업체 | (주)넥스팜코리아 | 1 |
| 업체 | 동화약품(주) | 1 |
| 업체 | 그 밖에 14종 | 14 |
| 제형 구성 | 단일제 | 19 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-simvastatin-1 -->

## 안전성 고려사항

- **금기 관련 지식그래프 신호**: 허가 문서가 아닌 지식그래프 기반 정보로, 췌장염, 간질환, 담낭질환, 근병증, 횡문근융해증, 통풍, 당뇨병 및 당뇨병성 케톤산증, 혈소판감소증, 혈액응고 질환, 관상동맥질환·심근경색 등이 연관 질환으로 나타났습니다. 실제 금기 여부는 허가사항으로 확인해야 합니다.
- **약물 상호작용**: 조회된 상호작용은 100건입니다. 주요(Major) 수준으로 확인된 항목은 amiodarone, amlodipine, fenofibrate입니다. 중등도(Moderate)에는 paclitaxel, nifedipine, omeprazole, aprepitant 등이 있습니다.
- HIV 관련 시험에서 simvastatin은 CYP3A4 기질로서 부스팅된 단백분해효소 억제제 및 cobicistat와 강한 상호작용이 있으며, 근병증 사례가 보고되었습니다.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
이형접합성 FH에서 simvastatin을 직접 평가한 Phase 3 시험(ENHANCE 등)과 가이드라인, 체계적 문헌고찰이 있어 근거가 충분합니다. 다만 simvastatin은 이미 확립된 지질 강하 약물이며, 동형접합성 FH(수용체 결핍형)는 반응이 제한적이고 다수 시험이 병용요법이라 단독요법 근거는 간접적입니다.

**진행하려면 필요한 것:**
- 허가사항의 경고·금기 및 허가 적응증 원문 확인 (현재 링크만 제공되어 미확인)
- 작용 기전 데이터 보완
- 동형접합성 FH 대상 반응성 및 단독요법 근거 확인
- 고위험 병용약물(amiodarone, amlodipine, fenofibrate, HIV 단백분해효소 억제제 등)에 대한 상호작용 관리 계획
- 근병증·횡문근융해증 및 간기능 모니터링 계획

---

**참고: 기타 예측 적응증 (요약)**
- **상염색체 우성 고콜레스테롤혈증**: 이형접합성 FH와 근거가 중복되며 L1, Proceed with Guardrails입니다.
- **HIV 감염**: simvastatin은 항바이러스제가 아니며, 관련 시험은 약물상호작용 중심입니다(L3). 항바이러스 활성은 관찰되지 않았습니다(PMID 16184043).
- **뇌간 경색, CETP 결핍증, CYP7A1 결핍 고콜레스테롤혈증, ABri 아밀로이드증, 신경발달장애**: 직접 근거가 없고 모델 예측만 있어(L5) Hold입니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 단일·복합 표기: “위 표는 전체 20건 중 5건만 표시한 것이며, 모두 단일 성분 제제로 …” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

