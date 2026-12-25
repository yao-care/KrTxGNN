---
layout: default
title: Mannitol
parent: 모델 예측만 (L5)
nav_order: 494
evidence_level: L5
indication_count: 9
monitor_inn: "Mannitol"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "acute pulmonary heart disease", "exercise-induced malignant hyperthermia", "familial periodic paralysis", "hypokalemic periodic paralysis", "congenital multicore myopathy with external ophthalmoplegia", "moderate multiminicore disease with hand involvement", "nephrogenic diabetes insipidus", "central core myopathy"]
last_modified_at: 2026-11-24
description: "Mannitol: 예측 신규 적응증 신성 항이뇨 부적절 증후군 (근거 수준 L5). 기존 적응증: 1. 수술중, 수술후, 외상후의 급성신부전의 예방 및 치료 2. 약물중독시의 배설촉진 3. 두개내압 강하…"
---

# Mannitol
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

## Mannitol: 허가 용도에서 신성 항이뇨 부적절 증후군으로
{: .text-alpha }

## 한 문장 요약

Mannitol은 한국에서 단일 성분 주사제와 흡입용 캡슐로 허가된 삼투성 약물입니다. TxGNN 모델은 **신성 항이뇨 부적절 증후군(nephrogenic syndrome of inappropriate antidiuresis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험은 없고 **관련 문헌 1편**(저나트륨혈증 평가 일반 리뷰)만 있어 근거는 모델 예측 수준에 머뭅니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 수술중, 수술후, 외상후의 급성신부전의 예방 및 치료 2. 약물중독시의 배설촉진 3. 두개내압 강하 및 뇌용적의 축소가 필요한 경우 4. 안내압 강하가 필요한 경우 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197100027/EE)) |
| 예측 신규 적응증 | 신성 항이뇨 부적절 증후군 |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 10건 / 전체 10건) |
| 허가증 수 | 10건 (유효 10건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Mannitol 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “만니톨은 정맥 투여 시 주로 세포외 공간에 국한되는 비교적 작은 분자 크기의 용질로서 삼투성 이뇨 효과를 나타낸다. 만니톨은 사구체 여과액의 삼투질 농도를 높여 세뇨관의 수분 재흡수를 저해하고 나트륨 및 염화물의 배설을 증가시킨다.” 영어 원문: "Mannitol, when administered intravenously, exerts its osmotic diuretic effect as a solute of relatively small molecular size being largely confined to the extracellular space. Mannitol hinders tubular reabsorption of water and enhances excretion of sodium and chloride by elevating the osmolarity of the glomerular filtrate." ([DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc), 버전 2025-08-26; 확인일 2026-11-19). 알려진 정보에 따르면 Mannitol은 삼투성 이뇨제로, 신장에서 물과 용질 배설을 늘리는 약물입니다.

신성 항이뇨 부적절 증후군은 물 재흡수가 과도해 저나트륨혈증이 생기는 질환입니다. 삼투성 이뇨가 이론상 수분 배설을 돕는다고 볼 여지는 있습니다. 그러나 Mannitol은 혈관 내 용적을 늘리고 용질을 함께 배설시키므로, 이 질환에서 이득이 제한적일 것으로 예상됩니다. 연결된 문헌도 저나트륨혈증 평가 시 흔한 함정을 다룬 일반 리뷰일 뿐 Mannitol 사용을 뒷받침하지 않습니다. 높은 TxGNN 점수는 임상 근거 없는 네트워크 기반 예측입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [26706473](https://pubmed.ncbi.nlm.nih.gov/26706473/) | 2016 | Review | European Journal of Internal Medicine | 저나트륨혈증 환자 평가 시 흔한 함정 10가지를 정리한 리뷰. Mannitol 사용 근거는 제시하지 않음 |

<!-- review:begin kr-lt-20261225-mannitol-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Mannitol을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02168075](https://clinicaltrials.gov/study/NCT02168075) | Mannitol Brain Relaxation Effect | N/A | Unknown | 124 | Seoul National University of Hospital | 2014-06 |
| [NCT02373735](https://clinicaltrials.gov/study/NCT02373735) | Effect of SVV Guided Fluid Therapy on Blood Loss and Postoperative Outcomes | N/A | Completed | 64 | Asan Medical Center | 2015-03 – 2015-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-mannitol-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197100027 | 대한디-만니톨주사액(25%) | 이 약은 무색투명한 유리 또는 플라스틱 용기에 단맛을 가진 무색투명한 액… | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197100027/EE) | 유효 |
| 199101334 | 이노엔20%만니톨주사액 | 외부를 반투명의 고밀도폴리에칠렌으로 포장한 무색투명한 수액용플라스틱용기에… | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199101334/EE) | 유효 |
| 200805048 | 아리돌흡입용캡슐콤비팩(만니톨) | 이 약은 흰색 또는 거의 흰색의 가루가 든 만니톨 흡입캡슐 및 흡입용기로… | 클리니젠코리아(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200805048/EE) | 유효 |
| 197500054 | 중외20%만니톨주 | 폴리프로필렌, 다층필름플라스틱용기에 든 무색투명한 액 | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197500054/EE) | 유효 |
| 197100029 | 대한디-만니톨주사액(15%) | 이 약은 무색투명한 유리 또는 플라스틱 용기에 단맛을 가진 무색투명한 액… | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197100029/EE) | 유효 |

