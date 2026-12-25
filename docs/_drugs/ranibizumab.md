---
layout: default
title: Ranibizumab
parent: 모델 예측만 (L5)
nav_order: 643
evidence_level: L5
indication_count: 8
monitor_inn: "RANIBIZUMAB"
predicted_indications: ["immature cataract", "tetanic cataract", "mature cataract", "craniostenosis cataract", "nuclear senile cataract", "cortical cataract", "senile cataract", "hemorrhagic disease of newborn"]
last_modified_at: 2026-11-24
description: "Ranibizumab: 예측 신규 적응증 미성숙 백내장 (근거 수준 L5). 기존 적응증: 1. 신생혈관성 (습성) 연령관련 황반변성의 치료 2. 당뇨병성 황반부종에 의한 시력 손상의 치료 3…"
---

# Ranibizumab
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## Ranibizumab: 안과 질환(신생혈관성 망막 질환)에서 미성숙 백내장으로
{: .text-alpha }

## 한 문장 요약

Ranibizumab은 항VEGF-A 항체 절편으로, 한국에서 안과용 유리체강내 주사제로 허가되어 있습니다.
TxGNN 모델은 **미성숙 백내장(Immature Cataract)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험이나 문헌은 없어 **모델 예측만 존재하는 상태(L5)**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 신생혈관성 (습성) 연령관련 황반변성의 치료 2. 당뇨병성 황반부종에 의한 시력 손상의 치료 3. 증식성 당뇨망막병증의 치료 4. 망막정맥폐쇄성 황반부종에 의한 시력 손상의 치료 5. 맥락막 신생혈관 형성에 따른 시력 손상의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203870/EE)) |
| 예측 신규 적응증 | 미성숙 백내장 |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 6건 / 전체 6건) |
| 허가증 수 | 6건 (유효 6건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ranibizumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “라니비주맙 제품은 생물학적 활성을 갖는 절단형 분자인 VEGF110을 포함한 VEGF-A 활성형의 수용체 결합 부위에 결합한다. VEGF-A는 안구 혈관신생 및 혈관 폐쇄 모델에서 신생혈관 형성과 누출을 유발하는 것으로 확인되었으며, 신생혈관성 AMD, mCNV, DR, DME 및 RVO 후 황반부종의 병태생리에 기여하는 것으로 생각된다.” 영어 원문: "Ranibizumab products bind to the receptor binding site of active forms of VEGF-A, including the biologically active, cleaved form of this molecule, VEGF110. VEGF-A has been shown to cause neovascularization and leakage in models of ocular angiogenesis and vascular occlusion and is thought to contribute to pathophysiology of neovascular AMD, mCNV, DR, DME and macular edema following RVO." ([DailyMed: Nufymco (ranibizumab-leyk) prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=05ed75bc-ae21-480b-9be4-cbc51689dd8a), 버전 2026-11-05; 확인일 2026-11-19). 알려진 정보에 따르면 ranibizumab은 VEGF-A를 차단하는 항체 절편으로, 안과 영역의 비정상 혈관신생과 혈관 누출을 줄이는 데 사용됩니다.

그러나 백내장은 수정체 혼탁이 본질이며, 노화에 따른 산화 변화나 결정체(crystallin) 응집, 칼슘 대사 이상 등이 주된 원인입니다. VEGF 차단이 이 과정에 관여한다는 근거는 확립되어 있지 않습니다. 오히려 백내장은 유리체강내 주사 후 발생할 수 있는 이상반응으로 보고되는 경우가 더 많습니다.

따라서 TxGNN 모델(딥러닝)의 높은 점수(0.9999)는 모델이 관련 질환 간에 학습한 유사성을 반영한 것일 수 있으며 생물학적 근거는 아닙니다. 기전적으로 타당하다고 판단할 근거는 현재 없습니다.

같은 점수대의 다른 예측(tetanic cataract, mature cataract, craniostenosis cataract, nuclear senile cataract, cortical cataract, senile cataract)도 모두 같은 한계를 가집니다. 이들을 포함한 상위 예측은 모두 백내장 계열로, 이 약물의 치료 효과를 직접 보여주는 연구는 확인되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

참고로 순위 8번 예측(신생아 출혈성 질환)에서 확인된 시험은 다른 질환을 대상으로 한 것이어서 이 보고서의 예측 질환과는 무관합니다.

## 문헌 근거

미성숙 백내장을 직접 다룬 문헌은 없습니다. 참고로, 같은 백내장 계열의 다른 예측에서 검색된 문헌은 다음과 같으며, 모두 백내장 치료 효과를 지지하지 않는 간접 근거입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [40790176](https://pubmed.ncbi.nlm.nih.gov/40790176/) | 2025 | 코호트/임상 연구 | BMC Ophthalmology | 당뇨황반부종이 있는 성숙 백내장 눈에서 백내장 수술과 ranibizumab 병용 결과를 비교(백내장이 아닌 망막 질환이 치료 목표) |
| [30666092](https://pubmed.ncbi.nlm.nih.gov/30666092/) | 2019 | 메타분석 | Drug Des Devel Ther | 황반부종에서 스테로이드 임플란트와 ranibizumab 비교 |
| [30593547](https://pubmed.ncbi.nlm.nih.gov/30593547/) | 2018 | 네트워크 메타분석 | BMJ Open | 망막중심정맥폐쇄에 따른 황반부종에서 항VEGF와 스테로이드 비교 |
| [38476863](https://pubmed.ncbi.nlm.nih.gov/38476863/) | 2024 | 증례 보고 | Case Rep Ophthalmol | ranibizumab 유리체강내 주사 후 수정체낭 차단 증후군 발생(이상반응 보고) |
| [30606142](https://pubmed.ncbi.nlm.nih.gov/30606142/) | 2019 | 증례 보고 | BMC Ophthalmology | 덱사메타손 임플란트 주사 후 백내장이 성숙 단계로 빠르게 진행(ranibizumab과 무관) |

<!-- review:begin kr-lt-20261225-ranibizumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ranibizumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01846273](https://clinicaltrials.gov/study/NCT01846273) | Visual Outcome in Patients With Symptomatic Macular Polypoidal Choroidal Vasculopathy (PCV) Treated With Either Ranibizumab as Monotherapy or Combined… | Phase 4 | Completed | 321 | Novartis Investigative Site | 2013-08-07 – 2017-03-02 |
| [NCT00674323](https://clinicaltrials.gov/study/NCT00674323) | Efficacy and Safety of Verteporfin Added to Ranibizumab in the Treatment of Symptomatic Macular Polypoidal Choroidal Vasculopathy | Phase 4 | Completed | 61 | Novartis Investigative Site | 2008-04 |
| [NCT01810042](https://clinicaltrials.gov/study/NCT01810042) | Indocyanine Angiographic Changes of Choroidal Neovascularization by Ranibizumab | Phase 4 | Completed | 49 | Pusan National University Hospital · Haeundae Baik Hospital | 2010-10 – 2013-02 |
| [NCT02976194](https://clinicaltrials.gov/study/NCT02976194) | Intraocular Cytokine in Recurrence of Polypoidal Choroidal Vasculopathy | Phase 4 | Unknown | 28 | Pusan National University Yangsan Hospital · Pusan National University Hospital | 2016-11-22 – 2020-01 |
| [NCT02944227](https://clinicaltrials.gov/study/NCT02944227) | Efficacy of Fixed Monthly Dosing of Ranibizumab in Neovascular Age-related Macular Degeneration | Phase 4 | Completed | 20 | Seoul National University Hospital | 2016-03-03 – 2017-08-21 |
| [NCT01795209](https://clinicaltrials.gov/study/NCT01795209) | Ranibizumab for Macular Edema Secondary to Branch Retinal Vein Occlusion in Patients With Fair Vision | Phase 4 | Terminated | 19 | Seoul National University Bundang Hospital · Samsung Medical Center | 2013-01 – 2017-12 |
| [NCT03759860](https://clinicaltrials.gov/study/NCT03759860) | Laser (Selective Retina Therapy) and Drug Combined Intervention in Clinically Significant Diabetic Macular Edema | Phase 4 | Unknown | 12 | Hallym University Kangnam Sacred Heart Hospital | 2018-01-08 – 2020-07-30 |
| [NCT00637377](https://clinicaltrials.gov/study/NCT00637377) | Vascular Endothelial Growth Factor (VEGF) Trap-Eye: Investigation of Efficacy and Safety in Wet Age-Related Macular Degeneration (AMD) | Phase 3 | Completed | 1240 | Seongnam · Incheon · Seoul | 2008-04 – 2011-08 |
| [NCT04757610](https://clinicaltrials.gov/study/NCT04757610) | OPT-302 With Ranibizumab in Neovascular Age-related Macular Degeneration (nAMD) | Phase 3 | Terminated | 986 | ShORe Investigational Site | 2021-03-12 – 2025-03-31 |
| [NCT02462928](https://clinicaltrials.gov/study/NCT02462928) | A Safety and Efficacy Study of Abicipar Pegol in Participants With Neovascular Age-related Macular Degeneration | Phase 3 | Completed | 939 | Seoul National University Bundang Hospital · The Catholic Univ. Of Seoul St. Mary's Hospital · Asan Medical Center 외 2곳 | 2015-06-25 – 2019-06-19 |
| [NCT03150589](https://clinicaltrials.gov/study/NCT03150589) | A Study to Compare SB11 (Proposed Ranibizumab Biosimilar) to Lucentis in Subjects With Neovascular Age-related Macular Degeneration (AMD) | Phase 3 | Completed | 705 | Pusan National University Hospital · Yeungnam University Hospital · Seoul National University Bundang Hospital 외 4곳 | 2018-03-14 – 2019-12-09 |
| [NCT01948830](https://clinicaltrials.gov/study/NCT01948830) | Randomized Study for Efficacy and Safety of Ranibizumab 0.5mg in Treat-extend and Monthly Regimens in Patients With nAMD | Phase 3 | Completed | 650 | Novartis Investigative Site | 2013-12-17 – 2015-11-19 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 33건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ranibizumab-1 -->

## 한국 시판 정보

허가 적응증 본문은 이번 데이터에 텍스트로 포함되지 않고 허가 문서 링크만 제공되어 표에서는 생략했습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202203870 | 루센비에스주10밀리그램/밀리리터(라니비주맙) | 투명하거나 유백광이 있는 무색 또는 엷은 황색의 액이 무색 투명한 바이알… | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203870/EE) | 유효 |
| 202202008 | 아멜리부주10밀리그램/밀리리터(라니비주맙,유전자재조합) | 투명하거나 유백광이 있는 무색 또는 엷은 황색의 액이 무색투명한 바이알에… | 삼성바이오에피스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202202008/EE) | 유효 |
| 201607376 | 루센티스프리필드시린지(0.5mg/0.05mL)(라니비주맙) | 투명하거나 유백광이 있는 무색 또는 엷은 황색의 주사액이 충전되어 있는… | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201607376/EE) | 유효 |
| 202301618 | 루센비에스프리필드시린지(라니비주맙) | 투명하거나 유백광이 있는 무색 또는 엷은 황색의 주사액이 충전되어 있는… | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202301618/EE) | 유효 |
| 202402591 | 아멜리부프리필드시린지(0.5mg/0.05mL)(라니비주맙) | 투명하거나 유백광이 있는 무색 또는 엷은 황색의 액이 무색투명한 프리필드… | 삼성바이오에피스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402591/EE) | 유효 |

위 표는 허가 6건 중 5건입니다.

<!-- licenses:end -->

위 5건 외에 루센티스주 10mg/mL(허가번호 200708787, 한국노바티스, 바이알 주사제)가 있어 총 6건입니다.

<!-- review:begin kr-lf-20261225-ranibizumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ranibizumab의 자료에는 허가 6건이 있고, 그중 6건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M215125]라니비주맙 | 6 |
| 업체 | (주)종근당 | 2 |
| 업체 | 삼성바이오에피스(주) | 2 |
| 업체 | 한국노바티스(주) | 2 |
| 제형 구성 | 단일제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 6건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ranibizumab-1 -->

## 안전성 고려사항

- **지식 그래프 상 금기 관계**: 안구 감염성 질환, 결막염 (허가 문서가 아닌 지식 그래프 기반 정보)

허가사항의 경고 및 금기 정보는 이번 데이터에서 확인되지 않았으므로 허가사항을 참조하세요. 약물 상호작용 정보도 확인되지 않았습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
미성숙 백내장에 대한 직접적인 임상시험이나 문헌이 없고, 항VEGF 작용으로 수정체 혼탁을 치료할 수 있다는 기전적 근거도 없습니다. 오히려 주사 후 수정체 관련 이상반응이 보고되어 있어 현 시점에서는 진행을 권고하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가 문서(허가 적응증, 경고, 금기)를 확보하여 안전성 검토 수행
- DrugBank 등에서 작용 기전 데이터 보완
- 백내장 치료 가능성을 뒷받침하는 전임상 연구 또는 기전 연구
- 이 질환을 직접 대상으로 한 임상시험 또는 문헌 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Nufymco (ranibizumab-leyk) prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=05ed75bc-ae21-480b-9be4-cbc51689dd8a) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 6건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

