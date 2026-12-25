---
layout: default
title: Tacrolimus
parent: 높은 근거 (L1-L2)
nav_order: 713
evidence_level: L2
indication_count: 2
last_modified_at: 2026-11-25
monitor_inn: "tacrolimus"
predicted_indications: ["seborrheic dermatitis", "parapsoriasis"]
description: "Tacrolimus: 예측 신규 적응증 지루피부염 (seborrheic dermatitis) (근거 수준 L2). 기존 적응증: - 신이식에서의 거부반응의 억제 - 간이식에서의 거부반응의 억제 - 골수이식: 골수이식 후에 따르는…"
---

# Tacrolimus
{: .fs-9 }

근거 수준: **L2** | 예측 적응증: **2** 건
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

## Tacrolimus: 지루피부염 (seborrheic dermatitis)
{: .text-alpha }

## 한 문장 요약

타크로리무스는 칼시뉴린 억제제로, 한국에서 경구·주사제(이식 면역억제)와 외용 연고제(아토피피부염)로 허가되어 사용되어 왔습니다. TxGNN 모델은 **지루피부염(Seborrheic Dermatitis)**에 효과가 있을 수 있다고 예측하며, 현재 **2건의 직접 관련 임상시험**(완료된 3상 1건 포함)과 **약 20편의 문헌**이 이 방향을 지지합니다.

> 참고: 이번 보고서에 취합된 허가 정보에는 적응증 원문이 링크로만 제공되어, 위 기존 적응증은 제품 유형(경구·주사·연고)과 일반적으로 알려진 허가 범위를 기준으로 정리했습니다. 정확한 허가 문구는 허가증 링크에서 확인해야 합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | - 신이식에서의 거부반응의 억제 - 간이식에서의 거부반응의 억제 - 골수이식: 골수이식 후에 따르는 조직이식 거부반응과 이식편대숙주질환(graft versus-host disease) 방지 - 만성류마티스관절염 (항류마티스제(DMARD)로 충분한 효과를 얻을 수 없는 경우에한함) -… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200500213/EE)) |
| 예측 신규 적응증 | 지루피부염 (seborrheic dermatitis) |
| TxGNN 예측 점수 | 0.9926 |
| 근거 수준 | L2 (완료된 3상 1건, 4상 1건. 3상이 1건뿐이라 L1 기준 미충족) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Proceed with Guardrails |

## 이 예측이 타당한 이유는?

타크로리무스는 칼시뉴린을 억제해 NFAT 의존적 T세포 활성화를 차단하고, IL-2, IFN-γ, TNF-α 같은 염증성 사이토카인의 분비를 줄입니다. 이 보고서에 취합된 데이터에는 약물 수준의 상세한 작용 기전 항목이 비어 있습니다. 위 기전은 예측 근거 분석에 기재된 내용과 알려진 약리 정보를 따랐습니다.

