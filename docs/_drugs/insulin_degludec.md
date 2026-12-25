---
layout: default
title: Insulin Degludec
parent: 모델 예측만 (L5)
nav_order: 424
evidence_level: L5
indication_count: 5
monitor_inn: "INSULIN DEGLUDEC"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "focal stiff limb syndrome", "classic stiff person syndrome"]
last_modified_at: 2026-11-24
description: "Insulin Degludec: 예측 신규 적응증 자가면역 난소염 (autoimmune oophoritis) (근거 수준 L5). 기존 적응증: 만 2세 이상의 소아와 청소년 및 성인에서의 당뇨병 치료"
---

# Insulin Degludec
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## 인슐린 데글루덱: 장기 지속형 인슐린 유사체 → 자가면역 난소염 (autoimmune oophoritis)
{: .text-alpha }

## 한 문장 요약

인슐린 데글루덱(Insulin Degludec)은 한국에서 단일 성분 제제로 허가된 인슐린 제제입니다.
TxGNN 모델은 **자가면역 난소염(autoimmune oophoritis)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다. 현재는 모델 예측 단계에 머물러 있습니다.

---

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 만 2세 이상의 소아와 청소년 및 성인에서의 당뇨병 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201401271/EE)) |
| 예측 신규 적응증 | 자가면역 난소염 (autoimmune oophoritis) |
| TxGNN 예측 점수 | 0.9923 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 4건) |
| 허가증 수 | 4건 (유효 3건) |
| 권장 결정 | Hold |

---

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Insulin Degludec 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “TRESIBA를 포함한 인슐린의 주된 작용은 포도당 대사의 조절이다. 인슐린과 그 유사체는 특히 골격근 및 지방에 의한 말초 포도당 흡수를 촉진하고 간의 포도당 생성을 억제함으로써 혈당을 낮춘다.” 영어 원문: "The primary activity of insulin, including TRESIBA, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17), 버전 2024-02-22; 확인일 2026-11-19). 작용 기전은 출처와 함께 위에 인용되어 있습니다 ([DailyMed](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17)).

높은 예측 점수(0.9923)는 컴퓨터 모델의 계산 결과입니다. 제1형 당뇨병과 관련된 자가면역·내분비 질환군(예: 자가면역 다발성 내분비 증후군)이 서로 연결되어 있어 점수가 높게 나왔을 가능성이 있습니다. 그러나 인슐린이 난소의 자가면역 반응을 직접 치료한다고 볼 만한 기전은 알려져 있지 않습니다.

따라서 이 예측은 가설 수준이며, 기전상의 타당성을 뒷받침할 근거가 부족합니다.

---

