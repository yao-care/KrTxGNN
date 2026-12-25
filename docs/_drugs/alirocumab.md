---
layout: default
title: Alirocumab
parent: 모델 예측만 (L5)
nav_order: 39
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Alirocumab: 예측 신규 적응증 X-연관 어린선, 스테로이드 설파타아제 결핍 없음 (ichthyosis, X-linked… (근거 수준 L5). 기존 적응증: 1) 원발성 고콜레스테롤혈증 및 혼합형 이상지질혈증 이 약은 원발성 고콜레스테롤혈증 (이종접합 가족형 및…"
monitor_inn: "Alirocumab"
predicted_indications: ["ichthyosis, X-linked, without steroid sulfatase deficiency", "disorder of other vitamins and cofactors metabolism and transport", "xanthomatosis (disease)", "46,XY disorder of sexual development due to dihydrotestosterone backdoor pathway biosynthesis defect", "cholesterol catabolic process disease", "46,XY disorder of sex development due to a cholesterol synthesis defect", "dappled diaphyseal dysplasia", "neutral lipid storage disease", "3-hydroxyacyl-CoA dehydrogenase deficiency", "spastic paraplegia-optic atrophy-neuropathy and spastic paraplegia-optic atrophy-neuropathy-related disorder"]
---

# Alirocumab
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **10** 건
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

## Alirocumab: 고콜레스테롤혈증에서 X-연관 어린선, 스테로이드 설파타아제 결핍 없음으로
{: .text-alpha }

## 한 문장 요약

Alirocumab은 PCSK9를 표적으로 하는 단클론항체로, 원래 LDL 콜레스테롤을 낮추는 지질강하 치료에 사용되었습니다.
TxGNN 모델은 **X-연관 어린선(스테로이드 설파타아제 결핍 없음)**에 효과가 있을 수 있다고 예측하지만(예측 점수 0.9943), 이 질환을 직접 뒷받침하는 **임상시험은 0건, 문헌도 0건**입니다.
이 예측의 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 모델이 관련 질환 간에 학습한 유사성을 반영한 것일 수 있고 생물학적 근거는 아닙니다. 따라서 현 단계에서는 보류가 타당합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1) 원발성 고콜레스테롤혈증 및 혼합형 이상지질혈증 이 약은 원발성 고콜레스테롤혈증 (이종접합 가족형 및 비가족형) 또는 혼합형 이상지질혈증을 가진 성인 환 자의 치료를 위하여, 식이요법에 대한 보조요법으로 사용한다. - 최대 내약 용량의 스타틴으로 충분히 LDL-콜레스테롤이 조절되지… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202300530/EE)) |
| 예측 신규 적응증 | X-연관 어린선, 스테로이드 설파타아제 결핍 없음 (ichthyosis, X-linked, without steroid sulfatase deficiency) |
| TxGNN 예측 점수 | 0.9943 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 5건 / 전체 5건) |
| 허가증 수 | 5건 (유효 5건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Alirocumab 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “알리로쿠맙은 프로단백질 전환효소 서브틸리신/켁신 9형(PCSK9)에 결합하는 인간 단클론항체이다. PCSK9은 간세포 표면의 저밀도지단백(LDL) 수용체(LDLR)에 결합하여 간 내에서 LDLR 분해를 촉진한다.” 영어 원문: "Alirocumab is a human monoclonal antibody that binds to proprotein convertase subtilisin kexin type 9 (PCSK9). PCSK9 binds to the low-density lipoprotein (LDL) receptors (LDLR) on the surface of hepatocytes to promote LDLR degradation within the liver." ([DailyMed: Praluent (alirocumab) prescribing information, Regeneron Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7bcfbac2-e8ac-4569-8edc-bcde3b1fd172), 버전 2026-07-16; 확인일 2026-11-19). 다만 약리 정보에 따르면 Alirocumab은 PCSK9(proprotein convertase subtilisin/kexin type 9)에 결합하는 항체입니다. PCSK9를 억제하면 LDL 수용체 재순환이 늘어 혈중 LDL-C가 감소합니다. 미국 FDA는 2015년 7월 이형접합 가족성 고콜레스테롤혈증과 임상적 죽상경화성 심혈관질환 환자에게 이 약을 승인했습니다.

X-연관 어린선은 스테로이드 설파타아제와 콜레스테롤 황산염 축적과 연관된 피부 질환입니다. PCSK9 억제 및 LDL-C 저하와 직접 이어지는 기전적 연결 고리는 확인되지 않았습니다. 높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영한 것일 수 있으며, 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-alirocumab-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Alirocumab을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT06083961](https://clinicaltrials.gov/study/NCT06083961) | The Effect of Early Administration of PCSK9 Inhibitor to Acute Ischemic Stroke Patients Associated With Atherosclerosis on the Stroke Prognosis and Li… | Phase 4 | Unknown | 200 | Asan Medical Center | 2023-10-15 – 2026-11-15 |
| [NCT01663402](https://clinicaltrials.gov/study/NCT01663402) | ODYSSEY Outcomes: Evaluation of Cardiovascular Outcomes After an Acute Coronary Syndrome During Treatment With Alirocumab | Phase 3 | Completed | 18924 | Investigational Site Number 410013 · Investigational Site Number 410003 · Investigational Site Number 410002 외 10곳 | 2012-10 – 2018-01-23 |
| [NCT01644188](https://clinicaltrials.gov/study/NCT01644188) | Efficacy and Safety of Alirocumab (SAR236553/REGN727) Versus Ezetimibe on Top of Statin in High Cardiovascular Risk Patients With Hypercholesterolemia… | Phase 3 | Completed | 720 | Investigational Site Number 410908 · Investigational Site Number 410920 · Investigational Site Number 410926 외 11곳 | 2012-08 – 2015-07 |
| [NCT02289963](https://clinicaltrials.gov/study/NCT02289963) | Evaluation of Alirocumab in Addition to Lipid-Modifying Therapy in Patients With High Cardiovascular Risk and Hypercholesterolemia in South Korea and… | Phase 3 | Completed | 199 | Investigational Site Number 410001 · Investigational Site Number 410009 · Investigational Site Number 410017 외 13곳 | 2015-01 – 2016-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 4건이 확인되었고 그중 4건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-alirocumab-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202300530 | 프랄런트펜주300mg(알리로쿠맙) | 무색 내지 미황색의 주사액이 충전되어 있는 주사침이 부착된 투명 유리 프… | (주)사노피-아벤티스코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202300530/EE) | 유효 |
| 201700394 | 프랄런트주75mg(알리로쿠맙) | 무색 내지 미황색의 주사액이 충전되어 있는 주사침이 부착된 투명 유리 프… | (주)사노피-아벤티스코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201700394/EE) | 유효 |
| 201700395 | 프랄런트펜주150mg(알리로쿠맙) | 무색 내지 미황색의 주사액이 충전되어 있는 주사침이 부착된 투명 유리 프… | (주)사노피-아벤티스코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201700395/EE) | 유효 |
| 201700396 | 프랄런트펜주75mg(알리로쿠맙) | 무색 내지 미황색의 주사액이 충전되어 있는 주사침이 부착된 투명 유리 프… | (주)사노피-아벤티스코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201700396/EE) | 유효 |
| 201700393 | 프랄런트주150mg(알리로쿠맙) | 무색 내지 미황색의 주사액이 충전되어 있는 주사침이 부착된 투명 유리 프… | (주)사노피-아벤티스코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201700393/EE) | 유효 |

