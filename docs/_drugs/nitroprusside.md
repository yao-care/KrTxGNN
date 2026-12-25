---
layout: default
title: Nitroprusside
parent: 중등도 근거 (L3-L4)
nav_order: 550
evidence_level: L4
indication_count: 9
last_modified_at: 2026-11-24
description: "Nitroprusside: 예측 신규 적응증 편두통 (migraine disorder) (근거 수준 L4). 기존 적응증: 응급성고혈압(고혈압성 발증), 외과수술시 출혈감소를 위한 마취중 혈압강하(주사제)"
monitor_inn: "nitroprusside"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "alopecia", "congenital hypotrichosis milia", "diffuse alopecia areata", "hypotrichosis simplex of the scalp", "pulmonary hypertension", "benign prostatic hyperplasia (disease)", "kyphoscoliotic heart disease"]
---

# Nitroprusside
{: .fs-9 }

근거 수준: **L4** | 예측 적응증: **9** 건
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

## Nitroprusside: 고혈압성 응급 치료에서 편두통으로
{: .text-alpha }

## 한 문장 요약

Nitroprusside(나이트로프레스주)는 혈관확장제로, 한국 허가 자료의 제품은 주사제입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 원래는 혈압 조절 목적으로 사용되었으며, 정확한 허가 적응증 문구는 이번 데이터에서 확인되지 않았습니다.
TxGNN 모델은 **편두통(migraine disorder)**에 효과가 있을 수 있다고 예측하지만, 임상시험은 **0건**이고 문헌 20편은 대부분 전임상 연구 또는 인체 생리 연구입니다. 특히 이 약은 편두통을 치료하기보다 유발하는 모델에 쓰이는 약물이어서, 근거가 예측을 지지한다고 보기 어렵습니다.

<!-- review:begin kr-lic-20261201s-nitroprusside-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Nitroprusside(나이트로프레스주)는 한국에서 주사제로 허가된 혈관확장제입니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-nitroprusside-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 응급성고혈압(고혈압성 발증), 외과수술시 출혈감소를 위한 마취중 혈압강하(주사제) ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200803322/EE)) |
| 예측 신규 적응증 | 편두통 (migraine disorder) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L4 (전임상·기전 연구 수준) |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Nitroprusside 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “니트로프루시드나트륨은 옥시헤모글로빈과 상호작용하여 메트헤모글로빈, 시안화물 및 산화질소(NO)를 생성한다. 이후 NO는 혈관 평활근에서 구아닐산 고리화효소와 반응하여 cGMP를 생성하며, cGMP는 세포내 칼슘 농도를 감소시켜 혈관 평활근의 이완과 그에 따른 말초 동맥 및 정맥의 확장을 초래한다.” 영어 원문: "Sodium nitroprusside interacts with oxyhemoglobin to produce methemoglobin, cyanide, and nitric oxide (NO). NO then reacts with guanylate cyclase in vascular smooth muscle to produce cGMP that reduces intracellular calcium concentrations resulting in relaxation of vascular smooth muscle and consequent dilatation of peripheral arteries and veins." ([DailyMed: Nipride Rtu (sodium nitroprusside) prescribing information, EXELA PHARMA SCIENCES, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5acf0836-93ff-4064-b888-3f560e8a558d), 버전 2018-07-20; 확인일 2026-11-19). 알려진 정보에 따르면 nitroprusside는 일산화질소(NO) 공여체로, 가용성 구아닐산 고리화효소를 활성화해 cGMP를 높이고 혈관을 확장시킵니다.

