---
layout: default
title: Tramadol
parent: 모델 예측만 (L5)
nav_order: 751
drugbank_id: DB00193
evidence_level: L5
indication_count: 9
monitor_inn: "Tramadol"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "juvenile idiopathic arthritis", "juvenile arthritis due to defect in LACC1", "rheumatoid nodulosis", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis"]
last_modified_at: 2026-11-24
description: "Tramadol: 예측 신규 적응증 Hunter-Thompson형 말단중간부 이형성증 (근거 수준 L5). 기존 적응증: 중등도-중증의 급·만성 통증"
---

# Tramadol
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

## Tramadol: 알려진 진통 용도에서 선천성 골이형성증(Hunter-Thompson형 말단중간부 이형성증)으로
{: .text-alpha }

## 한 문장 요약

Tramadol은 mu-오피오이드 수용체 작용과 세로토닌·노르에피네프린 재흡수 억제 작용을 가진 진통제로, 한국에서 단일 성분 제품으로 다수 허가되어 있습니다.
TxGNN 모델은 **Hunter-Thompson형 말단중간부 이형성증(acromesomelic dysplasia, Hunter-Thompson type)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 **임상시험은 0건, 문헌도 0편**입니다.
따라서 이 예측은 모델 점수만 있는 단계(L5)이며, 현재로서는 보류가 적절합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 중등도-중증의 급·만성 통증 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200713092/EE)) |
| 예측 신규 적응증 | Hunter-Thompson형 말단중간부 이형성증 |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Tramadol 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “트라마돌염산염 서방형 캡슐은 오피오이드 작용제이자 노르에피네프린 및 세로토닌 재흡수 억제제인 트라마돌을 함유한다. 작용 기전이 완전히 밝혀지지는 않았으나, 동물 시험 결과에 따르면 적어도 두 가지 상호보완적인 기전, 즉 모약물 및 M1 대사체의 뮤-오피오이드 수용체에 대한 결합과 노르에피네프린 및 세로토닌 재흡수의 약한 억제가 적용되는 것으로 보인다.” 영어 원문: "Tramadol Hydrochloride Extended-Release Capsules contain tramadol, an opioid agonist, and an inhibitor of reuptake of norepinephrine and serotonin. Although its mode of action is not completely understood, from animal tests, at least two complementary mechanisms appear applicable: binding of parent and M1 metabolite to mu-opioid receptors and weak inhibition of reuptake of norepinephrine and serotonin." ([DailyMed: Tramadol Hydrochloride Extended-Release (tramadol hydrochloride) prescribing information, Trigen Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0bc7218-3fd0-4646-96f4-25355fc84aa9), 버전 2026-01-23; 확인일 2026-11-19). 일반적으로 알려진 바에 따르면 tramadol은 mu-오피오이드 수용체 작용제이자 세로토닌·노르에피네프린 재흡수 억제제로, 통증 조절에 사용됩니다.

Hunter-Thompson형 말단중간부 이형성증은 CDMP1/GDF5 유전자 변이로 뼈 성장에 이상이 생기는 유전성 골격 질환입니다. Tramadol은 뼈 발달 경로에 작용하지 않으므로 질환 자체를 개선할 기전상 근거는 확인되지 않습니다. 증상으로서의 통증을 완화할 수는 있어도, 그 이상의 가능성을 뒷받침하는 자료는 없습니다.

높은 예측 점수(0.9999)는 TxGNN 모델(딥러닝)이 산출한 값으로, 모델이 관련 질환 간에 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아니며, 임상시험이나 문헌으로 확인된 것도 아닙니다.

같은 방식으로 예측된 다른 질환(brachyolmia-amelogenesis imperfecta 증후군, myosclerosis, brachyolmia, pseudoachondroplasia, 소아 특발성 관절염, LACC1 결핍 소아 관절염, 류마티스 결절증, 류마티스인자 양성 다관절 소아 특발성 관절염)도 모두 질환 개선 기전은 확인되지 않았고, 통증 완화라는 간접적 근거만 이론상 가능합니다.

