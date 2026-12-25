---
layout: default
title: Entecavir
parent: 모델 예측만 (L5)
nav_order: 311
drugbank_id: DB00442
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "ENTECAVIR"
predicted_indications: ["chronic hepatitis C virus infection", "HIV infectious disease", "hepatitis C virus infection", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "hepatitis, viral, animal", "hepatitis E virus infection", "hepatitis A virus infection"]
description: "Entecavir: 예측 신규 적응증 만성 C형 간염 바이러스 감염 (chronic hepatitis C virus infection) (근거 수준 L5). 기존 적응증: 활동성 바이러스의 복제가 확인되고, 혈청 아미노전이효소(ALT 또는 AST)의 지속적 상승 또는…"
---

# Entecavir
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

## Entecavir: 만성 C형 간염 바이러스 감염 (chronic hepatitis C virus infection)
{: .text-alpha }

## 한 문장 요약

Entecavir는 구아노신 뉴클레오시드 유사체로, B형 간염 바이러스(HBV) 중합효소를 억제하는 약물입니다.
TxGNN 모델은 **만성 C형 간염 바이러스 감염(chronic hepatitis C virus infection)**에 효과가 있을 수 있다고 예측했습니다(예측 점수 0.9998).
다만 수집된 **2건의 임상시험**과 **20편의 문헌**은 모두 HCV 치료 중 HBV 재활성화 예방 등 HBV 관리를 다루며, C형 간염 자체의 치료 효과를 직접 검증한 연구는 없어 근거 수준은 **L5**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 활동성 바이러스의 복제가 확인되고, 혈청 아미노전이효소(ALT 또는 AST)의 지속적 상승 또는 조직학적으로 활동성 질환이 확인된 성인(16세 이상)의 만성 B형 간염바이러스 감염의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201404379/EE)) |
| 예측 신규 적응증 | 만성 C형 간염 바이러스 감염 (chronic hepatitis C virus infection) |
| TxGNN 예측 점수 | 0.9998 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Entecavir 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “엔테카비르는 B형 간염 바이러스에 대한 항바이러스 약물이다. […] HBV 역전사효소(rt)에 대한 활성을 갖는 데옥시구아노신 뉴클레오시드 유사체인 엔테카비르는 효율적으로 인산화되어 활성형인 삼인산염 형태가 되며, 이 형태의 세포 내 반감기는 15시간이다. 엔테카비르 삼인산염은 천연 기질인 데옥시구아노신 삼인산과 경쟁함으로써 HBV 역전사효소의 세 가지 활성, 즉 염기 프라이밍, 전유전체 전령 RNA로부터 음성 가닥의 역전사, 그리고 HBV DNA 양성 가닥의 합성을 모두 기능적으로 억제한다.” 영어 원문: "Entecavir is an antiviral drug against hepatitis B virus. […] Entecavir, a deoxyguanosine nucleoside analogue with activity against HBV reverse transcriptase (rt), is efficiently phosphorylated to the active triphosphate form, which has an intracellular half-life of 15 hours. By competing with the natural substrate deoxyguanosine triphosphate, entecavir triphosphate functionally inhibits all three activities of the HBV reverse transcriptase: base priming, reverse transcription of the negative strand from the pregenomic messenger RNA, and synthesis of the positive strand of HBV DNA." ([DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20), 버전 2019-11-06; 확인일 2026-11-19). 알려진 정보에 따르면 entecavir는 구아노신 뉴클레오시드 유사체로, HBV 중합효소를 억제합니다.

HCV는 NS5B 중합효소로 복제하는 RNA 바이러스입니다. Entecavir는 이 효소에 직접적인 항바이러스 활성이 없어, C형 간염 자체를 치료할 기전적 근거는 약합니다.

