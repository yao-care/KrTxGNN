---
layout: default
title: Etoposide
parent: 모델 예측만 (L5)
nav_order: 329
evidence_level: L5
indication_count: 10
monitor_inn: "Etoposide"
predicted_indications: ["well-differentiated fetal adenocarcinoma of the lung", "primary pulmonary lymphoma", "pulmonary blastoma", "Ewing sarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "rhabdomyosarcoma (disease)", "embryonal extrahepatic bile duct rhabdomyosarcoma", "parameningeal embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma"]
last_modified_at: 2026-11-24
description: "Etoposide: 예측 신규 적응증 폐의 고분화 태아형 선암 (근거 수준 L5). 기존 적응증: 소세포폐암, 악성림프종, 급성백혈병, 고환종양, 방광암, 융모성질환"
---

# Etoposide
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

## Etoposide: 항종양 화학요법제에서 폐의 고분화 태아형 선암으로
{: .text-alpha }

## 한 문장 요약

Etoposide는 한국에서 단일성분 주사제로 허가된 항종양 화학요법제입니다. 다만 이 보고서용으로 수집한 데이터에는 허가 적응증 본문이 없고 허가사항 링크만 있습니다.
TxGNN 모델은 **폐의 고분화 태아형 선암(well-differentiated fetal adenocarcinoma of the lung)**에 효과가 있을 수 있다고 예측합니다.
그러나 이 질환을 직접 다룬 임상시험은 **0건**이고, 연결된 문헌 **1편**은 다른 질환인 폐모세포종(pulmonary blastoma) 증례보고입니다. 근거는 모델 예측 수준에 머뭅니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 소세포폐암, 악성림프종, 급성백혈병, 고환종양, 방광암, 융모성질환 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003586/EE)) |
| 예측 신규 적응증 | 폐의 고분화 태아형 선암 |
| TxGNN 예측 점수 | 0.9994 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 6건 / 전체 8건) |
| 허가증 수 | 8건 (유효 6건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Etoposide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “에토포시드는 DNA-topoisomerase II와의 상호작용 또는 자유 라디칼의 형성을 통해 DNA 가닥 절단을 유도하며, 이는 주로 세포주기의 G2기에서의 세포주기 정지 및 세포 사멸로 이어진다.” 영어 원문: "Etoposide causes the induction of DNA strand breaks by an interaction with DNA-topoisomerase II or the formation of free radicals, leading to cell cycle arrest, primarily at the G2 stage of the cell cycle, and cell death." ([DailyMed: Avopef (etoposide) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=acc1e443-ef7b-486f-a638-710a20e81059), 버전 2026-10-07; 확인일 2026-11-19). 이 보고서용으로 수집한 정보에 따르면, etoposide는 topoisomerase II 억제 기전을 가진 항종양제로 폐 악성종양(예: 소세포폐암)에서 활성이 알려져 있습니다. 이 때문에 폐에 생기는 증식성 종양에도 기전상 적용 가능성이 있습니다.

그러나 예측 점수가 높은 것은 지식 네트워크 기반 예측일 뿐입니다. 연결된 문헌은 고분화 태아형 선암을 구성 요소로 포함하는 폐모세포종 증례보고 한 편뿐이며, 이 질환 자체에서 etoposide의 효과를 보여주는 자료는 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

<!-- review:begin kr-lic-20261105-etoposide-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “6건의 허가증이 모두 단일성분 제제이며 유효 상태입니다. 아래는 그중 5건입니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-etoposide-1 -->

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [33107372](https://pubmed.ncbi.nlm.nih.gov/33107372/) | 2020 | 증례보고/문헌고찰 | The Journal of International Medical Research | 고전적 이상성(biphasic) 폐모세포종 1례를 보고했습니다. 우상엽 절제 후 nedaplatin과 paclitaxel로 보조 항암요법을 시행했으며, 표준 치료 지침이 없다고 기술합니다. 제공된 초록에는 etoposide에 대한 언급이 없습니다. |

<!-- review:begin kr-lt-20261225-etoposide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Etoposide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01450761](https://clinicaltrials.gov/study/NCT01450761) | Trial in Extensive-Disease Small Cell Lung Cancer (ED-SCLC) Subjects Comparing Ipilimumab Plus Etoposide and Platinum Therapy to Etoposide and Platinu… | Phase 3 | Completed | 1351 | Local Institution | 2011-12-13 – 2017-05-17 |
| [NCT03043872](https://clinicaltrials.gov/study/NCT03043872) | Durvalumab ± Tremelimumab in Combination With Platinum Based Chemotherapy in Untreated Extensive-Stage Small Cell Lung Cancer (CASPIAN) | Phase 3 | Active Not Recruiting | 987 | Research Site | 2017-03-27 – 2027-12-31 |
| [NCT00363415](https://clinicaltrials.gov/study/NCT00363415) | Study of Pemetrexed and Carboplatin Compared With Etoposide Carboplatin to Treat Extensive-Stage Small Cell Lung Cancer | Phase 3 | Completed | 908 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2006-08 – 2008-06 |
| [NCT04380636](https://clinicaltrials.gov/study/NCT04380636) | Study of Pembrolizumab With Concurrent Chemoradiation Therapy Followed by Pembrolizumab With or Without Olaparib in Stage III Non-Small Cell Lung Canc… | Phase 3 | Active Not Recruiting | 870 | National Cancer Center ( Site 2800) · Seoul National University Bundang Hospital ( Site 2801) · The Catholic University of Korea St. Vincent s Hospital ( Site 2805) 외 6곳 | 2020-07-06 – 2029-07-06 |
| [NCT00043927](https://clinicaltrials.gov/study/NCT00043927) | Extensive Small Cell Lung Cancer Treatment Using An Investigational Drug Plus Chemotherapy In Chemotherapy-Naive Adults | Phase 3 | Completed | 760 | GSK Clinical Trials Call Center | 2001-04 |
| [NCT00003053](https://clinicaltrials.gov/study/NCT00003053) | Combination Chemotherapy in Treating Patients With Stage I, II, or IIIA Non-small Cell Lung Cancer That Has Been Surgically Removed | Phase 3 | Unknown | 750 | Inha University Hospital | 1994-01 |
| [NCT00632853](https://clinicaltrials.gov/study/NCT00632853) | Radiation Therapy Regimens in Treating Patients With Limited-Stage Small Cell Lung Cancer Receiving Cisplatin and Etoposide | Phase 3 | Completed | 731 | Yonsei University Health System-Severance Hospital | 2008-03 – 2026-04-15 |
| [NCT04624204](https://clinicaltrials.gov/study/NCT04624204) | Placebo-controlled, Study of Concurrent Chemoradiation Therapy With Pembrolizumab Followed by Pembrolizumab and Olaparib in Newly Diagnosed Treatment-… | Phase 3 | Active Not Recruiting | 672 | National Cancer Center ( Site 3306) · Seoul National University Bundang Hospital ( Site 3301) · The Catholic University of Korea St. Vincent s Hospital ( Site 3303) 외 5곳 | 2020-12-08 – 2027-11-15 |
| [NCT07472517](https://clinicaltrials.gov/study/NCT07472517) | DAREON ® -Lung-1: A Study in People With Advanced Small Cell Lung Cancer to Compare Obrixtamig Plus Atezolizumab, Carboplatin, and Etoposide Treatment… | Phase 3 | Recruiting | 670 | Pusan National University Hospital · Chungnam National University Hospital · National Cancer Center 외 7곳 | 2026-04-13 – 2029-07-30 |
| [NCT05091567](https://clinicaltrials.gov/study/NCT05091567) | A Phase III, Open-Label Study of Maintenance Lurbinectedin in Combination With Atezolizumab Compared With Atezolizumab in Participants With Extensive-… | Phase 3 | Active Not Recruiting | 660 | Chungbuk National University Hospital · Chilgok Kyungpook National University Medical Center · Samsung Changwon Hospital 외 5곳 | 2021-11-18 – 2028-02-28 |
| [NCT06712355](https://clinicaltrials.gov/study/NCT06712355) | Safety and Efficacy of BNT327, an Investigational Therapy in Combination With Chemotherapy for Patients With Untreated Small-cell Lung Cancer | Phase 3 | Recruiting | 621 | Korea University Guro Hospital · National Cancer Center · The Catholic University Of Korea, St. Vincent's Hospital 외 7곳 | 2025-02-03 – 2029-07 |
| [NCT05298423](https://clinicaltrials.gov/study/NCT05298423) | Study of Pembrolizumab/Vibostolimab (MK-7684A) in Combination With Concurrent Chemoradiotherapy Followed by Pembrolizumab/Vibostolimab Versus Concurre… | Phase 3 | Completed | 610 | The Catholic University Of Korea St. Vincent's Hospital-Medical Oncology ( Site 2401) · Ajou University Hospital-Hematology-Oncology ( Site 2402) · Chungbuk National University Hospital-Internal medicine ( Site 2400) 외 1곳 | 2022-05-03 – 2026-06-15 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 69건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-etoposide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201003586 | 에토시드주(에토포시드)(수출용)(수출명:① Etosid Inj. ② Etoposide-Asteria Inj. ③ MEDIBILS Etoposid… | 엷은 황색-황색의 점성이 있는 맑은 액이든 바이알 주사제 | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003586/EE) | 유효 |
| 199000999 | 이피에스주(에토포시드) | 엷은 황색-황색의 점성이 있는 맑은 액이든 바이알 주사제 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199000999/EE) | 유효 |
| 199101473 | 에토폴주(에토포시드) | 무색 또는 연한 미황색의 액이든 갈색의 앰플 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199101473/EE) | 유효 |
| 200003750 | 토포주사(에토포시드)(수출명 : TOPOSIDE, Huons Etoposide Inj. 100mg, Etoposide Inj.)(수출용) | 미황색~밝은 황색의 투명한 액이 들어있는 무색 앰플 또는 바이알 | (주)휴온스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200003750/EE) | 유효 |
| 201201790 | 이티에스주(에토포시드)(바이알)(수출용) | 무색 또는 연한 미황색의 투명한 액이든 갈색의 바이알 주사제 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201201790/EE) | 유효 |

위 표는 허가 8건 중 5건입니다.

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (topoisomerase II 억제제) |
| 골수억제 위험 | 골수억제 및 이차 백혈병에 대한 모니터링이 필요합니다. 상세 수치는 허가사항의 경고 및 주의사항을 참조하세요. |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요. |
| 모니터링 항목 | 혈구검사(CBC), 간·신기능 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-etoposide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Etoposide의 자료에는 허가 8건이 있고, 그중 6건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M081926]에토포시드 | 6 |
| 업체 | 한국코러스(주) | 2 |
| 업체 | (주)보령 | 1 |
| 업체 | 한국유나이티드제약(주) | 1 |
| 업체 | (주)휴온스 | 1 |
| 업체 | 대한뉴팜(주) | 1 |
| 제형 구성 | 단일제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 6건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-etoposide-1 -->

## 안전성 고려사항

- **주요 경고 및 금기**: 허가사항 본문을 확보하지 못했으므로 허가사항을 참조하세요.
- **약물 상호작용**: 총 100건이 확인되었습니다. 아래는 수집된 목록의 일부입니다.
  - 중등도(Moderate): Aprepitant, Metronidazole, Eliglustat, Rolapitant, Rosuvastatin, Simvastatin, Tinidazole
  - 경미(Minor): Levofloxacin
  - 등급 미상: Calcitriol, Vitamin A, Doxycycline, Cimetidine, Morphine 등

## 결론 및 다음 단계

**결정: Hold**

**사유:**
고분화 태아형 선암을 직접 연구한 임상시험이나 문헌이 없고, 연결된 증례보고도 다른 질환(폐모세포종)을 다루고 있어 근거 수준은 L5입니다. 높은 예측 점수만으로는 효능을 뒷받침할 수 없습니다.

**진행하려면 필요한 것:**
- 이 질환(또는 폐모세포종 아형)에서 etoposide 포함 요법을 직접 평가한 증례 시리즈나 임상시험
- 허가사항(경고, 금기, 허가 적응증 본문) 확보
- 상세 작용 기전(MOA) 데이터 보완

**참고:** 같은 데이터에는 Ewing 육종과 횡문근육종 예측도 있습니다. 이 두 질환은 etoposide 포함 요법을 직접 평가한 시험과 문헌이 있어 별도로 평가할 가치가 있습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “6건의 허가증이 모두 단일성분 제제이며 유효 상태입니다. 아래는 그중 5건입니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Avopef (etoposide) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=acc1e443-ef7b-486f-a638-710a20e81059) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 6건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

