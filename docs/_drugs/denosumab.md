---
layout: default
title: Denosumab
parent: 모델 예측만 (L5)
nav_order: 260
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-25
description: "Denosumab: 예측 신규 적응증 중증 비증식성 당뇨망막병증 (Severe Nonproliferative Diabetic Retinopathy) (근거 수준 L5). 기존 적응증: 1. 폐경 후 여성 골다공증 환자의 치료 2. 남성 골다공증 환자의 골밀도 증가를 위한 치료 3…"
monitor_inn: "DENOSUMAB"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy"]
---

# Denosumab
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

## Denosumab: 골다공증 등 뼈 질환에서 중증 비증식성 당뇨망막병증으로
{: .text-alpha }

## 한 문장 요약

Denosumab은 한국에서 허가를 받아 시판 중인 RANKL 중화 단클론항체 주사제입니다(허가 건수와 상태는 빠른 개요 참조). 다만 허가 적응증 원문은 데이터에 링크로만 제공되어 구체적인 적응증은 확인하지 못했습니다.
TxGNN 모델은 **중증 비증식성 당뇨망막병증(Severe Nonproliferative Diabetic Retinopathy)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 지지하는 **임상시험은 0건, 문헌은 0편**입니다. 같은 질환군인 당뇨망막병증에서도 간접 문헌 2편만 확인되어 가설 수준의 예측입니다.

