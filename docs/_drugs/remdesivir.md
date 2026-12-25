---
layout: default
title: Remdesivir
parent: 모델 예측만 (L5)
nav_order: 649
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Remdesivir: 예측 신규 적응증 다중 내분비 종양증 (Multiple Endocrine Neoplasia) (근거 수준 L5). 기존 적응증: 1) PCR 검사 등을 통해 확진된, 다음 중 어느 하나 이상에 해당하는 입원한 성인 및 소아(생후 28일…"
monitor_inn: "Remdesivir"
predicted_indications: ["multiple endocrine neoplasia", "HIV infectious disease", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "homozygous familial hypercholesterolemia"]
---

# Remdesivir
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

## Remdesivir: 바이러스 감염증에서 다중 내분비 종양증으로
{: .text-alpha }

## 한 문장 요약

Remdesivir는 바이러스 RNA 중합효소를 억제하는 뉴클레오티드 유사체 항바이러스제로, 한국 허가 자료의 제품은 베클루리주(정맥주사제)입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조).
TxGNN 모델은 **다중 내분비 종양증(Multiple Endocrine Neoplasia)**에 효과가 있을 수 있다고 예측하지만, 이를 지지하는 **임상시험은 0건, 문헌도 0편**입니다.
따라서 이 예측은 모델 계산 결과일 뿐이며 생물학적 근거가 확인되지 않습니다.

<!-- review:begin kr-lic-20261201s-remdesivir-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Remdesivir는 바이러스 RNA 중합효소를 억제하는 뉴클레오티드 유사체 항바이러스제로, 한국에서는 베클루리주(정맥주사제)로 허가되어 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-remdesivir-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1) PCR 검사 등을 통해 확진된, 다음 중 어느 하나 이상에 해당하는 입원한 성인 및 소아(생후 28일 이상이고체중 3 kg 이상) 코로나바이러스감염증-19 환자의 치료: ‧ 폐렴 ‧ 실내공기(room air)에서 산소포화도(SpO2) 94% 이하인 환자 ‧ 보조산소 치료가 필요한… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202005381/EE)) |
| 예측 신규 적응증 | 다중 내분비 종양증 (Multiple Endocrine Neoplasia) |
| TxGNN 예측 점수 | 0.9950 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Remdesivir 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “렘데시비르는 중증급성호흡기증후군 코로나바이러스 2(SARS-CoV-2)에 대해 활성을 갖는 항바이러스제이다. […] 렘데시비르는 바이러스 복제에 필수적인 SARS-CoV-2 RNA 의존성 RNA 중합효소(RdRp)의 억제제이다. 렘데시비르는 세포 내로 분포되는 아데노신 뉴클레오티드 전구약물로, 세포 내에서 세포 유형에 따라 카르복시에스테라제 1 및/또는 카텝신 A에 의해 뉴클레오시드 일인산 중간체로 대사된다.” 영어 원문: "Remdesivir is an antiviral drug with activity against severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2). […] Remdesivir is an inhibitor of the SARS-CoV-2 RNA-dependent RNA polymerase (RdRp), which is essential for viral replication. Remdesivir is an adenosine nucleotide prodrug that distributes into cells where it is metabolized to a nucleoside monophosphate intermediate by carboxyesterase 1 and/or cathepsin A, depending upon the cell type." ([DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca), 버전 2026-07-29; 확인일 2026-11-19). 알려진 정보에 따르면, Remdesivir는 바이러스 RNA 의존성 RNA 중합효소(RdRp)를 억제하는 뉴클레오티드 유사체 전구약물입니다.

다중 내분비 종양증은 MEN1, RET 변이 등으로 발생하는 유전성 종양 증후군입니다. 항바이러스 기전은 이 질환의 병태생리와 연결되는 고리가 없으며, 높은 예측 점수는 계산상의 결과일 뿐 생물학적 타당성이 뒷받침되지 않습니다.

### 참고: 다른 예측 적응증

