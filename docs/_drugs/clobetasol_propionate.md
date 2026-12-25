---
layout: default
title: Clobetasol Propionate
parent: 모델 예측만 (L5)
nav_order: 223
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-25
description: "Clobetasol Propionate: 예측 신규 적응증 외음부 역전모낭각화증 (Vulvar inverted follicular keratosis) (근거 수준 L5). 기존 적응증: (연고제)(크림제) 습진ㆍ피부염군(진행성 지장각피증, 만성단순태선, 광피부염을 포함)…"
monitor_inn: "CLOBETASOL PROPIONATE"
predicted_indications: ["vulvar inverted follicular keratosis", "acrodermatitis chronica atrophicans", "exanthem (disease)", "acne keloid", "neonatal dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "amyopathic dermatomyositis"]
---

# Clobetasol Propionate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Clobetasol Propionate: 국소 코르티코스테로이드 적응증에서 외음부 역전모낭각화증으로
{: .text-alpha }

## 한 문장 요약

Clobetasol propionate는 초고강도 국소 코르티코스테로이드로, 습진·건선 등 피부 염증과 가려움증 치료에 사용되어 왔습니다.
TxGNN 모델은 가장 높은 점수 순으로 **외부 발진(Exanthem)**을 비롯한 여러 피부·자가면역 질환에 효과가 있을 수 있다고 예측하지만, 1순위 예측(외음부 역전모낭각화증)은 임상시험과 문헌이 모두 없는 모델 예측 단계입니다.
이 보고서는 1순위 예측을 기준으로 평가했으며, 임상시험(7건)이 확인된 3순위 예측 외진(Exanthem)은 참고용으로 별도 정리했습니다.

> 제목은 보고서의 대표 후보인 외진(Exanthem)을 기준으로 작성했습니다. 아래 "빠른 개요"는 1순위 예측을 기준으로 하고, 근거가 있는 후보는 별도로 설명합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | (연고제)(크림제) 습진ㆍ피부염군(진행성 지장각피증, 만성단순태선, 광피부염을 포함), 양진군(구진두드러기를 포함), 손ㆍ발바닥농포증, 건선 (액제) 주로 두부의 피부질환(습진ㆍ피부염군, 건선) ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199800872/EE)) |
| 예측 신규 적응증 (1순위) | 외음부 역전모낭각화증 (Vulvar inverted follicular keratosis) |
| TxGNN 예측 점수 | 0.9946 |
| 근거 수준 | L5 (1순위) / 외진(3순위)은 L2 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold (1순위) / 외진(3순위): Research Question |

### 예측 후보 전체 비교

| 순위 | 예측 신규 적응증 | 점수 | 근거 수준 | 임상시험 | 문헌 | 권장 |
|-----|--------------|------|---------|--------|-----|-----|
| 1 | 외음부 역전모낭각화증 | 0.9946 | L5 | 0 | 0 | Hold |
| 2 | 만성 위축성 말단피부염 | 0.9930 | L5 | 0 | 0 | Hold |
| 3 | 외진 (Exanthem) | 0.9926 | L5 | 7 | 0 | Research Question |
| 4 | 여드름켈로이드 | 0.9921 | L5 | 0 | 1 | Research Question |
| 5 | 신생아 피부근염 | 0.9916 | L5 | 0 | 0 | Hold |
| 6 | 소아 결합조직질환 연관 이차성 간질성 폐질환 | 0.9907 | L5 | 0 | 0 | Hold |
| 7 | 무근병증 피부근염 | 0.9905 | L5 | 0 | 0 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Clobetasol Propionate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “다른 국소 코르티코스테로이드와 마찬가지로 클로베타솔 프로피오네이트는 항염증, 진양(가려움 완화) 및 혈관수축 특성을 갖는다. 국소 스테로이드의 항염증 작용 기전은 일반적으로 명확하지 않다.” 영어 원문: "Like other topical corticosteroids, clobetasol propionate has anti-inflammatory, antipruritic, and vasoconstrictive properties. The mechanism of the anti-inflammatory activity of the topical steroids, in general, is unclear." ([DailyMed: Clobetasol Propionate (Emollient) (clobetasol propionate) prescribing information, The J. Molner Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=26ccb1d8-c466-e238-e063-6394a90a0069), 버전 2026-11-10; 확인일 2026-11-19). 알려진 정보에 따르면, clobetasol propionate는 글루코코르티코이드 수용체(NR3C1)에 작용하는 합성 코르티코스테로이드이며, 피부 염증과 가려움증 치료에 쓰입니다. 이 수용체 매개 항염·면역억제 작용은 염증성 피부 질환 전반에 적용될 수 있습니다.

