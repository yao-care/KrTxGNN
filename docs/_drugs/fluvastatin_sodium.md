---
layout: default
title: Fluvastatin Sodium
parent: 모델 예측만 (L5)
nav_order: 477
evidence_level: L5
indication_count: 6
drugbank_id: DB01095
monitor_inn: "Fluvastatin"
predicted_indications: ["HIV infectious disease", "cholesterol-ester transfer protein deficiency", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "fibroma of prostate"]
last_modified_at: 2026-12-20
description: "Fluvastatin Sodium: 예측 신규 적응증 HIV 감염증 (HIV infectious disease) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Fluvastatin Sodium
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **6** 건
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

## Fluvastatin Sodium: HIV 감염증 (HIV infectious disease)
{: .text-alpha }

## 한 문장 요약

Fluvastatin Sodium은 HMG-CoA 환원효소 억제제(스타틴) 계열의 약물입니다.
TxGNN 모델은 **HIV 감염증(HIV infectious disease)**에 효과가 있을 수 있다고 예측합니다.
다만 이 질환 자체를 직접 다룬 임상시험은 없고, HIV 환자 대상 문헌 14편이 있으나 대부분 지질 관리, 약물 상호작용, 동반 감염을 다룹니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200108760/EE) |
| 예측 신규 적응증 | HIV 감염증 (HIV infectious disease) |
| TxGNN 예측 점수 | 0.9988 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Fluvastatin Sodium 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “플루바스타틴은 HMG-CoA 환원효소의 경쟁적 억제제이며, 이 효소는 3-히드록시-3-메틸글루타릴-조효소 A (HMG-CoA)를 콜레스테롤의 전구체인 메발론산으로 전환하는 속도 제한 효소이다.” 영어 원문: "Fluvastatin is a competitive inhibitor of HMG-CoA reductase, the rate limiting enzyme that converts 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) to mevalonate, a precursor of cholesterol." ([DailyMed: Fluvastatin Sodium Er (fluvastatin sodium) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ab4296c-87c2-4c64-b218-d620eef51310), 버전 2024-01-31; 확인일 2026-12-20). 일반적으로 스타틴은 HMG-CoA 환원효소를 억제해 콜레스테롤 합성을 낮추며, 항염증 및 면역조절 작용(다면 효과)도 보고되어 있습니다.

HIV 감염에서는 만성 면역 활성화와 염증이 심혈관 질환 등 동반 질환을 유발합니다. 스타틴이 이런 염증·면역 활성화 지표를 완화할 수 있다는 가설이 예측의 배경으로 보입니다. 전임상 연구에서는 fluvastatin이 HIV 연관 신병증 마우스 모델에서 podocyte 손상을 막았습니다(PMID 19188342).

그러나 HIV 환자 대상 임상 연구 대부분은 항바이러스 효과가 아니라 지질 저하(심혈관 대사) 목적이었습니다. HIV/HCV 동반 감염 연구도 HIV 자체가 아닌 C형 간염 바이러스 치료 보조 효과를 평가했습니다. 따라서 HIV 감염증 자체에 대한 치료 효과를 직접 뒷받침하는 연구는 확인되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [19838098](https://pubmed.ncbi.nlm.nih.gov/19838098/) | 2010 | RCT | AIDS | 프로테아제 억제제를 복용하는 이상지질혈증 HIV 환자에서 rosuvastatin과 pravastatin 비교 |
| [20118492](https://pubmed.ncbi.nlm.nih.gov/20118492/) | 2010 | 임상연구 (공개, 무작위) | J Antimicrob Chemother | HIV/HCV 동반 감염자에서 peg-interferon·ribavirin 보조요법으로서 fluvastatin 평가 |
| [16868453](https://pubmed.ncbi.nlm.nih.gov/16868453/) | 2006 | 코호트 | AIDS | HIV 환자에서 ezetimibe와 fluvastatin 80 mg의 LDL 콜레스테롤 감소 효과 비교 (각각 약 20%, 24%) |
| [33238713](https://pubmed.ncbi.nlm.nih.gov/33238713/) | 2021 | 코호트 | AIDS Res Hum Retroviruses | 항레트로바이러스 치료 중인 HIV 감염자에서 스타틴 사용과 염증·면역 활성화 지표의 연관성 |
| [15293079](https://pubmed.ncbi.nlm.nih.gov/15293079/) | 2004 | 임상연구 | Infection | HIV 환자에서 fluvastatin과 pravastatin의 지질 저하 효과 및 indinavir과의 상호작용 비교 |
| [19215577](https://pubmed.ncbi.nlm.nih.gov/19215577/) | 2009 | 파일럿 연구 | J Viral Hepat | HIV-HCV 동반 감염자에서 fluvastatin이 HCV 복제에 미치는 영향 |
| [19188342](https://pubmed.ncbi.nlm.nih.gov/19188342/) | 2009 | 전임상 (마우스) | Nephrol Dial Transplant | HIV 연관 신병증 마우스 모델에서 fluvastatin의 podocyte 손상 예방 |
| [23703578](https://pubmed.ncbi.nlm.nih.gov/23703578/) | 2013 | 리뷰 | Clin Pharmacokinet | 스타틴과 항바이러스 프로테아제 억제제 간 약물 상호작용 |
| [19372973](https://pubmed.ncbi.nlm.nih.gov/19372973/) | 2008 | 리뷰 | Curr Opin HIV AIDS | HIV 환자에서 지질 저하 요법의 효과 분석 |
| [12660532](https://pubmed.ncbi.nlm.nih.gov/12660532/) | 2003 | 리뷰 | AIDS | HAART 중인 HIV 환자의 고지혈증에 대한 스타틴·fibrate 역할 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200108760 | 레스콜엑스엘서방정(플루바스타틴나트륨) | 황색의 원형 필름 코팅 서방정 | 한국노바티스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200108760/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
HIV 감염증 자체를 직접 연구한 임상시험이나 문헌이 확인되지 않아 근거 수준은 L5입니다. 기존 문헌은 지질 관리, 약물 상호작용, HCV 동반 감염에 집중되어 있습니다.

**진행하려면 필요한 것:**
- HIV 감염 자체(바이러스 부하, 면역 활성화 등)를 평가변수로 한 임상시험 또는 전임상 근거
- 작용 기전(MOA) 데이터 확보 및 HIV와의 기전적 연관성 분석
- 허가사항(경고·금기) 확보를 통한 안전성 검토
- 항레트로바이러스제와의 약물 상호작용 평가

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Fluvastatin Sodium Er (fluvastatin sodium) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ab4296c-87c2-4c64-b218-d620eef51310) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Fluvastatin Sodium Er (fluvastatin sodium) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ab4296c-87c2-4c64-b218-d620eef51310) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

