---
layout: default
title: Palonosetron Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 710
evidence_level: L5
indication_count: 4
drugbank_id: DB00377
monitor_inn: "Palonosetron"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "atrophoderma vermiculata", "ulerythema ophryogenesis"]
last_modified_at: 2026-12-19
description: "Palonosetron Hydrochloride: 예측 신규 적응증 편두통 (migraine disorder) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Palonosetron Hydrochloride
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Palonosetron Hydrochloride: 편두통 (migraine disorder)
{: .text-alpha }

## 한 문장 요약

Palonosetron은 5-HT3 수용체 길항제 계열의 약물입니다.
TxGNN 모델은 **편두통(migraine disorder)**에 효과가 있을 수 있다고 예측하지만, 이를 지지하는 문헌은 **1편**(약물이 오히려 편두통성 두통을 유발했다는 증례 보고)뿐이며 임상시험은 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201900325/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201801427/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201602732/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201802133/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202000799/EE);  |
| 예측 신규 적응증 | 편두통 (migraine disorder) |
| TxGNN 예측 점수 | 0.9974 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 15건) |
| 허가 건수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Palonosetron Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “팔로노세트론은 5-HT 3 수용체 길항제로서, 이 수용체에 대한 강한 결합 친화도를 가지며 다른 수용체에 대해서는 친화도가 거의 또는 전혀 없다. 암 화학요법은 특히 시스플라틴과 같은 특정 약제가 사용될 때 높은 발생률의 구역 및 구토와 연관될 수 있다.” 영어 원문: "Palonosetron is a 5-HT 3 receptor antagonist with a strong binding affinity for this receptor and little or no affinity for other receptors. Cancer chemotherapy may be associated with a high incidence of nausea and vomiting, particularly when certain agents, such as cisplatin, are used." ([DailyMed: Posfrea (palonosetron) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=13a201ba-c86d-48c5-a0e1-a3e0b4e6a2a7), 버전 2025-04-29; 확인일 2026-12-19). 다만 Palonosetron은 5-HT3 수용체 길항제로 알려져 있으며, 세로토닌 신호전달이 편두통의 병태생리에 관여한다는 점에서 기전상 연관성을 가정해 볼 수 있습니다.

그러나 이 가설을 임상적으로 뒷받침하는 자료는 없습니다. 유일하게 확인된 문헌(PMID 21132477)은 Palonosetron 투여 후 **편두통성 두통이 유발된** 증례를 보고한 것으로, 치료 효과와는 방향이 반대입니다. 두통은 5-HT3 길항제의 흔한 이상반응으로도 알려져 있습니다. 따라서 높은 예측 점수는 계산상의 예측일 뿐 임상 자료로 확인된 것이 아닙니다.

