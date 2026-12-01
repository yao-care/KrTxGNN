---
layout: default
title: Arginine
parent: 중등도 근거 (L3-L4)
nav_order: 84
evidence_level: L4
indication_count: 1
last_modified_at: 2026-12-01
description: "Arginine: 예측 신규 적응증 위마비 (Gastroparesis) (근거 수준 L4). 기존 적응증: 간질환의 보조 치료"
monitor_inn: "ARGININE"
predicted_indications: ["gastroparesis (disease)"]
---

# Arginine
{: .fs-9 }

근거 수준: **L4** | 예측 적응증: **1** 건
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

## Arginine: 간질환 보조 치료에서 위마비(Gastroparesis)로
{: .text-alpha }

## 한 문장 요약

Arginine은 한국에서 간질환 및 간기능장애에 의한 소화불량의 보조 치료에 사용되어 온 약물입니다.
TxGNN 모델은 **위마비(Gastroparesis)**에 효과가 있을 수 있다고 예측하지만, 현재 **등록된 임상시험은 0건**이며 지지 근거는 주로 동물 대상의 **전임상 문헌 9편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 간질환의 보조 치료 |
| 예측 신규 적응증 | 위마비 (Gastroparesis) |
| TxGNN 예측 점수 | 0.9942 |
| 근거 수준 | L4 (전임상·기전 연구 수준) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Arginine 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “R-Gene ® 10을 정맥 주입하면 뇌하수체 기능이 정상인 피험자에서 혈장 중 인간 성장호르몬(HGH) 농도가 현저히 상승하는 경우가 많다. 이러한 상승은 이 기능이 손상된 환자에서는 대개 감소되거나 나타나지 않는다.” 영어 원문: "Intravenous infusion of R-Gene ® 10 often induces a pronounced rise in the plasma level of human growth hormone (HGH) in subjects with intact pituitary function. This rise is usually diminished or absent in patients with impairment of this function." ([DailyMed: R-Gene (arginine hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6accf33f-9841-4327-8923-93c42020ef12), 버전 2024-04-02; 확인일 2026-12-01). 다만 알려진 정보에 따르면 Arginine은 아미노산으로서 일산화질소 합성효소(nNOS)의 기질입니다. 장관 신경계의 억제성 뉴런에서 일산화질소(NO) 신호는 위 수용(gastric accommodation)과 유문부 이완을 조절하며, 이 질소성(nitrergic) 신호가 손상되면 위마비와 관련될 수 있습니다.

전임상 연구에서 글루코코르티코이드가 L-arginine을 고갈시켜 마우스에 위마비를 유발할 수 있음이 보고되었습니다(PMID 25057793). 또한 파킨슨병 모델 쥐의 유문부 질소성 이완 장애(PMID 35380456)와 당뇨 BB 쥐의 근층신경병증(PMID 18312542)은 L-arginine/NO 경로와 위마비의 연관 가능성을 뒷받침합니다.

다만 기존 적응증(간질환 보조 치료, 간기능장애에 의한 소화불량)은 위마비와 직접적인 연관이 크지 않습니다. 사람 대상 위마비 데이터도 없어, 높은 예측 점수는 어디까지나 계산 모델의 예측입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

모두 전임상(동물) 연구 또는 사례 보고이며, RCT나 사람 대상 연구는 없습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [25057793](https://pubmed.ncbi.nlm.nih.gov/25057793/) | 2014 | 동물 연구 (마우스) | Endocrinology | 글루코코르티코이드가 L-arginine 고갈을 통해 위마비를 유발 |
| [35380456](https://pubmed.ncbi.nlm.nih.gov/35380456/) | 2022 | 동물 연구 (쥐, 기전) | Am J Physiol Gastrointest Liver Physiol | 파킨슨병 모델 쥐의 유문부 질소성 이완 장애 |
| [18312542](https://pubmed.ncbi.nlm.nih.gov/18312542/) | 2008 | 동물 연구 (쥐, 기전) | Neurogastroenterol Motil | 당뇨 BB 쥐 공장의 근층신경병증과 nNOS 발현 변화 |
| [21193530](https://pubmed.ncbi.nlm.nih.gov/21193530/) | 2011 | 동물 연구 (생리) | Am J Physiol Gastrointest Liver Physiol | 고혈당에 의한 위 운동 억제가 결절신경절 KATP 채널을 통해 매개됨 |
| [18322959](https://pubmed.ncbi.nlm.nih.gov/18322959/) | 2008 | 동물 연구 (마우스) | World J Gastroenterol | 당뇨 위마비 마우스에서 ghrelin 및 GHRP-6의 위 운동 효과 |
| [19023028](https://pubmed.ncbi.nlm.nih.gov/19023028/) | 2009 | 동물 연구 (기기 기반) | Am J Physiol Gastrointest Liver Physiol | 동기화 위 전기자극이 질소성 경로를 통해 위 수용 장애를 개선 |
| [31984783](https://pubmed.ncbi.nlm.nih.gov/31984783/) | 2020 | 동물 연구 (쥐, 기기 기반) | Am J Physiol Gastrointest Liver Physiol | 천골신경 자극이 위 수용을 증가 |
| [8194696](https://pubmed.ncbi.nlm.nih.gov/8194696/) | 1994 | 동물 연구 (쥐, 생리) | Gastroenterology | 음식 단백질 유발 아나필락시스에 의한 위 배출 지연 |
| [33867519](https://pubmed.ncbi.nlm.nih.gov/33867519/) | 2021 | 증례 보고 | Am J Case Rep | m.3243A>G 보인자에서 생활습관 변화로 혈청 젖산 정상화 (위마비와 직접 관련성은 낮음) |

## 한국 시판 정보

주요 허가를 기재합니다(허가 건수와 상태는 빠른 개요 참조).

<!-- review:begin kr-lic-20261124b-arginine-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “총 19건의 허가 중 주요 5건을 기재합니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않아, 건수를 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-arginine-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201802270 | 내간애액 | 갈색의 불투명한 플라스틱 바이알에 든 엷은 담갈색의 액제 | 초당약품공업(주) | — | 유효 |
| 200905355 | 씨큐어리버액 | 갈색의 플라스틱 바이알에 든 연한 담갈색의 액제 | 경남제약(주) | — | 유효 |
| 201201493 | 바이오아지니나액(L-아르기닌) | 엷은 황색의 맑은 액이 갈색의 바이알에 든 액제 | (주)엠앤에스그룹 | — | 유효 |
| 200200614 | 리버올라액 | 갈색의 불투명한 플라스틱 바이알에 든 엷은 담갈색의 내용액제 | (주)유한양행 | — | 유효 |
| 200200931 | 통크린정(수출용) | 연분홍색의 장방형 필름코팅정 | 명인제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200931/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

- **금기(지식그래프 기반 참고 정보, 허가사항 아님)**: 지식그래프에서는 신장질환(만성신부전·말기신부전 포함), 고칼슘혈증, 부갑상선기능항진증, 사르코이드증, 신석회화증, 신결석, 대사성 산증, 신세뇨관산증, 겸상적혈구빈혈, 심장·심혈관질환, 디기탈리스 중독, 심실세동, 페닐케톤뇨증, 변비 등과의 연관이 보고되어 있습니다. 허가 문서로 확인된 내용이 아니므로 반드시 허가사항과 대조해야 합니다.

약물 상호작용 정보는 조회되지 않았습니다. 그 외 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
위마비에 대한 근거는 동물 및 기전 연구에 한정되고, 임상시험과 사람 대상 데이터가 없습니다. 기존 적응증과의 연관성도 낮으며 작용 기전과 허가 안전성 정보도 확보되지 않아 현 단계에서 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확인 및 안전성 검토 (특히 신장질환, 전해질 이상, 심혈관질환 관련)
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 위마비 환자 대상 사람 연구 근거 (예: 위 배출 개선을 평가하는 탐색적 임상시험)
- 동물 모델에서 arginine 보충의 효과를 직접 검증하는 전임상 데이터
- 경구 제형의 위마비 적용 적합성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 허가 건수: “총 19건의 허가 중 주요 5건을 기재합니다.” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: R-Gene (arginine hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6accf33f-9841-4327-8923-93c42020ef12) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

