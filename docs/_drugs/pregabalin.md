---
layout: default
title: Pregabalin
parent: 모델 예측만 (L5)
nav_order: 626
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-25
description: "Pregabalin: 예측 신규 적응증 건염 (Tendinitis) (근거 수준 L5). 기존 적응증: 1. 성인에서 말초와 중추 신경병증성 통증의 치료 2. 간질 성인에서 이차적 전신증상을 동반하거나 동반하지…"
monitor_inn: "PREGABALIN"
predicted_indications: ["tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa", "inclusion body myositis", "migraine disorder", "migraine with brainstem aura"]
---

# Pregabalin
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

## Pregabalin: 신경병증성 통증 등에서 건염(Tendinitis)으로
{: .text-alpha }

## 한 문장 요약

Pregabalin은 신경병증성 통증 등에 사용되는 약물입니다. 다만 이번에 정리한 데이터에는 허가 적응증 원문이 링크로만 들어 있어, 이 표현은 일반적으로 알려진 적응증을 기준으로 한 것이며 허가사항에서 확인이 필요합니다.
TxGNN 모델은 **건염(Tendinitis)**에 효과가 있을 수 있다고 예측합니다(예측 점수 0.9971).
그러나 건염 자체를 직접 다룬 **임상시험은 0건**이고, 문헌 6편도 대부분 수술 후 진통이나 무관한 주제여서 **직접적인 근거는 없습니다**.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 성인에서 말초와 중추 신경병증성 통증의 치료 2. 간질 성인에서 이차적 전신증상을 동반하거나 동반하지 않은 부분발작의 보조제 3. 섬유근육통의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201603622/EE)) |
| 예측 신규 적응증 | 건염 (Tendinitis) |
| TxGNN 예측 점수 | 0.9971 |
| 근거 수준 | L5 (모델 예측 중심, 건염에 대한 직접 연구 없음) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

Pregabalin은 전압 의존성 칼슘 채널의 alpha2-delta 소단위에 결합합니다. 이로써 興奮성 신경전달물질의 방출을 줄이고, 신경병증성 통증과 일부 침해수용성 통증 성분을 완화할 수 있습니다. 현재 상세한 작용 기전(MOA) 데이터는 별도로 확보되지 않았으며, 위 설명은 일반적으로 알려진 기전입니다.

건염은 힘줄의 염증과 퇴행에 따른 통증 질환입니다. Pregabalin이 통증 신호 전달을 줄여 증상을 완화할 가능성은 있습니다. 그러나 힘줄 자체의 병태를 개선하는 질환 조절 기전은 확립되어 있지 않습니다.

