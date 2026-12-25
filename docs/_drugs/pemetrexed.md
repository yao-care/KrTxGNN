---
layout: default
title: Pemetrexed
parent: 모델 예측만 (L5)
nav_order: 586
evidence_level: L5
indication_count: 3
monitor_inn: "pemetrexed"
predicted_indications: ["pleural adenomatoid tumor", "pericardium cancer", "iminoglycinuria"]
last_modified_at: 2026-11-24
description: "Pemetrexed: 예측 신규 적응증 흉막 선양종양 (pleural adenomatoid tumor) (근거 수준 L5). 기존 적응증: - 화학 요법을 받은 적이 없는 수술 불가능한 악성 흉막 중피종 환자에게 시스플라틴과 병용하여 사용 -…"
---

# Pemetrexed
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Pemetrexed: 항엽산제 계열 세포독성 항암제 → 흉막 선양종양 (pleural adenomatoid tumor)
{: .text-alpha }

## 한 문장 요약

Pemetrexed는 엽산 대사를 억제하는 항엽산제 계열의 세포독성 항암제입니다. TxGNN 모델은 **흉막 선양종양(pleural adenomatoid tumor)**에 효과가 있을 수 있다고 예측했습니다. 그러나 이 질환을 직접 다룬 **임상시험은 0건, 문헌도 0편**이어서 현재 근거는 모델 예측뿐입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | - 화학 요법을 받은 적이 없는 수술 불가능한 악성 흉막 중피종 환자에게 시스플라틴과 병용하여 사용 - 편평상피세포 조직을 갖는 경우를 제외한 국소 진행성 혹은 전이성 비소세포폐암 환자에게 일차치료제로서 시스플라틴과 병용하여 사용 - 이전 화학요법 실시 후, 편평상피세포 조직을 갖는… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201204635/EE)) |
| 예측 신규 적응증 | 흉막 선양종양 (pleural adenomatoid tumor) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 19건 / 전체 20건) |
| 허가증 수 | 20건 (유효 19건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Pemetrexed 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “페메트렉시드는 세포 복제에 필수적인 엽산 의존성 대사 과정을 교란하는 엽산 유사체 대사 억제제이다. 시험관 내 연구에서 페메트렉시드는 티미딘 및 퓨린 뉴클레오타이드의 de novo 생합성에 관여하는 엽산 의존성 효소인 티미딜산 합성효소(TS), 디하이드로엽산 환원효소(DHFR) 및 글리신아미드 리보뉴클레오타이드 포르밀전이효소(GARFT)를 억제하는 것으로 나타났다.” 영어 원문: "Pemetrexed is a folate analog metabolic inhibitor that disrupts folate-dependent metabolic processes essential for cell replication. In vitro studies show that pemetrexed inhibits thymidylate synthase (TS), dihydrofolate reductase (DHFR), and glycinamide ribonucleotide formyltransferase (GARFT), which are folate-dependent enzymes involved in the de novo biosynthesis of thymidine and purine nucleotides." ([DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0), 버전 2026-06-18; 확인일 2026-11-19). 알려진 정보에 따르면 pemetrexed는 엽산 의존적 핵산 합성 경로를 방해하는 항엽산제입니다. 따라서 빠르게 분열하는 악성 세포에 작용하는 세포독성 약물로 분류됩니다.

예측 점수가 높은 것은 중피(mesothelium) 유래 질환과의 유사성에 기반한 것으로 보입니다. 선양종양은 대체로 중피세포에서 기원하는 양성 병변입니다. 증식이 느린 양성 병변에 세포독성 항암제를 쓰는 것은 임상적으로 정당화하기 어렵습니다. 기전상 적용 가능성은 가설 수준에 머뭅니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-pemetrexed-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Pemetrexed을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02477826](https://clinicaltrials.gov/study/NCT02477826) | An Investigational Immuno-therapy Trial of Nivolumab, or Nivolumab Plus Ipilimumab, or Nivolumab Plus Platinum-doublet Chemotherapy, Compared to Plati… | Phase 3 | Completed | 2747 | Local Institution - 0136 · Local Institution - 0249 · Local Institution - 0133 외 2곳 | 2015-08-05 – 2024-10-25 |
| [NCT00087711](https://clinicaltrials.gov/study/NCT00087711) | A Randomized Phase 3 Trial of Pemetrexed and Cisplatin Versus Gemcitabine and Cisplatin in Patients With Locally Advanced or Metastatic Non Small Cell… | Phase 3 | Completed | 1713 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Monday-Friday from 9:00 AM to 5:00 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician | 2004-07 – 2008-03 |
| [NCT06712316](https://clinicaltrials.gov/study/NCT06712316) | Safety, Efficacy, and Pharmacokinetics of BNT327 in Combination With Chemotherapy and Other Investigational Agents for Lung Cancer (ROSETTA Lung-02) | Phase 2/3 | Recruiting | 1580 | Chungbuk National University Hospital · Chungnam National University Hospital (CNUH) · National Cancer Center 외 9곳 | 2025-01-07 – 2031-12 |
| [NCT05687266](https://clinicaltrials.gov/study/NCT05687266) | Phase III, Open-label, First-line Study of Dato-DXd in Combination With Durvalumab and Carboplatin for Advanced NSCLC Without Actionable Genomic Alter… | Phase 3 | Active Not Recruiting | 1350 | Research Site | 2022-12-29 – 2027-11-01 |
| [NCT02486718](https://clinicaltrials.gov/study/NCT02486718) | Study to Assess Safety and Efficacy of Atezolizumab (MPDL3280A) Compared to Best Supportive Care Following Chemotherapy in Patients With Lung Cancer [… | Phase 3 | Completed | 1280 | Chonnam National University Hwasun Hospital · The Catholic University of Korea St. Vincent's Hospital | 2015-10-31 – 2026-08-26 |
| [NCT06119581](https://clinicaltrials.gov/study/NCT06119581) | A Study of First-Line Olomorasib (LY3537982) and Pembrolizumab With or Without Chemotherapy in Patients With Advanced KRAS G12C-Mutant Non-small Cell… | Phase 3 | Recruiting | 1264 | Chungbuk National University Hospital · Keimyung University Dongsan Hospital · Kyungpook National University Chilgok Hospital 외 12곳 | 2023-12-21 – 2031-01 |
| [NCT05555732](https://clinicaltrials.gov/study/NCT05555732) | Datopotamab Deruxtecan (Dato-DXd) and Pembrolizumab With or Without Platinum Chemotherapy in 1L Non-Small Cell Lung Cancer (TROPION-Lung07) | Phase 3 | Active Not Recruiting | 1233 | Chungbuk National University Hospital · Kyungpook National University Chilgok Hospital · Samsung Medical Center 외 6곳 | 2023-01-11 – 2031-05-11 |
| [NCT02576574](https://clinicaltrials.gov/study/NCT02576574) | Avelumab in First-line NSCLC (JAVELIN Lung 100) | Phase 3 | Completed | 1214 | Yonsei University Wonju Severance Christian Hospital · Inje University Haeundae Paik Hospital · National Cancer Center 외 16곳 | 2015-10-29 – 2024-01-29 |
| [NCT03164616](https://clinicaltrials.gov/study/NCT03164616) | Study of Durvalumab + Tremelimumab With Chemotherapy or Durvalumab With Chemotherapy or Chemotherapy Alone for Patients With Lung Cancer (POSEIDON). | Phase 3 | Active Not Recruiting | 1186 | Research Site | 2017-06-01 – 2027-11-15 |
| [NCT06627647](https://clinicaltrials.gov/study/NCT06627647) | A Global Phase III Study of Rilvegostomig or Pembrolizumab Plus Chemotherapy for First-Line Treatment of Locally Advanced or Metastatic Non-Squamous N… | Phase 3 | Recruiting | 1160 | Research Site | 2024-11-27 – 2030-11-18 |
| [NCT02453282](https://clinicaltrials.gov/study/NCT02453282) | Phase III Open Label First Line Therapy Study of MEDI 4736 (Durvalumab) With or Without Tremelimumab Versus SOC in Non Small-Cell Lung Cancer (NSCLC) | Phase 3 | Active Not Recruiting | 1118 | Research Site | 2015-07-21 – 2026-12-31 |
| [NCT05502237](https://clinicaltrials.gov/study/NCT05502237) | Zimberelimab and Domvanalimab in Combination With Chemotherapy Versus Pembrolizumab With Chemotherapy in Patients With Untreated Metastatic Non-Small… | Phase 3 | Active Not Recruiting | 1021 | Samsung Medical Center · National Cancer Center · Chungbuk National University Hospital 외 4곳 | 2022-10-12 – 2029-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 184건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-pemetrexed-1 -->

## 한국 시판 정보

주요 허가는 아래와 같습니다.

<!-- review:begin kr-lic-20261105-pemetrexed-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “이번 보고서를 위해 정리된 데이터에서 20건 모두 유효 상태이며 단일 성분 제제입니다. 이 중 수출용 허가도 포함되어 있습니다. 주요 5건은 아래와 같습니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-pemetrexed-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201204635 | 페림타주500밀리그램(페메트렉시드이나트륨염2.5수화물) | 흰색 내지 연황색 또는 황록색의 주사용 동결건조 분말이 충진된 바이알 | 광동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201204635/EE) | 유효 |
| 201800591 | 메인타주사액100밀리그램(페메트렉시드이나트륨2.5수화물) | 무색 내지 미황색의 투명한 액이 무색투명한 바이알에 든 주사제 | 동아에스티(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201800591/EE) | 유효 |
| 201501028 | 펨타주25밀리그램/밀리리터(페메트렉시드이나트륨2.5수화물) | 무색 내지 황색 또는 황록색의 투명한 액이 무색투명한 유리바이알에 든 주… | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201501028/EE) | 취하 |
| 201505185 | 알림시드주800밀리그램(페메트렉시드이나트륨염2.5수화물) | 흰색 내지 연황색 또는 황록색의 주사용 동결건조 분말이 충진된 바이알 | (주)보령바이오파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201505185/EE) | 유효 |
| 201203021 | 알지크주사500밀리그램(페메트렉시드이나트륨염2.5수화물) | 흰색 내지 연황색 또는 황록색의 주사용 동결건조 분말이 충전된 바이알 | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201203021/EE) | 유효 |

위 표는 허가 20건 중 5건입니다.

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (항엽산제 계열) |
| 골수억제 위험 | 중~고 (호중구감소증, 혈소판감소증, 빈혈 등 혈액학적 독성에 주의) |
| 구토 유발성 등급 | 저~중 |
| 모니터링 항목 | CBC(분류 포함), 신기능, 간기능 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-pemetrexed-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pemetrexed의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M254413]페메트렉시드이나트륨염2.5수화물 | 14 |
| 주성분 (MFDS 원문) | [M256078]페메트렉시드 이나트륨 2.5수화물 | 5 |
| 업체 | (주)종근당 | 4 |
| 업체 | 동아에스티(주) | 4 |
| 업체 | 한국유나이티드제약(주) | 3 |
| 업체 | (주)삼양바이오팜 | 3 |
| 업체 | (주)보령바이오파마 | 2 |
| 업체 | 그 밖에 2종 | 3 |
| 제형 구성 | 단일제 | 19 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pemetrexed-1 -->

## 안전성 고려사항

- **주의가 필요한 질환**: 신장 질환 및 신기능 저하, 호중구감소증, 무과립구증, 혈소판감소증, 빈혈 등이 정리되어 있습니다. 이는 허가사항 문구가 아니므로 실제 금기 여부는 허가사항으로 확인해야 합니다.
- **약물 상호작용**: 총 367건이 확인되었습니다. 이 중 확인된 항목은 모두 중등도(Moderate) 수준이며, 주요 항목은 다음과 같습니다.
  - 아스피린(acetylsalicylic acid)
  - 파모티딘, 라니티딘, 시메티딘
  - 메트포르민
  - 암포테리신 B 제제
  - 아미노글리코시드계 항생제(카나마이신, 네오마이신)
  - 반코마이신
  - 레보플록사신
  - 메살라진 계열

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 이 질환을 직접 다룬 임상시험과 문헌이 없어 근거는 모델 예측뿐(L5)입니다.
- 대상이 대체로 양성 병변이어서 독성이 큰 세포독성 약물을 쓸 임상적 타당성이 낮습니다.

**진행하려면 필요한 것:**
- 흉막 선양종양에 대한 직접 근거(증례, 전임상 또는 임상 연구)
- 양성 병변에서 세포독성 항암제 사용의 이익과 위험에 대한 평가
- 작용 기전 데이터 보완 및 허가사항(경고, 금기) 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “이번 보고서를 위해 정리된 데이터에서 20건 모두 유효 상태이며 단일 성분 제제입니다. 이 중 수출용 허가도 포함되어 있습니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

