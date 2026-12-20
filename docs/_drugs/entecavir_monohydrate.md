---
layout: default
title: Entecavir Monohydrate
parent: 모델 예측만 (L5)
nav_order: 402
evidence_level: L5
indication_count: 9
drugbank_id: DB00442
monitor_inn: "Entecavir"
predicted_indications: ["chronic hepatitis C virus infection", "HIV infectious disease", "hepatitis C virus infection", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "hepatitis, viral, animal", "hepatitis E virus infection", "hepatitis A virus infection"]
last_modified_at: 2026-12-20
description: "Entecavir Monohydrate: 예측 신규 적응증 만성 C형 간염 바이러스 감염 (chronic hepatitis C virus infection) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Entecavir Monohydrate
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

## Entecavir Monohydrate: 만성 C형 간염 바이러스 감염 (chronic hepatitis C virus infection)
{: .text-alpha }

## 한 문장 요약

Entecavir Monohydrate는 구아노신 뉴클레오시드 유사체 계열의 항바이러스제입니다.
TxGNN 모델은 **만성 C형 간염 바이러스 감염(chronic hepatitis C virus infection)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 근거는 없고 HCV/HBV 동시감염 환자에서 B형 간염 재활성화를 다룬 **임상시험 2건**과 관련 문헌만 확인됩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201404379/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201501535/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403512/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206904/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201405425/EE);  |
| 예측 신규 적응증 | 만성 C형 간염 바이러스 감염 (chronic hepatitis C virus infection) |
| TxGNN 예측 점수 | 0.9998 |
| 근거 수준 | L5 |
| 한국 시판 현황 | ✓ 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부일 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Entecavir Monohydrate 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “엔테카비르는 B형 간염 바이러스에 대한 항바이러스 약물이다. […] HBV 역전사효소(rt)에 대한 활성을 갖는 데옥시구아노신 뉴클레오시드 유사체인 엔테카비르는 효율적으로 인산화되어 활성형인 삼인산염 형태가 되며, 이 형태의 세포 내 반감기는 15시간이다. 엔테카비르 삼인산염은 천연 기질인 데옥시구아노신 삼인산과 경쟁함으로써 HBV 역전사효소의 세 가지 활성, 즉 염기 프라이밍, 전유전체 전령 RNA로부터 음성 가닥의 역전사, 그리고 HBV DNA 양성 가닥의 합성을 모두 기능적으로 억제한다.” 영어 원문: "Entecavir is an antiviral drug against hepatitis B virus. […] Entecavir, a deoxyguanosine nucleoside analogue with activity against HBV reverse transcriptase (rt), is efficiently phosphorylated to the active triphosphate form, which has an intracellular half-life of 15 hours. By competing with the natural substrate deoxyguanosine triphosphate, entecavir triphosphate functionally inhibits all three activities of the HBV reverse transcriptase: base priming, reverse transcription of the negative strand from the pregenomic messenger RNA, and synthesis of the positive strand of HBV DNA." ([DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20), 버전 2019-11-06; 확인일 2026-12-20). 알려진 약리학에 따르면 entecavir는 구아노신 뉴클레오시드 유사체로, 세포 내에서 삼인산 형태로 전환되어 B형 간염 바이러스(HBV) DNA 중합효소를 억제합니다.

HCV는 NS5B RNA 의존성 RNA 중합효소로 복제하는 RNA 바이러스이며, entecavir의 항-HCV 활성은 알려져 있지 않습니다. 따라서 기전상 이 예측을 뒷받침하기 어렵습니다.

