---
layout: default
title: Itraconazole
parent: 모델 예측만 (L5)
nav_order: 444
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Itraconazole: 예측 신규 적응증 폐포자충증 (Pneumocystosis) (근거 수준 L5). 기존 적응증: 1. 칸디다성 질염 2. 어루러기 3. 피부사상균에 의한 체부백선, 고부백선(완선), 수부백선, 족부백선…"
monitor_inn: "ITRACONAZOLE"
predicted_indications: ["pneumocystosis"]
---

# Itraconazole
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

## Itraconazole: 진균 감염에서 폐포자충증(Pneumocystosis)으로
{: .text-alpha }

## 한 문장 요약

Itraconazole은 아졸계 항진균제로, 한국에서 진균 감염 치료에 사용되고 있습니다.
TxGNN 모델은 **폐포자충증(Pneumocystosis)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험은 0건**이며 **문헌 18편**은 대부분 일반 리뷰나 증례 보고로 직접적인 근거로 보기 어렵습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 칸디다성 질염 2. 어루러기 3. 피부사상균에 의한 체부백선, 고부백선(완선), 수부백선, 족부백선 4. 구강칸디다증 5. 진균성각막염 6. 손ㆍ발톱진균증 7. 다음과 같은 전신진균감염증 : 아스페르길루스증, 칸디다증, 크립토콕쿠스증(크립토콕쿠스 수막염 포함)… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201402364/EE)) |
| 예측 신규 적응증 | 폐포자충증 (Pneumocystosis) |
| TxGNN 예측 점수 | 0.9934 |
| 근거 수준 | L5 (모델 예측 중심, 직접적인 임상 연구 없음) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Itraconazole 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “시험관 내 연구에서 itraconazole은 진균 세포막의 필수 구성 성분인 ergosterol의 cytochrome P450 의존성 합성을 억제하는 것으로 입증되었다.” 영어 원문: "In vitro studies have demonstrated that itraconazole inhibits the cytochrome P450-dependent synthesis of ergosterol, which is a vital component of fungal cell membranes." ([DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0), 버전 2026-07-13; 확인일 2026-11-19). 일반적으로 itraconazole은 진균의 lanosterol 14-alpha-demethylase(CYP51)를 억제하여 에르고스테롤 합성을 차단하는 아졸계 항진균제로 알려져 있습니다.

그러나 이 기전은 폐포자충증에는 잘 맞지 않습니다. *Pneumocystis jirovecii*는 세포막의 주요 스테롤이 에르고스테롤이 아닌 콜레스테롤이어서 아졸계 약물의 활성이 제한적일 것으로 예상됩니다. 높은 TxGNN 점수는 히스토플라스마증, 아스페르길루스증 등 다른 항진균 적응증과의 네트워크 근접성을 반영했을 가능성이 크며, 폐포자충증에 대한 검증된 기전을 뜻하지는 않습니다.

표준 치료는 trimethoprim-sulfamethoxazole이며, 대체 약물로 pentamidine, atovaquone, primaquine-clindamycin이 있습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

