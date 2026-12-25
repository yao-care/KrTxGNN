---
layout: default
title: Dabigatran Etexilate
parent: 모델 예측만 (L5)
nav_order: 245
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Dabigatran Etexilate: 예측 신규 적응증 경화성 담관염 (Sclerosing Cholangitis) (근거 수준 L5). 기존 적응증: 1. 비판막성 심방세동 환자에서 뇌졸중 및 전신색전증의 위험 감소 2. 심재성 정맥혈전증 및 폐색전증의…"
monitor_inn: "DABIGATRAN ETEXILATE"
predicted_indications: ["sclerosing cholangitis", "obsolete familial combined hyperlipidemia", "hypoalphalipoproteinemia", "homozygous familial hypercholesterolemia", "primary release disorder of platelets"]
---

# Dabigatran Etexilate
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

## Dabigatran etexilate: 항응고 치료에서 경화성 담관염으로
{: .text-alpha }

## 한 문장 요약

Dabigatran etexilate는 직접 트롬빈 억제제 계열의 경구 항응고제로, 한국에서 시판 중입니다. TxGNN 모델은 **경화성 담관염(sclerosing cholangitis)**에 효과가 있을 수 있다고 예측하지만, 이 약을 직접 평가한 임상시험은 **0건**이고 직접 관련된 문헌도 **없습니다**. 현재로서는 모델 예측 수준의 근거만 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 비판막성 심방세동 환자에서 뇌졸중 및 전신색전증의 위험 감소 2. 심재성 정맥혈전증 및 폐색전증의 치료 3. 심재성 정맥혈전증 및 폐색전증의 재발 위험 감소 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804541/EE)) |
| 예측 신규 적응증 | 경화성 담관염 (Sclerosing Cholangitis) |
| TxGNN 예측 점수 | 0.9982 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 6건 / 전체 14건) |
| 허가증 수 | 14건 (유효 6건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Dabigatran Etexilate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “다비가트란 및 그 아실 글루쿠로나이드는 경쟁적 직접 트롬빈 억제제이다. 트롬빈(세린 프로테아제)은 응고 연쇄반응 중 피브리노겐이 피브린으로 전환되도록 하므로, 트롬빈의 억제는 혈전의 생성을 방지한다.” 영어 원문: "Dabigatran and its acyl glucuronides are competitive, direct thrombin inhibitors. Because thrombin (serine protease) enables the conversion of fibrinogen into fibrin during the coagulation cascade, its inhibition prevents the development of a thrombus." ([DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901), 버전 2026-11-02; 확인일 2026-11-19). 알려진 정보에 따르면 dabigatran etexilate는 활성 대사체인 dabigatran으로 전환되어 트롬빈을 직접 억제하는 경구 항응고제입니다.

경화성 담관염과의 연관성은 간접적이며 추측 수준입니다. 트롬빈/PAR 신호 전달이 간 섬유화와 염증에 관여한다는 점에서 이론적 연결 고리가 있을 수 있습니다. 그러나 이를 뒷받침하는 직접 연구는 확인되지 않았습니다.

TxGNN 점수가 매우 높더라도 이는 계산상의 예측일 뿐, 실제 효능을 입증하는 것이 아닙니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [36906733](https://pubmed.ncbi.nlm.nih.gov/36906733/) | 2023 | DDI/시험관 약리 연구 | Clinical Pharmacokinetics | FXR 작용제 cilofexor(원발성 경화성 담관염 등 개발 중)의 CYP 및 수송체 매개 약물 상호작용 평가. dabigatran과 무관하여 효능 근거가 되지 않음 |

임상시험 근거로 제시할 수 있는 등록 시험은 없습니다. 현재 관련 임상시험 등록이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201804541 | 다비란캡슐150mg(다비가트란에텍실레이트) | 미황색의 펠렛이 충진된 상부 밝은 파란색, 하부 흰색의 경질 캡슐제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804541/EE) | 유효 |
| 201804539 | 다비올캡슐110밀리그램(다비가트란에텍실레이트) | 미황색의 펠렛이 충진된 상부 밝은 파란색, 하부 밝은 파란색의 경질 캡슐… | (주)다산제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804539/EE) | 유효 |
| 201100747 | 프라닥사캡슐150밀리그램(다비가트란에텍실레이트메실산염) | 황색 펠렛이 든 상부 밝은 파란색, 하부 흰색의 경질 캡슐제 | 한국베링거인겔하임(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201100747/EE) | 유효 |
| 201804538 | 다비올캡슐150밀리그램(다비가트란에텍실레이트) | 미황색의 펠렛이 충진된 상부 밝은 파란색, 하부 흰색의 경질 캡슐제 | (주)다산제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201804538/EE) | 유효 |
| 201100749 | 프라닥사캡슐110밀리그램(다비가트란에텍실레이트메실산염) | 황색 펠렛이 든 상부 밝은 파란색, 하부 밝은 파란색의 경질 캡슐제 | 한국베링거인겔하임(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201100749/EE) | 유효 |

위 표는 허가 14건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-dabigatran_etexilate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Dabigatran Etexilate의 자료에는 허가 14건이 있고, 그중 6건이 유효하며 8건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M265645]다비가트란에텍실레이트 | 4 |
| 주성분 (MFDS 원문) | [M251630]다비가트란에텍실레이트메실산염 | 2 |
| 업체 | 삼진제약(주) | 2 |
| 업체 | (주)다산제약 | 2 |
| 업체 | 한국베링거인겔하임(주) | 2 |
| 제형 구성 | 단일제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 6건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-dabigatran_etexilate-1 -->

## 안전성 고려사항

- **지식그래프상 금기 질환** (허가사항이 아닌 TxGNN 지식그래프 기반): 혈액응고 질환, 빈혈, 대적혈구성 빈혈, 뇌내출혈

허가사항의 경고 및 금기는 허가사항 원문을 참조하세요. 항응고제 특성상 출혈 위험에 대한 별도 평가가 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
경화성 담관염에 대한 근거는 모델 예측(L5)뿐이며, 검색된 문헌 1편은 다른 약물(cilofexor)에 관한 것이어서 효능 근거가 되지 않습니다. 기전 연결도 추측 수준이고, 항응고제의 출혈 위험이 담관염 환자에게 추가 부담이 될 수 있습니다.

**진행하려면 필요한 것:**
- 허가사항 원문의 경고·금기 확인 (안전성 선별의 차단 요소)
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 트롬빈/PAR 신호와 경화성 담관염·간 섬유화의 연관성에 대한 전임상 또는 기전 연구
- 간·담도 질환 환자에서의 출혈 위험 평가 및 간 기능 저하 시 약동학 자료
- 본 약물을 직접 평가하는 임상시험 또는 관찰 연구 자료

> 참고: 순위 2~5위 예측(가족성 복합 고지질혈증, 저알파지단백혈증, 동형접합 가족성 고콜레스테롤혈증, 혈소판 방출 장애)도 모두 근거 수준 L5 또는 L4이며 Hold 상태입니다. 특히 혈소판 방출 장애는 출혈성 결함이어서 항응고제가 오히려 악화시킬 우려가 있습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 6건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