<!-- licenses:end -->

제조사는 모두 (주)사노피-아벤티스코리아입니다(허가 건수와 상태는 빠른 개요와 위 표 참조).

<!-- review:begin kr-lic-20261124c-alirocumab-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “제조사는 모두 (주)사노피-아벤티스코리아이며, 5건 모두 단일제로 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 단일 성분 제제입니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-alirocumab-1 -->

<!-- review:begin kr-lf-20261225-alirocumab-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Alirocumab의 자료에는 허가 5건이 있고, 그중 5건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M265526]알리로쿠맙 | 5 |
| 업체 | (주)사노피-아벤티스코리아 | 5 |
| 제형 구성 | 단일제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 5건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-alirocumab-1 -->

## 안전성 고려사항

- **약물 상호작용**: 약리 데이터베이스에서 확인된 항목은 표적인 PCSK9(상호작용 대상: proprotein convertase subtilisin/kexin type 9)뿐이며, 병용 약물과의 임상적 상호작용 등급은 제시되지 않았습니다.

그 외 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
X-연관 어린선에 대한 임상시험과 문헌이 전혀 없고(근거 수준 L5), PCSK9 억제와 이 질환 사이의 타당한 기전적 연결도 확인되지 않았습니다. 높은 모델 점수만으로는 개발을 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- X-연관 어린선의 병태생리(콜레스테롤 황산염 대사)와 PCSK9 경로의 연관성을 입증하는 전임상 또는 기전 연구
- 허가사항(경고, 금기, 허가 적응증)의 확보 및 분석: 현재 안전성 선별을 진행할 수 없는 상태
- 상세한 작용 기전(MOA) 데이터 보완

**참고: 다른 예측 후보**
같은 모델의 상위 예측 중 다음 두 가지는 상대적으로 의미 있는 검토 대상입니다.
- **황색종증(xanthomatosis, 점수 0.9937, L4)**: 심한 고콜레스테롤혈증에서 지질이 침착되어 생기는 질환이므로, LDL-C 저하가 병변 소실을 도울 수 있다는 간접적이나 생물학적으로 일관된 근거가 있습니다. 다만 확인된 문헌 2편은 증례 보고 수준이어서 Alirocumab의 효과를 확증하지 못합니다(sitosterolemia는 ABCG5/ABCG8 이상이라 효과가 불확실). 연구 질문(Research Question) 단계입니다.
- **콜레스테롤 이화과정 질환(cholesterol catabolic process disease, 점수 0.9936, L4)**: 가족성 고콜레스테롤혈증 등 이미 승인된 적응증과 겹치는 범주입니다. 검색된 문헌 19편은 주로 PCSK9 치료제 리뷰와 안전성 분석(47,296 환자-년 관찰 포함)이며, 새로운 재창출이라기보다 기존 용도의 재발견에 가깝습니다.

나머지 상위 예측(비타민·보조인자 대사 장애, 46,XY 성분화 장애, 반점 골간 이형성증, 중성지질 저장병, 3-하이드록시아실-CoA 탈수소효소 결핍증, 경직성 하지마비-시신경위축-신경병증)은 기전적 연결과 임상 근거가 모두 없어 Hold가 적절합니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Praluent (alirocumab) prescribing information, Regeneron Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7bcfbac2-e8ac-4569-8edc-bcde3b1fd172) |
| 2026-11-24 | 단일·복합 표기: “제조사는 모두 (주)사노피-아벤티스코리아이며, 5건 모두 단일제로 유효 …” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 5건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 4건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

