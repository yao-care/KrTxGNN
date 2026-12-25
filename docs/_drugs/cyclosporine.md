---
layout: default
title: Cyclosporine
parent: 중등도 근거 (L3-L4)
nav_order: 242
evidence_level: L4
indication_count: 7
last_modified_at: 2026-11-25
description: "Cyclosporine: 예측 신규 적응증 만성 육아종성 질환, 상염색체 열성 (근거 수준 L4). 기존 적응증: 1. 장기이식 1) 신장, 간장, 심장 및 폐복합, 폐 및 췌장의 이인자형 장기이식 거부 반응 예방 2)…"
monitor_inn: "CYCLOSPORINE"
predicted_indications: ["granulomatous disease, chronic, autosomal recessive", "brain aneurysm", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "congenital ichthyosiform erythroderma", "fetal erythroblastosis", "brachydactyly-syndactyly syndrome", "prolapse of lacrimal gland"]
---

# Cyclosporine
{: .fs-9 }

근거 수준: **L4** | 예측 적응증: **7** 건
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

## Cyclosporine: 만성 육아종성 질환, 상염색체 열성
{: .text-alpha }

## 한 문장 요약

Cyclosporine(사이클로스포린)은 칼시뉴린 억제제로, 장기이식 면역억제 및 안과 영역(점안액) 등에 사용되어 온 약물입니다.
TxGNN 모델은 **만성 육아종성 질환, 상염색체 열성(Chronic Granulomatous Disease, CGD)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험은 0건**, 관련 **문헌은 1편**(조혈모세포이식 코호트)에 그치며 직접적인 치료 근거는 부족합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 장기이식 1) 신장, 간장, 심장 및 폐복합, 폐 및 췌장의 이인자형 장기이식 거부 반응 예방 2) 다른 면역억제제를 투여중인 환자의 장기이식 거부 반응 치료 2. 골수이식 1) 조직이식 거부반응 예방 2) 이식편-숙주반응질환(GVHD)의 예방 및 치료 3. 건선 다른 요법이… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202107512/EE)) |
| 예측 신규 적응증 | 만성 육아종성 질환, 상염색체 열성 (Chronic Granulomatous Disease) |
| TxGNN 예측 점수 | 0.9968 |
| 근거 수준 | L4 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 cyclosporine은 칼시뉴린을 억제해 T세포 활성화를 차단하는 면역억제제입니다.

CGD에서의 역할은 제한적입니다. 이 약은 CGD의 근본 결함인 NADPH 산화효소 이상을 치료하지 못합니다. 다만 CGD의 근치적 치료인 조혈모세포이식에서 이식편대숙주병(GVHD) 예방 요법의 일부로 사용될 수 있습니다.

따라서 높은 예측 점수는 직접적인 치료 기전보다 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 것일 수 있으며, 생물학적 근거는 아닙니다. 기전상 타당성은 낮은 편입니다.

참고로 이 약물의 다른 예측 후보(순위 2~7)는 다음과 같습니다.

