---
layout: default
title: Fludrocortisone
parent: 모델 예측만 (L5)
nav_order: 354
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Fludrocortisone: 예측 신규 적응증 원발성 피부 T세포 림프종 (primary cutaneous T-cell lymphoma) (근거 수준 L5). 기존 적응증: 애디슨 질환에 있어서 원발성ㆍ속발성 부신피질부전증 및 염손실성 부신성기증후군의 치료를 위한 부분적대체요법"
monitor_inn: "fludrocortisone"
predicted_indications: ["primary cutaneous T-cell lymphoma", "cystic teratoma", "spinal cord dermoid cyst", "dermoid cyst of ovary", "disease of orbital part of eye adnexa", "eye disease", "disease of orbital region", "exostosis"]
---

# Fludrocortisone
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

## Fludrocortisone: 허가 적응증 정보 미확인에서 원발성 피부 T세포 림프종으로
{: .text-alpha }

## 한 문장 요약

Fludrocortisone은 합성 미네랄로코르티코이드(부신피질호르몬)로, 한국 허가 자료의 제품명은 플로리네프정입니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 다만 이번 보고서에 사용된 데이터에서는 허가 적응증의 구체적인 문구를 확인할 수 없었습니다.
TxGNN 모델은 **원발성 피부 T세포 림프종(primary cutaneous T-cell lymphoma)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다.
따라서 현재는 모델 예측만 있는 단계(L5)이며, 권장 결정은 **Hold**입니다.

<!-- review:begin kr-lic-20261201s-fludrocortisone-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Fludrocortisone은 합성 미네랄로코르티코이드(부신피질호르몬)로, 한국에서는 플로리네프정으로 시판되고 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-fludrocortisone-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 애디슨 질환에 있어서 원발성ㆍ속발성 부신피질부전증 및 염손실성 부신성기증후군의 치료를 위한 부분적대체요법 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199907231/EE)) |
| 예측 신규 적응증 | 원발성 피부 T세포 림프종 (primary cutaneous T-cell lymphoma) |
| TxGNN 예측 점수 | 0.9958 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Fludrocortisone 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “코르티코스테로이드는 적어도 부분적으로는 단백질의 합성 속도를 조절함으로써 작용하는 것으로 생각된다. 코르티코스테로이드에 의해 특정 단백질의 합성이 유도되는 것으로 알려진 사례가 다수 있으나, 호르몬의 초기 작용과 최종 대사 효과 사이의 연관성은 완전히 규명되지 않았다. […] 플루드로코르티손아세테이트의 생리적 작용은 히드로코르티손의 작용과 유사하다.” 영어 원문: "Corticosteroids are thought to act at least in part, by controlling the rate of synthesis of proteins. Although there are a number of instances in which the synthesis of specific proteins is known to be induced by corticosteroids, the links between the initial actions of the hormones and the final metabolic effects have not been completely elucidated. […] The physiologic action of fludrocortisone acetate is similar to that of hydrocortisone." ([DailyMed: fludrocortisone acetate prescribing information, Major Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=933e28ef-05e8-419e-a786-21eab67f33a2), 버전 2026-06-24; 확인일 2026-11-19). 알려진 정보에 따르면 fludrocortisone은 미네랄로코르티코이드 작용이 주되고 일부 글루코코르티코이드 작용도 가진 코르티코스테로이드입니다. 일반적으로 부신 기능부전 등에서 미네랄로코르티코이드 효과를 목적으로 사용됩니다.

글루코코르티코이드는 림프구를 억제하는 효과가 있어 림프종 치료에 일부 활용됩니다. 그러나 fludrocortisone 자체가 피부 T세포 림프종에 의미 있는 활성을 보인다는 근거는 없습니다. 이번 예측과 기존 적응증 사이의 연관성은 **추측 수준**입니다.

참고로 상위 예측 8건(낭성 기형종, 척수 유피낭종, 난소 유피낭종, 안와 질환, 외골종 등)도 모두 약리학적 근거가 뚜렷하지 않습니다. 이들은 모델 네트워크 구조에서 비롯된 결과일 가능성이 있습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

> 참고: 예측 순위 6위인 "안질환(eye disease)"에는 문헌 20편이 연결되어 있습니다. 이 중 기전상 의미가 있는 것은 망막 변성 모델에서 fludrocortisone의 항염증·신경보호 효과를 보고한 전임상 연구(PMID 34509498, 2021)와 지도모양 위축 환자 대상 1B상 안전성 연구(PMID 36161841, 2022) 정도입니다. 나머지는 부신 기능부전, 자가면역 다선증후군, 자율신경 이상, 신세뇨관 산증 등 기존 용도와 관련된 문헌이거나 녹내장 비-안압 치료 리뷰입니다. 다만 "안질환"은 범위가 너무 넓어 구체적인 임상 질문을 정하기 어렵고, 이 보고서의 주 예측(피부 T세포 림프종)과는 별개입니다.

