---
layout: default
title: Pravastatin Sodium
parent: 모델 예측만 (L5)
nav_order: 770
evidence_level: L5
indication_count: 6
drugbank_id: DB00175
monitor_inn: "Pravastatin"
predicted_indications: ["HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "hypoalphalipoproteinemia", "cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-19
description: "Pravastatin Sodium: 예측 신규 적응증 HIV 감염증 (HIV infectious disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Pravastatin Sodium
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **6** 건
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

## Pravastatin Sodium: HIV 감염증 (HIV infectious disease)
{: .text-alpha }

## 한 문장 요약

Pravastatin Sodium은 HMG-CoA 환원효소를 억제하는 스타틴계 약물입니다.
TxGNN 모델은 **HIV 감염증(HIV infectious disease)**에 효과가 있을 수 있다고 예측하며, 이 방향과 관련된 **13건의 임상시험**과 **20편의 문헌**이 확인됩니다.
다만 이 연구들은 대부분 HIV 환자의 이상지질혈증과 심혈관 위험 관리를 다룹니다. HIV 감염 자체의 치료 효과를 직접 평가한 연구는 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200723/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199300175/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200705083/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202300635/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100914/EE);  |
| 예측 신규 적응증 | HIV 감염증 (HIV infectious disease) |
| TxGNN 예측 점수 | 0.9974 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 18건 / 전체 20건) |
| 허가증 수 | 20건 (유효 18건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 확보되지 않았습니다. 알려진 정보에 따르면 Pravastatin은 HMG-CoA 환원효소를 억제해 LDL 콜레스테롤을 낮추는 스타틴계 약물입니다. HIV 환자에서는 항레트로바이러스 치료, 특히 프로테아제 억제제와 관련된 이상지질혈증과 심혈관 위험 증가가 흔한 문제입니다. 그래서 지질 강하 치료가 이 환자군에서 연구 대상이 되어 왔습니다.

Pravastatin은 CYP3A4로 대사되지 않아, 리토나비르 등으로 부스팅된 프로테아제 억제제와 병용할 때 다른 스타틴보다 상호작용 부담이 비교적 적다고 알려져 있습니다. 그래서 HIV 환자의 지질 관리에 자주 연구되었습니다. 다만 다루나비르/리토나비르 등 일부 항레트로바이러스제는 Pravastatin 노출량을 바꿀 수 있습니다(NCT00630734, NCT00665717).

중요한 한계가 있습니다. 확인된 근거는 HIV 환자의 **동반 질환(이상지질혈증, 심혈관 위험)** 관리를 지지할 뿐, Pravastatin이 HIV 바이러스에 직접 작용한다는 근거는 아닙니다. 예측 점수가 매우 높은 것은 HIV와 이상지질혈증의 연관성을 반영한 것으로 보이며, 항바이러스 활성을 뜻하지는 않습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00221754](https://clinicaltrials.gov/study/NCT00221754) | Phase 2 | 완료 | 21 | 프로테아제 억제제 치료 중인 고콜레스테롤혈증 HIV 환자에서 Pravastatin 이중맹검 평가 |
| [NCT00227500](https://clinicaltrials.gov/study/NCT00227500) | Phase 4 | 완료 | 40 | HIV 환자의 고지혈증에서 Pravastatin vs 위약 무작위 이중맹검 |
| [NCT00006412](https://clinicaltrials.gov/study/NCT00006412) | Phase 3 | 완료 | 630 | HIV 관련 지질 이상에서 Fenofibrate vs Pravastatin 비교 (HIV 감염 자체가 아닌 지질 이상이 대상) |
| [NCT00117494](https://clinicaltrials.gov/study/NCT00117494) | Phase 4 | 완료 | 86 | 항레트로바이러스제 치료 중 이상지질혈증 환자에서 Rosuvastatin vs Pravastatin |
| [NCT02841774](https://clinicaltrials.gov/study/NCT02841774) | Phase 2 | 완료 | 10 | 관상동맥질환이 있는 HIV 환자에서 Pravastatin 40mg vs Rosuvastatin 고용량 (소규모) |
| [NCT00843661](https://clinicaltrials.gov/study/NCT00843661) | Phase 4 | 불명 | 60 | 프로테아제 억제제 치료 HIV 환자에서 Ezetimibe+Fenofibrate vs Pravastatin 단독 |
| [NCT00982189](https://clinicaltrials.gov/study/NCT00982189) | 해당 없음 | 완료 | 37 | HIV 환자의 심혈관 위험 감소를 위한 복합제(Polypill) 파일럿 |
| [NCT00630734](https://clinicaltrials.gov/study/NCT00630734) | Phase 4 | 완료 | 32 | Darunavir/Ritonavir와 Pravastatin의 약동학적 상호작용 및 SLCO1B1 유전다형성의 역할 |
| [NCT00665717](https://clinicaltrials.gov/study/NCT00665717) | Phase 1 | 완료 | 24 | 건강한 자원자에서 Raltegravir와 Pravastatin의 약동학적 상호작용 |
| [NCT00017758](https://clinicaltrials.gov/study/NCT00017758) | Phase 1 | 완료 | 56 | Efavirenz, Nelfinavir이 Pravastatin 등 스타틴 혈중 농도에 미치는 영향 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [18991624](https://pubmed.ncbi.nlm.nih.gov/18991624/) | 2008 | RCT | Current HIV Research | 프로테아제 억제제 치료 HIV 환자의 고콜레스테롤혈증에서 Rosuvastatin, Pravastatin, Atorvastatin 비교 (공개 라벨, 환자 94명) |
| [16603852](https://pubmed.ncbi.nlm.nih.gov/16603852/) | 2006 | 무작위 위약대조 연구 | AIDS | 고콜레스테롤혈증 HIV 남성에서 Pravastatin이 체성분과 심혈관 위험 표지자에 미치는 효과 평가 |
| [25907504](https://pubmed.ncbi.nlm.nih.gov/25907504/) | 2015 | 체계적 문헌고찰 | Am J Cardiol | HIV 감염 환자에서 스타틴 치료의 유용성을 고찰. HIV 환자는 심혈관 질환 위험이 높음 |
| [32240298](https://pubmed.ncbi.nlm.nih.gov/32240298/) | 2020 | 코호트 | J Antimicrob Chemother | 프로테아제 억제제와 스타틴 간 약물 상호작용의 실제 임상 관리 |
| [23703578](https://pubmed.ncbi.nlm.nih.gov/23703578/) | 2013 | 리뷰 | Clin Pharmacokinet | 스타틴과 항바이러스 프로테아제 억제제 간 약물 상호작용 정리 |
| [27192322](https://pubmed.ncbi.nlm.nih.gov/27192322/) | 2016 | 리뷰 | Expert Opin Pharmacother | HIV 관련 대사 이상의 약물 치료 |
| [28364370](https://pubmed.ncbi.nlm.nih.gov/28364370/) | 2017 | 미분류 | Am J Cardiovasc Drugs | 스타틴과 HIV 치료제 병용 시 약물 상호작용 관리 권고 |
| [28252528](https://pubmed.ncbi.nlm.nih.gov/28252528/) | 2017 | 미분류 | AIDS | HIV에서 Pitavastatin과 Pravastatin이 면역 활성화 및 동맥 염증 표지자에 미치는 효과 비교 |
| [14727985](https://pubmed.ncbi.nlm.nih.gov/14727985/) | 2002 | 리뷰 | Am J Cardiovasc Drugs | 프로테아제 억제제 관련 고지혈증의 관리 |
| [12904155](https://pubmed.ncbi.nlm.nih.gov/12904155/) | 2002 | 미분류 | Expert Opin Drug Saf | 프로테아제 억제제 관련 고지혈증에서 스타틴의 위험-이득 평가 |

<!-- review:begin kr-lt-20261225-pravastatin_sodium-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Pravastatin Sodium을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01557075](https://clinicaltrials.gov/study/NCT01557075) | Aspirin Mono Therapy 12-months After Drug-eluting Stents Implantation | Phase 4 | Unknown | 2000 | Hong Myeong-Ki | 2010-07 – 2015-08 |
| [NCT01857843](https://clinicaltrials.gov/study/NCT01857843) | Early Effects of Intensive Lipid Lowering Treatment With Ezetimibe/ Simvastatin (Vytorin®) Assessed by Virtual Histology-Intravascular Ultrasound (VH-… | Phase 4 | Completed | 160 | Severance Hospital | 2009-11 – 2014-01 |
| [NCT01502904](https://clinicaltrials.gov/study/NCT01502904) | Neointimal Coverage After Implantation of Biolimus Eluting Stent With Biodegradable Polymer: Optical Coherence Tomographic Assessment According to the… | Phase 4 | Completed | 120 | Severance Hospital | 2010-07 – 2015-06 |
| [NCT00701285](https://clinicaltrials.gov/study/NCT00701285) | South Korean Pitavastatin Heart Failure Study | Phase 4 | Completed | 70 | SEOUL St. Mary's Hospital | 2008-07 – 2014-05 |
| [NCT02305355](https://clinicaltrials.gov/study/NCT02305355) | Efficacy and Safety of Prescription Omega-3 Fatty Acid Added to Stable Statin Therapy in Patients With Type 2 Diabetes and Hypertriglyceridemia | Phase 4 | Completed | 68 | Bucheon St. Mary's Hospital | 2009-02 – 2011-02 |
| [NCT02992548](https://clinicaltrials.gov/study/NCT02992548) | Effect of Pravastatin on Erythrocyte Membrane Fatty Acid Contents in Patients With Chronic Kidney Disease | Phase 4 | Completed | 62 | Dong-A University · Inje University, Pusan Paik Hospital | 2015-09 – 2018-12-31 |
| [NCT01856374](https://clinicaltrials.gov/study/NCT01856374) | Serial EValuation of multiplE Coronary Artery Diseases by an Optical Coherence Tomography; Assessment of the Changes of de Novo Lesions and Comparison… | Phase 4 | Completed | 60 | Severance Hospital | 2011-08 – 2014-10 |
| [NCT01004237](https://clinicaltrials.gov/study/NCT01004237) | Additive Effects of Pravastatin and Valsartan | Phase 4 | Completed | 52 | Gil Medical Center | 2009-11 – 2012-04 |
| [NCT02754739](https://clinicaltrials.gov/study/NCT02754739) | Effect of Pravastatin in the Subjects With Prediabetes or Early Diabetes | Phase 4 | Completed | 44 | Division of Endocrinology and Metabolism, Department of Internal Medicine, Samsung Medical Center, Sungkyunkwan University School of Medicine | 2014-04-15 – 2017-08-31 |
| [NCT01872845](https://clinicaltrials.gov/study/NCT01872845) | A Trial Comparing the Effect of Pravastatin and Rosuvastatin on Atherosclerosis Progression Measured by Carotid Intima Media Thickness in Patients Wit… | N/A | Completed | 671 | Severance Hospital | 2013-06-12 – 2017-05-25 |
| [NCT01857921](https://clinicaltrials.gov/study/NCT01857921) | Combination Effects of High-dose Statin and Trimetazidine on Patients With Aspirin Mono Antiplatelet Therapy 12-months After Coronary Artery Bypass Su… | N/A | Completed | 290 | Severance Hospital | 2010-12 – 2018-04-08 |
| [NCT02155530](https://clinicaltrials.gov/study/NCT02155530) | COmparison and Modification in Neointimal Pattern Assessed by Optical Coherence Tomography With High Versus Moderate Efficacy Statin Treatment After D… | N/A | Completed | 30 | Severance Hospital | 2014-06 – 2016-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 13건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-pravastatin_sodium-1 -->

## 한국 시판 정보

단일 성분 제제 중 유효한 허가 18건입니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199000074 | 메바로친정5밀리그램(프라바스타틴나트륨) | 본 제는 백색의 원형정제이다. | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199000074/EE) | 유효 |
| 199300175 | 메바로친정10밀리그램(프라바스타틴나트륨) | 본 제는 미홍색의 원형정제이다. | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199300175/EE) | 유효 |
| 200100914 | 파바틴정10밀리그램(프라바스타틴나트륨)(수출용) | 백색의 원형 정제 | 삼천당제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100914/EE) | 유효 |
| 200200143 | 메바로친정20밀리그램(프라바스타틴나트륨) | 장방형의 양면에 할선이 있는 미황색의 정제 | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200143/EE) | 유효 |
| 200200723 | 프라스탄정10밀리그람(프라바스타틴나트륨) | 백색의 원형 정제이다 | 영진약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200723/EE) | 유효 |

위 표는 허가 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-pravastatin_sodium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pravastatin Sodium의 자료에는 허가 20건이 있고, 그중 18건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M084105]프라바스타틴나트륨 | 14 |
| 주성분 (MFDS 원문) | 페노피브릭산/프라바스타틴나트륨 | 3 |
| 주성분 (MFDS 원문) | [M051799]페노피브레이트\|[M084105]프라바스타틴나트륨 | 1 |
| 업체 | 에이치케이이노엔(주) | 4 |
| 업체 | 영진약품(주) | 3 |
| 업체 | 명문제약(주) | 3 |
| 업체 | (주)유영제약 | 1 |
| 업체 | 삼천당제약(주) | 1 |
| 업체 | 그 밖에 6종 | 6 |
| 제형 구성 | 단일제 | 14 |
| 제형 구성 | 복합제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 18건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pravastatin_sodium-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 이번 데이터에 포함되어 있지 않습니다. 안전성 정보는 허가사항을 참조하세요.

임상시험 자료에서 확인되는 점은 다음과 같습니다.
- **약물 상호작용**: Darunavir/Ritonavir는 Pravastatin의 혈중 농도를 높일 수 있고, 그 정도는 개인차가 있으며 SLCO1B1 유전다형성의 영향을 받을 수 있습니다(NCT00630734). Raltegravir, Efavirenz, Nelfinavir 등과의 약동학적 상호작용도 연구되었습니다(NCT00665717, NCT00017758).

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 모델 점수는 높지만(0.9974), 근거는 HIV 환자의 이상지질혈증과 심혈관 위험 관리에 한정됩니다. HIV 감염 자체에 대한 Pravastatin의 효과를 직접 평가한 시험이나 문헌은 없으므로 근거 수준은 L5입니다.
- 항바이러스 작용을 뒷받침하는 기전 근거도 확인되지 않았습니다.

**진행하려면 필요한 것:**
- HIV 감염 자체(바이러스 부하, 면역 회복 등)를 평가변수로 하는 임상 또는 전임상 연구
- 상세한 약물 작용 기전(MOA) 데이터와 HIV와의 기전적 연결 분석
- 허가사항(경고, 금기)의 확인 및 항레트로바이러스제와의 상호작용 관리 계획
- 목표를 HIV 감염 치료가 아니라 HIV 환자의 지질·심혈관 위험 관리로 재설정할지 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 18건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

