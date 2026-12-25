---
layout: default
title: Ephedra Herb
parent: 모델 예측만 (L5)
nav_order: 406
evidence_level: L5
indication_count: 2
drugbank_id: DB01364
monitor_inn: "Ephedrine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia"]
last_modified_at: 2026-12-20
description: "Ephedra Herb: 예측 신규 적응증 비강 질환 (nasal cavity disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Ephedra Herb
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

## Ephedra Herb: 비강 질환 (nasal cavity disease)
{: .text-alpha }

## 한 문장 요약

Ephedra Herb(마황)는 에페드린과 슈도에페드린을 함유한 생약 성분으로, 한국에서는 여러 한방 복합제의 구성 성분으로 허가되어 있습니다.
TxGNN 모델은 **비강 질환(nasal cavity disease)**에 효과가 있을 수 있다고 예측합니다.
다만 이 질환을 직접 다룬 임상시험은 없고, 관련성이 낮은 문헌 2편만 확인되어 근거는 모델 예측 수준에 머뭅니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401444/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202103615/EE); 이 약은 기침, 가래, 천식에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198901461/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200201673/EE); https://nedrug.mfds.go.kr/pbp/cmn/p |
| 예측 신규 적응증 | 비강 질환 (nasal cavity disease) |
| TxGNN 예측 점수 | 0.9990 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ephedra Herb 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “에페드린 황산염은 α- 및 β-아드레날린 수용체에 작용제로서 직접 작용하고 교감신경 뉴런으로부터 노르에피네프린의 방출을 간접적으로 유발하는 교감신경 흥분성 아민이다. 알파- 및 베타-아드레날린 수용체의 직접적인 활성화에 의한 승압 효과는 동맥압, 심박출량 및 말초 저항의 증가에 의해 매개된다.” 영어 원문: "Ephedrine sulfate is a sympathomimetic amine that directly acts as an agonist at α- and β-adrenergic receptors and indirectly causes the release of norepinephrine from sympathetic neurons. Pressor effects by direct alpha- and beta-adrenergic receptor activation are mediated by increases in arterial pressures, cardiac output, and peripheral resistance." ([DailyMed: Emerphed Pfs (ephedrine sulfate) prescribing information, Nexus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14601778-93ac-43ec-b66b-5a942317133f), 버전 2024-09-16; 확인일 2026-12-20). 알려진 정보에 따르면 마황은 에페드린과 슈도에페드린 같은 교감신경 작용 알칼로이드를 함유하며, 이들은 알파 아드레날린 작용과 노르에피네프린 유리를 통해 작용합니다.

비점막 혈관의 알파-1 매개 수축은 충혈을 줄일 수 있어, 비염에서 코막힘을 완화하는 기전으로 생물학적으로 일관됩니다. 에페드린과 슈도에페드린이 비충혈 제거제로 쓰인다는 점도 이 가설과 부합합니다.