<!-- review:begin kr-lt-20261225-fludrocortisone-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Fludrocortisone을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06136650](https://clinicaltrials.gov/study/NCT06136650) | A Study of Opevesostat (MK-5684) Versus Alternative Next-generation Hormonal Agent (NHA) in Metastatic Castration-resistant Prostate Cancer (mCRPC) Po… | Phase 3 | Recruiting | 1314 | National Cancer Center-Center for Urologic Cancer ( Site 1254) · Seoul National University Bundang Hospital-Urology ( Site 1253) · Kyungpook National University Chilgok Hospital-Urology ( Site 1252) 외 3곳 | 2023-12-18 – 2030-12-02 |
| [NCT06136624](https://clinicaltrials.gov/study/NCT06136624) | Study of Opevesostat (MK-5684) Versus Alternative NHA in mCRPC (MK-5684-003) | Phase 3 | Recruiting | 1310 | Asan Medical Center-Oncology ( Site 1402) · Seoul National University Hospital-Oncology ( Site 1401) · Severance Hospital, Yonsei University Health System-Medical oncology ( Site 1404) 외 1곳 | 2023-12-31 – 2030-03-29 |
| [NCT07908524](https://clinicaltrials.gov/study/NCT07908524) | MK-2870-U01 Substudy 1: A Clinical Trial of Sacituzumab Tirumotecan to Treat Prostate Cancer (MK-2870-01A) | Phase 1/2 | Recruiting | 290 | Samsung Medical Center ( Site 1503) | 2026-12-08 – 2032-06-29 |
| [NCT06353386](https://clinicaltrials.gov/study/NCT06353386) | Substudy 01A: Safety and Efficacy of Opevesostat (MK-5684)-Based Treatment Combinations or Opevesostat Alone in Participants With Metastatic Castratio… | Phase 1/2 | Active Not Recruiting | 220 | Asan Medical Center-Oncology ( Site 1500) · Severance Hospital, Yonsei University Health System-Medical oncology ( Site 1502) · Samsung Medical Center-Division of Hematology/Oncology ( Site 1501) | 2024-05-20 – 2029-01-15 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 4건이 확인되었고 그중 4건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-fludrocortisone-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199907231 | 플로리네프정(미분화플루드로코르티손아세테이트) | 흰색의 양면이 볼록한 원형의 정제 | 삼일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199907231/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-fludrocortisone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Fludrocortisone의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M263521]미분화플루드로코르티손아세테이트 | 1 |
| 업체 | 삼일제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-fludrocortisone-1 -->

## 안전성 고려사항

- **약물 상호작용**: 데이터에서 총 446건의 상호작용이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - **Major**: Bupropion
  - **Moderate**: 혈당강하제 계열(Acarbose, Pioglitazone, Chlorpropamide, Alogliptin, Linagliptin, Canagliflozin, Dapagliflozin, Empagliflozin, Albiglutide, Dulaglutide), Amphotericin B, Aprepitant, Acetylsalicylic acid, Clarithromycin, 하제(Bisacodyl, Picosulfuric acid), 동화스테로이드(Oxandrolone, Oxymetholone)

경고 및 금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
원발성 피부 T세포 림프종에 대한 근거는 TxGNN 예측 점수(0.9958)뿐이며, 임상시험과 문헌이 없고 기전상 연결고리도 추측 수준입니다. 허가 문서의 경고·금기 정보도 확인되지 않아 안전성 검토를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처 허가 문서(첨부문서)를 내려받아 허가 적응증, 경고, 금기 정보 확보
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 피부 T세포 림프종과 fludrocortisone의 연관성에 대한 전임상 또는 문헌 근거 탐색
- 장기적으로 미네랄로코르티코이드 부작용(고혈압, 저칼륨혈증, 체액 저류)에 대한 안전성 평가
- 대안으로, 상대적으로 문헌이 있는 망막 변성 등 좁게 정의된 안과 적응증을 별도 연구 질문으로 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: fludrocortisone acetate prescribing information, Major Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=933e28ef-05e8-419e-a786-21eab67f33a2) |
| 2026-12-01 | „플로리네프정으로 시판“ → 허가 자료의 제품명 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 4건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

