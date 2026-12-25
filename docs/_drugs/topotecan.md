---
layout: default
title: Topotecan
parent: 모델 예측만 (L5)
nav_order: 748
drugbank_id: DB01030
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Topotecan: 예측 신규 적응증 여성 유방암 (female breast carcinoma) (근거 수준 L5). 기존 적응증: 1. 표준화학요법에 실패한 전이성 난소암 2. 1차 화학요법에 실패한 재발성 소세포폐암 3. 수술요법 또는…"
monitor_inn: "Topotecan"
predicted_indications: ["female breast carcinoma", "adult germ cell tumor"]
---

# Topotecan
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

## Topotecan: 허가 적응증에서 여성 유방암으로
{: .text-alpha }

## 한 문장 요약

Topotecan은 topoisomerase I을 억제하는 항종양 주사제로, 한국에서 2개 허가증으로 시판 중입니다. 다만 이번 데이터에는 허가 적응증 본문이 담겨 있지 않고 허가 문서 링크만 확인됩니다.
TxGNN 모델은 **여성 유방암(female breast carcinoma)**에 효과가 있을 수 있다고 예측하며, 관련 **임상시험 3건**과 **문헌 20편**이 검색되었으나 대부분 간접 근거입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 표준화학요법에 실패한 전이성 난소암 2. 1차 화학요법에 실패한 재발성 소세포폐암 3. 수술요법 또는 방사선 요법으로 치료되지 않는 Ⅳ-B기, 재발성, 지속성 자궁경부암 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200108697/EE)) |
| 예측 신규 적응증 | 여성 유방암 (female breast carcinoma) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Topotecan 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “토포이소머라제 I은 가역적인 단일가닥 절단을 유도함으로써 DNA의 비틀림 응력을 완화한다. 토포테칸은 토포이소머라제 I-DNA 복합체에 결합하여 이러한 단일가닥 절단의 재결합을 방지한다. 토포테칸의 세포독성은 DNA 합성 중 복제 효소가 토포테칸, 토포이소머라제 I 및 DNA로 형성된 삼원 복합체와 상호작용할 때 생성되는 이중가닥 DNA 손상에 기인하는 것으로 생각된다.” 영어 원문: "Topoisomerase I relieves torsional strain in DNA by inducing reversible single-strand breaks. Topotecan binds to the topoisomerase I-DNA complex and prevents re-ligation of these single-strand breaks. The cytotoxicity of topotecan is thought to be due to double-strand DNA damage produced during DNA synthesis, when replication enzymes interact with the ternary complex formed by topotecan, topoisomerase I, and DNA." ([DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579), 버전 2023-09-18; 확인일 2026-11-19). 다만 이번 평가에서 확인된 문헌에 따르면 Topotecan은 topoisomerase I 억제제로, 증식 중인 세포에 DNA 손상을 일으켜 항종양 효과를 냅니다.

전임상 연구에서는 MYC 구동 암(유방암 세포주 포함)에서 topoisomerase 1 억제가 합성 치사를 유도할 수 있다고 보고되었습니다(PMID 37987734). 이는 기전상 유방암 적용 가능성을 뒷받침합니다.

