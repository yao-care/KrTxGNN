---
layout: default
title: Adefovir Dipivoxil
parent: 모델 예측만 (L5)
nav_order: 26
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Adefovir Dipivoxil: 예측 신규 적응증 만성 C형 간염 (chronic hepatitis C virus infection) (근거 수준 L5). 기존 적응증: (정제) 활동성 바이러스 복제가 확인되고, 혈청 아미노전달효소(ALT 또는 AST) 가 지속적으로…"
monitor_inn: "ADEFOVIR DIPIVOXIL"
predicted_indications: ["chronic hepatitis C virus infection", "HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "hepatitis C virus infection", "hepatitis E virus infection", "hepatitis, viral, animal", "hepatitis A virus infection"]
---

# Adefovir Dipivoxil
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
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

## 아데포비어 디피복실(Adefovir Dipivoxil): 만성 B형 간염에서 만성 C형 간염으로
{: .text-alpha }

## 한 문장 요약

아데포비어 디피복실은 원래 만성 B형 간염 치료에 사용되는 뉴클레오티드 유사체 항바이러스제입니다.
TxGNN 모델은 **만성 C형 간염(chronic hepatitis C virus infection)**에 효과가 있을 수 있다고 예측했지만, 이 예측을 직접 지지하는 **임상시험은 0건**입니다. 연결된 **10편의 문헌**도 모두 B형 간염 또는 바이러스성 간염 일반을 다루며, C형 간염에서 아데포비어를 평가한 문헌은 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | (정제) 활동성 바이러스 복제가 확인되고, 혈청 아미노전달효소(ALT 또는 AST) 가 지속적으로 상승되거나 조직학적으로 활동성 질환이 확인된 만성 B형 간염 바이러스 감염증 환자의 치료 (조직학적, 바이러스학적, 생화학적, 혈청학적 반응을 근거로 대상성 간기능을 나타내는 HBeAg+… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003206/EE)) |
| 예측 신규 적응증 | 만성 C형 간염 (chronic hepatitis C virus infection) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 (모델 예측만 있고 직접 근거 없음) |
| 한국 시판 현황 | 시판 중 (유효 허가 9건 / 전체 12건) |
| 허가증 수 | 12건 (유효 9건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Adefovir Dipivoxil 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “아데포비어는 항바이러스제이다. […] 아데포비어는 아데노신 일인산의 비고리형 뉴클레오티드 유사체로서, 세포 키나아제에 의해 활성 대사체인 아데포비어 이인산으로 인산화된다. 아데포비어 이인산은 천연 기질인 데옥시아데노신 삼인산과 경쟁하고, 바이러스 DNA에 삽입된 후 DNA 사슬 종결을 일으킴으로써 HBV DNA 중합효소(역전사효소)를 억제한다.” 영어 원문: "Adefovir is an antiviral drug. […] Adefovir is an acyclic nucleotide analog of adenosine monophosphate which is phosphorylated to the active metabolite adefovir diphosphate by cellular kinases. Adefovir diphosphate inhibits HBV DNA polymerase (reverse transcriptase) by competing with the natural substrate deoxyadenosine triphosphate and by causing DNA chain termination after its incorporation into viral DNA." ([DailyMed: adefovir dipivoxil prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=08e07fae-3191-b6a3-c894-d3a8cc53923f), 버전 2025-07-22; 확인일 2026-11-19). 알려진 정보에 따르면 아데포비어는 세포 안에서 활성형인 아데포비어 이인산으로 바뀌어 B형 간염 바이러스(HBV)의 DNA 중합효소(역전사효소)를 억제하고 바이러스 DNA 사슬 합성을 중단시킵니다.

그러나 C형 간염 바이러스(HCV)는 DNA 중간체 없이 RNA 의존성 RNA 중합효소로 복제하는 RNA 바이러스입니다. 따라서 아데포비어가 HCV에 활성을 가질 기전적 근거는 확인되지 않습니다. 예측 점수가 매우 높은 것은 TxGNN 모델(딥러닝)이 B형 간염과 C형 간염 같은 관련 질환 사이에서 학습한 유사성을 반영한 결과일 수 있으며, 생물학적 근거를 뜻하지는 않습니다. C형 간염은 현재 직접작용항바이러스제(DAA)가 표준 치료입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다. 이 적응증과 연결된 시험은 없으며, 같은 약물의 다른 예측 적응증에서 참조된 시험(HBV/HCV/HIV 3중 감염 대상 Phase 2, 중도 철회, 등록 0명)이 있을 뿐입니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [18221137](https://pubmed.ncbi.nlm.nih.gov/18221137/) | 2006 | 미분류 | Recent Pat Anti-infect Drug Discov | 만성 B형 간염에서 페그인터페론의 역할 정리 (HCV 내용 없음) |
| [15588803](https://pubmed.ncbi.nlm.nih.gov/15588803/) | 2004 | Review | Best Pract Res Clin Gastroenterol | 만성 바이러스성 간염 치료 개관. 아데포비어와 라미부딘은 B형 간염 치료제로 언급 |
| [16107195](https://pubmed.ncbi.nlm.nih.gov/16107195/) | 2005 | 미분류 | Expert Rev Anti Infect Ther | B형 간염에서 페그인터페론 알파-2a 검토 |
| [15918324](https://pubmed.ncbi.nlm.nih.gov/15918324/) | 2004 | 미분류 | Lijecnicki Vjesnik | 바이러스성 간염의 치료와 예방 (크로아티아어 논문) |
| [19149648](https://pubmed.ncbi.nlm.nih.gov/19149648/) | 2009 | 미분류 | Medicinal Chemistry | B형·C형 간염 신약 후보 비시클롤 소개 (아데포비어 무관) |
| [16699274](https://pubmed.ncbi.nlm.nih.gov/16699274/) | 2006 | Review | Digestive Diseases | 바이러스성 간염의 기존·신규 치료. 아데포비어는 B형 간염에만 허가, C형 간염에는 인터페론과 리바비린을 사용 |
| [24797262](https://pubmed.ncbi.nlm.nih.gov/24797262/) | 2014 | 미분류 | Viral Immunology | 항바이러스 치료 중단 후 HBeAg 혈청전환과 연관된 사이토카인 양상 |
| [25027705](https://pubmed.ncbi.nlm.nih.gov/25027705/) | 2014 | Review | Minerva Gastroenterol Dietol | B형·C형 간염 항바이러스제가 신기능에 미치는 영향 |
| [22370225](https://pubmed.ncbi.nlm.nih.gov/22370225/) | 2012 | 미분류 | Orv Hetil | 헝가리 B·C·D형 간염 진단·치료 합의 지침 |
| [31572002](https://pubmed.ncbi.nlm.nih.gov/31572002/) | 2019 | 미분류 | Cancer Manag Res | HBV 관련 소형 간세포암에서 뉴클레오시드(티드) 유사체 치료와 생존 |

위 문헌은 어느 것도 C형 간염에서의 아데포비어 효과를 평가하지 않았습니다.

<!-- review:begin kr-lic-20261105-adefovir_dipivoxil-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “전체 9건이 모두 단일제로 유효하며, 이 중 주요 5건만 표시했습니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-adefovir_dipivoxil-1 -->

<!-- review:begin kr-lt-20261225-adefovir_dipivoxil-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Adefovir Dipivoxil을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00347009](https://clinicaltrials.gov/study/NCT00347009) | Adefovir Dipivoxil For The Treatment Of Patients With Chronic Hepatitis B Related Advanced Fibrosis Or Cirrhosis | Phase 4 | Completed | 155 | GSK Investigational Site | 2005-05 – 2009-09 |
| [NCT00403585](https://clinicaltrials.gov/study/NCT00403585) | Study of Adefovir Dipivoxil for Korean Patients With Chronic Hepatitis B(CHB) Who Have Completed ADF 103814 | Phase 4 | Completed | 80 | GSK Investigational Site | 2006-07 – 2008-04 |
| [NCT01264354](https://clinicaltrials.gov/study/NCT01264354) | An Open Study to Evaluate the Efficacy, Safety of Clevudine Monotherapy or Adefovir and Clevudine Combination in Patients With Chronic Hepatitis B | Phase 4 | Completed | 60 | Samsung Medical Center | 2010-03 – 2013-02 |
| [NCT00641082](https://clinicaltrials.gov/study/NCT00641082) | A Double-Blind Randomized Clinical Trial Comparing the Safety and Antiviral Activity of 48-week Clevudine and Adefovir Dipivoxil in HBeAg(-) Chronic H… | Phase 4 | Completed | 43 | Seoul National University Bundang Hospital · Seoul National University Hospital | 2008-02 |
| [NCT00672867](https://clinicaltrials.gov/study/NCT00672867) | A Pilot Study to Evaluate the Safety and Efficacy of Clevudine or Adefovir Patients With LC-B | Phase 3 | Completed | 102 | Samsung Medical Center | 2007-12 – 2014-09 |
| [NCT00376259](https://clinicaltrials.gov/study/NCT00376259) | Study of Combination Therapy With LdT Plus Adefovir Versus Adefovir Alone | Phase 3 | Terminated | 43 | Seoul | 2007-01 |
| [NCT00115245](https://clinicaltrials.gov/study/NCT00115245) | Telbivudine Versus Adefovir Dipivoxil in Adults With HBegAg-Positive, Compensated Chronic Hepatitis B | Phase 3 | Completed | – | Seoul | 2004-11 – 2006-08 |
| [NCT01581242](https://clinicaltrials.gov/study/NCT01581242) | A Clinical Trial to Investigate the Pharmacokinetic Drug-drug Interaction of Clevudine and Adefovir Dipivoxil After Oral Administration in Healthy Mal… | Phase 1 | Completed | 42 | Clinical Trial Center, Seoul National University Hospital | 2012-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 8건이 확인되었고 그중 8건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-adefovir_dipivoxil-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201003206 | 헵큐어정10밀리그램(아데포비어디피복실) | 흰색 내지 회백색의 원형 정제 | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003206/EE) | 유효 |
| 201003191 | 부광아데포비어정10밀리그램(아데포비어디피복실) | 백색 또는 회백색 원형 정제 | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003191/EE) | 유효 |
| 201003213 | 헵세비어정10밀리그램(아데포비어디피복실) | 흰색 내지 회백색의 원형 정제 | 동아에스티(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003213/EE) | 유효 |
| 201508403 | 헵세비르정10밀리그램(아데포비어디피복실) | 흰색 내지 회백색의 원형 정제 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201508403/EE) | 유효 |
| 201003199 | 아뎁틴정10밀리그램(아데포비어디피복실) | 흰색 내지 회백색의 원형 정제 | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003199/EE) | 유효 |

위 표는 허가 12건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-adefovir_dipivoxil-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Adefovir Dipivoxil의 자료에는 허가 12건이 있고, 그중 9건이 유효하며 3건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M101796]아데포비어디피복실 | 9 |
| 업체 | 에이치케이이노엔(주) | 1 |
| 업체 | 부광약품(주) | 1 |
| 업체 | 동아에스티(주) | 1 |
| 업체 | 하나제약(주) | 1 |
| 업체 | 제일약품(주) | 1 |
| 업체 | 그 밖에 4종 | 4 |
| 제형 구성 | 단일제 | 9 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 9건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-adefovir_dipivoxil-1 -->

## 안전성 고려사항

- **금기(지식 그래프 기반, 허가사항 본문 아님)**: 신장 질환, 화농성 요관(pyoureter), 비만 질환, 단일유전자 비만, 지방간 질환, 비알코올성 지방간염, 젖산산증이 연관 질환으로 표시되어 있습니다.
- **신독성**: HIV 대상 연구에서 고용량(120 mg)은 용량 제한 신독성을 보였고, B형 간염 장기 치료에서도 신기능과 인산염 모니터링이 필요합니다.
- **약물 상호작용**: 조회된 상호작용은 총 25건이며, 모두 중증도 등급은 '미상'입니다. 대표적으로 판토프라졸, 오메프라졸, 란소프라졸, 라베프라졸, 라니티딘, 파모티딘, 모르핀, 와파린, 헤파린, 이부프로펜, 프레드니솔론, 카나마이신, 메토클로프라미드, 리도카인, 염화칼륨, 락툴로오스 등이 있습니다.

허가사항의 경고·금기 본문은 이 보고서용 자료에 없으므로 허가사항을 직접 확인하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
C형 간염에 대한 임상시험이 없고 문헌도 모두 B형 간염 중심이어서 근거 수준이 L5입니다. 아데포비어는 DNA 중합효소를 억제하는 약이라 RNA 바이러스인 HCV에 작용할 기전적 근거가 없고, 이미 효과가 입증된 DAA 치료제가 있어 재창출 필요성도 낮습니다.

**진행하려면 필요한 것:**
- HCV 복제체(replicon) 등 전임상 연구에서 아데포비어의 항HCV 활성 확인 (현재 이를 시사하는 자료 없음)
- 한국 허가사항 본문(적응증, 경고, 금기) 확보
- 작용 기전(MOA) 데이터 보완

참고로 같은 약물의 다른 예측 중 **B형 간염**은 Phase 3 시험이 여러 건 완료되어 근거 수준이 L1입니다. 다만 이는 기존 허가 적응증이므로 신규 재창출이 아닙니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “전체 9건이 모두 단일제로 유효하며, 이 중 주요 5건만 표시했습니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: adefovir dipivoxil prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=08e07fae-3191-b6a3-c894-d3a8cc53923f) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 9건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 8건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