편두통 자체를 직접 연구한 시험이나 치료 효과를 보고한 문헌이 없으므로, 근거 수준은 L5로 판정했습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [21132477](https://pubmed.ncbi.nlm.nih.gov/21132477/) | 2011 | 증례 보고 | Canadian Journal of Anaesthesia | Palonosetron 투여 후 편두통성 두통이 발생한 증례 (이상반응 보고, 치료 효과 아님) |

<!-- review:begin kr-lt-20261225-palonosetron_hydrochloride-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Palonosetron Hydrochloride을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02480088](https://clinicaltrials.gov/study/NCT02480088) | Comparison of Palonosetron and Ramosetron for Preventing Patient-controlled Analgesia Related Nausea and Vomiting Following Spine Surgery; Association… | Phase 4 | Completed | 300 | Department of Anesthesiology and Pain Medicine and Anesthesia | 2014-09-22 – 2015-03-11 |
| [NCT02532634](https://clinicaltrials.gov/study/NCT02532634) | Ramosetron, Aprepitant, and Dexamethasone Versus Palonosetron, Aprepitant, and Dexamethasone | Phase 4 | Completed | 292 | St. Vincent'S Hospital · Keimyung University Dongsan Medical Center · Chungnam National University Hospita 외 7곳 | 2015-08-19 – 2018-05-08 |
| [NCT02809378](https://clinicaltrials.gov/study/NCT02809378) | The Effects of Anesthetic Techniques and Palonosetron Administration on the Incidence of PONV | Phase 4 | Completed | 150 | Ajou universiry hospital | 2016-06 – 2017-04-20 |
| [NCT01568268](https://clinicaltrials.gov/study/NCT01568268) | Therapeutic Efficacy and Safety of Palonosetron in Treatment of Postoperative Nausea and Vomiting | Phase 3 | Completed | 384 | Samsung Medical Center · Bungdang Seoul National University Hospital · Kangpook Samsung Hospital 외 1곳 | 2012-01 – 2012-06 |
| [NCT02744508](https://clinicaltrials.gov/study/NCT02744508) | Comparison of Palonosetron Versus Combination of Palonosetron and Dexamethasone for Preventing Postoperative Vomiting in Patients Receiving Fentanyl b… | N/A | Completed | 202 | Department of Anaesthesiology and Pain Medicine, Anaesthesia and Pain Research Institute, Yonsei University College of Medicine | 2015-07-24 – 2017-03-20 |
| [NCT01482468](https://clinicaltrials.gov/study/NCT01482468) | Continuous Infusion of Palonosetron for Preventing of Postoperative Nausea and Vomiting | N/A | Unknown | 132 | Incheon St Mary's hospital | 2012-03 – 2012-07 |
| [NCT01169805](https://clinicaltrials.gov/study/NCT01169805) | Prophylactic Effects of Ondansetron, Ramosetron, and Palonosetron on Patient-Controlled Analgesia Related Nausea and Vomiting After Urologic Laparosco… | N/A | Completed | 105 | Severance Hospital, Yonsei University College of Medicine | 2010-08 – 2011-06 |
| [NCT01476280](https://clinicaltrials.gov/study/NCT01476280) | Palonosetron Versus Ramosetron for the Prevention of Postoperative Nausea and Vomiting | N/A | Completed | 100 | Incheon St. Mary's hospital | 2011-05 – 2011-08 |
| [NCT01478165](https://clinicaltrials.gov/study/NCT01478165) | Comparison of TIVA (Total Intravenous Anesthesia) and TIVA Plus Palonosetron in Preventing Postoperative Nausea and Vomiting | N/A | Completed | 100 | Incheon St. Mary's hospital | 2011-09 – 2011-11 |
| [NCT01650961](https://clinicaltrials.gov/study/NCT01650961) | The Effect of Palonosetron on the QTc Interval During Perioperative Period | N/A | Completed | 100 | Seoul National University Hospital | 2012-07 – 2013-02 |
| [NCT03933605](https://clinicaltrials.gov/study/NCT03933605) | Postoperative Nausea and Vomiting After Laparoscopic Cholecystectomy | N/A | Completed | 88 | Eun kyung Choi | 2017-07-10 – 2019-02-08 |
| [NCT01952626](https://clinicaltrials.gov/study/NCT01952626) | Prevention of Intrathecal Morphine Induced Pruritus: Comparison of Ondansetron and Palonosetron | N/A | Completed | 80 | Kyungpook National Hospital | 2013-04 – 2014-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 14건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-palonosetron_hydrochloride-1 -->

## 한국 시판 정보

목록은 일부만 포함되었을 수 있으며, 허가 적응증 텍스트는 데이터에 기재되어 있지 않습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200711681 | 알록시주(팔로노세트론염산염) | 무색투명한 액이 들어있는 무색투명한 유리바이알 주사제 | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200711681/EE) | 유효 |
| 201602732 | 파록시주(팔로노세트론염산염) | 무색투명한 액이 들어있는 무색투명한 유리 바이알 주사제 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201602732/EE) | 유효 |
| 201700895 | 팔제론주(팔로노세트론염산염) | 무색 투명한 액이 들어있는 무색 투명한 유리바이알 주사제 | (주)삼양바이오팜 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201700895/EE) | 유효 |
| 201708545 | 유세트론주(팔로노세트론염산염) | 무색투명한 액이 들어있는 무색투명한 프리필드시린지 | (주)유영제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201708545/EE) | 유효 |
| 201801339 | 알록트론주(팔로노세트론염산염) | 무색투명한 액이 들어있는 무색투명한 프리필드시린지 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201801339/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-palonosetron_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Palonosetron Hydrochloride의 자료에는 허가 20건이 있고, 그중 15건이 유효하며 5건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M246059]팔로노세트론염산염 | 8 |
| 주성분 (MFDS 원문) | [M246060]팔로노세트론염산염 | 6 |
| 주성분 (MFDS 원문) | [M246059]팔로노세트론염산염\|[M265905]네투피탄트 | 1 |
| 업체 | 하나제약(주) | 2 |
| 업체 | 에이치케이이노엔(주) | 2 |
| 업체 | 일성아이에스(주) | 1 |
| 업체 | (주)옵투스제약 | 1 |
| 업체 | 이연제약(주) | 1 |
| 업체 | 그 밖에 8종 | 8 |
| 제형 구성 | 단일제 | 14 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 15건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-palonosetron_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
편두통에 대한 직접적인 임상시험이나 치료 효과를 보고한 문헌이 없고, 유일한 문헌은 약물이 편두통성 두통을 유발했다는 보고로 기대되는 방향과 반대입니다. 근거는 모델 예측뿐입니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보 및 안전성 검토
- 상세한 작용 기전(MOA) 데이터
- 편두통에 대한 전임상 또는 임상 근거
- 두통 이상반응과 치료 효과의 방향성에 대한 면밀한 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Posfrea (palonosetron) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=13a201ba-c86d-48c5-a0e1-a3e0b4e6a2a7) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 15건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