다만 이 논리는 분리된 알칼로이드에 대한 것이며, 생약 전체에 대한 근거는 제한적입니다. 0.9990이라는 높은 점수는 계산상의 예측일 뿐 임상 근거를 대신하지 못합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [11789239](https://pubmed.ncbi.nlm.nih.gov/11789239/) | 2000 | 예비 임상 관찰(비대조) | Zhongguo Zhong Xi Yi Jie He Za Zhi | 비염 스프레이(복합제, 마황이 성분 중 하나일 가능성)의 만성 비염 효과를 관찰한 예비 연구. 초록에는 결과가 기재되어 있지 않음 |
| [14211229](https://pubmed.ncbi.nlm.nih.gov/14211229/) | 1964 | 기타 | Svenska Lakartidningen | 비강 내 N-하이드록시에틸프로메타진과 에페드린 염산염 복합제의 실험적 임상 시험. 마황 단독이 아니며 초록 없음 |

두 문헌 모두 마황 단독 생약을 평가한 것이 아니어서 직접적인 근거로 보기 어렵습니다.

<!-- review:begin kr-lt-20261225-ephedra_herb-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ephedra Herb을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06257316](https://clinicaltrials.gov/study/NCT06257316) | Appropriate Dosage of Vasopressor in Neonates and Infants | Phase 4 | Recruiting | 132 | Seoul National University Hospital | 2024-02-15 – 2028-02-28 |
| [NCT02522858](https://clinicaltrials.gov/study/NCT02522858) | Anticholinergic Premedication for Sedation With Dexmedetomidine During Spinal Anesthesia | Phase 4 | Completed | 120 | Inje University Seoul Paik Hospital, Seoul, Korea | 2015-08 – 2016-01 |
| [NCT03984526](https://clinicaltrials.gov/study/NCT03984526) | Atropine or Ephedrine Pretreatment for Preventing Bradycardia in Elderly Patients | Phase 4 | Completed | 102 | Ajou universitiy school of medicine | 2019-06-25 – 2020-09-15 |
| [NCT02476981](https://clinicaltrials.gov/study/NCT02476981) | Comparison of Remifentanil and Dexmedetomidine for Monitored Anaesthesia Care During Vertebroplasty and Kyphoplasty | N/A | Completed | 75 | Hallym University Sacred Heart Hospital | 2012-08 – 2014-10 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 4건이 확인되었고 그중 4건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ephedra_herb-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 195900045 | 자모 | 적갈색의 감미가 있는 연조엑스제이다. | 정우신약(주) | — | 유효 |
| 198000358 | 한신마행감석탕엑스과립 | 본 품은 회갈색의 과립제이다. | (주)한국신약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198000358/EE) | 유효 |
| 198300660 | 신텍스소청룡탕엑스과립 | 회갈색 과립제 | 한국신텍스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198300660/EE) | 유효 |
| 198500296 | 한해산(소청룡탕엑스과립) | 담갈색의 과립제 | 신화제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198500296/EE) | 유효 |
| 198901461 | 신텍스마행의감탕엑스과립 | 황갈색의 과립제 | 한국신텍스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198901461/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

위 허가는 모두 복합제이며, 단일 성분 허가는 확인되지 않았습니다. 허가 목록은 일부만 표시되었을 수 있습니다.

<!-- review:begin kr-lf-20261225-ephedra_herb-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ephedra Herb의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040006]감초\|[M040293]세신\|[M040445]오미자\|[M040007]건강\|[M050037]계지\|[M040523]작약\|[M040135]마황\|[M040202]반하 | 7 |
| 주성분 (MFDS 원문) | [M040006]감초\|[M040279]석고\|[M040135]마황\|[M040769]행인 | 3 |
| 주성분 (MFDS 원문) | [M051291]인삼\|[M040048]길경\|[M050058]구아이페네신\|[M040482]원지\|[M040135]마황 | 2 |
| 주성분 (MFDS 원문) | [M040048]길경\|[M050036]육계\|[M050058]구아이페네신\|[M040135]마황\|[M040769]행인\|[M051301]자소엽 | 1 |
| 주성분 (MFDS 원문) | [M040006]감초\|[M040487]의이인\|[M040135]마황\|[M040769]행인 | 1 |
| 주성분 (MFDS 원문) | [M040048]길경\|[M050058]구아이페네신\|[M040482]원지\|[M040213]인삼\|[M040135]마황 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 5종 | 5 |
| 업체 | 경방신약(주) | 5 |
| 업체 | 한국신텍스제약(주) | 4 |
| 업체 | (주)한국신약 | 2 |
| 업체 | 경진제약(주) | 2 |
| 업체 | 제일헬스사이언스(주) | 1 |
| 업체 | 그 밖에 6종 | 6 |
| 제형 구성 | 복합제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ephedra_herb-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

다만 에페드린 계열 성분은 일반적으로 고혈압, 빈맥 등 심혈관계 부작용 위험이 있어, 신규 적응증 검토 시 별도의 안전성 평가가 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 비강 질환을 직접 다룬 임상시험이나 마황 단독 문헌이 없어 근거 수준은 L5입니다.
- 기전은 그럴듯하지만, 분리된 알칼로이드에 대한 설명이며 생약 전체에 대한 근거는 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고·금기 정보 확보 (식약처 의약품안전나라에서 PDF 확인)
- 작용 기전(MOA) 데이터 보완 (DrugBank 조회)
- 비염 등 비강 질환에서 마황 또는 마황 함유 제제를 직접 평가한 임상 근거 수집
- 심혈관계 위험을 포함한 안전성 검토와 투여 경로 적합성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Emerphed Pfs (ephedrine sulfate) prescribing information, Nexus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14601778-93ac-43ec-b66b-5a942317133f) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 4건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

