---
layout: default
title: Apixaban
parent: 모델 예측만 (L5)
nav_order: 78
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-25
monitor_inn: "Apixaban"
predicted_indications: ["migraine disorder"]
description: "Apixaban: 예측 신규 적응증 편두통 (migraine disorder) (근거 수준 L5). 기존 적응증: 1. 고관절 또는 슬관절 치환술을 받은 성인 환자에서 정맥혈전색전증의 예방 2. 비판막성 심방세동 환자에서…"
---

# Apixaban
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## Apixaban: 편두통 (migraine disorder)
{: .text-alpha }

## 한 문장 요약

Apixaban은 경구 인자 Xa 억제 항응고제 계열의 약물입니다. TxGNN 모델은 **편두통(migraine disorder)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 근거는 확인되지 않아 근거 수준은 **L5**입니다. 이 방향을 지지하는 연구는 없으며, 오히려 apixaban 복용 중 전조 편두통이 악화되었거나 호전되지 않았다는 증례 보고 2건이 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 고관절 또는 슬관절 치환술을 받은 성인 환자에서 정맥혈전색전증의 예방 2. 비판막성 심방세동 환자에서 뇌졸중 및 전신 색전증의 위험 감소 3. 심재성 정맥혈전증 및 폐색전증의 치료 4. 심재성 정맥혈전증 및 폐색전증의 재발 위험 감소 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202400817/EE)) |
| 예측 신규 적응증 | 편두통 (migraine disorder) |
| TxGNN 예측 점수 | 0.9902 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 18건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Apixaban 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “아픽사반은 FXa의 선택적 저해제이다. 아픽사반은 항혈전 활성을 위해 안티트롬빈 III를 필요로 하지 않는다. 아픽사반은 유리 FXa 및 혈전 결합 FXa와 프로트롬비나아제 활성을 저해한다. 아픽사반은 혈소판 응집에 직접적인 영향은 없으나, 트롬빈에 의해 유도되는 혈소판 응집을 간접적으로 억제한다.” 영어 원문: "Apixaban is a selective inhibitor of FXa. It does not require antithrombin III for antithrombotic activity. Apixaban inhibits free and clot-bound FXa, and prothrombinase activity. Apixaban has no direct effect on platelet aggregation, but indirectly inhibits platelet aggregation induced by thrombin." ([DailyMed: Eliquis (apixaban) prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41a133ef-e461-48ad-8221-b735bdd0ec25), 버전 2026-09-24; 확인일 2026-11-19). Apixaban은 혈액응고 인자 Xa를 억제하는 항응고제 계열로 알려져 있으나, 인자 Xa 억제와 편두통 예방을 연결하는 확립된 기전은 없습니다.

가설로는 전조 편두통에 혈전색전증 또는 역설색전(난원공 개존, 항인지질항체 등)이 관여할 가능성이 제기됩니다. 그러나 이는 추측 수준입니다. 관련 증례 보고도 서로 상반됩니다. 한 건은 apixaban 시작 후 악화를, 다른 한 건은 와파린에서는 호전되었으나 apixaban에서는 호전되지 않았음을 보고했습니다.

## 임상시험 근거

