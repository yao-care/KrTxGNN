---
layout: default
title: Prednisolone Acetate
parent: 모델 예측만 (L5)
nav_order: 625
evidence_level: L5
indication_count: 10
monitor_inn: "PREDNISOLONE ACETATE"
predicted_indications: ["chronic follicular conjunctivitis", "conjunctival folliculosis", "serous conjunctivitis except viral", "parasitic conjunctivitis", "papillary conjunctivitis", "Angelucci syndrome", "pseudomembranous conjunctivitis", "acute hemorrhagic conjunctivitis", "vernal conjunctivitis", "postinfectious vasculitis"]
last_modified_at: 2026-11-24
description: "Prednisolone Acetate: 예측 신규 적응증 만성 여포성 결막염 (근거 수준 L5). 기존 적응증: 치열·치핵의 아픔, 가려움, 부종(부기)…"
---

# Prednisolone Acetate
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

## Prednisolone Acetate: 안과 염증·치핵 증상 완화에서 만성 여포성 결막염으로
{: .text-alpha }

## 한 문장 요약

Prednisolone acetate는 한국에서 점안액, 주사제, 치열·치핵 증상 완화용 크림 등으로 허가된 스테로이드 성분입니다.
TxGNN 모델은 **만성 여포성 결막염(chronic follicular conjunctivitis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험과 문헌은 **0건**으로 모델 예측만 있는 상태입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 안검염, 결막염, 각막염, 공막염, 포도막염, 수술 후 염증 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201905235/EE)) |
| 예측 신규 적응증 | 만성 여포성 결막염 |
| TxGNN 예측 점수 | 0.9974 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Prednisolone Acetate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “프레드니솔론은 주로 글루코코르티코이드 특성을 갖는 합성 부신피질 스테로이드 약물이다. 이러한 특성 중 일부는 내인성 글루코코르티코스테로이드의 생리적 작용을 재현하지만, 다른 일부는 부신 호르몬의 정상적인 기능을 반드시 반영하지는 않으며, 이 약물을 대량의 치료 용량으로 투여한 후에만 나타난다.” 영어 원문: "Prednisolone is a synthetic adrenocortical steroid drug with predominantly glucocorticoid properties. Some of these properties reproduce the physiological actions of endogenous glucocorticosteroids, but others do not necessarily reflect any of the adrenal hormones' normal functions; they are seen only after administration of large therapeutic doses of the drug." ([DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1), 버전 2025-06-03; 확인일 2026-11-19). 알려진 정보에 따르면 prednisolone acetate는 항염증 작용이 넓은 국소 글루코코르티코이드 계열이며, 한국에서 점안액 제형이 다수 허가되어 있습니다. 따라서 결막의 염증성 질환에서 이득이 있을 가능성은 기전상 그럴듯합니다.

다만 여포성 결막염은 감염성 또는 독성 원인인 경우가 많습니다. 이 경우 코르티코스테로이드가 부적절하거나 해로울 수 있습니다. 또한 지식 그래프에는 이 약과 결막염, 눈 감염성 질환, 단순포진 각막염 사이에 금기 관계가 기록되어 있어 주의가 필요합니다.

