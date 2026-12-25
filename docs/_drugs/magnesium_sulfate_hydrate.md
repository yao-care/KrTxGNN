---
layout: default
title: Magnesium Sulfate Hydrate
parent: 모델 예측만 (L5)
nav_order: 661
evidence_level: L5
indication_count: 8
drugbank_id: DB00653
monitor_inn: "Magnesium sulfate"
predicted_indications: ["thrombotic disease", "pharyngitis", "nasal cavity disease", "psychotic disorder", "acute laryngopharyngitis", "headache disorder", "trigeminal autonomic cephalalgia", "treatment-refractory schizophrenia"]
last_modified_at: 2026-12-20
description: "Magnesium Sulfate Hydrate: 예측 신규 적응증 혈전성 질환 (thrombotic disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Magnesium Sulfate Hydrate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## Magnesium Sulfate Hydrate: 혈전성 질환 (thrombotic disease)
{: .text-alpha }

## 한 문장 요약

황산마그네슘수화물은 생리적 칼슘 길항 작용을 가진 마그네슘 제제입니다.
TxGNN 모델은 **혈전성 질환(thrombotic disease)**에 효과가 있을 수 있다고 예측하지만, 현재 직접 관련된 근거는 상태가 불명확한 **1건의 임상시험**(혈전성 혈소판감소성 자반증)뿐이며 모델 예측 외의 직접 근거는 매우 제한적입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199100647/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100340/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199903188/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199101442/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100339/EE);  |
| 예측 신규 적응증 | 혈전성 질환 (thrombotic disease) |
| TxGNN 예측 점수 | 0.9990 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Magnesium Sulfate Hydrate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “마그네슘은 신경근 전달을 차단하고 운동신경 자극에 의해 종판에서 유리되는 아세틸콜린의 양을 감소시킴으로써 전자간증 환자에서 발작을 예방하고 자간증 환자에서 발작을 조절한다. 마그네슘은 중추신경계에 대한 억제 효과를 가진다.” 영어 원문: "Magnesium prevents seizures in patients with preeclampsia and controls seizures in patients with eclampsia by blocking neuromuscular transmission and decreasing the amount of acetylcholine liberated at the end plate by the motor nerve impulse. Magnesium has a depressant effect on the central nervous system." ([DailyMed: Magnesium Sulfate In Dextrose (magnesium sulfate) prescribing information, WG Critical Care, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8da9c33f-e3cd-4026-b034-2b964401b346), 버전 2026-09-30; 확인일 2026-12-20). 알려진 정보에 따르면 마그네슘은 생리적 칼슘 길항제로서 혈소판 응집과 혈관 수축을 어느 정도 억제할 수 있어, 기전상 혈전성 질환과 연결될 가능성이 있습니다.

다만 이 연결은 이론적 수준입니다. 유일한 임상시험은 혈전성 혈소판감소성 자반증(TTP)이라는 좁은 하위 유형을 대상으로 하며 상태가 불명확합니다. 문헌 대부분은 자간전증/자간증(발작 예방 목적), 증례 보고, 또는 동물 연구로, 혈전성 질환 전반에 대한 항혈전 효과를 직접 입증하지 못합니다.