| 순위 | 질환 | 점수 | 근거 수준 | 비고 |
|------|------|------|----------|------|
| 2 | 뇌동맥류 | 0.9950 | L5 | 거미막하출혈 후 혈관연축 예방에 관한 오래된 소규모 임상 보고가 있으나, T세포 기능이 동맥류 형성에 불필요하다는 전임상 연구가 기전적 근거를 약화시킴 |
| 3 | 안구결손 소안구증-근위지단 이형성 증후군 | 0.9939 | L5 | 기전적 연관성 없음 |
| 4 | 선천성 어린선양 홍피증 | 0.9938 | L5 | 염증성 피부질환과 느슨한 개념적 연관만 존재 |
| 5 | 태아 적아세포증 | 0.9937 | L5 | 임신·신생아 사용 안전성 우려 |
| 6 | 합지증-단지증 증후군 | 0.9931 | L5 | 기전적 연관성 없음 |
| 7 | 눈물샘 탈출 | 0.9908 | L5 | 구조적 질환으로 수술적 치료 대상 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [22078471](https://pubmed.ncbi.nlm.nih.gov/22078471/) | 2012 | 코호트 | J Allergy Clin Immunol | 형제 또는 비혈연 공여자 조혈모세포이식 후 CGD 환자의 생존율이 우수함. cyclosporine 자체의 효능을 평가한 연구는 아님 |

현재 관련 임상시험 등록은 없습니다.

<!-- review:begin kr-lt-20261225-cyclosporine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Cyclosporine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04127851](https://clinicaltrials.gov/study/NCT04127851) | Evaluating HA 0.15% Compared With Cyclosporine 0.05%, and Efficacy of Combination Therapy in Dry Eye Disease Patients | Phase 4 | Completed | 438 | Taejoon Pharmaceutical Co., Ltd. | 2019-11-12 – 2021-10-14 |
| [NCT04775303](https://clinicaltrials.gov/study/NCT04775303) | A Clinical Trial to Evaluate the Clinical Efficacy of Cyclosporine 0.1% (Ikervis®) for Moderate to Severe Dry Eye Patients. (IKE-03-SWITCHING) | Phase 4 | Unknown | 90 | Severance Hospital | 2020-09-25 – 2022-01 |
| [NCT07397936](https://clinicaltrials.gov/study/NCT07397936) | Rebamipide Versus Diquafosol and Cyclosporine for Perioperative Dry Eye in Cataract Surgery | Phase 4 | Completed | 56 | Samsung Medical Center | 2025-08-01 – 2026-05-01 |
| [NCT04426240](https://clinicaltrials.gov/study/NCT04426240) | The Effect of Cyclosporin Before Cataract Surgery | Phase 4 | Completed | 40 | Samsung Medical Center | 2020-08-03 – 2022-04-19 |
| [NCT02660684](https://clinicaltrials.gov/study/NCT02660684) | Study to Assess the Safety and Efficacy of Tacrolimus (Prograf Capsule/Injection) and Methotrexate (MTX) Combination Therapy for Prevention of Graft V… | Phase 4 | Completed | 39 | Daegu · Hwasun-gun · Seoul | 2008-02 – 2010-02 |
| [NCT02655705](https://clinicaltrials.gov/study/NCT02655705) | Comparison Study of Psoriasis Severity Assessment Tools | Phase 4 | Completed | 34 | Seoul National University Bundang Hospital | 2014-08 – 2016-03 |
| [NCT06876116](https://clinicaltrials.gov/study/NCT06876116) | Once-daily Fluorometholone vs Twice-daily Cyclosporine in Dry Eye Disease | Phase 4 | Completed | 32 | Korea University Anam Hospital | 2022-09-01 – 2024-05-24 |
| [NCT05245604](https://clinicaltrials.gov/study/NCT05245604) | Evaluating the Efficacy and Safety of TJO-087 in Moderate to Severe Dry Eye Disease Patients | Phase 3 | Unknown | 182 | Hyo Myung, Kim | 2020-06-19 – 2023-04 |
| [NCT02461719](https://clinicaltrials.gov/study/NCT02461719) | Efficacy and Safety Study of TJCS for Treatment of Moderate to Severe Dry Eye Syndromes | Phase 3 | Completed | 158 | The Catholic University of Korea Seoul St. Mary's Hospital | 2014-01 – 2014-10 |
| [NCT01804361](https://clinicaltrials.gov/study/NCT01804361) | Efficacy and Safety Study of Haporine-S for Treatment of Moderate to Severe Dry Eye Syndromes | Phase 3 | Completed | 90 | Busan National University Hospital · Seoul National University Hospital · Yonsei University Gangnam Severance Hospital 외 3곳 | 2013-03 – 2014-02 |
| [NCT02229955](https://clinicaltrials.gov/study/NCT02229955) | Study of Tisporin Eye Drops Group and Restasis Eye Drops Group After Treatment, Each Treatment Group Comparisons for Evaluation of Efficacy and Safety… | Phase 3 | Completed | 86 | The catholic university of Korea seoul st. Mary's hospital | 2013-12 – 2014-07 |
| [NCT01768312](https://clinicaltrials.gov/study/NCT01768312) | Study of Cyclosporine Ophthalmic Soution Group and Cyclosporine Ophthalmic Suspension Group | Phase 3 | Completed | 84 | The catholic university of Korea seoul st. Mary's hospital | 2012-08-23 – 2013-07-31 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 23건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-cyclosporine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202107512 | 사이크린연질캡슐50밀리그램(사이클로스포린) | 기름 또는 알코올 냄새가 있는 엷은 황색~ 엷은 황갈색의 마이크로에멀젼액… | (주)동구바이오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202107512/EE) | 유효 |
| 199900119 | 사이폴-엔내복액(사이클로스포린)(수출명:데나스포내복액,사이클로랄내복액) | 엷은 황색-엷은 황갈색의 맑은 액으로 기름 냄새가 있는 마이크로에멀젼화한… | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199900119/EE) | 유효 |
| 199304152 | 산디문주사(사이클로스포린) | 황갈색의 점조성 주사제 | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199304152/EE) | 유효 |
| 199504165 | 산디문뉴오랄연질캡슐100밀리그램(사이클로스포린) | 이 약은 기름 또는 알코올 냄새가 있는 엷은 황색-엷은 황갈색의 마이크로… | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199504165/EE) | 유효 |
| 200510968 | 레스타시스점안액0.05%(사이클로스포린)(1회용) | 백색의 반투명한 용기에 든 백색의 불투명하거나 약간 반투명한 균질한 액제 | 한국애브비(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200510968/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

이 외에도 연질캡슐, 점안액(1회용), 세립 등의 유효 허가가 더 있습니다(일부 수출용 포함; 허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261125c-cyclosporine-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “이 외에도 연질캡슐, 점안액(1회용), 세립 등 총 20건의 유효 허가가 있습니다(일부 수출용 포함).” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-cyclosporine-1 -->

<!-- review:begin kr-lf-20261225-cyclosporine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cyclosporine의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M085282]사이클로스포린 | 18 |
| 주성분 (MFDS 원문) | [M269630]사이클로스포린 | 1 |
| 주성분 (MFDS 원문) | [M085565]시클로스포린 | 1 |
| 업체 | (주)종근당 | 4 |
| 업체 | (주)동구바이오제약 | 2 |
| 업체 | (주)태준제약 | 2 |
| 업체 | 한미약품(주) | 2 |
| 업체 | 한국노바티스(주) | 2 |
| 업체 | 그 밖에 8종 | 8 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cyclosporine-1 -->

## 안전성 고려사항

- **금기(지식 그래프 기반, 허가 문구 아님)**: 고혈압, 간질, 신장질환, 간질환, 감염성 질환, 고요산혈증, 고중성지방혈증, 고빌리루빈혈증, 혈소판감소성 자반증, 가성뇌종양, 암·림프종(원발성 중추신경계 림프종 포함) 등이 연관 질환으로 나타났습니다.
- **약물 상호작용**: 총 100건이 조회되었으며, 그중 **Loperamide는 Major(중대)** 등급입니다. Rabeprazole, Hydrocortisone, Amphotericin B, Bupropion, Aprepitant, Mesalazine, Dexamethasone, Metronidazole, Budesonide, 아스피린 등은 Moderate(중등도), Ranitidine과 Doxycycline은 Minor(경미)입니다.

허가사항의 경고 및 주의사항 원문은 확보되지 않았으므로 허가사항을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
CGD에 대한 cyclosporine의 직접적인 임상시험이나 치료 근거가 없고, 유일한 문헌은 조혈모세포이식 일반 성적에 관한 것입니다. 이 약은 CGD의 근본 병태를 교정하지 못하므로 예측은 모델 점수에 의존한 수준입니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증) 원문 확보 및 분석 (현재 안전성 선별 단계 진행의 차단 요인)
- 작용 기전(MOA) 데이터 보완
- CGD 환자의 이식 전처치·GVHD 예방에서 cyclosporine 사용 성적에 대한 문헌 검토
- 근거가 상대적으로 많은 대안(뇌동맥류 후 거미막하출혈 혈관연축 등)과의 우선순위 비교

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-25 | 허가 건수: “이 외에도 연질캡슐, 점안액(1회용), 세립 등 총 20건의 유효 허가가 있습니다…” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