**1순위(외음부 역전모낭각화증):** 항염 및 항증식 작용으로 양성 염증성·과각화성 병변에 이론적으로 적용될 수 있습니다. 그러나 이 병변은 보통 절제로 치료하는 양성 병변이어서 코르티코스테로이드 치료의 근거가 약하고, 이를 뒷받침하는 자료도 없습니다.

**3순위(외진):** 연구된 시험 대부분이 바이러스성·약물성 발진이 아니라 구강 편평태선(OLP) 등 점막피부 염증 질환입니다. 따라서 clobetasol이 염증성 점막피부 질환에 효과가 있다는 점은 지지하지만, 제시된 적응증에 대해서는 간접 근거입니다. 질환 라벨 매핑을 먼저 확인해야 합니다.

## 임상시험 근거

1순위 예측(외음부 역전모낭각화증)에 대해서는 현재 관련 임상시험 등록이 없습니다.

아래는 3순위 예측(외진)에 연결된 시험입니다. 대부분 구강 편평태선 등 간접 근거입니다.

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT04364555](https://clinicaltrials.gov/study/NCT04364555) | Phase 2/3 | 모집 종료(진행 중) | 90 | 증상성 구강 편평태선에서 국소 clobetasol의 다기관 위약대조 시험 |
| [NCT02573883](https://clinicaltrials.gov/study/NCT02573883) | Phase 3 | 완료 | 52 | 외음부 경화태선에서 clobetasol 0.05% 연고 vs 분획 CO2 레이저 비교 |
| [NCT03592342](https://clinicaltrials.gov/study/NCT03592342) | Phase 2 | 완료 | 140 | 구강 편평태선에서 clobetasol 함유 패치(0·1·5·20 μg) 4주 투여, 이중맹검 위약대조 |
| [NCT03026478](https://clinicaltrials.gov/study/NCT03026478) | Phase 2 | 불명 | 30 | 구강 편평태선에서 Orabase 제형의 clobetasol과 betamethasone(clotrimazole 병용) 비교 |
| [NCT07278999](https://clinicaltrials.gov/study/NCT07278999) | 해당 없음 | 모집 중 | 60 | 미란형 구강 편평태선에서 광생체조절·광역동요법 vs clobetasol(표준치료) |
| [NCT07536737](https://clinicaltrials.gov/study/NCT07536737) | 해당 없음 | 완료 | 65 | 구강 편평태선에서 광역동요법 vs 국소 코르티코스테로이드, 맛 인지 및 타액 산화 스트레스 지표 평가 |
| [NCT03386643](https://clinicaltrials.gov/study/NCT03386643) | Phase 2 | 완료 | 22 | 구강 편평태선에서 프로바이오틱스(HN019)의 효과 평가, clobetasol은 비교 또는 배경 치료로 추정 |

## 문헌 근거

1순위 예측에 대해서는 현재 관련 문헌이 없습니다.

아래는 4순위 예측(여드름켈로이드)에 연결된 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [16047868](https://pubmed.ncbi.nlm.nih.gov/16047868/) | 2005 | 공개 라벨 임상 연구 | Cutis | 경증~중등도 여드름켈로이드 환자 20명(아프리카계 미국인)에서 clobetasol 0.05% 및 betamethasone valerate 0.12% 폼을 8~12주 간헐 투여하여 효능과 내약성 평가 |

<!-- review:begin kr-lt-20261225-clobetasol_propionate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Clobetasol Propionate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00862654](https://clinicaltrials.gov/study/NCT00862654) | Clobetasol Propionate 0.05% Shampoo in Association With Antifungal Shampoo in Scalp Seborrheic Dermatitis | Phase 3 | Completed | 326 | Galderma Investigational Center | 2009-03 – 2010-02 |
| [NCT06120140](https://clinicaltrials.gov/study/NCT06120140) | Enhanced Dermatological Care to Reduce Rash and Paronychia in Epidermal Growth Factor Receptor (EGRF)-Mutated Non-Small Cell Lung Cancer (NSCLC) Treat… | Phase 2 | Active Not Recruiting | 305 | Chungbuk National University Hospital · Gachon University Gil Medical Center · Severance Hospital Yonsei University Health System | 2024-02-16 – 2030-06-30 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-clobetasol_propionate-1 -->

## 한국 시판 정보

허가 적응증 원문은 링크로만 제공되어 요약할 수 없습니다. 아래는 주요 허가 5건입니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199800872 | 스테이벤액(클로베타솔프로피오네이트) | 전질 균등한 무색의 액제 | 동화약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199800872/EE) | 유효 |
| 200201038 | 더비솔액(클로베타솔프로피오네이트) | 전질균등한 투명한 액상제 | (주)메디카코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200201038/EE) | 유효 |
| 201403285 | 클로베타크림(클로베타솔프로피오네이트) | 흰색~거의 흰색의 유연한 크림으로 이물질이 없이 전질 균등한 외용 크림제 | 이연제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403285/EE) | 유효 |
| 201309134 | 프로솔액(클로베타솔프로피오네이트) | 전질균등한 투명한 액제 | 주식회사제뉴원사이언스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201309134/EE) | 유효 |
| 199601855 | 베타베이트크림(클로베타솔프로피오네이트) | 전질균등한 백색의 크림제 | 고려제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199601855/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

이 외에도 연고, 로션, 수출용 제품 등의 유효 허가가 더 있습니다(허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261125c-clobetasol_propionate-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “이 외에도 연고, 로션, 수출용 제품 등 총 20건의 유효 허가가 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-clobetasol_propionate-1 -->

## 세포독성

해당 없음 (항종양약이 아니므로 생략 기준에 해당하지만, 본 보고서에서는 별도 평가하지 않았습니다).

<!-- review:begin kr-lf-20261225-clobetasol_propionate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Clobetasol Propionate의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223224]클로베타솔프로피오네이트 | 20 |
| 업체 | 주식회사제뉴원사이언스 | 3 |
| 업체 | (주)동구바이오제약 | 2 |
| 업체 | 동화약품(주) | 1 |
| 업체 | 시믹씨엠오코리아주식회사 | 1 |
| 업체 | (주)메디카코리아 | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-clobetasol_propionate-1 -->

## 안전성 고려사항

허가사항(경고·금기)의 상세 정보가 확보되지 않았으므로 허가사항을 참조하세요.

참고로 약물-질환 지식그래프(TxGNN)에는 다음 질환이 금기로 연결되어 있습니다. 이는 허가 문서가 아니라 모델의 지식그래프 정보이므로 참고용입니다.
- 고혈당, 당뇨병, 당뇨병성 케톤산증
- 부신피질 기능부전, 애디슨병
- 모낭염, 지루성 피부염, 피부 위축
- 녹내장
- 말초혈관질환, 간헐성 파행, 말초동맥질환

**약물 상호작용:** 약물 간 상호작용은 확인되지 않았습니다. 확인된 항목은 글루코코르티코이드 수용체(NR3C1)에 대한 약리학적 표적 정보뿐입니다.

**후보별 추가 우려:**
- 신생아 피부근염: 초고강도 스테로이드의 경피 흡수, 시상하부-뇌하수체-부신(HPA)축 억제, 피부 위축 위험이 큽니다.
- 만성 위축성 말단피부염: 감염성 질환이므로 항생제 없이 면역억제를 하면 오히려 해로울 수 있습니다.

## 결론 및 다음 단계

**결정: Hold (1순위 외음부 역전모낭각화증 기준)**

**사유:**
- 1순위 예측은 모델 점수만 있고 임상시험과 문헌이 없으며(L5), 해당 병변은 보통 절제로 치료하는 양성 병변이어서 근거가 약합니다.
- 외진(3순위)은 L2 수준이지만 시험 대부분이 구강 편평태선이어서 간접 근거이며, 해당 적응증에 대한 직접 근거가 아닙니다. 따라서 Research Question 단계로 두는 것이 적절합니다.

**진행하려면 필요한 것:**
- 허가 적응증과 경고·금기 등 허가사항 원문 확보 (안전성 선별 진행에 필수)
- 작용 기전(MOA) 데이터 보완
- 외진(Exanthem) 질환 라벨이 실제로 어떤 질환을 가리키는지 확인하고, 구강 편평태선 시험을 해당 적응증의 근거로 인정할 수 있는지 판단
- 4순위(여드름켈로이드)에 대한 대조군이 있는 추가 연구 검토
- 제형·투여 경로와 대상 병변의 적합성 평가 (현재 경로 호환성 미확인)
- 신생아·소아 등 취약 인구집단에 대한 별도 안전성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Clobetasol Propionate (Emollient) (clobetasol propionate) prescribing information, The J. Molner Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=26ccb1d8-c466-e238-e063-6394a90a0069) |
| 2026-11-25 | 허가 건수: “이 외에도 연고, 로션, 수출용 제품 등 총 20건의 유효 허가가 있습니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

