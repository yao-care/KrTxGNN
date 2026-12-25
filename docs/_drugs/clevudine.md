---
layout: default
title: Clevudine
parent: 모델 예측만 (L5)
nav_order: 221
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Clevudine: 예측 신규 적응증 만성 C형 간염 바이러스 감염 (chronic hepatitis C virus infection) (근거 수준 L5). 기존 적응증: 활동성 바이러스의 복제가 확인되고, 혈청 아미노전이효소(ALT또는 AST)의 상승이 확인된 만성B형간염…"
monitor_inn: "CLEVUDINE"
predicted_indications: ["chronic hepatitis C virus infection", "hepatitis C virus infection", "hepatitis E virus infection", "hepatitis A virus infection", "hepatitis, viral, animal", "Omsk hemorrhagic fever", "Kyasanur forest disease"]
---

# Clevudine
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## 클레부딘: 만성 B형 간염에서 만성 C형 간염으로
{: .text-alpha }

## 한 문장 요약

클레부딘(Clevudine)은 원래 만성 B형 간염 치료에 사용되는 뉴클레오시드 유사체 항바이러스제입니다.
TxGNN 모델은 **만성 C형 간염 바이러스 감염(chronic hepatitis C virus infection)**에도 효과가 있을 수 있다고 예측했지만, 이 적응증을 직접 검증한 **임상시험은 0건**이고 **문헌 2편**은 B형·C형 간염을 함께 다룬 일반 리뷰뿐입니다. 따라서 현재는 모델 예측 단계(L5)입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 활동성 바이러스의 복제가 확인되고, 혈청 아미노전이효소(ALT또는 AST)의 상승이 확인된 만성B형간염 바이러스감염증 환자(HBeAg 양성 및 HBeAg 음성)의 바이러스 증식 억제 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200607938/EE)) |
| 예측 신규 적응증 | 만성 C형 간염 바이러스 감염 (chronic hepatitis C virus infection) |
| TxGNN 예측 점수 | 0.9996 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 등록되어 있지 않습니다. 다만 클레부딘은 피리미딘계 L-뉴클레오시드 유사체(L-FMAU)로 알려져 있습니다. 세포 안에서 활성형인 삼인산체로 바뀌어 B형 간염 바이러스(HBV)의 DNA 중합효소(역전사효소)를 억제하고, 바이러스 DNA 합성을 막습니다.

C형 간염 바이러스(HCV)는 DNA가 아닌 RNA 바이러스로, NS5B RNA 의존성 RNA 중합효소를 통해 복제합니다. 클레부딘이 억제하는 HBV 중합효소와는 표적 계열이 다르므로, 기전상 C형 간염에 효과가 있다고 볼 근거는 확인되지 않았습니다.