NO와 CGRP 신호전달은 모두 편두통 병태생리와 관련이 있습니다. 그러나 NO 공여체는 편두통 유사 발작을 **유발**하는 것으로 알려져 있습니다. 실제로 이번 문헌 중 다수가 nitroprusside를 편두통 동물 모델의 유발 물질로 사용했습니다. 따라서 이 연관성은 치료 근거라기보다 경로 관련성 신호 또는 유발 모델에 가깝습니다. 높은 TxGNN 점수는 NO/cGMP 생물학에서의 네트워크 근접성을 반영했을 가능성이 큽니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [39988876](https://pubmed.ncbi.nlm.nih.gov/39988876/) | 2025 | 전임상(마우스) | Cephalalgia | CBD와 THC 병용이 CGRP, SNP, 피질 확산성 탈분극으로 유발한 편두통 유사 행동을 완화 (SNP는 유발 물질) |
| [38215227](https://pubmed.ncbi.nlm.nih.gov/38215227/) | 2024 | 전임상(마우스) | Cephalalgia | CGRP 수용체 길항이 편두통 모델의 멀미 지표를 감소 |
| [36697259](https://pubmed.ncbi.nlm.nih.gov/36697259/) | 2023 | 전임상 | J Neurosci | NO 공여체 유발 편두통 모델에서 퍼옥시나이트라이트가 행동 반응과 삼차신경 흥분성에 기여 |
| [36299248](https://pubmed.ncbi.nlm.nih.gov/36299248/) | 2023 | 전임상(마우스) | Brain | MNK1/2가 편두통 모델의 안와 주위 과민과 통각과민 프라이밍에 기여 |
| [21122149](https://pubmed.ncbi.nlm.nih.gov/21122149/) | 2010 | 횡단 연구(인체) | BMC Neurol | 편두통 환자의 내피 기능 평가 (치료 효과 아님) |
| [19528518](https://pubmed.ncbi.nlm.nih.gov/19528518/) | 2009 | 인체 생리 연구 | Neurology | 편두통 환자에서 혈관 평활근 세포 기능 이상 |
| [18384419](https://pubmed.ncbi.nlm.nih.gov/18384419/) | 2008 | 인체 생리 비교 | Cephalalgia | 편두통 환자와 대조군의 말초 미세순환에서 CGRP·NO 반응 비교 |
| [16396667](https://pubmed.ncbi.nlm.nih.gov/16396667/) | 2006 | 인체 생리 연구 | Cephalalgia | 편두통 환자 10명과 대조군의 NO·CGRP에 대한 전완 혈관 반응 비교 |
| [11921057](https://pubmed.ncbi.nlm.nih.gov/11921057/) | 2002 | 기전 연구 | Ann Neurol | NO 공여체가 iNOS 발현을 증가시키며 NF-κB가 편두통 치료 표적이 될 가능성 |
| [6745825](https://pubmed.ncbi.nlm.nih.gov/6745825/) | 1984 | 임상 보고 | Fortschr Med | 편두통에 쓰는 에르고타민 중독의 혈관 연축을 nitroprusside로 치료 (편두통 자체 치료 아님) |

위 10편 외에 전임상 연구와 주제와 거리가 있는 연구도 포함되어 있습니다. 가장 큰 한계는 nitroprusside가 편두통을 치료한다는 직접 근거가 없다는 점입니다.

<!-- review:begin kr-lt-20261225-nitroprusside-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Nitroprusside을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02001298](https://clinicaltrials.gov/study/NCT02001298) | Remifentanil and Nitroprusside for Controlled Hypotension | N/A | Completed | 30 | Jeju National University Hospital | 2012-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-nitroprusside-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200803322 | 나이트로프레스주(니트로푸루시드나트륨) | 갈색 바이알에 들어있는 주홍색의 투명한 액 | 한국화이자제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200803322/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-nitroprusside-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Nitroprusside의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M234430]니트로 푸루시드 나트륨 | 1 |
| 업체 | 한국화이자제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-nitroprusside-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 58건이 확인되었으며, 표시된 항목은 모두 중등도입니다. 주요 항목은 다음과 같습니다.
  - 코르티코스테로이드: hydrocortisone, prednisolone, prednisone, dexamethasone, betamethasone, triamcinolone, budesonide
  - SGLT2 억제제: canagliflozin, dapagliflozin, empagliflozin, ertugliflozin
  - 기타: bupropion, morphine, opium, dronabinol, nabilone, promethazine, amifostine, sapropterin, iodide I-123

경고와 금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요. 문헌에서는 전신 저혈압과 시안화물 독성 위험이 이 약의 사용을 제한하는 요인으로 언급됩니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
편두통에 대한 임상시험이 없고, 문헌은 전임상 및 인체 생리 연구 위주입니다. 또한 nitroprusside는 편두통 유발 물질로 알려져 있어 치료 가설과 방향이 반대입니다.

**참고: 다른 예측 적응증**
- **폐고혈압**(근거 수준 L3): 혈관확장 기전이 직접 관련되며, 주술기 흡입 혈관확장제 비교 연구 등이 있습니다. 다만 소규모·주술기 연구 위주이고 전신 저혈압과 시안화물 독성 한계가 있어 후속 연구 질문 수준입니다.
- **편두통 관련 질환**(뇌줄기 조짐 편두통, 편두통 감수성): L4, Hold.
- **양성 전립선 비대증**(L4, Hold), **탈모 관련 질환과 후만측만성 심장질환**(L5, Hold): 직접 근거가 없습니다.

**진행하려면 필요한 것:**
- 허가 적응증 원문과 경고·금기 등 허가사항 확보 (현재 안전성 선별 불가)
- 상세한 약물 작용 기전(MOA) 데이터 보완
- 편두통에서 치료 효과를 시사하는 인체 데이터 (현재는 유발 모델 근거만 있음)
- 신규 적응증 우선순위를 폐고혈압으로 재검토하고, 흡입 투여 등 투여 경로 타당성과 안전성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Nipride Rtu (sodium nitroprusside) prescribing information, EXELA PHARMA SCIENCES, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5acf0836-93ff-4064-b888-3f560e8a558d) |
| 2026-12-01 | „주사제로 허가된“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

