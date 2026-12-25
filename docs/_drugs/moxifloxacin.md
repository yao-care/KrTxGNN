---
layout: default
title: Moxifloxacin
parent: 모델 예측만 (L5)
nav_order: 530
drugbank_id: DB00218
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Moxifloxacin: 예측 신규 적응증 폴리클로날 과점성 증후군 (Polyclonal Hyperviscosity Syndrome) (근거 수준 L5). 기존 적응증: 다음의 감수성 균종에 의한 세균성 결막염, 검판선염, 각막염(각막궤양포함)의 치료, 안과수술전후의…"
monitor_inn: "MOXIFLOXACIN"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder", "hematopoietic and lymphoid system neoplasm"]
---

# Moxifloxacin
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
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

## Moxifloxacin: 세균 감염증에서 폴리클로날 과점성 증후군으로
{: .text-alpha }

## 한 문장 요약

Moxifloxacin은 플루오로퀴놀론계 항균제로, 한국에서 정제, 주사제, 점안액 형태로 시판되고 있습니다.
TxGNN 모델은 **폴리클로날 과점성 증후군(Polyclonal Hyperviscosity Syndrome)**에 효과가 있을 수 있다고 예측하지만, 이 질환에 대한 **임상시험과 문헌은 한 건도 없어** 근거는 모델 예측에 그칩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 다음의 감수성 균종에 의한 세균성 결막염, 검판선염, 각막염(각막궤양포함)의 치료, 안과수술전후의 무균화요법 : 포도구균속, 연쇄상구균속, 폐렴구균, 장구균속, 마이크로코카스속, 모라셀라속,코리네박테리움속, 시트로박터속, 클렙시엘라속, 엔테로박터속, 세라치아속, 프로테우스속, 몰가네라… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202003650/EE)) |
| 예측 신규 적응증 | 폴리클로날 과점성 증후군 (Polyclonal Hyperviscosity Syndrome) |
| TxGNN 예측 점수 | 0.9998 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Moxifloxacin 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “목시플록사신 정제는 플루오로퀴놀론계 항균제에 속한다. […] 목시플록사신의 살균 작용은 세균의 DNA 복제, 전사, 복구 및 재조합에 필요한 토포이소머라제 II(DNA 자이레이스) 및 토포이소머라제 IV의 억제에 기인한다.” 영어 원문: "Moxifloxacin Tablet is a member of the fluoroquinolone class of antibacterial agents. […] The bactericidal action of moxifloxacin results from inhibition of the topoisomerase II (DNA gyrase) and topoisomerase IV required for bacterial DNA replication, transcription, repair, and recombination." ([DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5), 버전 2026-11-06; 확인일 2026-11-19). 알려진 정보에 따르면 Moxifloxacin은 세균의 DNA gyrase와 topoisomerase IV를 억제하는 플루오로퀴놀론계 항균제입니다.

그러나 이 기전은 혈청 점도나 다클론성 감마글로불린혈증과 연결되지 않습니다. 기존 적응증(세균 감염)과 예측 질환 사이에 기전상 타당한 연관성을 찾기 어렵습니다. 높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 산출한 값으로, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아니며, 임상적·문헌적 뒷받침도 없습니다.

참고로 다른 상위 예측들도 같은 양상입니다. 고아밀라아제혈증, 선천성 무알부민혈증, 혈액형 부적합 등은 근거가 없거나 간접적입니다. 상위 10개 예측 중 기전상 가장 설득력 있는 것은 **선페스트(bubonic plague)**로, 항균 활성에 기반한 전임상 근거가 있으나 이는 기존 항균제 용도의 연장선입니다.

## 임상시험 근거

폴리클로날 과점성 증후군에 대한 관련 임상시험 등록이 현재 없습니다.

## 문헌 근거

폴리클로날 과점성 증후군에 대한 관련 문헌이 현재 없습니다.