이 높은 예측 점수는 TxGNN 모델(딥러닝)이 산출한 값이며, 검증된 기전이 아니라 모델이 관련 질환들 사이에서 학습한 유사성을 반영한 것일 수 있습니다. 즉 지금은 "간염 관련 항바이러스제"라는 연관성만 있을 뿐, HCV에 대한 직접 근거는 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [16937041](https://pubmed.ncbi.nlm.nih.gov/16937041/) | 2006 | Review | Wiener medizinische Wochenschrift | 만성 B형·C형 간염의 현재 치료와 향후 전망. B형 간염에서는 페그인터페론이 라미부딘 단독요법보다 효과적일 수 있다고 정리 |
| [21999649](https://pubmed.ncbi.nlm.nih.gov/21999649/) | 2011 | Review | Paediatric drugs | 소아 만성 간질환의 내과적 관리(치료 가능·잠재적 완치 가능 질환 중심). 클레부딘의 C형 간염 효능을 직접 다룬 자료는 아님 |

두 편 모두 클레부딘의 C형 간염 효과를 직접 검증한 연구가 아닙니다.

<!-- review:begin kr-lt-20261225-clevudine-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Clevudine을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01264094](https://clinicaltrials.gov/study/NCT01264094) | A Study to Evaluate the Efficacy and the Change of sAg Levels in Chronic Hepatitis B Patients Receiving Clevudine Treatment Over the Long Period | Phase 4 | Terminated | 200 | Gangnam Severance Hospital | 2009-11 – 2015-06 |
| [NCT01264133](https://clinicaltrials.gov/study/NCT01264133) | A Study With Clevudine Monotherapy or Adefovir and Clevudine Combination in Patients With Chronic Hepatitis B | Phase 4 | Terminated | 200 | Samsung Medical Center | 2009-09 – 2014-12 |
| [NCT00558818](https://clinicaltrials.gov/study/NCT00558818) | Long-term Study With Clevudine | Phase 4 | Completed | 150 | KoreaUniversity Guro Hospital | 2007-06 – 2011-09 |
| [NCT00558493](https://clinicaltrials.gov/study/NCT00558493) | Switching Study From Lamivudine to Clevudine in the Chronic Hepatitis B Patients | Phase 4 | Completed | 100 | Youngnam University Medical Center | 2007-11 |
| [NCT01266005](https://clinicaltrials.gov/study/NCT01266005) | A Study to Compare and Evaluate Intrahepatic cccDNA Reduction After Administrating Clevudine or Entecavir in the Chronic HBV Patients | Phase 4 | Terminated | 75 | 9 Sites | 2009-08 – 2014-01 |
| [NCT00501124](https://clinicaltrials.gov/study/NCT00501124) | Safety and Efficacy Study of Clevudine Compared With Clevudine and Vaccine in Patient With HBeAg(+) Chronic HBV | Phase 4 | Completed | 70 | Dankook University Hospital · Soon Chun Hyang University Cheonan Hospital · The Catholic University of Korea, Daejeon St. Mary's Hospital 외 4곳 | 2007-05 |
| [NCT01264354](https://clinicaltrials.gov/study/NCT01264354) | An Open Study to Evaluate the Efficacy, Safety of Clevudine Monotherapy or Adefovir and Clevudine Combination in Patients With Chronic Hepatitis B | Phase 4 | Completed | 60 | Samsung Medical Center | 2010-03 – 2013-02 |
| [NCT01264367](https://clinicaltrials.gov/study/NCT01264367) | A Study to Evaluate the Efficacy and Safety of Clevudine and Peg-interferon in Sequence Compared With Clevudine Alone in the Patients With HBeAg(+) Ch… | Phase 4 | Completed | 60 | Uijeongbu St.Mary's Hospital | 2008-12 – 2014-05 |
| [NCT00641082](https://clinicaltrials.gov/study/NCT00641082) | A Double-Blind Randomized Clinical Trial Comparing the Safety and Antiviral Activity of 48-week Clevudine and Adefovir Dipivoxil in HBeAg(-) Chronic H… | Phase 4 | Completed | 43 | Seoul National University Bundang Hospital · Seoul National University Hospital | 2008-02 |
| [NCT01263002](https://clinicaltrials.gov/study/NCT01263002) | A Study With Clevudine Monotherapy or Adefovir and Clevudine Combination in Proportion to Roadmap Concept in Patients With HBV Associated-HCC | Phase 4 | Completed | 33 | Seoul National University Hospital | 2010-06 – 2013-09 |
| [NCT00798460](https://clinicaltrials.gov/study/NCT00798460) | Efficacy of Clevudine Plus Lamivudine for Lamivudine-resistant Chronic Hepatitis B Patients | Phase 4 | Terminated | 30 | Ilsanpaik hospital | 2008-12 – 2010-11 |
| [NCT00313287](https://clinicaltrials.gov/study/NCT00313287) | Safety and Antiviral Activity Study of Clevudine 30 mg QD in Patient With Chronic HBV | Phase 3 | Terminated | 180 | St. Mercy's Hospital · Pusan Paik Hospital · Kangbuk Samsung Hospital 외 30곳 | 2003-06 – 2004-11 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 21건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-clevudine-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200607938 | 레보비르캡슐30밀리그램(클레부딘) | 내수용 : 흰색의 냄새가 없는 분말이 든 연녹색의 불투명한 경질캡슐 수출… | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200607938/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-clevudine-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Clevudine의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M207075]클레부딘 | 1 |
| 업체 | 부광약품(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-clevudine-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

참고로, 클레부딘 관련 문헌에는 장기 투여 시 미토콘드리아성 근병증이 보고되어 있습니다(PMID 28960041). 어떤 적응증이든 사용하려면 CK 등 근육 관련 모니터링이 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
HCV는 HBV와 복제 기전과 표적 효소가 달라 기전적 근거가 없고, 이 적응증을 직접 검증한 임상시험이나 문헌도 없습니다. 예측 점수(0.9996)는 높지만 모델 예측일 뿐이므로 지금은 개발을 진행할 수 없습니다.

**진행하려면 필요한 것:**
- HCV 복제 모델(레플리콘 등)에서 클레부딘의 항바이러스 활성을 확인하는 전임상(in vitro) 연구
- HCV NS5B 중합효소에 대한 억제 가능성을 검토하는 기전 연구
- 허가사항(경고·금기)의 확보 및 분석, 근병증 위험에 대한 모니터링 계획
- 현재 HCV 표준치료제(직접작용 항바이러스제)와 비교한 필요성 평가

**참고:** 같은 예측 목록의 B형 간염(2순위)은 클레부딘의 기존 허가 적응증입니다. 여러 Phase 3 RCT가 있어 근거 수준은 L1이고 결정은 Proceed with Guardrails이지만, 신규 적응증이 아니라 허가 범위 내 사용입니다. 이 경우에도 근병증 모니터링과 엔테카비르·테노포비르 등 1차 약제와의 위험·이익 비교가 필요합니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