지루피부염은 *Malassezia* 효모에 대한 염증 반응과 피부 장벽 손상이 관여하는 만성 염증성 피부질환입니다. 외용 칼시뉴린 억제는 홍반, 인설, 소양감을 줄일 수 있다고 추정됩니다. *Malassezia*에 대한 일부 항진균 활성도 보고되어 있습니다. 같은 약물이 이미 아토피피부염 외용제로 허가되어 있어 약물의 피부 적용 경험이 축적되어 있습니다. 또한 높은 TxGNN 점수(0.9926)는 아래 임상시험 결과와 방향이 일치합니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT02004860](https://clinicaltrials.gov/study/NCT02004860) | Phase 3 | 완료 | 120 | 성인 안면 중증 지루피부염에서 프로토픽(타크로리무스 연고)의 유지요법. 재발 빈도 감소, 관해 연장, 국소 스테로이드 사용 감소를 평가 |
| [NCT01591070](https://clinicaltrials.gov/study/NCT01591070) | Phase 4 | 완료 | 104 | 성인 안면 지루피부염에서 0.1% 타크로리무스 연고를 주 1~2회 사전 예방적으로 사용해 관해 유지 및 악화 감소 여부를 평가 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [26512166](https://pubmed.ncbi.nlm.nih.gov/26512166/) | 2015 | 임상시험 | Annals of Dermatology | 안면 지루피부염에서 0.1% 타크로리무스 연고의 유지요법 평가 |
| [27804089](https://pubmed.ncbi.nlm.nih.gov/27804089/) | 2017 | 체계적 문헌고찰 | Am J Clin Dermatol | 안면 지루피부염의 외용 치료(항진균제, 각질용해제, 코르티코스테로이드 등) 종합 검토 |
| [19222250](https://pubmed.ncbi.nlm.nih.gov/19222250/) | 2009 | Review | Am J Clin Dermatol | 지루피부염에서 외용 칼시뉴린 억제제의 병태생리, 안전성, 효능을 검토. 장기 부작용이 있는 스테로이드의 안전한 대안으로 제시 |
| [24171300](https://pubmed.ncbi.nlm.nih.gov/24171300/) | 2013 | 임상시험 | Annals of Parasitology | 환자 60명 대상으로 세르타코나졸 2% 크림과 타크로리무스 0.03% 크림의 지루피부염 효능 비교 |
| [19213227](https://pubmed.ncbi.nlm.nih.gov/19213227/) | 2009 | Review | J Drugs Dermatol | 안면 지루피부염의 현황과 치료 전망 |
| [31476936](https://pubmed.ncbi.nlm.nih.gov/31476936/) | 2019 | Review | J Cutan Med Surg | 외용 칼시뉴린 억제제의 적응증 외 피부질환 사용 근거 정리 |
| [17685874](https://pubmed.ncbi.nlm.nih.gov/17685874/) | 2007 | Review | Expert Opin Investig Drugs | 외용 타크로리무스의 새로운 적용 분야 검토 |
| [11770914](https://pubmed.ncbi.nlm.nih.gov/11770914/) | 2001 | Review | Semin Cutan Med Surg | 외용 면역조절제의 건선, 지루피부염 등 다른 피부질환 사용 경험 |
| [15461548](https://pubmed.ncbi.nlm.nih.gov/15461548/) | 2004 | Review | Expert Opin Pharmacother | 타크로리무스 연고의 아토피피부염 및 기타 염증성 피부질환 치료 |
| [39219446](https://pubmed.ncbi.nlm.nih.gov/39219446/) | 2024 | 체계적 문헌고찰/네트워크 메타분석 | Clin Exp Allergy | 습진에 대한 외용 항염증 치료 비교(간접 근거) |

<!-- review:begin kr-lt-20261225-tacrolimus-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Tacrolimus을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01159080](https://clinicaltrials.gov/study/NCT01159080) | Treatment of the optImuM Dose of calcineUrin Inhibitor and Mycophenolate Sodium in Kidney Recipients | Phase 4 | Completed | 350 | Asan Medical Center | 2010-04-01 – 2016-11-30 |
| [NCT02036554](https://clinicaltrials.gov/study/NCT02036554) | Evaluate Efficacy Study of Combination Therapy of Everolimus and Low Dose Tacrolimus in Renal Allograft Recipients | Phase 4 | Unknown | 234 | division of nephrology;Seoul St Mary's Hospital | 2013-03 – 2015-12 |
| [NCT04224350](https://clinicaltrials.gov/study/NCT04224350) | Study to Evaluate the Efficacy and Safety of Tacrolimus in Kidney Transplant Recipients (BLOSSOM) | Phase 4 | Unknown | 184 | The Catholic University of Korea, Seoul, St.Mary's Hospital. | 2018-12-17 – 2020-11-30 |
| [NCT02075242](https://clinicaltrials.gov/study/NCT02075242) | TO Compare the Triple Drug Therapy and Dual Therapy . | Phase 4 | Unknown | 170 | Asan Medical Center | 2014-01 – 2016-01 |
| [NCT03794492](https://clinicaltrials.gov/study/NCT03794492) | Impact of Lymphocyte Anti-metabolite Immunosuppressions on Donor-Specific Anti-HLA Antibody and Kidney Graft Outcome | Phase 4 | Completed | 169 | Ajou University Hospital | 2018-03-31 – 2023-04-27 |
| [NCT04069065](https://clinicaltrials.gov/study/NCT04069065) | Efficacy and Safety of Once-Daily Tacrolimus in Liver Transplant Recipients (SOUL) | Phase 4 | Unknown | 146 | Samsung Medical Center | 2019-07-31 – 2021-04-08 |
| [NCT01763580](https://clinicaltrials.gov/study/NCT01763580) | A Study to Evaluate the Effect of Tacrolimus and Corticosteroid Combination Therapy in Patients With Minimal Change Nephrotic Syndrome | Phase 4 | Completed | 144 | Seoul | 2012-07-16 – 2017-08-21 |
| [NCT01839929](https://clinicaltrials.gov/study/NCT01839929) | A Study to Assess the Safety and Efficacy of ADVAGRAF (Tacrolimus Modified Release Formulation) in Kidney Transplant Patients Who Were Treated With PR… | Phase 4 | Completed | 138 | Busan · Daegu · Daejeon 외 1곳 | 2010-09 – 2013-02 |
| [NCT01511003](https://clinicaltrials.gov/study/NCT01511003) | A Study is to Assess Efficacy and Safety of Tacrolimus in Active Rheumatoid Arthritis Patients Who Showed Unsuccessful Response to Existing Disease Mo… | Phase 4 | Completed | 128 | Busan · Daejeon · Gyeonggi-do 외 1곳 | 2011-12-05 – 2015-05-11 |
| [NCT04102943](https://clinicaltrials.gov/study/NCT04102943) | Study to Evaluate the Pharmacokinetics and Tolerability of Tacrolimus in Kidney Transplant Recipients. | Phase 4 | Completed | 128 | Seoul National University Hospital | 2017-11-30 – 2020-09-29 |
| [NCT01746680](https://clinicaltrials.gov/study/NCT01746680) | Efficacy and Safety Study of Tacrobell to Treat Rheumatoid Arthritis | Phase 4 | Completed | 111 | Kyung Hee University Hospital | 2012-08 – 2015-06 |
| [NCT03968588](https://clinicaltrials.gov/study/NCT03968588) | Standard- Versus Reduced-dose Tacrolimus Combined With Generic Mycophenolate Mofetil in De Novo Renal Transplantation | Phase 4 | Completed | 108 | Chonbuk National University Hospital · Gangnam Severance Hospital · Samsung Medical Center 외 1곳 | 2014-07-29 – 2017-06-14 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 51건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-tacrolimus-1 -->

## 한국 시판 정보

타크로리무스의 허가 건수와 상태는 빠른 개요와 아래 표에 있으며, 제형은 경구 캡슐·정제, 주사제, 연고, 점안액이 있습니다. 지루피부염과 관련성이 높은 연고제를 중심으로 주요 5건을 정리했습니다. 허가 적응증은 허가증 원문 링크로만 제공됩니다.

<!-- review:begin kr-lic-20261125c-tacrolimus-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “타크로리무스는 모두 20건의 허가증이 유효하며,” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-12-01 수정: 고정된 허가 건수·상태 문구를 삭제했습니다. 최신 현황은 빠른 개요와 표를 참조하십시오. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-tacrolimus-1 -->

<!-- review:begin kr-lic-20261201f-tacrolimus-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “제형은 경구 캡슐·정제, 주사제, 연고가 있습니다.” 정정: 원래 문장은 일부 허가 품목만 보고 제형을 단정하거나 일부 제형만 적었습니다. 같은 성분의 허가 품목 전체(원래 수집 규칙으로 집계된 품목; 식품의약품안전처 품목허가 상세 자료 2026-03과 현행 nedrug 허가 목록)의 제형으로 확인해 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201f-tacrolimus-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200511278 | 프로토픽연고0.03%(타크로리무스수화물) | 백색 내지 미황색의 연고 | 레오파마(유) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200511278/EE) | 유효 |
| 201403978 | 타크로연고0.1%(타크로리무스수화물) | 흰색 내지 미황색의 연고 | (주)동구바이오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403978/EE) | 유효 |
| 201207501 | 토피크로연고0.1%(타크로리무스수화물) | 백색 내지 미황색의 연고 | 코오롱제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201207501/EE) | 유효 |
| 200511276 | 프로그랍캡슐0.5밀리그램(타크로리무스수화물) | 흰색 분말이 들어있는 담황색의 경질캅셀 | 한국아스텔라스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200511276/EE) | 유효 |
| 200803380 | 타크로벨주5밀리그램(타크로리무스수화물) | 갈색의 유리 앰플에 든 점조성이 있는 무색 또는 연노란색의 투명한 주사액 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200803380/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-tacrolimus-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Tacrolimus의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M089193]타크로리무스수화물 | 16 |
| 주성분 (MFDS 원문) | [M227652]타크로리무스 수화물 | 3 |
| 주성분 (MFDS 원문) | [M227652]타크로리무스 수화물\|[M089193]타크로리무스수화물 | 1 |
| 업체 | (주)종근당 | 5 |
| 업체 | 이연제약(주) | 2 |
| 업체 | (주)한국피엠지제약 | 2 |
| 업체 | 한국아스텔라스제약(주) | 2 |
| 업체 | 한미약품(주) | 2 |
| 업체 | 그 밖에 7종 | 7 |
| 제형 구성 | 단일제 | 19 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-tacrolimus-1 -->

## 안전성 고려사항

허가사항의 경고·금기 원문은 이번 보고서에 포함되지 않았으므로 허가사항을 직접 확인하세요. 아래는 지식그래프와 상호작용 데이터베이스에서 확인된 정보입니다.

- **지식그래프 기반 금기 관련 질환** (허가 문구가 아닌 모델 지식그래프의 약물-질환 연결): 고혈압, QT 연장 증후군, 심실빈맥(torsades de pointes), 간부전, 신장질환, 고혈당·당뇨병, 감염성 질환(단순포진, 대상포진 등), 암·림프종, 진행성 다초점 백질뇌병증, 후백질뇌병증 증후군, 간질 등
- **약물 상호작용**: 총 868건이 확인되었습니다. 주요(Major) 등급은 다음과 같습니다.
  - Amphotericin B (일반 제형 및 지질 복합체)
  - Loperamide
  - Mesalazine
  - Balsalazide
  - Omeprazole
- **중등도(Moderate) 상호작용 예**: 아카보스, 파모티딘, 라베프라졸, 하이드로코르티손, 메트포르민, 피오글리타존, 덱사메타손, 메트로니다졸, 부데소니드

외용 연고제는 전신 흡수가 적지만, 암 위험에 대한 경고(boxed warning)가 있습니다. 최근 메타분석에서는 암 위험이 낮게 보고되었습니다([36370744](https://pubmed.ncbi.nlm.nih.gov/36370744/), 2023).

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
성인 안면 지루피부염에서 타크로리무스 연고를 평가한 완료된 3상(n=120)과 4상(n=104) 시험이 있고, 외용 제형이 한국에서 이미 시판 중입니다. 다만 3상이 1건뿐이고 대규모 위약대조 결과가 확인되지 않아 근거는 L2 수준입니다.

**진행하려면 필요한 것:**
- 완료된 두 시험(NCT02004860, NCT01591070)의 결과 데이터를 확인하고, 이를 바탕으로 검증용 3상 RCT 필요 여부를 판단
- 허가사항(경고, 금기, 적응증 원문)을 확인해 안전성 검토 완료
- 외용 사용 시 장기 안전성 모니터링 계획(악성종양 경고 반영), 감염 피부 사용 제한, 자외선 차단 지침 수립
- 한국 허가 연고제(0.03%, 0.1%)를 지루피부염에 적용할 때의 용량·사용 기간 근거 정리
- 허가 외 사용에 해당하는 적응증 확대 추진 시 규제 경로 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | 허가 건수: “타크로리무스는 모두 20건의 허가증이 유효하며,” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 (2026-12-01 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | 제형 목록에 점안액 추가 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

