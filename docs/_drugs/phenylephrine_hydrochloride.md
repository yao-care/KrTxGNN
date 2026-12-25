---
layout: default
title: Phenylephrine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 740
evidence_level: L5
indication_count: 2
drugbank_id: DB00388
monitor_inn: "Phenylephrine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia"]
last_modified_at: 2026-12-19
description: "Phenylephrine Hydrochloride: 예측 신규 적응증 비강 질환 (nasal cavity disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Phenylephrine Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Phenylephrine Hydrochloride: 비강 질환 (nasal cavity disease)
{: .text-alpha }

## 한 문장 요약

Phenylephrine Hydrochloride는 알파-1 아드레날린 수용체 작용제 계열의 약물입니다.
TxGNN 모델은 **비강 질환(nasal cavity disease)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험은 없고 문헌 5편도 대부분 간접 근거입니다.
따라서 근거 수준은 **L5**(모델 예측 중심)로 판단합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202000234/EE); 이 약은 감기 또는 알레르기성 및 혈관운동성 비염(코염)에 의한 재채기, 콧물, 코막힘, 눈물과 부비동염에 의한 비충혈(코막힘)의 일시적 완화에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706570/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503199/EE); https://nedrug.mfds.go.kr/pbp/c |
| 예측 신규 적응증 | 비강 질환 (nasal cavity disease) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Phenylephrine Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “페닐에프린 염산염은 α-1 아드레날린 수용체 작용제이다.” 영어 원문: "Phenylephrine hydrochloride is an α-1 adrenergic receptor agonist." ([DailyMed: phenylephrine hydrochloride prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb7af81-62ec-4ae7-8055-89453f7a161d), 버전 2023-12-30; 확인일 2026-12-19). 다만 Phenylephrine은 일반적으로 알려진 선택적 알파-1 아드레날린 작용제로, 비강 점막 혈관을 수축시켜 충혈과 부종을 줄이고 출혈을 감소시키는 것으로 이해됩니다. 이는 비강 질환과 생물학적으로 일관된 연결고리입니다.