그러나 임상적으로는 한계가 뚜렷합니다. 진행성 유방암에서 지속 주입 Topotecan을 평가한 2상 연구는 효능 증가의 근거가 없다고 결론지었습니다(PMID 9413954). 유방암은 현재 Topotecan의 허가 적응증이 아닙니다. 또한 TxGNN 예측 점수는 높지만 이는 모델 예측일 뿐 임상적 효능을 보증하지 않습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Phase 2 | 조기 종료 | 미보고 | 전이성 유방암에서 고용량 Topotecan·Ifosfamide/Mesna·Etoposide(TIME) 후 자가 줄기세포 구제. 고용량 병용 요법이라 단독 투여 근거로는 제한적 |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Phase 1 | 조기 종료 | 221 | Selinexor와 여러 표준 항암요법 병용의 안전성 시험. Topotecan은 여러 병용 약물 중 하나이며 Topotecan 고유 효능 자료 없음 |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Phase 1 | 모집 중 | 426 | 진행성 고형암 대상 PHST001 최초 인체 용량 증량 시험. Topotecan의 역할이 불분명하여 관련성 낮음 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [9413954](https://pubmed.ncbi.nlm.nih.gov/9413954/) | 1997 | Phase 2 | Br J Cancer | 진행성 유방암·비소세포폐암에서 지속 주입 Topotecan의 효능 증가 근거 없음 |
| [11455218](https://pubmed.ncbi.nlm.nih.gov/11455218/) | 2001 | 파일럿 연구 | Onkologie | 유방암 뇌전이 환자에서 Topotecan 1차 화학요법의 역할을 평가한 예비 연구 |
| [37987734](https://pubmed.ncbi.nlm.nih.gov/37987734/) | 2023 | 전임상 | Cancer Res | MYC 구동 암에서 topoisomerase 1 억제가 R-loop 축적을 통해 합성 치사 유도 |
| [9425961](https://pubmed.ncbi.nlm.nih.gov/9425961/) | 1997 | 리뷰 | Semin Oncol | 진행성 유방암에서 Topotecan의 잠재적 역할 논의 |
| [10472342](https://pubmed.ncbi.nlm.nih.gov/10472342/) | 1999 | 전임상 | Anticancer Res | 대장·폐·유방암 이종이식 모델에서 doxorubicin, cisplatin, irinotecan, Topotecan 효능 비교 |
| [10930538](https://pubmed.ncbi.nlm.nih.gov/10930538/) | 2000 | 전임상 | Biochem Pharmacol | Topotecan 내성 유방암 세포에서 BCRP 발현 |
| [15836850](https://pubmed.ncbi.nlm.nih.gov/15836850/) | 2005 | 전임상 | J Surg Res | MCF-7, MDA-MB-231 유방암 세포에서 quercetin이 Topotecan 세포독성에 미치는 영향 |
| [27084985](https://pubmed.ncbi.nlm.nih.gov/27084985/) | 2016 | Review | Aging | 삼중음성 유방암에서의 메트로놈 항암요법 |
| [7910993](https://pubmed.ncbi.nlm.nih.gov/7910993/) | 1994 | Review | World J Surg | 전이성 유방암 관리 개관 |
| [39657238](https://pubmed.ncbi.nlm.nih.gov/39657238/) | 2024 | 전임상 | ACS Appl Mater Interfaces | Topotecan을 탑재한 약물-유전자 나노입자의 전이성 유방암 병용 치료 |

<!-- review:begin kr-lt-20261225-topotecan-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Topotecan을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07213804](https://clinicaltrials.gov/study/NCT07213804) | A Three-Part Phase 3 Study of Sofetabart Mipitecan in Participants With Platinum-Resistant (Part A) and Platinum-Sensitive (Parts B and C) Ovarian Can… | Phase 3 | Recruiting | 1630 | Keimyung University Dongsan Hospital · National Cancer Center · Seoul National University Bundang Hospital 외 5곳 | 2025-10-22 – 2031-08 |
| [NCT07218809](https://clinicaltrials.gov/study/NCT07218809) | AZD5335 vs. Mirvetuximab Soravtansine in FRα-high and AZD5335 vs. Chemotherapy in FRα-low Platinum-resistant Ovarian Cancer | Phase 3 | Recruiting | 1100 | Research Site | 2025-12-29 – 2029-12-27 |
| [NCT06161025](https://clinicaltrials.gov/study/NCT06161025) | A Study of Raludotatug Deruxtecan (R-DXd) in Subjects With Platinum-resistant, High-grade Ovarian, Primary Peritoneal, or Fallopian Tube Cancer | Phase 2/3 | Recruiting | 920 | National Cancer Center · Seoul National University Bundang Hospital · CHA Bundang Medical Center, CHA University 외 6곳 | 2024-02-27 – 2030-04-30 |
| [NCT00043927](https://clinicaltrials.gov/study/NCT00043927) | Extensive Small Cell Lung Cancer Treatment Using An Investigational Drug Plus Chemotherapy In Chemotherapy-Naive Adults | Phase 3 | Completed | 760 | GSK Clinical Trials Call Center | 2001-04 |
| [NCT05153239](https://clinicaltrials.gov/study/NCT05153239) | Clinical Trial of Lurbinectedin as Single-agent or in Combination With Irinotecan Versus Topotecan or Irinotecan in Patients With Relapsed Small-cell… | Phase 3 | Completed | 705 | Chungbuk National University Hospital · CHA Bundang Medical Center, CHA University · The Catholic University of Korea, St.Vincents Hospital 외 6곳 | 2022-07-22 – 2026-04-10 |
| [NCT06801834](https://clinicaltrials.gov/study/NCT06801834) | Study of Sacituzumab Govitecan Versus Standard of Care in Participants With Previously Treated Extensive Stage Small Cell Lung Cancer | Phase 3 | Recruiting | 695 | Samsung Changwon Hospital · Chonnam National University Hwasun Hospital · Korea University Anam Hospital 외 9곳 | 2025-04-04 – 2029-10 |
| [NCT06459180](https://clinicaltrials.gov/study/NCT06459180) | A Study to Compare Sacituzumab Tirumotecan (MK-2870) Monotherapy Versus Treatment of Physician's Choice as Second-line Treatment for Participants With… | Phase 3 | Active Not Recruiting | 686 | Seoul National University Hospital ( Site 3403) · Severance Hospital, Yonsei University Health System ( Site 3402) · Asan Medical Center-Division of Gynecologic Oncology, Dept. of Obstetrics & Gynecology ( Site 3401) 외 1곳 | 2024-07-24 – 2028-06-15 |
| [NCT05870748](https://clinicaltrials.gov/study/NCT05870748) | REFRaME-O1: A Study to Investigate the Efficacy and Safety of Luveltamab Tazevibulin Versus Investigator's Choice (IC) Chemotherapy in Women With Ovar… | Phase 2/3 | Terminated | 600 | Seoul National University Bundang Hospital · Ajou University Hospital · Keimyung University Dongsan Hospital 외 4곳 | 2023-07-12 – 2025-08-26 |
| [NCT02502266](https://clinicaltrials.gov/study/NCT02502266) | Testing the Combination of Cediranib and Olaparib in Comparison to Each Drug Alone or Other Chemotherapy in Recurrent Platinum-Resistant Ovarian Cance… | Phase 2/3 | Active Not Recruiting | 582 | Keimyung University-Dongsan Medical Center · Seoul National University Bundang Hospital · Gachon University Gil Hospital 외 4곳 | 2016-05-03 – 2027-03-04 |
| [NCT02481830](https://clinicaltrials.gov/study/NCT02481830) | Effectiveness Study of Nivolumab Compared to Chemotherapy in Patients With Relapsed Small-cell Lung Cancer | Phase 3 | Completed | 569 | Local Institution - 0145 · Local Institution - 0146 · Local Institution - 0147 외 1곳 | 2015-09-14 – 2022-08-30 |
| [NCT06203210](https://clinicaltrials.gov/study/NCT06203210) | A Study of Ifinatamab Deruxtecan Versus Treatment of Physician's Choice in Subjects With Relapsed Small Cell Lung Cancer | Phase 3 | Recruiting | 540 | Chungbuk National University Hospital · Kyungpook National University Chilgok Hospital · Seoul National University Bundang Hospital 외 6곳 | 2024-05-21 – 2029-12-01 |
| [NCT05740566](https://clinicaltrials.gov/study/NCT05740566) | Study Comparing Tarlatamab With Standard of Care Chemotherapy in Relapsed Small Cell Lung Cancer | Phase 3 | Active Not Recruiting | 509 | Chungbuk National University Hospital · National Cancer Center · Gachon University Gil Hospital 외 7곳 | 2023-05-31 – 2028-11-30 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 30건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-topotecan-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200108697 | 하이캄틴주4밀리그램(토포테칸염산염) | 연황색 내지 녹색의 동결건조분말 | 삼일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200108697/EE) | 유효 |
| 201109515 | 토포칸주(토포테칸염산염) | 연황색 내지 녹색 동결건조물이 무색 투명한 바이알에 든 주사제 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201109515/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (topoisomerase I 억제제, camptothecin 계열) |
| 골수억제 위험 | 고 (문헌상 골수억제가 주요 용량제한 독성으로 보고됨, PMID 11607767) |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | CBC(분류 포함), 간·신기능 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-topotecan-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Topotecan의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M244792]토포테칸염산염 | 2 |
| 업체 | 삼일제약(주) | 1 |
| 업체 | 한국유나이티드제약(주) | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-topotecan-1 -->

## 안전성 고려사항

**약물 상호작용** (총 100건 조회, 일부 발췌):
- **Major**: Deferiprone, Samarium (153Sm) lexidronam
- **Moderate**: Eliglustat, Rolapitant, Iobenguane (I-131), Palifermin, Strontium chloride Sr-89, Ibritumomab tiuxetan
- **Minor**: Levofloxacin, Caffeine

그 외 경고·금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
유방암 직접 근거는 고용량 병용 요법의 조기 종료된 2상 시험 1건과 효능 증가가 없다고 보고한 소규모 2상 연구뿐입니다. 높은 TxGNN 점수에도 불구하고 임상적 지지는 약합니다. 참고로 같은 후보 목록의 난소 투명세포암·자궁내막양 난소암은 Topotecan이 승인된 난소암과 가까워 근거가 더 풍부합니다.

**진행하려면 필요한 것:**
- 허가 문서에서 허가 적응증, 경고, 금기 확보 (현재 안전성 검토 진행을 막는 공백)
- 작용 기전 데이터 (DrugBank 등) 보완
- 유방암에서 Topotecan 단독 또는 표준 병용 요법의 전향적 임상 근거 (특히 뇌전이, BRCA 또는 MYC 구동 아형 등 선별 집단)
- 우선순위 재검토: 난소암 계열 신규 적응증 후보와 비교

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