편두통을 직접 연구한 임상시험은 확인되지 않았습니다. 아래 시험은 뇌졸중 재발 예방 연구로, 편두통에 대한 직접 근거로 볼 수 없습니다.

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00562289](https://clinicaltrials.gov/study/NCT00562289) | Phase 3 | 완료 | 664 | 난원공 개존 폐쇄술 vs 항응고제 또는 항혈소판제의 뇌졸중 재발 예방 비교. 편두통이 연구 대상이 아니며 apixaban이 특정 중재도 아님 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [33402037](https://pubmed.ncbi.nlm.nih.gov/33402037/) | 2021 | 후향적 연구 | Lupus | 항인지질항체 양성 난치성 편두통 환자 75명에서 항혈전 치료 반응을 분석한 소규모 연구. apixaban에 특화되지 않음 |
| [37582651](https://pubmed.ncbi.nlm.nih.gov/37582651/) | 2023 | 증례 보고 | The Neurologist | apixaban 시작 후 전조 편두통이 악화된 사례와 문헌 고찰 |
| [28960288](https://pubmed.ncbi.nlm.nih.gov/28960288/) | 2017 | 증례 보고 | Headache | 와파린 복용 중 12년간 관해였던 전조 편두통이 apixaban 전환 3주 내 재발, 와파린 재개 후 다시 호전 |

<!-- review:begin kr-lt-20261225-apixaban-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Apixaban을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02415400](https://clinicaltrials.gov/study/NCT02415400) | A Study of Apixaban in Patients With Atrial Fibrillation, Not Caused by a Heart Valve Problem, Who Are at Risk for Thrombosis (Blood Clots) Due to Hav… | Phase 4 | Completed | 4614 | Local Institution | 2015-06-04 – 2018-11-10 |
| [NCT07753200](https://clinicaltrials.gov/study/NCT07753200) | Net Clinical Benefit of Edoxaban Versus Apixaban in Patients With Atrial Fibrillation and Coronary Artery Disease | Phase 4 | Recruiting | 3000 | Samsung Medical Center | 2026-07-20 – 2031-12-31 |
| [NCT07852637](https://clinicaltrials.gov/study/NCT07852637) | Edoxaban Versus Apixaban in Cancer-Associated Venous Thromboembolism | Phase 4 | Not Yet Recruiting | 2300 | National Cancer Center · Dong-A University Hospital · Inje University Ilsan Paik Hospital 외 9곳 | 2026-11-01 – 2030-12-31 |
| [NCT02100228](https://clinicaltrials.gov/study/NCT02100228) | Study Of The Blood Thinner, Apixaban, For Patients Who Have An Abnormal Heart Rhythm (Atrial Fibrillation) And Expected To Have Treatment To Put Them… | Phase 4 | Completed | 1500 | Korea University Guro Hospital · Dong-A Unversity Hospital · Keimyung University Dongsan Medical Center 외 9곳 | 2014-07-14 – 2017-02-08 |
| [NCT04432220](https://clinicaltrials.gov/study/NCT04432220) | AnticoaguLation ONE Year After Ablation of Atrial Fibrillation in Patients With Atrial Fibrillation (ALONE AF Study) | Phase 4 | Recruiting | 840 | Severance Cardiovascular Hospital Yonsei University | 2020-07-28 – 2028-10 |
| [NCT07237308](https://clinicaltrials.gov/study/NCT07237308) | BEACON-AA: Apixaban With or Without Clopidogrel in Stroke Patients With Atrial Fibrillation and Cerebral Atherosclerosis | Phase 4 | Recruiting | 586 | Dong-A University Hospital · Pusan National University Hospital · Hallym University Chuncheon Sacred Heart Hospital 외 18곳 | 2026-07-14 – 2029-08-31 |
| [NCT00412984](https://clinicaltrials.gov/study/NCT00412984) | Apixaban for the Prevention of Stroke in Subjects With Atrial Fibrillation | Phase 3 | Completed | 20976 | Local Institution | 2006-12-31 – 2011-05-25 |
| [NCT05757869](https://clinicaltrials.gov/study/NCT05757869) | A Study of Milvexian Versus Apixaban in Participants With Atrial Fibrillation | Phase 3 | Active Not Recruiting | 20284 | Hallym University Sacred Heart Hospital · Inje University Busan Paik Hospital · Pusan National University Hospital 외 30곳 | 2023-04-11 – 2026-12-08 |
| [NCT05643573](https://clinicaltrials.gov/study/NCT05643573) | A Study to Learn How Well the Study Treatment Asundexian Works and How Safe it is Compared to Apixaban to Prevent Stroke or Systemic Embolism in Peopl… | Phase 3 | Terminated | 14830 | Pusan National University Hospital · Kyungpook National University Hospital · Yonsei University Wonju Christian Hospital 외 17곳 | 2022-12-05 – 2024-01-31 |
| [NCT00831441](https://clinicaltrials.gov/study/NCT00831441) | Phase III Acute Coronary Syndrome | Phase 3 | Terminated | 7484 | Local Institution | 2009-03 – 2011-03 |
| [NCT00457002](https://clinicaltrials.gov/study/NCT00457002) | Study of Apixaban for the Prevention of Thrombosis-related Events in Patients With Acute Medical Illness | Phase 3 | Completed | 6758 | Local Institution | 2007-06 – 2011-05 |
| [NCT00496769](https://clinicaltrials.gov/study/NCT00496769) | A Phase III Study of Apixaban in Patients With Atrial Fibrillation | Phase 3 | Completed | 6421 | Local Institution | 2007-08-31 – 2017-05-25 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 24건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-apixaban-1 -->

## 한국 시판 정보

한국에서 시판 중이며, 유효 허가와 취소된 허가가 함께 있습니다(허가 건수와 상태는 빠른 개요 참조). 목록은 일부일 수 있습니다. 허가 적응증 텍스트는 본문이 아닌 허가 문서 링크로만 기록되어 있습니다.

<!-- review:begin kr-lic-20261125c-apixaban-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “한국에서 시판 중이며, 유효 허가는 18건, 취소는 2건입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-apixaban-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202400817 | 아피가반정5밀리그램(아픽사반) | 분홍색의 달걀형의 양쪽이 볼록한 필름코팅정 | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202400817/EE) | 유효 |
| 201801005 | 엘리반정2.5밀리그램(아픽사반) | 연한 노란색의 원형 필름코팅정 | 아주약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201801005/EE) | 유효 |
| 201800474 | 엘릭사반정5밀리그램(아픽사반) | 분홍색의 달걀형의 양쪽이 볼록한 필름코팅정 | (주)비보존제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201800474/EE) | 유효 |
| 201801643 | 아픽큐정2.5밀리그램(아픽사반) | 연한 노란색의 원형 필름코팅정 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201801643/EE) | 유효 |
| 201907173 | 아픽스정5밀리그램(아픽사반) | 분홍색의 달걀형의 양쪽이 볼록한 필름코팅정 | (주)휴비스트제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201907173/EE) | 행정(취소) |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-apixaban-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Apixaban의 자료에는 허가 20건이 있고, 그중 18건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M253531]아픽사반 | 18 |
| 업체 | 동국제약(주) | 2 |
| 업체 | (주)비보존제약 | 2 |
| 업체 | 한림제약(주) | 2 |
| 업체 | 아주약품(주) | 1 |
| 업체 | (주)한국파비스제약 | 1 |
| 업체 | 그 밖에 10종 | 10 |
| 제형 구성 | 단일제 | 18 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 18건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-apixaban-1 -->

## 안전성 고려사항

- **약물 상호작용**: 조회된 상호작용은 총 100건이며, 일부 주요 항목은 다음과 같습니다.
  - 주요(Major): Acetylsalicylic acid, Cobicistat, Deferasirox, Ibritumomab tiuxetan, Tositumomab
  - 중등도(Moderate): Aprepitant, Clarithromycin, Clotrimazole, Dexamethasone, Miconazole 등

그 외 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
편두통에 대한 apixaban의 효능을 직접 연구한 임상시험이나 문헌이 없고, 증례 보고는 악화 또는 무반응을 시사합니다. 기전적 근거도 없어 근거 수준은 L5입니다.

**진행하려면 필요한 것:**
- 인자 Xa 억제와 편두통을 연결하는 기전 근거 확보
- 허가사항의 경고 및 금기 정보 확인
- 편두통, 특히 전조 편두통 환자 대상 전향적 연구 근거 확보

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Eliquis (apixaban) prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41a133ef-e461-48ad-8221-b735bdd0ec25) |
| 2026-11-25 | 허가 건수: “한국에서 시판 중이며, 유효 허가는 18건, 취소는 2건입니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 18건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