같은 순위권의 다른 예측(결막 여포증, 비바이러스성 장액성 결막염, 기생충성 결막염, 가성막성 결막염, 급성 출혈성 결막염, 앙젤루치 증후군, 감염 후 혈관염)도 모두 직접 근거가 없습니다. 이들은 아래 결론에서 함께 다룹니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-prednisolone_acetate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Prednisolone Acetate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03794492](https://clinicaltrials.gov/study/NCT03794492) | Impact of Lymphocyte Anti-metabolite Immunosuppressions on Donor-Specific Anti-HLA Antibody and Kidney Graft Outcome | Phase 4 | Completed | 169 | Ajou University Hospital | 2018-03-31 – 2023-04-27 |
| [NCT01941589](https://clinicaltrials.gov/study/NCT01941589) | Corticosteroids+5-aminosalicylic Acid Compared to Corticosteroids in the Treatment of Moderate-severe Ulcerative Colitis | Phase 4 | Completed | 149 | nstitute of Gastroenterology and Department of Internal Medicine, Yonsei University College of Medicine | 2013-09 – 2021-04 |
| [NCT01763580](https://clinicaltrials.gov/study/NCT01763580) | A Study to Evaluate the Effect of Tacrolimus and Corticosteroid Combination Therapy in Patients With Minimal Change Nephrotic Syndrome | Phase 4 | Completed | 144 | Seoul | 2012-07-16 – 2017-08-21 |
| [NCT01437982](https://clinicaltrials.gov/study/NCT01437982) | A Study to Evaluate the Safety and Efficacy of Lotemax Ophthalmic Suspension 0.5% | Phase 4 | Completed | 140 | Bausch & Lomb Korea Ltd | 2010-08-05 – 2015-10-19 |
| [NCT02618057](https://clinicaltrials.gov/study/NCT02618057) | Effects of Oral Steroid in Mycoplasma Pneumoniae Pneumonia | Phase 4 | Unknown | 80 | Seoul National University Children's Hospital | 2016-06 – 2020-12 |
| [NCT02695797](https://clinicaltrials.gov/study/NCT02695797) | Immunotherapy in Intractable Cryptogenic Epilepsy Patients With Autoimmune Antibody | Phase 4 | Unknown | 40 | Seoul National University Hospital | 2015-09 – 2016-12 |
| [NCT01908972](https://clinicaltrials.gov/study/NCT01908972) | The Safety and Efficiency of Propranolol as an Initial Treatment for Pediatric Hemangioma | Phase 4 | Completed | 34 | Seould National University Hospital | 2013-06 – 2015-05 |
| [NCT01550445](https://clinicaltrials.gov/study/NCT01550445) | Steroid Withdrawal Immunosuppression After Renal Transplantation | Phase 4 | Unknown | 30 | Ajou University Hospital | 2008-05 – 2012-07 |
| [NCT00519285](https://clinicaltrials.gov/study/NCT00519285) | Aflibercept in Combination With Docetaxel in Metastatic Androgen Independent Prostate Cancer | Phase 3 | Completed | 1224 | Sanofi-Aventis Administrative Office | 2007-08 – 2012-04 |
| [NCT01308580](https://clinicaltrials.gov/study/NCT01308580) | Cabazitaxel at 20 mg/m² Compared to 25 mg/m² With Prednisone for the Treatment of Metastatic Castration Resistant Prostate Cancer | Phase 3 | Completed | 1200 | Investigational Site Number 410003 · Investigational Site Number 410002 · Investigational Site Number 410004 외 2곳 | 2011-04 – 2015-08 |
| [NCT03072238](https://clinicaltrials.gov/study/NCT03072238) | Ipatasertib Plus Abiraterone Plus Prednisone/Prednisolone, Relative to Placebo Plus Abiraterone Plus Prednisone/Prednisolone in Adult Male Patients Wi… | Phase 3 | Completed | 1101 | National Cancer Center · Seoul National University Bundang Hospital · Severance Hospital, Yonsei University Health System 외 3곳 | 2017-06-30 – 2024-04-24 |
| [NCT06717347](https://clinicaltrials.gov/study/NCT06717347) | A Study to Evaluate Zilovertamab Vedotin (MK-2140) Combination With Rituximab Plus Cyclophosphamide, Doxorubicin, and Prednisone (R-CHP) Versus Rituxi… | Phase 3 | Recruiting | 1046 | National Cancer Center- Center for Hemotologic malignancy ( Site 3806) · Pusan National University Hospital ( Site 3804) · Chungnam National University Hospital ( Site 3801) 외 4곳 | 2025-01-27 – 2032-03-29 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 54건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-prednisolone_acetate-1 -->

## 한국 시판 정보

주요 허가는 아래와 같습니다(허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261124b-prednisolone_acetate-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “허가 16건 중 주요 5건입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않아, 건수를 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-prednisolone_acetate-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201905235 | 포르텐점안액(프레드니솔론아세테이트) | 불투명한 용기에 든 흰색의 현탁성 점안액 | 삼천당제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201905235/EE) | 유효 |
| 199504099 | 프레드포르테점안액(프레드니솔론아세테이트) | 백색의 현탁성 점안액 | 한국애브비(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199504099/EE) | 유효 |
| 201802749 | 프레드벨1%점안액(프레드니솔론아세테이트)(1회용) | 무색투명한 플라스틱 용기에 든 흰색의 현탁성 점안액 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201802749/EE) | 유효 |
| 201901128 | 치치엔더블유크림 | 흰색 또는 미황색의 크림제 | (주)퍼슨 | — | 유효 |
| 201904220 | 한미치쏙크림 | 흰색 또는 연한 노란색의 크림제 | 한미약품(주) | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

이 밖에 점안액 다수, 수출용 주사제 및 점안액, 주입크림 제품이 허가되어 있습니다.

<!-- review:begin kr-lf-20261225-prednisolone_acetate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Prednisolone Acetate의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223298]프레드니솔론아세테이트 | 13 |
| 주성분 (MFDS 원문) | [M040131]리도카인\|[M051015]알란토인\|[M223298]프레드니솔론아세테이트\|[M223240]토코페롤아세테이트 | 3 |
| 주성분 (MFDS 원문) | [M241764]리도카인염산염\|[M279284]L-멘톨\|[M070611]살리실산글리콜\|[M051499]크로타미톤\|[M223298]프레드니솔론아세테이트\|[M223051]벤제토늄염화물\|[M223211]클로르페니라민말레산염 | 2 |
| 주성분 (MFDS 원문) | [M279284]L-멘톨\|[M241764]리도카인염산염\|[M070611]살리실산글리콜\|[M051499]크로타미톤\|[M223298]프레드니솔론아세테이트\|[M223051]벤제토늄염화물\|[M223211]클로르페니라민말레산염 | 1 |
| 주성분 (MFDS 원문) | [M241764]리도카인염산염\|[M070611]살리실산글리콜\|[M051499]크로타미톤\|[M223298]프레드니솔론아세테이트\|[M223051]벤제토늄염화물\|[M230875]l-멘톨\|[M223211]클로르페니라민말레산염 | 1 |
| 업체 | (주)퍼슨 | 3 |
| 업체 | 삼천당제약(주) | 1 |
| 업체 | 유니메드제약(주) | 1 |
| 업체 | (주)제일제약 | 1 |
| 업체 | 한국애브비(주) | 1 |
| 업체 | 그 밖에 13종 | 13 |
| 제형 구성 | 단일제 | 13 |
| 제형 구성 | 복합제 | 7 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-prednisolone_acetate-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 이번 데이터에 포함되어 있지 않습니다. 허가사항을 참조하세요.

지식 그래프(라벨 문구가 아님)에 기록된 금기 관련 질환은 다음과 같습니다.
- **눈 관련**: 단순포진 각막염, 개방각 녹내장, 고안압증, 눈 감염성 질환, 결막염, 눈 진균 감염, 바이러스성 눈 감염, 눈 결핵, 각막 색소침착
- **전신 대사 관련**: 당뇨병, 당뇨병성 케톤산증, 포르피린증, G6PD 결핍증, 글리코겐 저장병, 시스틴뇨증, 갈락토오스혈증

약물 상호작용 정보는 조회되지 않았습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
만성 여포성 결막염에 대해서는 임상시험과 문헌이 없고 모델 예측(근거 수준 L5)뿐입니다. 지식 그래프에서도 결막염 및 눈 감염과의 금기 관계가 기록되어 있어, 원인 규명 없이 진행하기 어렵습니다.

**참고: 다른 예측 질환**
- 유두성 결막염: Phase 4 시험은 loteprednol(다른 스테로이드) 대상이고, 문헌도 계열 수준이거나 증례 중심입니다. 이 질환을 직접 다룬 근거는 아니므로 L5로 판단하며 Hold입니다.
- 가성막성 결막염: 이식편대숙주병 등 증례·리뷰만 있어 이 약을 직접 평가한 근거는 없습니다. L5이며 Hold입니다.
- 봄철 결막염: 연구 질문 후보입니다. 시험은 면역억제제(cyclosporine, tacrolimus) 비교이며, prednisolone acetate 1%를 포함한 실험적 알레르기 결막염 모델 RCT(PMID 24055903)가 있으나 동물 모델입니다. 인체에서 이 약을 직접 평가한 근거는 확인되지 않아 L5입니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증 문구) 확보 및 분석
- 작용 기전(MOA) 데이터 보완
- 대상 질환의 원인(감염성·알레르기성) 구분 및 스테로이드 적합 환자군 정의
- 봄철 결막염의 경우 단기 투여 프로토콜 설계와 안압 상승·백내장 위험 관리 계획
- 대상 질환을 직접 평가하는 임상 연구 근거 확보

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1) |
| 2026-11-24 | 허가 건수: “허가 16건 중 주요 5건입니다.” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