다만 이 약은 이미 비강 충혈 완화제로 널리 쓰이고, 내시경 부비동 수술에서 혈관수축제로도 사용됩니다. 따라서 높은 예측 점수는 새로운 재창출 기회라기보다 기존 사용 양상을 반영했을 가능성이 있습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [25133491](https://pubmed.ncbi.nlm.nih.gov/25133491/) | 2014 | RCT | PloS one | 만성 비부비동염 환자의 내시경 부비동 수술에서 국소 트라넥삼산의 출혈 및 수술 시야 개선 효과를 평가. Phenylephrine이 연구 대상 중재가 아니어서 간접 근거 |
| [40899890](https://pubmed.ncbi.nlm.nih.gov/40899890/) | 2025 | 실험·임상 평가 | Vestnik otorinolaringologii | 급성 비부비동염에서 phenylephrine 함유 Polydexa 복합 스프레이의 안전성과 효능을 평가. 복합제여서 phenylephrine 단독 효과는 분리 불가 |
| [37970776](https://pubmed.ncbi.nlm.nih.gov/37970776/) | 2023 | Review | Vestnik otorinolaringologii | 비강 및 부비동 염증성 질환의 병태생리 기반 치료 접근법을 개관 |
| [37184554](https://pubmed.ncbi.nlm.nih.gov/37184554/) | 2023 | 관찰·진단 연구 | Vestnik otorinolaringologii | 수술 및 국소 항생제 치료 후 만성 비강 질환의 내시경 소견 평가. Phenylephrine 효능 평가는 아님 |
| [7378007](https://pubmed.ncbi.nlm.nih.gov/7378007/) | 1980 | Case report | Arch Ophthalmol | 누낭비강문합술 전 비강 내 코카인 투여 후 독성 사례. 한 환자는 phenylephrine에도 추가 반응을 보임 |

<!-- review:begin kr-lt-20261225-phenylephrine_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Phenylephrine Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02802683](https://clinicaltrials.gov/study/NCT02802683) | Hemodynamic Impact of Hyperbaric Versus Isobaric for Spinal Anesthesia During Cesarean Delivery | Phase 4 | Completed | 72 | Seoul National University Hospital | 2015-09 – 2016-06 |
| [NCT02969239](https://clinicaltrials.gov/study/NCT02969239) | Norepinephrine and Phenylephrine for Maternal Cardiac Output During Spinal Anesthesia for Elective Cesarean Delivery | Phase 4 | Unknown | 50 | Jeju National University Hospital | 2016-01 – 2017-07 |
| [NCT06677970](https://clinicaltrials.gov/study/NCT06677970) | Outcome in Patients Treated With Endovascular Thrombectomy - optIMAL Blood Pressure Control 2 (OPTIMAL-BP 2) | Phase 3 | Recruiting | 176 | Department of Neurology, Yonsei University College of Medicine | 2024-10-01 – 2029-12-03 |
| [NCT01600235](https://clinicaltrials.gov/study/NCT01600235) | Safety and Efficacy of Therapeutic INduced HYPERTENSION in Acute Non-cardioembolic Ischemic Stroke (SETIN-HYPERTENSION) | Phase 3 | Unknown | 170 | Samsung Medical Center, Sungkyunkwan University School of Medicine | 2012-06 – 2017-12 |
| [NCT06770426](https://clinicaltrials.gov/study/NCT06770426) | CompARing Between CO2 Phenylephrine and Phenylephrine Only Treatment in Patients With proGrEssing Cerebral infarctioN | Phase 3 | Not Yet Recruiting | 40 | Yonsei University Health System, Severance Hospital | 2025-02 – 2027-12 |
| [NCT04839224](https://clinicaltrials.gov/study/NCT04839224) | Comparing Between CO2 and Phenylephrine Treatment in Patients With Progressive Lacunar Infarction (CARBOGEN Study) | Phase 3 | Terminated | 3 | Yonsei University Health System, Severance Hospital | 2021-04-05 – 2024-09-12 |
| [NCT01080625](https://clinicaltrials.gov/study/NCT01080625) | Effect of Epinephrine/ Phenylephrine for Preventing the Postreperfusion Syndrome During Reperfusion in Liver Transplantation | N/A | Completed | 96 | Seoul National University Hospital | 2010-04 – 2011-10 |
| [NCT04214145](https://clinicaltrials.gov/study/NCT04214145) | The Effect of Vasopressors on Cerebral Oxygentaion During Off Pump CABG | N/A | Completed | 90 | Department of Anesthesiology and Pain Medicine, Seoul National University Hospital | 2020-01-07 – 2021-09-03 |
| [NCT02585570](https://clinicaltrials.gov/study/NCT02585570) | Effect of Phenylephrine During Shoulder Arthroscopic Surgery | N/A | Completed | 66 | Haeundae paik hospital, inje university | 2015-10 – 2016-09 |
| [NCT02009007](https://clinicaltrials.gov/study/NCT02009007) | Vasopressors for Cerebral Oxygenation | Phase 1 | Unknown | 50 | Samsung medical center | 2012-12 – 2014-12 |
| [NCT05049278](https://clinicaltrials.gov/study/NCT05049278) | Effects of Vasopressor on the Graft Blood Flow in TRAM | N/A | Completed | 20 | Seoul National University Hospital | 2021-09-24 – 2023-02-23 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 11건이 확인되었고 그중 11건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-phenylephrine_hydrochloride-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 196800036 | 판콜에이내복액 | 미황색의 투명한 액제 | 동화약품(주) | — | 유효 |
| 199702362 | 하나페닐레프린염산염주사1% | 무색투명한 액이 든 갈색바이알 주사액 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199702362/EE) | 유효 |
| 199800766 | 코미시럽 | [색소제품] 딸기향이 있는 담적색의 단맛이 있는 시럽제 [무색소제품] 딸… | 코오롱제약(주) | — | 유효 |
| 199900675 | 코벤시럽 | 딸기향이 있는 담적색의 단맛이 있는 시럽제 | 대우제약(주) | — | 유효 |
| 200100614 | 코미정 | 흰색의 장방형 정제 | 코오롱제약(주) | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

위 표는 단일 성분 허가만 정리한 것이며, 전체 허가 목록의 일부일 수 있습니다.

<!-- review:begin kr-lf-20261225-phenylephrine_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Phenylephrine Hydrochloride의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222724]페닐레프린염산염\|[M223211]클로르페니라민말레산염 | 9 |
| 주성분 (MFDS 원문) | [M222724]페닐레프린염산염 | 4 |
| 주성분 (MFDS 원문) | [M222724]페닐레프린염산염\|[M040657]트로픽아미드 | 2 |
| 주성분 (MFDS 원문) | [M223279]페닐레프린염산염 | 1 |
| 주성분 (MFDS 원문) | [M246661]프라목신염산염\|[M223279]페닐레프린염산염 | 1 |
| 주성분 (MFDS 원문) | [M246661]프라목신염산염\|[M222724]페닐레프린염산염 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 2종 | 2 |
| 업체 | 태극제약(주) | 3 |
| 업체 | 코오롱제약(주) | 2 |
| 업체 | 주식회사큐엘파마 | 1 |
| 업체 | 신일제약(주) | 1 |
| 업체 | (주)퍼슨 | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 복합제 | 15 |
| 제형 구성 | 단일제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-phenylephrine_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
비강 질환을 직접 연구한 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 높은 예측 점수는 이미 알려진 약리와 일치하지만, 새로운 재창출 가치를 입증하는 근거는 아닙니다.

**진행하려면 필요한 것:**
- 비강 질환에서 phenylephrine 단독 효능을 직접 평가한 임상 또는 문헌 근거
- 상세한 작용 기전(MOA) 데이터
- 허가사항(첨부문서)의 경고, 금기 정보 확보 및 안전성 검토
- 기존 비강 충혈 완화 사용과 구분되는 신규 가치가 있는지에 대한 판단

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: phenylephrine hydrochloride prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb7af81-62ec-4ae7-8055-89453f7a161d) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 11건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