| 순위 | 예측 질환 | 점수 | 근거 수준 | 평가 |
|------|---------|------|---------|------|
| 2 | HIV 감염증 | 0.9932 | L4 | 관련 시험(NCT04385719)은 약동학 연구로, HIV에서의 효능 근거는 없습니다. 문헌은 대부분 COVID-19 관련입니다. |
| 3 | 원숭이 면역결핍 바이러스 감염 | 0.9907 | L5 | 시험·문헌 근거 없음 |
| 4 | 고양이 후천성 면역결핍 증후군 | 0.9907 | L5 | 수의학 질환으로 인체 적용과 무관 |

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-remdesivir-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Remdesivir을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04292899](https://clinicaltrials.gov/study/NCT04292899) | Study to Evaluate the Safety and Antiviral Activity of Remdesivir (GS-5734™) in Participants With Severe Coronavirus Disease (COVID-19) | Phase 3 | Completed | 4891 | Kyungpook National University Hospital · Seoul Medical Center · National Medical Center | 2020-03-06 – 2020-06-30 |
| [NCT04292730](https://clinicaltrials.gov/study/NCT04292730) | Study to Evaluate the Safety and Antiviral Activity of Remdesivir (GS-5734™) in Participants With Moderate Coronavirus Disease (COVID-19) Compared to… | Phase 3 | Completed | 1113 | Kyungpook National University Hospital · Seoul Medical Center · National Medical Center | 2020-03-15 – 2020-06-26 |
| [NCT04280705](https://clinicaltrials.gov/study/NCT04280705) | Adaptive COVID-19 Treatment Trial (ACTT) | Phase 3 | Completed | 1062 | Seoul National University Bundang Hospital - Division of Infectious Diseases · Seoul National University Hospital | 2020-02-21 – 2020-05-21 |
| [NCT04401579](https://clinicaltrials.gov/study/NCT04401579) | Adaptive COVID-19 Treatment Trial 2 (ACTT-2) | Phase 3 | Completed | 1033 | Seoul National University Bundang Hospital - Division of Infectious Diseases · Seoul National University Hospital | 2020-05-08 – 2020-07-31 |
| [NCT04640168](https://clinicaltrials.gov/study/NCT04640168) | Adaptive COVID-19 Treatment Trial 4 (ACTT-4) | Phase 3 | Completed | 1010 | Seoul National University Bundang Hospital - Division of Infectious Diseases · Seoul National University Hospital | 2020-12-02 – 2021-06-18 |
| [NCT04492475](https://clinicaltrials.gov/study/NCT04492475) | Adaptive COVID-19 Treatment Trial 3 (ACTT-3) | Phase 3 | Completed | 969 | Seoul National University Bundang Hospital - Division of Infectious Diseases · Seoul National University Hospital | 2020-08-05 – 2020-12-21 |
| [NCT04713176](https://clinicaltrials.gov/study/NCT04713176) | Efficacy and Safety of DWJ1248 With Remdesivir in Severe COVID-19 Patients | Phase 3 | Terminated | 240 | National Medical Center | 2021-02-02 – 2022-12-09 |
| [NCT07013474](https://clinicaltrials.gov/study/NCT07013474) | A Study to Learn About the Study Medicine Ibuzatrelvir in Adults With COVID-19 Who Are Severely Immunocompromised | Phase 3 | Active Not Recruiting | 50 | Gachon University Gil Medical Center · Chonnam National University Hospital · The Catholic University of Korea, Eunpyeong St. Mary's Hospital 외 1곳 | 2025-07-14 – 2028-02-05 |
| [NCT04583969](https://clinicaltrials.gov/study/NCT04583969) | ACTIV-5 / Big Effect Trial (BET-B) for the Treatment of COVID-19 | Phase 2 | Completed | 527 | Seoul National University Bundang Hospital - Division of Infectious Diseases · Seoul National University Hospital | 2020-10-23 – 2022-04-22 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 9건이 확인되었고 그중 9건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-remdesivir-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202005381 | 베클루리주정맥주사용동결건조분말(렘데시비르) | 흰색 내지 미백색 내지 황색의 동결건조분말이 투명한 유리바이알에 든 주사… | 길리어드사이언스코리아(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202005381/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-remdesivir-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Remdesivir의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M279177]렘데시비르 | 1 |
| 업체 | 길리어드사이언스코리아(유) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-remdesivir-1 -->

## 안전성 고려사항

- **약물 상호작용**: 이 보고서용으로 수집된 데이터에서 100건의 상호작용이 확인되었으며, 목록에 제시된 20건은 모두 '중등도'입니다. 주요 항목은 다음과 같습니다.
  - 항생제: Doxycycline, Minocycline, Tetracycline, Clarithromycin, Levofloxacin, Vancomycin, Kanamycin, Neomycin
  - 항진균제: Amphotericin B (일반 및 지질 복합체)
  - 당뇨병 치료제: Acarbose, Pioglitazone
  - 기타: Bupropion, Mesalazine, Balsalazide, Olsalazine, Chenodeoxycholic acid, Oxandrolone, Oxymetholone, Naltrexone

허가사항의 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
다중 내분비 종양증에 대해 임상시험과 문헌 근거가 전혀 없고(L5), 항바이러스 기전과의 생물학적 연결고리도 없습니다. 높은 TxGNN 점수만으로는 개발을 진행할 근거가 되지 않습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증 본문) 확보 및 분석 (현재 안전성 선별 진행 불가)
- 상세한 약물 작용 기전(MOA) 데이터
- 다중 내분비 종양증과 관련된 전임상 또는 기전 연구 근거
- 추후 검토 대상으로는 HIV 감염증 및 CMV 감염이 있으나, 현재까지 직접적인 효능 근거는 없습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca) |
| 2026-12-01 | „허가되어 있음“ → 허가 자료의 제품 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 9건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