<!-- review:begin kr-lt-20261225-moxifloxacin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Moxifloxacin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01792700](https://clinicaltrials.gov/study/NCT01792700) | Long-term Follow up Helicobacter Pylori Reinfection Rate After Second-Line Treatment: Bismuth-Containing Quadruple Therapy Versus Moxifloxacin-Based T… | Phase 4 | Completed | 648 | Seoul National University Bundang Hospital | 2003-01 – 2010-12 |
| [NCT00840580](https://clinicaltrials.gov/study/NCT00840580) | Effect on Wound Healing of Vigamox Versus Cravit | Phase 4 | Completed | 79 | Seoul | 2009-01 |
| [NCT01968733](https://clinicaltrials.gov/study/NCT01968733) | Efficacy and Safety Study of Intravenous to Oral Solithromycin (CEM-101) Compared to Intravenous to Oral Moxifloxacin in Treatment of Patients With Co… | Phase 3 | Completed | 863 | Anyang-si · Seoul · Ansan-si 외 2곳 | 2013-11 – 2015-09 |
| [NCT02531438](https://clinicaltrials.gov/study/NCT02531438) | Omadacycline vs Moxifloxacin for the Treatment of CABP (EudraCT #2013-004071-13) | Phase 3 | Completed | 774 | Site 293 · Site 291 · Site 292 외 1곳 | 2015-11 – 2017-03-10 |
| [NCT02813694](https://clinicaltrials.gov/study/NCT02813694) | Study to Compare Lefamulin to Moxifloxacin for the Treatment of Adults With Pneumonia | Phase 3 | Completed | 738 | Site 2254 · Site 2257 · Site 2253 외 4곳 | 2016-08 – 2018-01 |
| [NCT07209761](https://clinicaltrials.gov/study/NCT07209761) | A Study of Quabodepistat-containing Regimens for the Treatment of Drug-resistant Pulmonary Tuberculosis | Phase 3 | Recruiting | 532 | The Catholic University of Korea, Incheon St. Mary's Hospital · Pusan National University Hospital · Asan Medical Center - Pulmonology | 2025-10-16 – 2028-09-29 |
| [NCT00453349](https://clinicaltrials.gov/study/NCT00453349) | A Trial Comparing Moxifloxacin Versus Levofloxacin Plus Metronidazole In Uncomplicated Pelvic Inflammatory Disease | Phase 3 | Completed | 460 | Seoul | 2007-01 – 2008-05 |
| [NCT00769171](https://clinicaltrials.gov/study/NCT00769171) | Dragon Study (the Safety and Efficacy for Treatment of Patients With Complicated Intra Abdominal Infections) | Phase 3 | Completed | 364 | Uijeongbu-si · Incheon · Seoul | 2005-10 – 2007-01 |
| [NCT01658020](https://clinicaltrials.gov/study/NCT01658020) | A Study to Evaluate Efficacy and Safety Profile of Zabofloxacin Tablet 400mg and Moxifloxacin Tablet 400mg | Phase 3 | Completed | 345 | Asan Medical Center | 2012-08 – 2014-08 |
| [NCT01055145](https://clinicaltrials.gov/study/NCT01055145) | Comparison of the Effect Between Levofloxacin and Moxifloxacin Among MDR-TB Patients | Phase 3 | Terminated | 182 | Korea University Ansan Hospital · Catholic University of Korea Bucheon St. Mary's Hospital · Bundang CHA Hospital 외 26곳 | 2010-03 – 2012-10 |
| [NCT02098486](https://clinicaltrials.gov/study/NCT02098486) | Comparisons of Intravenous Ceftriaxone With Intravenous Moxifloxacin in ERCP | Phase 2 | Completed | 86 | Sungkyunkwan University Kangbuk Samsung Hospital | 2014-03 – 2015-09 |
| [NCT02373280](https://clinicaltrials.gov/study/NCT02373280) | The Efficacy of the 7 Days Tailored Therapy as the 1st Eradication of H. Pylori Infection | N/A | Recruiting | 600 | Seoul National University Bundang Hospital | 2014-08 – 2027-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 19건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-moxifloxacin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202003650 | 리목신점안액(목시플록사신염산염) | 반투명한 플라스틱 용기에 든 엷은 녹황색의 점안액 | (주)휴온스메디텍 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202003650/EE) | 유효 |
| 201904236 | 플로나신점안액(목시플록사신염산염) | 투명한 플라스틱 용기에 든 엷은 녹황색의 점안액 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201904236/EE) | 유효 |
| 201310000 | 모벨록신정400밀리그램(목시플록사신염산염) | 진한 분홍색의 장방형 필름코팅정 | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201310000/EE) | 유효 |
| 201506838 | 퀴녹스주400밀리그램(목시플록사신) | 노란색의 투명한 액이 무색투명한 수액용 플라스틱 용기에 충전된 주사제 | (주)비씨월드제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201506838/EE) | 유효 |
| 200209450 | 아벨록스주400밀리그람(목시플록사신염산염)(병) | 노란색의 투명한 용액이 무색투명한 병에 들어 있는 주사제 | 바이엘코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200209450/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

허가에는 점안액·정제·주사제가 포함됩니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261124c-moxifloxacin-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “전체 20건(모두 단일제, 유효)이며, 점안액·정제·주사제가 포함됩니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-moxifloxacin-1 -->

<!-- review:begin kr-lf-20261225-moxifloxacin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Moxifloxacin의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M247915]목시플록사신염산염 | 17 |
| 주성분 (MFDS 원문) | [M247929]목시플록사신 | 3 |
| 업체 | 에이치케이이노엔(주) | 2 |
| 업체 | (주)비씨월드제약 | 2 |
| 업체 | 대한약품공업(주) | 2 |
| 업체 | (주)휴온스메디텍 | 1 |
| 업체 | 하나제약(주) | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-moxifloxacin-1 -->

## 안전성 고려사항

- **질환 금기(지식 그래프 기반, 허가사항 아님)**: QT 연장 증후군, 다형성 심실빈맥(torsades de pointes), 간질, 간경변, 저칼륨혈증, 건염, 말초신경병증, *Clostridium difficile* 대장염, 중증 근무력증, 약물유발 간손상, 심근허혈, 관상동맥질환, 심정지, 심장 전도 질환 등
- **약물 상호작용**: 총 100건 확인(상위 20건 조회). 주요(Major) 등급은 hydrocortisone, dexamethasone, betamethasone, triamcinolone(코르티코스테로이드), bupropion, chlorpropamide 등입니다. 중등도(Moderate)에는 metformin, pioglitazone 등 혈당강하제와 칼슘·칼륨 제제 등이 있습니다.
- 예측 순위 7위(후천성 말초신경병증 동반 혈액질환)는 플루오로퀴놀론의 말초신경병증 경고와 상충할 수 있습니다.

허가사항의 경고·금기 정보는 별도로 확인하시기 바랍니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
폴리클로날 과점성 증후군에 대한 임상시험과 문헌이 없고 기전상 연관성도 없어 모델 예측만 존재합니다(L5). 다른 상위 예측들 역시 근거가 없거나 간접적입니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증) 원문 확보 및 분석
- 작용 기전 데이터 보완
- 예측 질환과의 생물학적 연관성에 대한 가설 및 전임상 근거

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5) |
| 2026-11-24 | 단일·복합 표기: “전체 20건(모두 단일제, 유효)이며, 점안액·정제·주사제가 포함됩니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