일부 오래된 동물 연구(래트, 토끼, 개)에서 마그네슘이 동맥 혈전 형성을 억제한다고 보고되었으나, 사람 대상의 직접 근거로 보기는 어렵습니다. 따라서 혈전성 질환 자체를 직접 연구한 근거가 없어 근거 수준은 L5로 판단합니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT03237819](https://clinicaltrials.gov/study/NCT03237819) | Phase 3 | 불명 | 74 | 중환자실 TTP 환자에서 황산마그네슘의 효과를 평가하는 다기관 무작위 대조시험. 결과 미공개 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [11816720](https://pubmed.ncbi.nlm.nih.gov/11816720/) | 2001 | 전임상(동물) | Thrombosis and Haemostasis | 래트 경동맥 혈전 모델에서 마그네슘 정맥 투여가 혈전 형성을 억제 |
| [3441141](https://pubmed.ncbi.nlm.nih.gov/3441141/) | 1987 | 전임상(동물) | Magnesium | 부분 동맥 협착 모델에서 황산마그네슘의 항혈전 효과 |
| [7368083](https://pubmed.ncbi.nlm.nih.gov/7368083/) | 1980 | 전임상(동물) | Surgery | 토끼 동맥 폐쇄 후 혈소판 침착 감소 |
| [14506544](https://pubmed.ncbi.nlm.nih.gov/14506544/) | 2003 | 비무작위 예비연구 | J Cardiovasc Pharmacol Ther | 비응급 관상동맥 중재술(스텐트) 환자에서 마그네슘 투여의 실행 가능성 평가 |
| [8024163](https://pubmed.ncbi.nlm.nih.gov/8024163/) | 1994 | 임상 생리 연구 | Angiology | 원발성 레이노 현상 환자에서 마그네슘 주입 후 노르아드레날린 및 NPY 수치 변화 |
| [27749350](https://pubmed.ncbi.nlm.nih.gov/27749350/) | 2016 | 체계적 문헌고찰 | Anesthesia and Analgesia | 척추 수술 출혈에 관한 임상 근거 정리 |
| [35615616](https://pubmed.ncbi.nlm.nih.gov/35615616/) | 2021 | 리뷰 | Indian J Crit Care Med | 자간전증 및 관련 문제 개괄 |

<!-- review:begin kr-lt-20261225-magnesium_sulfate_hydrate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Magnesium Sulfate Hydrate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03208452](https://clinicaltrials.gov/study/NCT03208452) | The Effect of Intraoperative Magnesium Sulfate Infusion on the Occurrence of Emergence Agitation | Phase 4 | Completed | 92 | Seoul National University Bundang Hospital | 2017-03-19 – 2018-12-19 |
| [NCT01025245](https://clinicaltrials.gov/study/NCT01025245) | Effect of Intraoperative Magnesium on Remifentanil-induced Postoperative Hyperalgesia After Thyroidectomy | Phase 4 | Completed | 84 | Severance Hospital | 2009-11 – 2010-01 |
| [NCT02235246](https://clinicaltrials.gov/study/NCT02235246) | The Effect of Perioperative Intravenous Magnesium on Pain After Endoscopic Submucosal Dissection for Gastric Neoplasm: Prospective Randomized Double-b… | Phase 4 | Completed | 60 | Sevrance hospital | 2014-10 – 2015-02 |
| [NCT04514731](https://clinicaltrials.gov/study/NCT04514731) | Magnesium Sulfate and Neuroendocrine Hormone | Phase 4 | Unknown | 30 | Seoul National University Bundang Hospital | 2021-01-21 – 2021-12-15 |
| [NCT03253224](https://clinicaltrials.gov/study/NCT03253224) | Magnesium and Postoperative Pain | Phase 4 | Terminated | 24 | Seoul National University Bundang Hospital | 2017-09-10 – 2018-03-29 |
| [NCT01153256](https://clinicaltrials.gov/study/NCT01153256) | Intubating Condition After Magnesium Pre-treatment | N/A | Completed | 168 | Seoul National University Bundang Hospital | 2010-12 – 2011-03 |
| [NCT03020706](https://clinicaltrials.gov/study/NCT03020706) | Effect of Magnesium Sulphate on Neostigmine | N/A | Unknown | 166 | Seoul National University Bundang Hospital | 2016-12 – 2017-12 |
| [NCT01923831](https://clinicaltrials.gov/study/NCT01923831) | Comparison of the Effect of Magnesium Sulfate and Dexamethasone on Postoperative Sore Throat After Spinal Surgery in Prone Position With Tracheal Intu… | N/A | Completed | 146 | Department of Anesthesiology and Pain Medicine, Yonsei University College of Medicine | 2013-08 – 2014-09 |
| [NCT02185859](https://clinicaltrials.gov/study/NCT02185859) | Effect of Perioperative Intravenous Lidocaine Infusion and Magnesium Infusion on the Functional Recovery After General Anesthesia in the Patients Unde… | N/A | Completed | 126 | Yonsei University, College of Medicine, Yonsei Health System, Yonsei Cancer Center | 2014-07 – 2015-09 |
| [NCT01479751](https://clinicaltrials.gov/study/NCT01479751) | Comparison of Methods to Facilitate Rapid Sequence Intubation | N/A | Completed | 110 | Seoul National University Bundang hopital | 2011-11 – 2012-08 |
| [NCT01389791](https://clinicaltrials.gov/study/NCT01389791) | MgSO4 Combined With Rocuronium Priming | N/A | Unknown | 100 | Seoul national university Bundang hospital | 2011-05 – 2012-01 |
| [NCT02100293](https://clinicaltrials.gov/study/NCT02100293) | Effects of Magnesium Sulfate on Onset and Duration of Low Dose Rocuronium | N/A | Completed | 84 | Seoul National Univ. Bundang Hospita | 2013-10 – 2014-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 19건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-magnesium_sulfate_hydrate-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 195800020 | 마구내신주사액<황산마그네슘수화물> | 무색의 투명한 액이 든 무색 투명한 플라스틱 주사제 | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/195800020/EE) | 유효 |
| 199100647 | 제일제약황산마그네슘주사액50% | 무색투명한 액이 무색투명한 앰플 또는 플라스틱제(폴리프로필렌제 또는 폴리… | (주)제일제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199100647/EE) | 유효 |
| 199101442 | 마구내신주사액50%(황산마그네슘수화물) | 무색의 투명한 액이 든 무색 투명한 플라스틱 주사제 | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199101442/EE) | 유효 |
| 199903188 | 마시주사10%(황산마그네슘수화물) | 무색 앰플내의 무색액체 또는 투명한 플라스틱제(폴리프로필렌, 폴리에칠렌)… | (주)휴온스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199903188/EE) | 유효 |
| 200100339 | 대한황산마그네슘주사액10% | 무색 투명한 액을 충진한 무색투명한 유리앰플 또는 플라스틱제 수성주사제… | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100339/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

단일 성분 제품 기준 5건이며, 전체 허가 목록은 일부일 수 있습니다.

<!-- review:begin kr-lf-20261225-magnesium_sulfate_hydrate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Magnesium Sulfate Hydrate의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M080356]황산마그네슘수화물 | 9 |
| 주성분 (MFDS 원문) | [M082173]무수황산나트륨\|[M082533]무수황산마그네슘\|[M040806]황산칼륨 | 4 |
| 주성분 (MFDS 원문) | [M088656]글리신\|[M207042]엘-히스티딘\|[M207073]엘-티로신\|[M207074]엘-발린\|[M080356]황산마그네슘수화물\|[M207049]엘-아르기닌\|[M207040]엘-글루타민산\|[M224258]엘-메티오닌\|[M207051]엘-세린\|[M207072]엘-트리프토판\|[M207070]글리세로인산나트륨(무수물로서)\|[M207048]엘-프롤린\|[M081583]정제대두유\|[M044300]포도당일수화물\|[M207050]엘-알라닌\|[M040438]염화칼륨\|[M227966]아세트산나트륨수화물\|[M224624]엘-이소류신\|[M230895]엘-류신\|[M224275]엘-리신염산염\|[M207057]엘-아스파라긴산\|[M207071]엘-트레오닌\|[M207047]엘-페닐알라닌\|[M217500]염화칼슘수화물 | 2 |
| 주성분 (MFDS 원문) | [M088656]글리신\|[M218567]L-메티오닌\|[M204435]L-세린\|[M080356]황산마그네슘수화물\|[M102759]정제올리브유\|[M245287]정제어유(고단위 오메가-3 지방산 함유)\|[M214861]L-프롤린\|[M207070]글리세로인산나트륨(무수물로서)\|[M209366]L-알라닌\|[M215288]L-히스티딘\|[M222530]L-이소류신\|[M214274]L-트리프토판\|[M214313]L-티로신\|[M209360]L-발린\|[M081583]정제대두유\|[M209361]초산 L-리신\|[M040438]염화칼륨\|[M227966]아세트산나트륨수화물\|[M044300]포도당일수화물\|[M222531]L-류신\|[M102908]타우린\|[M103077]L-아르기닌\|[M103060]L-트레오닌\|[M090208]중쇄트리글리세라이드\|[M204442]L-페닐알라닌\|[M217500]염화칼슘수화물\|[M105265]황산아연칠수화물 | 1 |
| 주성분 (MFDS 원문) | [M082173]무수황산나트륨\|[M082533]무수황산마그네슘\|[M040806]황산칼륨\|[M223083]시메티콘 | 1 |
| 주성분 (MFDS 원문) | [M270749]엘-글루타민산\|[M088656]글리신\|[M270753]엘-리신염산염\|[M270759]엘-트리프토판\|[M080356]황산마그네슘수화물\|[M270756]엘-프롤린\|[M207049]엘-아르기닌\|[M270752]엘-류신\|[M270762]글리세로인산나트륨(무수물로서)\|[M270748]엘-아스파라긴산\|[M270750]엘-히스티딘\|[M081583]정제대두유\|[M044300]포도당일수화물\|[M270747]엘-알라닌\|[M040438]염화칼륨\|[M270751]엘-이소류신\|[M270760]엘-티로신\|[M270761]엘-발린\|[M270754]엘-메티오닌\|[M270758]엘-트레오닌\|[M270755]엘-페닐알라닌\|[M270757]엘-세린\|[M217500]염화칼슘수화물\|[M243246]아세트산나트륨수화물 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 2종 | 2 |
| 업체 | (주)와이즈메디 | 4 |
| 업체 | 대한약품공업(주) | 3 |
| 업체 | (주)한국팜비오 | 3 |
| 업체 | 대원제약(주) | 2 |
| 업체 | (주)제일제약 | 1 |
| 업체 | 그 밖에 7종 | 7 |
| 제형 구성 | 복합제 | 11 |
| 제형 구성 | 단일제 | 9 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-magnesium_sulfate_hydrate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
혈전성 질환을 직접 다룬 근거는 결과가 공개되지 않은 TTP 대상 Phase 3 시험 1건뿐이며, 나머지는 동물 연구와 다른 질환 중심의 문헌입니다. 모델 예측 점수는 높지만 이를 뒷받침할 직접적인 임상 근거가 부족합니다.

**진행하려면 필요한 것:**
- NCT03237819(TTP)의 결과 확인 및 혈전성 질환 전반으로의 일반화 가능성 검토
- 혈전성 질환 환자 대상 무작위 대조 임상 근거 확보
- 상세한 작용 기전(MOA) 데이터 보완
- 허가사항(경고, 금기, 약물 상호작용) 확인 및 안전성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Magnesium Sulfate In Dextrose (magnesium sulfate) prescribing information, WG Critical Care, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8da9c33f-e3cd-4026-b034-2b964401b346) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