<!-- review:begin kr-lic-20261125b-denosumab-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “Denosumab은 한국에서 10건의 허가증으로 시판 중인 RANKL 중화 단클론항체 주사제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 현행 허가 목록(2026-11-25 데이터) 기준으로 수정했습니다: 2026-03 이후 데노수맙 바이오시밀러 등이 새로 허가되어 건수가 맞지 않습니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125b-denosumab-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 폐경 후 여성 골다공증 환자의 치료 2. 남성 골다공증 환자의 골밀도 증가를 위한 치료 3. 글루코코르티코이드 유발성 골다공증의 치료 4. 안드로겐 차단요법을 받고 있는 비전이성 전립선암 환자의 골 소실 치료 5. 아로마타제 저해제 보조요법을 받고 있는 여성 유방암 환자의 골… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500817/EE)) |
| 예측 신규 적응증 | 중증 비증식성 당뇨망막병증 (Severe Nonproliferative Diabetic Retinopathy) |
| TxGNN 예측 점수 | 0.9963 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 14건 / 전체 14건) |
| 허가증 수 | 14건 (유효 14건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Denosumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “데노수맙 제품은 골흡수를 담당하는 세포인 파골세포의 형성, 기능 및 생존에 필수적인 막관통 또는 가용성 단백질인 RANKL에 결합한다. 데노수맙 제품은 RANKL이 파골세포 및 그 전구세포 표면의 수용체인 RANK를 활성화하는 것을 저해한다.” 영어 원문: "Denosumab products bind to RANKL, a transmembrane or soluble protein essential for the formation, function, and survival of osteoclasts, the cells responsible for bone resorption. Denosumab products prevent RANKL from activating its receptor, RANK, on the surface of osteoclasts and their precursors." ([DailyMed: Conexxence (denosumab) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39a0a789-778f-4695-b3a9-61643e6396cd), 버전 2026-11-04; 확인일 2026-11-19). 알려진 정보에 따르면 Denosumab은 RANKL(RANK 리간드)을 중화하는 단클론항체입니다. RANKL은 파골세포의 형성과 활성에 관여하므로, 뼈 흡수를 억제하는 약물로 사용됩니다.

신규 적응증과의 연관성은 가설 단계입니다. RANKL/RANK/OPG 신호가 당뇨병 환자의 혈관 석회화, 염증, 미세혈관 기능 이상에 영향을 줄 가능성이 제기될 수 있습니다. 그러나 RANKL 억제가 망막 신생혈관, 혈관 누출, 망막병증 진행에 영향을 준다는 직접적인 증거는 없습니다. 기존 적응증과 신규 적응증 사이의 기전적 유사성 평가도 아직 이루어지지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

중증 비증식성 당뇨망막병증에 대한 직접 문헌은 없습니다. 아래는 상위 질환군인 **당뇨망막병증**(예측 순위 2위)에서 검색된 간접 문헌입니다. 두 연구 모두 망막병증에 대한 Denosumab의 효과를 직접 검증하지 않았습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [38899553](https://pubmed.ncbi.nlm.nih.gov/38899553/) | 2024 | 코호트 연구 (관찰연구) | Diabetes Obes Metab | 골다공증 환자에서 Denosumab이 비스포스포네이트 대비 제2형 당뇨병 발생, 족부 궤양 위험, 전체 사망률을 낮추는 것으로 보고됨. 제목이 잘려 있어 망막병증 결과는 확인 불가 |
| [36960265](https://pubmed.ncbi.nlm.nih.gov/36960265/) | 2023 | 관찰/코호트 연구 | Cureus | 제2형 당뇨병 성인의 FRAX 골절 위험 평가 도구 사용 평가. 망막병증 결과와 무관 |

<!-- review:begin kr-lt-20261225-denosumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Denosumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06272227](https://clinicaltrials.gov/study/NCT06272227) | Effect of Alfacalcidol on Muscle Function in Osteoporosis Patients | Phase 4 | Unknown | 340 | Division of Endocrinology, Department of internal Medicine, Yonsei University College of Medicine, Severance Hospital | 2024-02-13 – 2025-09-01 |
| [NCT07988487](https://clinicaltrials.gov/study/NCT07988487) | Denosumab Followed by Zoledronic Acid in Postmenopausal Women With Advanced Osteopenia | Phase 4 | Not Yet Recruiting | 200 | The Catholic University of Korea, Yeouido St. Mary's Hospital | 2026-12 – 2029-12 |
| [NCT04241211](https://clinicaltrials.gov/study/NCT04241211) | Comparative Study for Incidence of Proximal Junctional Kyphosis Between Parathyroid Hormone and Denosumab Following Adult Spinal Deformity Surgery : A… | Phase 4 | Unknown | 64 | Ho joong Kim | 2014-01-01 – 2020-12-31 |
| [NCT01077154](https://clinicaltrials.gov/study/NCT01077154) | Study of Denosumab as Adjuvant Treatment for Women With High Risk Early Breast Cancer Receiving Neoadjuvant or Adjuvant Therapy (D-CARE) | Phase 3 | Terminated | 4509 | Research Site | 2010-06-02 – 2018-03-26 |
| [NCT01345019](https://clinicaltrials.gov/study/NCT01345019) | Denosumab Compared to Zoledronic Acid in the Treatment of Bone Disease in Patients With Multiple Myeloma | Phase 3 | Completed | 1718 | Research Site | 2012-05-17 – 2019-03-29 |
| [NCT01575873](https://clinicaltrials.gov/study/NCT01575873) | Efficacy and Safety of Denosumab Compared With Risedronate in Individuals Taking Glucocorticoids | Phase 3 | Completed | 795 | Research Site | 2012-03-28 – 2017-06-29 |
| [NCT01457950](https://clinicaltrials.gov/study/NCT01457950) | A Study in Korean Postmenopausal Women With Osteoporosis to Evaluate the Efficacy and Safety of Denosumab | Phase 3 | Completed | 135 | GSK Investigational Site | 2011-11 – 2013-06 |
| [NCT04907539](https://clinicaltrials.gov/study/NCT04907539) | A Study to Assess Efficacy of RXC004 +/- Nivolumab in Ring Finger Protein 43 (RNF43) or R-spondin (RSPO) Aberrated, Metastatic, Microsatellite Stable,… | Phase 2 | Completed | 25 | National Cancer Center · Seoul National University Hospital · Severance Hospital, Yonsei University Health System - Medical Oncology 외 2곳 | 2021-11-08 – 2024-04-02 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 8건이 확인되었고 그중 8건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-denosumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202500817 | 오보덴스프리필드시린지(데노수맙) | 무색 내지 약간 노란색이고, 투명하며 입자를 거의 포함하지 않는 액이 무… | 삼성바이오에피스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500817/EE) | 유효 |
| 202600308 | 이잠비아프리필드시린지(데노수맙) | 무색 내지 연한 노란색이고, 투명하거나 유백광이 있으며, 입자를 거의 포… | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202600308/EE) | 유효 |
| 202402753 | 스토보클로프리필드시린지(데노수맙) | 무색 또는 연한 노란색이고, 투명에서 약간 탁한 용액이 주사침이 부착된… | (주)셀트리온 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202402753/EE) | 유효 |
| 201404453 | 엑스지바주(데노수맙) | 무색 내지 약간 노란색이고, 투명하거나 유백광이 있으며 입자를 거의 포함… | 암젠코리아유한회사 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201404453/EE) | 유효 |
| 201404452 | 프롤리아프리필드시린지(데노수맙) | 무색 내지 약간 노란색이고 투명하거나 유백광이 있으며 입자를 거의 포함하… | 암젠코리아유한회사 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201404452/EE) | 유효 |

위 표는 허가 14건 중 5건입니다.

<!-- licenses:end -->

이 밖에 오센벨트주, 엑스브릭주, 메디팁데노수맙프리필드시린지, 덴브레이스주, 엑스지바프리필드시린지 허가도 있습니다(허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261124c-denosumab-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “이 밖에 5건의 허가(오센벨트주, 엑스브릭주, 메디팁데노수맙프리필드시린지, 덴브레이스주, 엑스지바프리필드시린지)가 유효하며, 총 10건 모두 단일제입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 2026-12-01 수정: 고정된 허가 건수·상태 문구를 삭제했습니다. 최신 현황은 빠른 개요와 표를 참조하십시오. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-denosumab-1 -->

<!-- review:begin kr-lf-20261225-denosumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Denosumab의 자료에는 허가 14건이 있고, 그중 14건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M260379]데노수맙 | 10 |
| 주성분 (MFDS 원문) | 데노수맙 | 4 |
| 업체 | 암젠코리아유한회사 | 3 |
| 업체 | 삼성바이오에피스(주) | 2 |
| 업체 | 에이치케이이노엔(주) | 2 |
| 업체 | (주)셀트리온 | 2 |
| 업체 | 알보젠코리아(주) | 2 |
| 업체 | 그 밖에 3종 | 3 |
| 제형 구성 | 단일제 | 14 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 14건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-denosumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건의 상호작용이 조회되었으며, 확인된 주요 항목은 모두 중등도(Moderate) 수준입니다.
  - 코르티코스테로이드: Hydrocortisone, Prednisone, Prednisolone, Methylprednisolone, Dexamethasone, Betamethasone, Budesonide, Triamcinolone
  - 면역억제·면역조절 약물: Tacrolimus, Dupilumab, Mercaptopurine
  - 방사성의약품·기타: Ibritumomab tiuxetan, Tositumomab, Iobenguane (I-131), Levamisole, Trimetrexate
  - 부신피질자극호르몬 계열: Corticotropin, Tetracosactide

경고 및 금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 매우 높지만(0.9963), 중증 비증식성 당뇨망막병증을 직접 지지하는 임상시험과 문헌이 없어 근거 수준이 L5에 머뭅니다. 작용 기전 데이터와 허가 적응증 원문도 확보되지 않아 가설 생성 단계로 판단합니다.

**진행하려면 필요한 것:**
- 허가 적응증 및 경고·금기 확인 (허가사항 PDF 확인)
- 작용 기전(MOA) 데이터 보충 (DrugBank 조회)
- RANKL 억제와 망막 신생혈관·혈관 누출·망막병증 진행 사이의 전임상 기전 근거
- 당뇨망막병증 결과를 직접 평가하는 관찰연구 또는 임상시험
- 주사제(전신 투여)의 망막 질환 적용 타당성 및 투여 경로 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Conexxence (denosumab) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39a0a789-778f-4695-b3a9-61643e6396cd) |
| 2026-12-01 | 단일·복합 표기: “이 밖에 5건의 허가(오센벨트주, 엑스브릭주, 메디팁데노수맙프리필드시린지…” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-12-01 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-25 | 허가 정보: “Denosumab은 한국에서 10건의 허가증으로 시판 중인 RANKL 중…” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 14건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 8건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