<!-- review:begin kr-lt-20261225-tramadol-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Tramadol을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01019265](https://clinicaltrials.gov/study/NCT01019265) | A Study Comparing Norspan Patch and Oral Tramadol | Phase 4 | Completed | 170 | Asan Medical Center · Hanyang University Medical Center · National Medical Center 외 2곳 | 2008-03 – 2009-05 |
| [NCT01983111](https://clinicaltrials.gov/study/NCT01983111) | Compare the Efficacy and Safety of Norspan to Tramadol/Acetaminophen With Prolonged Postoperative Pain (PASSION) | Phase 4 | Completed | 136 | Sanggye Paik Hospital, Dept. of Orthopedic Surgery | 2013-10 – 2014-11 |
| [NCT02416804](https://clinicaltrials.gov/study/NCT02416804) | Postoperative Analgesia With Buprenorphine for Postoperative Pain Control and Quality of Life After Spinal Surgery | Phase 4 | Completed | 69 | Seoul National University Bundang Hospital | 2015-01 – 2017-02 |
| [NCT02528253](https://clinicaltrials.gov/study/NCT02528253) | A Phase 3 Study of Tanezumab for Chronic Low Back Pain | Phase 3 | Completed | 1832 | CTC Pharmacy, Seoul National University Hospital · Seoul National University Hospital · CTC Pharmacy, Severance Hospital 외 3곳 | 2015-08-18 – 2018-12-20 |
| [NCT03850587](https://clinicaltrials.gov/study/NCT03850587) | Clinical Trial of YYC301 for Treatment of Osteoarthritis of the Knee | Phase 2 | Completed | 261 | Dong-A University Hospital. · Bundang Seoul University Hospital · Gachon University Gil Medical Center 외 7곳 | 2018-08-30 – 2020-09-07 |
| [NCT02307305](https://clinicaltrials.gov/study/NCT02307305) | Does Duloxetine Reduce Chronic Pain After Total Knee Arthroplasty? | Phase 2 | Unknown | 168 | Department of Orthopaedic Surgery, Hanyang University, College of Medicine | 2014-08 – 2016-12 |
| [NCT02883569](https://clinicaltrials.gov/study/NCT02883569) | Comparative Effectiveness Study for Surgery vs. Non-Surgery in Patients With Low Back Pain | N/A | Completed | 1102 | Seoul National University Hospital | 2016-09 – 2021-12 |
| [NCT01778075](https://clinicaltrials.gov/study/NCT01778075) | A Study to Assess the Bioequivalence of a New ULTRACET Extended Release (ER) Tablet With Respect to a Marketed ULTRACET ER Tablet Under Fasted Conditi… | Phase 1 | Completed | 56 | Seoul | 2012-12 – 2013-02 |
| [NCT03775629](https://clinicaltrials.gov/study/NCT03775629) | Drug-Drug Interaction Study of "CG100650" in Healthy Volunteers | Phase 1 | Completed | 41 | Seoul National University Hospital | 2018-12-01 – 2019-04-10 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 9건이 확인되었고 그중 9건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-tramadol-1 -->

## 한국 시판 정보

허가 목록은 일부일 수 있으며, 아래는 그중 주요 5건입니다. 허가 적응증 본문은 정리된 데이터에 포함되어 있지 않아 허가 문서 링크로만 확인됩니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200713092 | 트라칸정 | 연한 황색의 장방형 필름코팅정제 | 성원애드콕제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200713092/EE) | 유효 |
| 202201142 | 울트라셋세미정 | 연한 노란색의 장방형 필름코팅정제 | (주)한국얀센 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202201142/EE) | 유효 |
| 198300327 | 트리돌캡슐50mg(트라마돌염산염) | 백색내지 미황색의 미세한 분말이 충진된 상 : 녹색, 하 : 담황색 경질… | (주)유한양행 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198300327/EE) | 유효 |
| 198600090 | 타마돌주사(트라마돌염산염) | 무색투명한 액이 들어있는 무색 투명한 앰플제. | 동광제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198600090/EE) | 유효 |
| 201600211 | 트라놀주(트라마돌염산염) | 무색투명한 앰플내의 무색의 액이 들어있는 주사제 | (주)테라젠이텍스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201600211/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-tramadol-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Tramadol의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040353]아세트아미노펜\|[M255410]트라마돌염산염 | 6 |
| 주성분 (MFDS 원문) | [M040353]아세트아미노펜\|[M222893]트라마돌염산염 | 6 |
| 주성분 (MFDS 원문) | [M222893]트라마돌염산염 | 6 |
| 주성분 (MFDS 원문) | [M080418]염산트라마돌 | 1 |
| 주성분 (MFDS 원문) | [M255410]트라마돌염산염 | 1 |
| 업체 | 동광제약(주) | 2 |
| 업체 | 성원애드콕제약(주) | 1 |
| 업체 | (주)한국얀센 | 1 |
| 업체 | 맥널티제약(주) | 1 |
| 업체 | (주)에이프로젠바이오로직스 | 1 |
| 업체 | 그 밖에 14종 | 14 |
| 제형 구성 | 복합제 | 12 |
| 제형 구성 | 단일제 | 8 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-tramadol-1 -->

## 안전성 고려사항

- **약물 상호작용**: 조회된 상호작용은 총 100건이며, 그중 일부를 아래에 정리했습니다.
  - 주요(Major) 등급: Alvimopan, Bupropion, Cisapride, Dexfenfluramine, Diethylpropion, Dolasetron, Dronabinol, Ephedrine, Fenfluramine
  - 중등도(Moderate) 등급: Atropine, Bisacodyl, Castor oil, Cimetidine, Clarithromycin, Clidinium, Dicyclomine, Eliglustat, Eluxadoline, Famotidine, Glycerin
- **소아 사용 관련 주의**: 소아 특발성 관절염 등 소아 질환이 예측된 경우, 소아에서의 오피오이드 사용은 호흡억제와 CYP2D6 초고속 대사 문제 등 안전성 우려가 있으며 tramadol에는 소아 사용 제한이 있습니다.

주요 경고와 금기 등 그 외 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측된 질환에 대한 임상시험과 문헌이 없고, 질환 개선 기전도 확인되지 않아 근거는 모델 점수뿐입니다. 소아 관련 예측 질환에서는 안전성 우려도 있습니다.

**진행하려면 필요한 것:**
- 허가사항(적응증, 경고, 금기) 원문 확보 및 분석
- 작용 기전 데이터 보강 (DrugBank 조회)
- 예측 질환에 대한 전임상 또는 임상 근거 탐색
- 증상 완화 목적의 사용을 검토할 경우, 대상 질환별 통증 관리 필요성과 소아 안전성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Tramadol Hydrochloride Extended-Release (tramadol hydrochloride) prescribing information, Trigen Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0bc7218-3fd0-4646-96f4-25355fc84aa9) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 9건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