제공된 문헌은 대부분 HIV, 이식, 호중구감소증 환자의 기회감염에 관한 일반 리뷰이며, itraconazole은 주로 다른 진균(히스토플라스마 등)과 관련해 언급됩니다. 폐포자충증에 itraconazole이 효과가 있음을 직접 보여주는 연구는 확인되지 않았습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [11737382](https://pubmed.ncbi.nlm.nih.gov/11737382/) | 2001 | 무작위 대조 임상시험(제3상, 분류 미확정) | HIV Medicine | HIV 감염 환자에서 itraconazole 캡슐의 심부 진균 감염 예방 효과를 평가한 이중맹검 위약대조 시험 |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Review | Clinical Pharmacokinetics | 항진균제 등 항감염제의 폐 상피 내층액 침투에 관한 고찰 |
| [21418688](https://pubmed.ncbi.nlm.nih.gov/21418688/) | 2010 | Review | BMJ Clinical Evidence | HIV 환자의 기회감염 1차·2차 예방 |
| [15250025](https://pubmed.ncbi.nlm.nih.gov/15250025/) | 2004 | Review | Clinical Infectious Diseases | 호중구감소성 발열의 항균 예방요법. TMP-SMX가 폐포자충 폐렴 예방에 매우 효과적임 |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Review | Drugs | *Pneumocystis carinii*를 포함한 전신 원충 감염의 치료 및 예방 |
| [8016481](https://pubmed.ncbi.nlm.nih.gov/8016481/) | 1993 | Review | Seminars in Respiratory Infections | 폐이식 후 감염의 예방, 식별 및 치료 |
| [8397916](https://pubmed.ncbi.nlm.nih.gov/8397916/) | 1993 | Review | Current Clinical Topics in Infectious Diseases | 골수이식 수혜자의 감염 예방 및 치료 |
| [26036497](https://pubmed.ncbi.nlm.nih.gov/26036497/) | 2015 | Cohort | Transplantation Proceedings | 신장이식 후 침습성 진균 감염의 단일 기관 경험 |
| [2233233](https://pubmed.ncbi.nlm.nih.gov/2233233/) | 1990 | Case series | Medicine | AIDS에서의 파종성 히스토플라스마증 임상 소견, 진단 및 치료 |
| [36891307](https://pubmed.ncbi.nlm.nih.gov/36891307/) | 2023 | Case report | Frontiers in Immunology | STAT1 변이 소아의 *T. marneffei*와 *P. jirovecii* 동시 감염 |

<!-- review:begin kr-lt-20261225-itraconazole-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Itraconazole을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00336531](https://clinicaltrials.gov/study/NCT00336531) | Efficacy of Prophylactic Itraconazole in High-Dose Chemotherapy and Autologous Hematopoietic Stem Cell Transplantation | Phase 4 | Completed | 100 | Samsung Medical Center | 2006-04 – 2008-10 |
| [NCT01282879](https://clinicaltrials.gov/study/NCT01282879) | Evaluation of Antifungal Prophylaxis on Graft-versus-host Disease (GVHD) Patients | Phase 4 | Terminated | 36 | Inje University Pusan Paik Hospital · Gachon University Gil Hospital · Inha University Hospital 외 6곳 | 2009-12 – 2010-12 |
| [NCT05579366](https://clinicaltrials.gov/study/NCT05579366) | Rinatabart Sesutecan (Rina-S, PRO1184, GEN1184) for Advanced Solid Tumors (GCT1184-01/ PRO1184-001) | Phase 1/2 | Recruiting | 952 | Korea Institute of Radiological and Medical Sciences · Korea University Anam Hospital | 2022-12-07 – 2029-03 |
| [NCT05384626](https://clinicaltrials.gov/study/NCT05384626) | A Study of Neladalkib (NVL-655) in Patients With Advanced NSCLC and Other Solid Tumors Harboring ALK Rearrangement or Activating ALK Mutation (ALKOVE-… | Phase 1/2 | Recruiting | 840 | National Cancer Center · Seoul National University Hospital · Severance Hospital Yonsei University Health System 외 1곳 | 2022-06-09 – 2028-01 |
| [NCT05150691](https://clinicaltrials.gov/study/NCT05150691) | A Phase 1/2a Study of DB-1303/BNT323 in Advanced/Metastatic Solid Tumors | Phase 1/2 | Recruiting | 796 | Seoul National University Bundang Hospital · Samsung Medical Center · National Cancer Center 외 2곳 | 2022-01-31 – 2027-10 |
| [NCT01344681](https://clinicaltrials.gov/study/NCT01344681) | Micafungin Versus Intravenous Itraconazole as Empirical Antifungal Therapy for Febrile Neutropenic Patients With Hematological Diseases | Phase 2 | Completed | 153 | Dong-A Medical Center · Severance Hospital · Korea University Guro Hospital 외 4곳 | 2011-06 – 2014-03 |
| [NCT00585195](https://clinicaltrials.gov/study/NCT00585195) | A Study Of Oral PF-02341066, A C-Met/Hepatocyte Growth Factor Tyrosine Kinase Inhibitor, In Patients With Advanced Cancer | Phase 1 | Completed | 596 | Seoul National University Hospital | 2006-04-19 – 2022-01-19 |
| [NCT06400472](https://clinicaltrials.gov/study/NCT06400472) | A Study of Sofe-M in Participants With Selected Advanced Solid Tumors | Phase 1 | Recruiting | 575 | National Cancer Center | 2024-05-20 – 2029-06 |
| [NCT03460977](https://clinicaltrials.gov/study/NCT03460977) | A Study of Mevrometostat for Treatment of Relapsed/Refractory SCLC, Castration Resistant Prostate Cancer, and Follicular Lymphoma | Phase 1 | Recruiting | 453 | Seoul National University Bundang Hospital · Seoul National University Hospital · Severance Hospital, Yonsei University Health System 외 2곳 | 2018-04-17 – 2029-07-07 |
| [NCT06084481](https://clinicaltrials.gov/study/NCT06084481) | Study to Assess Adverse Events and Change in Disease Activity in Adult Participants With Select Advanced Solid Tumor Indications Receiving Intravenous… | Phase 1 | Recruiting | 325 | Inje University Haeundae Paik Hospital /ID# 260118 · Gyeongsang National University Hospital /ID# 260408 · Chungbuk National University Hospital /ID# 256698 외 3곳 | 2023-11-09 – 2027-09 |
| [NCT03383692](https://clinicaltrials.gov/study/NCT03383692) | Study of DS-8201a for Participants With Advanced Solid Malignant Tumors | Phase 1 | Completed | 40 | Seoul National University Hospital · Samsung Medical Center | 2018-01-12 – 2023-09-11 |
| [NCT02157883](https://clinicaltrials.gov/study/NCT02157883) | Study to Assess the Effect of Itraconazole (a CYP3A4 Inhibitor) on the Pharmacokinetics of AZD9291, in Patients With EGFR Positive Non-small Cell Lung… | Phase 1 | Completed | 39 | Research Site | 2014-11-06 – 2023-05-17 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 17건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-itraconazole-1 -->

## 한국 시판 정보

허가증에는 적응증 원문이 아닌 허가사항 PDF 링크만 수록되어 있어 적응증 요약은 제공할 수 없습니다. 주요 허가 5건은 다음과 같습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202105228 | 스포라녹스캡슐(이트라코나졸) | 흰색-연한노란색의 과립의 과립이 충진된 상부 불투명한 파란색/하부 분홍색… | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202105228/EE) | 유효 |
| 201402364 | 이트릭스정(이트라코나졸) | 흰색의 달걀형 필름코팅정 | 한국휴텍스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201402364/EE) | 유효 |
| 201405281 | 씨코나졸정(이트라코나졸) | 흰색 또는 거의 흰색의 달걀형 필름코팅정 | (주)씨엠지제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201405281/EE) | 유효 |
| 200003111 | 이트라정100밀리그램(이트라코나졸) | 흰색 또는 흐린 흰색의 장방형 필름코팅정제 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200003111/EE) | 유효 |
| 200301285 | 스파졸캡슐(이트라코나졸)(수출명:IconazoleCaps.100mg,KupitralCaps.100mg) | 흰색 내지 미황색의 과립이 충진된 상부 젖빛 청색, 하부 분홍색의 경질캡… | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200301285/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

허가 중 일부는 수출용입니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261124c-itraconazole-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “전체 20건 모두 유효한 단일제 허가이며, 이 중 일부는 수출용입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목에는 단일 성분 제제와 복합 성분 제제가 함께 있습니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-itraconazole-1 -->

<!-- review:begin kr-lf-20261225-itraconazole-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Itraconazole의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M083734]이트라코나졸 | 19 |
| 주성분 (MFDS 원문) | [M083734]이트라코나졸\|[M270057]이트라코나졸고체분산체 | 1 |
| 업체 | 제이더블유중외제약(주) | 2 |
| 업체 | (주)메디카코리아 | 2 |
| 업체 | 한국휴텍스제약(주) | 1 |
| 업체 | (주)팜젠사이언스 | 1 |
| 업체 | (주)씨엠지제약 | 1 |
| 업체 | 그 밖에 13종 | 13 |
| 제형 구성 | 단일제 | 19 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-itraconazole-1 -->

## 안전성 고려사항

허가사항 기반의 경고 및 금기 정보는 확보되지 않았으므로 허가사항을 참조하세요.

- **지식 그래프 기반 금기 관련 질환(허가사항 문구 아님)**: QT 연장 증후군, torsades de pointes, 울혈성 심부전, 심근병증, 간질환 및 약물 유발 간손상, 신장 질환, 만성 폐쇄성 폐질환, 말초신경병증, 관상동맥질환, 청력 소실 등
- **약물 상호작용**(총 100건 조회, 일부 표시):
  - 주요(Major): Loperamide, Triamcinolone, Budesonide
  - 중등도(Moderate): Famotidine, Ranitidine, Omeprazole, Rabeprazole, Cimetidine, Dexamethasone, Hydrocortisone, Betamethasone, Aprepitant, Alosetron
  - 경미(Minor): Metformin, Pioglitazone, Chlorpropamide, Amphotericin B

위산억제제(H2 차단제, PPI)와는 흡수 저하 가능성이 있어 투여 시 주의가 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
폐포자충증에 대한 임상시험이 없고 문헌도 직접적인 근거가 없으며, *Pneumocystis*의 세포막 구성상 아졸계 기전이 잘 맞지 않습니다. 높은 TxGNN 점수만으로는 진행하기 어려우며, 이미 확립된 표준 치료(TMP-SMX 등)가 있습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기 포함) 확보 및 분석 (현재 안전성 선별 진행을 막는 항목)
- 작용 기전(MOA) 데이터 보완
- *Pneumocystis*에 대한 itraconazole의 전임상(in vitro/in vivo) 활성 근거
- 표준 치료 불응·불내성 환자 등 특정 집단에 대한 타당성 검토
- 이후 소규모 탐색적 임상 연구 설계 여부 판단

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0) |
| 2026-11-24 | 단일·복합 표기: “전체 20건 모두 유효한 단일제 허가이며, 이 중 일부는 수출용입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