높은 TxGNN 점수는 HCV/HBV 동시감염 문헌에서 entecavir가 HCV가 아니라 HBV를 치료·예방한다는 내용이 반영된 결과일 가능성이 큽니다. 이 질환에 대해 entecavir의 항-HCV 효과를 직접 검증한 연구는 없으므로 근거 수준은 L5입니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT02555943](https://clinicaltrials.gov/study/NCT02555943) | Phase 2/3 | 완료 | 23 | HCV/HBV 동시감염 환자에서 직접작용 항바이러스제(DAA) 치료 중 HBV 재활성화 발생률과 위험요인 평가 |
| [NCT04405011](https://clinicaltrials.gov/study/NCT04405011) | 해당 없음 | 불명 | 60 | DAA 치료를 받는 HCV/HBV 동시감염 환자에서 뉴클레오시드 유사체 예방투여(12주 vs 24주)의 HBV 재활성화 예방 효과. 평가변수는 HCV 완치가 아닌 HBV 재활성화 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [34864158](https://pubmed.ncbi.nlm.nih.gov/34864158/) | 2022 | 무작위 시험 | Clin Gastroenterol Hepatol | HCV/HBV 이중감염에서 DAA 치료 중 entecavir가 HBV 재활성화를 예방하는지 평가 |
| [36146665](https://pubmed.ncbi.nlm.nih.gov/36146665/) | 2022 | Cohort | Viruses | 항-HCV 항체 양성 만성 B형 간염 환자 66명에서 항-HBV 치료 후 HCV 재활성화 여부 분석 |
| [29194858](https://pubmed.ncbi.nlm.nih.gov/29194858/) | 2018 | 관찰 연구 | J Viral Hepat | DAA 치료를 받은 만성 C형 간염 환자에서 HBV 재활성화 발생이 낮음 |
| [28230928](https://pubmed.ncbi.nlm.nih.gov/28230928/) | 2017 | 관찰 연구 | J Gastroenterol Hepatol | DAA 치료 중 HBV 재활성화 위험 조사 |
| [29081251](https://pubmed.ncbi.nlm.nih.gov/29081251/) | 2017 | Review | Expert Opin Pharmacother | HBV/HCV 동시감염 치료 옵션 개관 |
| [24773464](https://pubmed.ncbi.nlm.nih.gov/24773464/) | 2014 | Review | Expert Opin Pharmacother | HBV/HCV 동시감염 치료의 최신 동향 |
| [17033303](https://pubmed.ncbi.nlm.nih.gov/17033303/) | 2002 | Review | Curr Opin Gastroenterol | 바이러스성 간염 전반 개관 |
| [16937041](https://pubmed.ncbi.nlm.nih.gov/16937041/) | 2006 | Review | Wien Med Wochenschr | 만성 B형 및 C형 간염의 현재 치료와 향후 전망 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200605263 | 바라크루드정1.0밀리그램(엔테카비르) | 분홍색의 삼각형 모양의 필름코팅정 | (유)한국비엠에스제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200605263/EE) | 유효 |
| 201206804 | 카비어정1밀리그램(엔테카비르) | 분홍색의 삼각형 모양의 필름코팅정 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206804/EE) | 유효 |
| 201206904 | 엔페드정1밀리그램(엔테카비르) | 분홍색의 삼각형 모양의 필름코팅정 | 삼일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206904/EE) | 유효 |
| 201208629 | 엔테카벨정1밀리그램(엔테카비르) | 분홍색 삼각형 모양의 필름코팅정제 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201208629/EE) | 유효 |
| 201308188 | 엔카비어정1밀리그램(엔테카비르) | 분홍색 삼각형 모양의 필름코팅정 | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201308188/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 질환을 직접 연구한 근거가 없어 근거 수준은 L5입니다. 관련 시험과 문헌은 모두 HCV/HBV 동시감염에서의 HBV 관리에 관한 것이며, entecavir의 항-HCV 효과를 보여주지 않습니다. 기전상으로도 HCV 표적 활성이 알려져 있지 않습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보
- 작용 기전(MOA) 데이터 보완
- entecavir의 항-HCV 활성을 확인하는 전임상(in vitro) 근거
- 동시감염 환자에서 HCV 바이러스 반응을 직접 평가하는 임상 근거

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