<!-- review:begin kr-lt-20261225-insulin_degludec-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Insulin Degludec을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01959529](https://clinicaltrials.gov/study/NCT01959529) | A Trial Comparing Cardiovascular Safety of Insulin Degludec Versus Insulin Glargine in Subjects With Type 2 Diabetes at High Risk of Cardiovascular Ev… | Phase 3 | Completed | 7637 | Novo Nordisk Investigational Site | 2013-10-29 – 2016-10-16 |
| [NCT03882970](https://clinicaltrials.gov/study/NCT03882970) | A Study of Tirzepatide (LY3298176) Versus Insulin Degludec in Participants With Type 2 Diabetes | Phase 3 | Completed | 1444 | Bucheon St. Mary's Hospital · Seoul National University Bundang Hospital · Hanyang University Guri Hospital 외 7곳 | 2019-04-01 – 2021-01-04 |
| [NCT03268005](https://clinicaltrials.gov/study/NCT03268005) | Research Study Comparing a New Medicine "Fast-acting Insulin Aspart" to Another Already Available Medicine "NovoRapid"/"NovoLog" in People With Type 2… | Phase 3 | Completed | 1264 | Novo Nordisk Investigational Site | 2017-09-19 – 2019-01-29 |
| [NCT05275400](https://clinicaltrials.gov/study/NCT05275400) | A Study of Insulin Efsitora Alfa (LY3209590) Compared With Insulin Degludec in Participants With Type 2 Diabetes Currently Treated With Basal Insulin | Phase 3 | Completed | 986 | Kangwon National University Hospital · Yonsei University-Wonju Severance Christian Hospital · Korea University Ansan Hospital 외 9곳 | 2022-03-08 – 2024-05-15 |
| [NCT03214380](https://clinicaltrials.gov/study/NCT03214380) | A Study of LY900014 Compared to Insulin Lispro in Participants With Type 2 Diabetes | Phase 3 | Completed | 933 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2017-07-14 – 2019-03-13 |
| [NCT05362058](https://clinicaltrials.gov/study/NCT05362058) | A Study of Insulin Efsitora Alfa (LY3209590) Compared to Degludec in Adults With Type 2 Diabetes Who Are Starting Basal Insulin for the First Time | Phase 3 | Completed | 928 | Kangwon National University Hospital · Hanyang University Guri Hospital · Severance Hospital, Yonsei University Health System | 2022-06-03 – 2024-04-10 |
| [NCT01045707](https://clinicaltrials.gov/study/NCT01045707) | Comparison of NN5401 Versus Insulin Glargine, Both Combined With Metformin Treatment, in Subjects With Type 2 Diabetes | Phase 3 | Completed | 530 | Novo Nordisk Investigational Site | 2010-01 – 2010-10 |
| [NCT04770532](https://clinicaltrials.gov/study/NCT04770532) | A Research Study to Compare Two Types of Insulin, a New Weekly Insulin, Insulin Icodec and an Available Daily Insulin, Insulin Degludec, in People Wit… | Phase 3 | Completed | 526 | The Catholic University of Korea, ST. Vincent's Hospital · Seoul National University Bundang Hospital · Korea University Anam Hospital 외 4곳 | 2021-03-05 – 2022-03-01 |
| [NCT01045447](https://clinicaltrials.gov/study/NCT01045447) | Comparison of NN5401 With Insulin Glargine, Both in Combination With Oral Antidiabetic Drugs, in Subjects With Type 2 Diabetes | Phase 3 | Completed | 465 | Novo Nordisk Investigational Site | 2010-01 – 2010-10 |
| [NCT01059799](https://clinicaltrials.gov/study/NCT01059799) | Comparison of NN1250 Versus Insulin Glargine in Subjects With Type 2 Diabetes | Phase 3 | Completed | 435 | Novo Nordisk Investigational Site | 2010-02-01 – 2010-12-16 |
| [NCT01059812](https://clinicaltrials.gov/study/NCT01059812) | A Pan Asian Trial Comparing Efficacy and Safety of NN5401 and Biphasic Insulin Aspart 30 in Type 2 Diabetes | Phase 3 | Completed | 424 | Novo Nordisk Investigational Site | 2010-02-01 – 2010-12-23 |
| [NCT01365507](https://clinicaltrials.gov/study/NCT01365507) | Efficacy and Safety of Insulin Degludec/Insulin Aspart in Insulin-naïve Subjects With Type 2 Diabetes Using Two Dosing Regimens | Phase 3 | Completed | 276 | Novo Nordisk Investigational Site | 2011-06 – 2012-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 12건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-insulin_degludec-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201401271 | 리조덱플렉스터치주100단위/밀리리터 | 무색 투명한 액이 든 용량 조절이 가능한 펜 모양의 주사기 | 노보노디스크제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201401271/EE) | 유효 |
| 201401272 | 트레시바플렉스터치주 100단위/밀리리터(인슐린데글루덱) | 무색 투명한 액이 든 용량조절이 가능한 펜 모양의 주사제 | 노보노디스크제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201401272/EE) | 유효 |
| 201905977 | 줄토피플렉스터치주 | 무색 또는 거의 무색의 투명한 액이 든 용량 조절이 가능한 펜모양의 프리… | 노보노디스크제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201905977/EE) | 유효 |

위 표는 허가 4건 중 3건입니다.

<!-- licenses:end -->

---

<!-- review:begin kr-lf-20261225-insulin_degludec-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Insulin Degludec의 자료에는 허가 4건이 있고, 그중 3건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M259097]인슐린데글루덱\|[M097114]인슐린아스파트 | 1 |
| 주성분 (MFDS 원문) | [M259097]인슐린데글루덱 | 1 |
| 주성분 (MFDS 원문) | [M259097]인슐린데글루덱\|[M266520]리라글루티드 | 1 |
| 업체 | 노보노디스크제약(주) | 3 |
| 제형 구성 | 복합제 | 2 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-insulin_degludec-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건의 상호작용이 조회되었으며, 대부분 중등도(Moderate)입니다. 주요 항목은 다음과 같습니다.
  - 혈당 영향 가능 약물: 메트포르민, 피오글리타존, 알로글립틴, 알비글루티드
  - 교감신경 작용 약물: 페닐에프린, 슈도에페드린, 에피네프린, 살부타몰, 포르모테롤
  - 베타차단제: 아세부톨롤
  - 호르몬·스테로이드: 하이드로코르티손, 에스트라디올, 레보노르게스트렐, 노르에티스테론
  - 기타: 알코올(에탄올), 하이드로클로로티아지드, 독시사이클린, 알펠리십
  - 국소 코르티코스테로이드(하이드로코르티손 외용, 알클로메타손 외용)는 경미(Minor)한 수준입니다.

그 외 경고 및 금기 정보는 허가사항을 참조하세요.

---

## 결론 및 다음 단계

**결정: Hold**

**사유:**
자가면역 난소염에 대한 임상시험과 문헌이 전혀 없고, 인슐린이 난소 자가면역을 치료할 직접적인 기전도 알려져 있지 않습니다. 높은 TxGNN 점수만으로는 진행을 정당화하기 어렵습니다.

**진행하려면 필요한 것:**
- 자가면역 난소염과 인슐린 데글루덱의 연관성을 다루는 전임상·임상 연구 또는 문헌
- 작용 기전(MOA) 데이터 확보
- 허가 문서 원문에서 경고·금기 등 안전성 정보 확인
- 대상 질환에서 인슐린 투여 경로·용량의 적합성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17) |
| 2026-11-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

