---
layout: default
title: Dabigatran Etexilate Mesylate
parent: 모델 예측만 (L5)
nav_order: 302
evidence_level: L5
indication_count: 5
drugbank_id: DB06695
monitor_inn: "Dabigatran etexilate"
predicted_indications: ["sclerosing cholangitis", "obsolete familial combined hyperlipidemia", "hypoalphalipoproteinemia", "homozygous familial hypercholesterolemia", "primary release disorder of platelets"]
last_modified_at: 2026-12-20
description: "Dabigatran Etexilate Mesylate: 예측 신규 적응증 경화성 담관염 (sclerosing cholangitis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Dabigatran Etexilate Mesylate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Dabigatran Etexilate Mesylate: 경화성 담관염 (sclerosing cholangitis)
{: .text-alpha }

## 한 문장 요약

Dabigatran etexilate mesylate는 직접 트롬빈 억제제 계열의 항응고제입니다.
TxGNN 모델은 **경화성 담관염(sclerosing cholangitis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험은 없고 연결된 문헌 1편도 약동학적 약물 상호작용 연구여서 효능 근거로 보기 어렵습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804541/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804539/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201100747/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804538/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201100749/EE);  |
| 예측 신규 적응증 | 경화성 담관염 (sclerosing cholangitis) |
| TxGNN 예측 점수 | 0.9982 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 6건 (모두 단일제, 유효) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Dabigatran Etexilate Mesylate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “다비가트란 및 그 아실 글루쿠로나이드는 경쟁적 직접 트롬빈 억제제이다. 트롬빈(세린 프로테아제)은 응고 연쇄반응 중 피브리노겐이 피브린으로 전환되도록 하므로, 트롬빈의 억제는 혈전의 생성을 방지한다.” 영어 원문: "Dabigatran and its acyl glucuronides are competitive, direct thrombin inhibitors. Because thrombin (serine protease) enables the conversion of fibrinogen into fibrin during the coagulation cascade, its inhibition prevents the development of a thrombus." ([DailyMed: Pradaxa (dabigatran etexilate) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ac0a64a-8666-45f7-9d4f-40fd894f7e6d), 버전 2026-12-01; 확인일 2026-12-20). 알려진 정보에 따르면 dabigatran은 트롬빈을 직접 억제하는 항응고제입니다. 트롬빈은 PAR-1 신호전달을 통해 간 섬유화와 염증에 관여할 수 있고, 전임상 간 손상 모델에서 트롬빈 억제가 섬유화를 줄였다는 보고가 있어 기전상 연결 가능성은 있습니다.

다만 이는 가설 수준입니다. 담관질환에 특화된 데이터는 제공되지 않았습니다. 높은 TxGNN 점수(0.9982)는 모델 예측일 뿐 실제 효능을 입증하지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [36906733](https://pubmed.ncbi.nlm.nih.gov/36906733/) | 2023 | 약동학/시험관 DDI 평가 | Clinical Pharmacokinetics | FXR 작용제 cilofexor의 CYP 및 수송체 매개 약물 상호작용 평가. dabigatran의 효능과 무관하며 경화성 담관염에 대한 근거가 되지 않음 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201100747 | 프라닥사캡슐150밀리그램(다비가트란에텍실레이트메실산염) | 황색 펠렛이 든 상부 밝은 파란색, 하부 흰색의 경질 캡슐제 | 한국베링거인겔하임(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201100747/EE) | 유효 |
| 201100749 | 프라닥사캡슐110밀리그램(다비가트란에텍실레이트메실산염) | 황색 펠렛이 든 상부 밝은 파란색, 하부 밝은 파란색의 경질 캡슐제 | 한국베링거인겔하임(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201100749/EE) | 유효 |
| 201804538 | 다비올캡슐150밀리그램(다비가트란에텍실레이트) | 미황색의 펠렛이 충진된 상부 밝은 파란색, 하부 흰색의 경질 캡슐제 | (주)다산제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804538/EE) | 유효 |
| 201804539 | 다비올캡슐110밀리그램(다비가트란에텍실레이트) | 미황색의 펠렛이 충진된 상부 밝은 파란색, 하부 밝은 파란색의 경질 캡슐… | (주)다산제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804539/EE) | 유효 |
| 201804540 | 다비란캡슐110mg(다비가트란에텍실레이트) | 미황색의 펠렛이 충진된 상부 밝은 파란색, 하부 밝은 파란색의 경질 캡슐… | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804540/EE) | 유효 |

위 표는 허가 6건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
경화성 담관염을 직접 연구한 임상시험이나 문헌이 없어 근거 수준이 L5(모델 예측만 존재)입니다. 연결된 문헌은 다른 약물의 약동학 연구이며, 안전성 정보도 확인되지 않았습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기)의 확보 및 분석
- 작용 기전(MOA) 데이터 보완
- 담관 섬유화 및 담즙정체 전임상 모델에서 dabigatran의 효과 검증
- 경화성 담관염 환자에서의 출혈 위험 등 안전성 평가 계획

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Pradaxa (dabigatran etexilate) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ac0a64a-8666-45f7-9d4f-40fd894f7e6d) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Pradaxa (dabigatran etexilate) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ac0a64a-8666-45f7-9d4f-40fd894f7e6d) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