위 표는 허가 10건 중 5건입니다.

<!-- licenses:end -->

허가증은 총 10건이며, 위에는 5건만 나열했습니다.

<!-- review:begin kr-lf-20261225-mannitol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Mannitol의 자료에는 허가 10건이 있고, 그중 10건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M204408]D-만니톨 | 4 |
| 주성분 (MFDS 원문) | [M099736]디-만니톨 | 2 |
| 주성분 (MFDS 원문) | [M228276]디만니톨 | 2 |
| 주성분 (MFDS 원문) | [M040300]디소르비톨\|[M228276]디만니톨 | 1 |
| 주성분 (MFDS 원문) | [M089841]염산히스티딘\|[M089842]2-케토글루타르산수소칼륨\|[M051111]염화마그네슘\|[M050400]만니톨\|[M040426]염화나트륨\|[M040438]염화칼륨\|[M083887]트립프토판\|[M051997]히스티딘\|[M040439]염화칼슘 | 1 |
| 업체 | 대한약품공업(주) | 3 |
| 업체 | 에이치케이이노엔(주) | 3 |
| 업체 | 제이더블유중외제약(주) | 2 |
| 업체 | 클리니젠코리아(유) | 1 |
| 업체 | (주)제니스팜 | 1 |
| 제형 구성 | 단일제 | 8 |
| 제형 구성 | 복합제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 10건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-mannitol-1 -->

## 안전성 고려사항

- **약물 상호작용**: 조회된 상호작용은 100건입니다. 이 중 확인된 대표 항목은 다음과 같습니다.
  - 주요(Major): Amikacin
  - 중등도(Moderate): Lamivudine, Formoterol, Salbutamol, Amifostine, Benazepril, Captopril, Carbamazepine, Citalopram, Canagliflozin, Dapagliflozin, 조영제(Iothalamic acid, Diatrizoate), 하제(Bisacodyl, Picosulfuric acid, Polyethylene glycol)
  - 경미(Minor): Doxycycline
- 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 질환을 직접 다룬 임상시험이나 문헌이 없고, 연결된 리뷰 1편도 Mannitol의 효과를 뒷받침하지 않습니다. 기전상 이득도 불확실해 근거 수준은 L5입니다.

**진행하려면 필요한 것:**
- 허가 적응증 원문 확인 (식약처 허가사항 문서 파싱)
- 허가사항의 경고 및 금기 정보 확보 (안전성 선별의 선행 조건)
- 작용 기전 데이터 확보 (예: DrugBank)
- 신성 항이뇨 부적절 증후군에서 삼투성 이뇨제의 효과와 안전성(용적 증가, 전해질 이상)을 직접 평가한 연구

### 참고: 다른 예측 신규 적응증 현황

| 순위 | 예측 질환 | TxGNN 점수 | 근거 수준 | 비고 |
|------|---------|-----------|----------|------|
| 2 | 급성 폐성심 | 0.9988 | L5 | 간접 문헌만 있으며 직접 연구가 없어 L5로 판정. 용적 증가로 우심 부하가 악화될 안전성 우려 |
| 3 | 운동유발 악성 고열 | 0.9986 | L5 | 임상시험과 문헌 없음 |
| 4 | 가족성 주기성 마비 | 0.9975 | L5 | 칼륨 무함유 희석액 역할 등 보조적 언급뿐 |
| 5 | 저칼륨성 주기성 마비 | 0.9972 | L5 | 칼륨 정맥투여 시 희석액 관련 보고뿐 |
| 6 | 외안근마비를 동반한 선천성 다핵심 근병증 | 0.9972 | L5 | 임상시험과 문헌 없음 |
| 7 | 손 침범 중등도 다소핵 질환 | 0.9971 | L5 | 임상시험과 문헌 없음 |
| 8 | 신성 요붕증 | 0.9970 | L5 | 삼투성 이뇨로 악화될 우려가 있어 기전상 부적절 |
| 9 | 중심핵 근병증 | 0.9969 | L5 | 임상시험과 문헌 없음 |

위 질환들은 모두 이 질환 자체를 직접 연구한 시험이나 문헌이 없어 L5로 정리했으며, 모두 Hold를 권장합니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 10건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

