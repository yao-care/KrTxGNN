---
layout: default
title: Minocycline Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 633
evidence_level: L5
indication_count: 2
drugbank_id: DB01017
monitor_inn: "Minocycline"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis"]
last_modified_at: 2026-12-19
description: "Minocycline Hydrochloride: 예측 신규 적응증 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Minocycline Hydrochloride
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

## Minocycline Hydrochloride: 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## 한 문장 요약

Minocycline Hydrochloride는 테트라사이클린계 항생제로, 한국에서 캡슐제와 치과용 연고제 등으로 허가되어 있습니다.
TxGNN 모델은 **점상 상피성 각결막염(punctate epithelial keratoconjunctivitis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험과 문헌은 0건**입니다.
따라서 이 예측은 모델 단계의 가설로 보아야 합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200085/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200410457/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500078/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503299/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202203142/EE);  |
| 예측 신규 적응증 | 점상 상피성 각결막염 (punctate epithelial keratoconjunctivitis) |
| TxGNN 예측 점수 | 0.9963 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 9건 / 전체 9건) |
| 허가증 수 | 9건 (유효 9건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Minocycline Hydrochloride의 작용 기전(비공식 번역): “세균 70S 리보솜 억제제”. 영어 원문: "Bacterial 70S ribosome inhibitor" ([ChEMBL CHEMBL1200881 (minocycline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200881), CC BY-SA 3.0; 확인일 2026-12-19). 다만 일반적으로 알려진 바에 따르면, minocycline은 항균 작용과 함께 항염증 및 기질금속단백분해효소(MMP) 억제 작용을 가진 테트라사이클린계 약물입니다.

이러한 성질은 안구 표면의 염증과 각막 상피 손상에 관여할 수 있어, 기전상 점상 상피성 각결막염에도 적용 가능할 수 있다는 가설이 가능합니다. 그러나 이 연관성은 가설 수준이며, 제공된 데이터에서 이를 뒷받침하는 임상시험이나 문헌은 확인되지 않았습니다. 기존 적응증과의 유사성 분석도 아직 이루어지지 않았습니다.

참고로 동일 약물에 대해 예측된 다른 질환(노출성 각막염)도 있으나, 이 보고서의 주된 평가 대상은 아닙니다.

<!-- review:begin kr-lt-20261225-minocycline_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Minocycline Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06120140](https://clinicaltrials.gov/study/NCT06120140) | Enhanced Dermatological Care to Reduce Rash and Paronychia in Epidermal Growth Factor Receptor (EGRF)-Mutated Non-Small Cell Lung Cancer (NSCLC) Treat… | Phase 2 | Active Not Recruiting | 305 | Chungbuk National University Hospital · Gachon University Gil Medical Center · Severance Hospital Yonsei University Health System | 2024-02-16 – 2030-06-30 |
| [NCT01600625](https://clinicaltrials.gov/study/NCT01600625) | Effects of Minocycline on Cytokine Levels in Severe Meibomian Gland Dysfunction | N/A | Completed | 46 | Severance Hospital | 2011-11 – 2013-03 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-minocycline_hydrochloride-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198501028 | 미노씬캡슐50mg(미노사이클린염산염) | 노란색의 가루가 든 상부 주홍색, 하부 미황색 불투명의 경질캡슐 | 에스케이케미칼(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198501028/EE) | 유효 |
| 200200085 | 미노클린치과용연고(미노사이클린염산염) | 황색 - 진한 황갈색의 연고제 | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200085/EE) | 유효 |
| 200410457 | 페리오클린치과용연고(미노사이클린염산염) | 담황색 연고제로 구강용 시린지에 충전되어 있음 | 바이머 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200410457/EE) | 유효 |
| 201503299 | 미노큐어치과용연고(미노사이클린염산염) | 황색-진한 황갈색의 연고제 | (주)나이벡 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503299/EE) | 유효 |
| 201604890 | 트리톤치과용연고(미노사이클린염산염) | 노란색의 연고제 | 주식회사제뉴원사이언스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201604890/EE) | 유효 |

위 표는 허가 9건 중 5건입니다.

<!-- licenses:end -->

이 외에도 단일 성분 허가가 3건 있으며, 미노사이클린과 메트로니다졸 복합 치과용 연고 1건이 별도로 허가되어 있습니다. 복합제의 허가 내용은 단일 성분 약물의 허가 현황으로 해석하지 않습니다.

<!-- review:begin kr-lf-20261225-minocycline_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Minocycline Hydrochloride의 자료에는 허가 9건이 있고, 그중 9건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223036]미노사이클린염산염 | 8 |
| 주성분 (MFDS 원문) | 미노사이클린염산염이수화물/메트로니다졸벤조산염 | 1 |
| 업체 | 동국제약(주) | 1 |
| 업체 | 바이머 | 1 |
| 업체 | 주식회사더유제약 | 1 |
| 업체 | (주)나이벡 | 1 |
| 업체 | (주)메디카코리아 | 1 |
| 업체 | 그 밖에 4종 | 4 |
| 제형 구성 | 단일제 | 8 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 9건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-minocycline_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 매우 높지만 계산상의 예측일 뿐이며, 점상 상피성 각결막염을 직접 다룬 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 작용 기전 데이터와 안전성 정보도 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고 및 금기 정보 확보
- 상세 작용 기전(MOA) 데이터 확보
- 점상 상피성 각결막염에서 minocycline의 효과를 다룬 전임상 또는 임상 연구 문헌 검토
- 안구 적용 시 필요한 투여 경로 및 제형의 적합성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1200881 (minocycline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200881) |
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1200881 (minocycline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200881) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 9건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