유일하게 생각할 수 있는 연결고리는 간접적입니다. HCV/HBV 공동감염 환자가 직접작용 항바이러스제(DAA)로 HCV를 제거하면 HBV가 재활성화될 수 있고, entecavir는 이때 HBV를 억제합니다. 이는 공동감염 환자의 HBV 관리이지 C형 간염 치료가 아닙니다. 모델의 높은 점수는 간염이라는 질환 용어의 중복과 약물 계열 유사성을 반영했을 가능성이 큽니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT02555943](https://clinicaltrials.gov/study/NCT02555943) | Phase 2/3 | 완료 | 23 | HCV/HBV 공동감염 환자에서 항HCV 직접작용 항바이러스제 투여 중 HBV 재활성화의 발생률과 위험인자를 평가. HBV 위험 관리에 관한 연구이며 entecavir의 HCV 효과를 보는 시험은 아님 |
| [NCT04405011](https://clinicaltrials.gov/study/NCT04405011) | 해당 없음 | 불명 | 60 | DAA 치료를 받는 HCV/HBV 공동감염 환자에서 뉴클레오시드(티드) 유사체 예방 투여가 HBV 재활성화를 막는지, 12주와 24주 투여를 비교. 평가변수는 HBV 재활성화 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [34864158](https://pubmed.ncbi.nlm.nih.gov/34864158/) | 2022 | 무작위 시험 | Clin Gastroenterol Hepatol | HCV/HBV 이중감염에서 DAA 치료 중 entecavir가 HBV 재활성화를 예방하는지 평가. HBV 재활성화 예방이 목적 |
| [24773464](https://pubmed.ncbi.nlm.nih.gov/24773464/) | 2014 | Review | Expert Opin Pharmacother | HBV/HCV 공동감염의 치료 발전을 정리. 공동감염은 간경변·간세포암 위험이 높아 효과적 치료가 필요 |
| [35327336](https://pubmed.ncbi.nlm.nih.gov/35327336/) | 2022 | Review | Biomedicines | 만성 바이러스성 간염(B·C·D형)의 치료를 개관. B형은 뉴클레오시드/뉴클레오티드 유사체 장기 억제 치료가 질병 경과를 크게 바꿈 |
| [36146665](https://pubmed.ncbi.nlm.nih.gov/36146665/) | 2022 | 코호트 | Viruses | 항HCV 항체 양성 만성 B형 간염 환자 66명에서 항HBV 뉴클레오시드 유사체 치료 후 HCV 재활성화 여부를 추적 |
| [35108715](https://pubmed.ncbi.nlm.nih.gov/35108715/) | 2022 | 관찰 연구 | Dig Dis | HCV 치료용 DAA를 받은 환자에서 HBV 재활성화의 발생률과 임상 경과를 평가 |
| [28230928](https://pubmed.ncbi.nlm.nih.gov/28230928/) | 2017 | 관찰 연구 | J Gastroenterol Hepatol | DAA로 치료한 HCV 환자에서 HBV 재활성화 위험을 조사 |
| [25027705](https://pubmed.ncbi.nlm.nih.gov/25027705/) | 2014 | 문헌 개관 | Minerva Gastroenterol Dietol | B형·C형 간염 항바이러스제의 신장 기능 영향을 개관 |
| [24868325](https://pubmed.ncbi.nlm.nih.gov/24868325/) | 2014 | 문헌 개관 | World J Hepatol | 간·신장 이식 전후 B형·C형 간염 환자 관리를 다룸. entecavir는 HBV 재발 예방에 쓰이며 신기능에 따라 용량 조절이 필요 |
| [32173307](https://pubmed.ncbi.nlm.nih.gov/32173307/) | 2020 | 문헌 개관 | Clin Res Hepatol Gastroenterol | 소아 B형·C형 간염의 현재와 향후 관리를 다룸 |
| [18221137](https://pubmed.ncbi.nlm.nih.gov/18221137/) | 2006 | Review | Recent Pat Anti-Infect Drug Discov | 만성 B형 간염에서 페그인터페론과 다른 항바이러스제를 비교 |

<!-- review:begin kr-lt-20261225-entecavir-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Entecavir을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00823550](https://clinicaltrials.gov/study/NCT00823550) | Antiviral Therapy in Hepatitis B Virus (HBV)-Related Advanced Liver Disease Patients | Phase 4 | Unknown | 462 | Severance Hospital | 2009-01 – 2015-07 |
| [NCT00531167](https://clinicaltrials.gov/study/NCT00531167) | Adding Adefovir Dipivoxil Versus Switching to Entecavir in Patients With Lamivudine-resistant Chronic Hepatitis B | Phase 4 | Completed | 219 | Korea University Ansan Hospital · Korea University Anam Hospital | 2007-04 – 2012-10 |
| [NCT01456312](https://clinicaltrials.gov/study/NCT01456312) | HBsAg Related Response Guided Therapy | Phase 4 | Unknown | 200 | Shinchon Severance Hospital | 2012-09 – 2016-08 |
| [NCT02523547](https://clinicaltrials.gov/study/NCT02523547) | Study to Evaluate the Non-inferiority of Cavir in HBeAg(+)Chronic Hepatitis B Patients Treated With Baraclude | Phase 4 | Unknown | 134 | 15 Sites | 2015-01 – 2017-02 |
| [NCT00393484](https://clinicaltrials.gov/study/NCT00393484) | A Study in Korea of Entecavir Versus Lamivudine in Adults With Chronic Hepatitis B Infection | Phase 4 | Completed | 122 | Local Institution | 2007-02 – 2013-09 |
| [NCT02097004](https://clinicaltrials.gov/study/NCT02097004) | Study of Therapeutic Vaccination With Intensified Schedule Plus Pegasys Dual Therapy on Chronic Hepatitis B Infection | Phase 4 | Completed | 111 | Seoul National University | 2014-04 – 2018-03-13 |
| [NCT01588912](https://clinicaltrials.gov/study/NCT01588912) | Efficacy of Telbivudine With or Without add-on Tenofovir According to Roadmap Strategy Compare With Entecavir | Phase 4 | Unknown | 104 | Byung Chul Yoon · Eun Uk Jung · Hyun Young Woo 외 7곳 | 2012-04 – 2014-12 |
| [NCT01639066](https://clinicaltrials.gov/study/NCT01639066) | Tenofovir Plus Entecavir vs. Tenofovir in Adefovir-Resistant Chronic Hepatitis B | Phase 4 | Completed | 102 | Asan Medical Center | 2012-09-25 – 2017-09-22 |
| [NCT01023217](https://clinicaltrials.gov/study/NCT01023217) | Entecavir Plus Adefovir in Lamivudine-Resistant Chronic Hepatitis B Patients Who Fail Lamivudine Plus Adefovir | Phase 4 | Completed | 90 | Asan Medical Center | 2009-11 – 2012-09 |
| [NCT02482272](https://clinicaltrials.gov/study/NCT02482272) | Compare Continuing Lamivudine Plus Adefovir or Adefovir Versus Switching to Entecavir Plus Adefovir in Patients With LAM-resistant Chronic Hepatitis B | Phase 4 | Unknown | 90 | Asan Medical Center | 2015-05 – 2017-05 |
| [NCT01639092](https://clinicaltrials.gov/study/NCT01639092) | Tenofovir vs. Tenofovir Plus Entecavir in Entecavir-Resistant Chronic Hepatitis B | Phase 4 | Completed | 88 | Asan Medical Center | 2012-09-28 – 2018-03-29 |
| [NCT01266005](https://clinicaltrials.gov/study/NCT01266005) | A Study to Compare and Evaluate Intrahepatic cccDNA Reduction After Administrating Clevudine or Entecavir in the Chronic HBV Patients | Phase 4 | Terminated | 75 | 9 Sites | 2009-08 – 2014-01 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 40건이 확인되었고 그중 12건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-entecavir-1 -->

## 한국 시판 정보

한국의 entecavir 허가증 건수와 상태는 빠른 개요와 아래 표에 있습니다. 허가 적응증은 각 허가증 원문 링크에서 확인할 수 있습니다. 아래는 주요 5건입니다.

<!-- review:begin kr-lic-20261124c-entecavir-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “한국에는 entecavir 단일제 허가증이 **20건**(유효 20건, 취소 0건) 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-entecavir-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200605263 | 바라크루드정1.0밀리그램(엔테카비르) | 분홍색의 삼각형 모양의 필름코팅정 | (유)한국비엠에스제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200605263/EE) | 유효 |
| 201206804 | 카비어정1밀리그램(엔테카비르) | 분홍색의 삼각형 모양의 필름코팅정 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206804/EE) | 유효 |
| 201208629 | 엔테카벨정1밀리그램(엔테카비르) | 분홍색 삼각형 모양의 필름코팅정제 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201208629/EE) | 유효 |
| 201501657 | 엔테카벨구강붕해정1밀리그램(엔테카비르) | 흰색 또는 연한 노란색의 원형 구강붕해정 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201501657/EE) | 유효 |
| 201403953 | 바카비정0.5밀리그램(엔테카비르) | 흰색-회백색의 삼각형 모양의 필름코팅정 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403953/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-entecavir-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Entecavir의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M095516]엔테카비르 | 15 |
| 주성분 (MFDS 원문) | [M252071]엔테카비르 | 3 |
| 주성분 (MFDS 원문) | [M252478]엔테카비르 | 2 |
| 업체 | 제이더블유중외제약(주) | 2 |
| 업체 | 삼진제약(주) | 2 |
| 업체 | (주)종근당 | 2 |
| 업체 | 일동제약(주) | 1 |
| 업체 | 풍림무약(주) | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-entecavir-1 -->

## 안전성 고려사항

경고·금기 정보는 이번 자료에 확보되지 않았으므로 허가사항을 참조하세요.

**약물 상호작용**: 총 44건이 확인되었고, 아래는 모두 중등도 수준입니다(일부만 표시).
- 신독성 가능성이 있는 약물: Amphotericin B(지질복합체·리포좀·콜레스테릴황산염 제형 포함), Vancomycin, Kanamycin, Neomycin, Polymyxin B
- 위산 억제제: Famotidine, Ranitidine, Cimetidine
- 기타: Metformin, Amoxicillin, Levofloxacin, Orlistat, Mesalazine, Balsalazide, Olsalazine, Sulfasalazine

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- Entecavir는 HCV에 직접적인 항바이러스 기전이 없고, 수집된 시험과 문헌은 모두 공동감염 환자의 HBV 재활성화 예방을 다룹니다. C형 간염 치료 효과를 직접 검증한 연구가 없어 근거 수준은 L5이며, 모델의 높은 점수만으로 진행하기는 어렵습니다.

**진행하려면 필요한 것:**
- HCV 자체에 대한 entecavir의 항바이러스 활성을 보여주는 전임상 또는 임상 자료
- 상세한 작용 기전(MOA) 데이터 확보
- 허가사항의 경고·금기 정보 확인
- 공동감염 환자의 HBV 재활성화 예방은 C형 간염 치료와 별개의 질문으로, 필요하면 따로 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20) |
| 2026-11-24 | 단일·복합 표기: “한국에는 entecavir 단일제 허가증이 **20건**(유효 20건, …” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 12건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