현재 문헌은 관절경 회전근개 봉합술 후 진통 같은 수술 후 통증이나 신경병증성 통증을 다룹니다. 건염 자체에 대한 연구는 아닙니다. 따라서 높은 예측 점수는 계산상 유사성에 기반한 가설로 보는 것이 적절합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [34052386](https://pubmed.ncbi.nlm.nih.gov/34052386/) | 2022 | RCT | Arthroscopy | 관절경 회전근개 봉합술 후 경구 pregabalin의 진통 효과를 interscalene 신경차단술과 비교한 연구. 건염 자체가 아니라 수술 후 통증을 평가함 |
| [32839073](https://pubmed.ncbi.nlm.nih.gov/32839073/) | 2021 | 후향적 코호트 | J Orthop Sci | 관절경 회전근개 봉합술 후 pregabalin의 진통 및 아편유사제 절감 효과 평가. 건염 직접 근거는 아님 |
| [40818536](https://pubmed.ncbi.nlm.nih.gov/40818536/) | 2025 | 사설 | Arthroscopy | 이상근 증후군의 진단과 치료에 관한 논평. pregabalin 효능 근거는 아님 |
| [37051935](https://pubmed.ncbi.nlm.nih.gov/37051935/) | 2023 | 증례 보고 | Pain Pract | 마라톤 후 햄스트링 건염과 연관된 후대퇴피부신경 포착 1례. pregabalin 효능 근거는 아님 |
| [41017607](https://pubmed.ncbi.nlm.nih.gov/41017607/) | 2025 | 증례/리뷰 | Praxis | 시프로플록사신 복용 후 불릿 장애(건병증 포함) 1례. 건염의 원인(약물 부작용)에 관한 보고 |
| [39703364](https://pubmed.ncbi.nlm.nih.gov/39703364/) | 2024 | 전임상(동물) | Adv Pharmacol Pharm Sci | 식물 추출물이 쥐의 빈크리스틴 유발 말초신경병증을 완화한 연구. pregabalin 및 건염과 직접 관련 없음 |

<!-- review:begin kr-lt-20261225-pregabalin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Pregabalin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00156078](https://clinicaltrials.gov/study/NCT00156078) | A Study To Evaluate Pregabalin In Patients With Painful Diabetic Peripheral Neuropathy (DPN) | Phase 4 | Completed | 450 | Pfizer Investigational Site | 2005-01 – 2007-05 |
| [NCT00313820](https://clinicaltrials.gov/study/NCT00313820) | Efficacy Of Pregabalin In Subjects With Post-Stroke Central Neuropathic Pain | Phase 4 | Completed | 220 | Pfizer Investigational Site | 2006-08 – 2008-09 |
| [NCT07990515](https://clinicaltrials.gov/study/NCT07990515) | Preoperative Pregabalin Strategies for Pain Control After Arthroscopic Rotator Cuff Repair | Phase 4 | Not Yet Recruiting | 198 | Korea University Anam Hospital | 2027-02-01 – 2029-01-31 |
| [NCT00351611](https://clinicaltrials.gov/study/NCT00351611) | Vision Testing in Patients With Partial Seizures Receiving Either Lyrica or Placebo | Phase 4 | Completed | 187 | Keimyung University Dongsan Hospital · Seoul National University Hospital · Yonsei University Health System Severance Hospital 외 2곳 | 2006-07-26 – 2020-02-04 |
| [NCT01888536](https://clinicaltrials.gov/study/NCT01888536) | A Study to Evaluate Efficacy of 『Opast Tablet』for Neurologic Claudication in Patients With Lumbar Spinal Stenosis | Phase 4 | Completed | 182 | Hallym University Sacred Heart Hospital · Hanyang University Guri Hospital · Seoul National University Bundang Hospital 외 4곳 | 2013-02 – 2014-02 |
| [NCT00381095](https://clinicaltrials.gov/study/NCT00381095) | A Study To Evaluate Pregabalin In The Treatment Of Moderate To Severe Chronic Bone Pain Related To Metastatic Cancer | Phase 4 | Terminated | 152 | Pfizer Investigational Site | 2006-12 – 2010-10 |
| [NCT04846673](https://clinicaltrials.gov/study/NCT04846673) | Pregabalin and Alpha-lipoic Acid Combination Versus Each Monotherapy in Patients With Diabetic Peripheral Neuropathy | Phase 4 | Completed | 151 | Pusan National University Hospital · Chosun University Hospital, School of Medicine, Chosun University · Dongtan Sacred Heart Hospital, Hallym University College of Medicine 외 11곳 | 2021-05-14 – 2022-11-30 |
| [NCT03512574](https://clinicaltrials.gov/study/NCT03512574) | Combination Effects of Pregabalin and Dexmedetomidine on Postoperative Pain | Phase 4 | Completed | 150 | WonwangUH | 2018-01-02 – 2018-03-30 |
| [NCT05624853](https://clinicaltrials.gov/study/NCT05624853) | A Randomized, Active-controlled, Parallel, Open-label, Multicenter, Phase 4 Study to Compare the Efficacy and Safety of Pregabalin Sustained Release T… | Phase 4 | Completed | 130 | Dankook University Hospital · Catholic University of Korea's Bucheon St. Mary's Hospital · Chungbuk National University Hospital 외 5곳 | 2020-05-12 – 2022-12-20 |
| [NCT00905580](https://clinicaltrials.gov/study/NCT00905580) | Perioperative Administration of Pregabalin for Pain After Robot-assisted Endoscopic Thyroidectomy | Phase 4 | Completed | 99 | Department of Anesthesiology and Pain Medicine and Anesthesia and Pain Research Institute, Yonsei University College of Medicine | 2009-05 – 2009-09 |
| [NCT00938548](https://clinicaltrials.gov/study/NCT00938548) | Perioperative Administration of Pregabalin for Pain After Mastectomy | Phase 4 | Completed | 70 | Department of Anesthesiology and Pain Medicine and Anesthesia | 2009-06 – 2010-01 |
| [NCT00380874](https://clinicaltrials.gov/study/NCT00380874) | Prevention And Treatment Of Chemotherapy-Induced Peripheral Neuropathy In Subjects With Advanced Colorectal Cancer | Phase 4 | Terminated | 64 | Pfizer Investigational Site | 2007-01 – 2008-03 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 48건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-pregabalin-1 -->

## 한국 시판 정보

허가 적응증은 각 허가번호의 허가사항 링크로만 제공되어 있어 텍스트로 요약하지 못했습니다. 주요 5건입니다(허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261125c-pregabalin-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “전체 20건 중 주요 5건입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-pregabalin-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200511057 | 리리카캡슐75밀리그램(프레가발린) | 흰색 또는 연한 노란색을 띄는 흰색의 분말이 든 상부 적갈색, 하부 흰색… | 비아트리스코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200511057/EE) | 유효 |
| 201800928 | 리리카캡슐25밀리그램(프레가발린) | 흰색 또는 연한 노란색의 가루가 든 상부 흰색, 하부 흰색의 경질 캡슐제 | 비아트리스코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201800928/EE) | 유효 |
| 201802990 | 리리카CR서방정165밀리그램(프레가발린) | 연한 주황색의 아몬드형인 필름코팅 서방정 | 비아트리스코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201802990/EE) | 유효 |
| 201502555 | 카발린캡슐150밀리그램(프레가발린) | 흰색 또는 회백색의 분말이 든 상하부 흰색의 경질캡슐제 | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502555/EE) | 유효 |
| 202401341 | 제이가바CR서방정75밀리그램(프레가발린) | 이 약은 흰색 내지 미황색 장방형의 필름코팅된 서방성 삼층정제이다. | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401341/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-pregabalin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pregabalin의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M102323]프레가발린 | 20 |
| 업체 | 비아트리스코리아(주) | 3 |
| 업체 | 하나제약(주) | 2 |
| 업체 | (주)넥스팜코리아 | 1 |
| 업체 | 에이치케이이노엔(주) | 1 |
| 업체 | 이연제약(주) | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pregabalin-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

- **약물 상호작용**: 확인된 상호작용은 총 100건입니다. 조회된 항목 중 **중대(Major)** 등급은 다음과 같습니다.
  - Morphine
  - Morphine(리포좀)

  이외 **중등도(Moderate)** 등급 약물은 다음과 같습니다.
  - Pioglitazone
  - Rosiglitazone
  - Troglitazone
  - Difenoxin
  - Diphenoxylate
  - Dronabinol
  - Nabilone
  - Metoclopramide
  - Opium
  - Sibutramine
- **지식 그래프 기반 금기 질환** (허가 문구가 아닌 TxGNN 지식 그래프 상의 약물-질환 금기 관계입니다): 불안장애, 신경증, 기분부전장애, 혈소판감소증, 혈관부종(후천성, 유전성 등), 근병증, 근육 질환, 횡문근융해증, 가족성 주기성 마비, 결절성 근막염, 신기능 장애, 방실차단

## 결론 및 다음 단계

**결정: Hold**

**사유:**
건염에 대한 임상시험이 없고, 문헌도 수술 후 진통 등 간접 근거에 그칩니다. 힘줄 병태에 작용한다는 기전 근거도 없어, 현재는 모델 예측 수준에 머뭅니다.

**진행하려면 필요한 것:**
- 건염 또는 건병증 환자를 대상으로 한 무작위 대조 임상시험 또는 관찰 연구
- 허가사항(경고, 금기, 적응증 원문) 확인과 안전성 검토
- 상세 작용 기전 자료와 힘줄 병태와의 연관성 분석
- 투여 경로와 제형 적합성 검토

**참고:** 같은 약물의 다른 예측 적응증인 편두통(migraine disorder)은 소아 대상 소규모 RCT와 네트워크 메타분석 등 상대적으로 더 많은 근거가 있습니다. 다만 성인 대상 근거는 아직 불충분하므로, 우선순위를 재검토할 때 함께 고려할 만합니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-25 | 허가 건수: “전체 20건 중 주요 5건입니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

