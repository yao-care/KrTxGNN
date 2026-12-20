---
layout: default
title: Hydroxocobalamin Acetate
parent: 모델 예측만 (L5)
nav_order: 534
evidence_level: L5
indication_count: 2
drugbank_id: DB00200
monitor_inn: "Hydroxocobalamin"
predicted_indications: ["esophageal varices with bleeding", "esophageal varices without bleeding"]
last_modified_at: 2026-12-20
description: "Hydroxocobalamin Acetate: 예측 신규 적응증 출혈을 동반한 식도 정맥류 (esophageal varices with bleeding) (근거 수준 L5). 기존 적응증: 이 약은 육체피로, 임신ㆍ수유기, 병중ㆍ병후(병을 앓는 동안이나 회복 후)의 체력 저하 시 비타민 B1…"
---

# Hydroxocobalamin Acetate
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

## Hydroxocobalamin Acetate: 출혈을 동반한 식도 정맥류 (esophageal varices with bleeding)
{: .text-alpha }

## 한 문장 요약

Hydroxocobalamin Acetate는 비타민 B12 계열 약물로, 국내에 단일 주사제와 복합 비타민제 형태로 허가되어 있습니다.
TxGNN 모델은 **출혈을 동반한 식도 정맥류(esophageal varices with bleeding)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험과 문헌은 각각 0건**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 육체피로, 임신ㆍ수유기, 병중ㆍ병후(병을 앓는 동안이나 회복 후)의 체력 저하 시 비타민 B1, B6의 보급과 신경통, 근육통, 관절통(요(허리)통, 어깨결림 등), 구각염(입꼬리염), 구순염(입술염), 구내염(입안염), 설염(혀염), 습진, 피부염 증상의 완화, 각기, 눈의 피로에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201604382/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200103845/EE); 이 약은 육체피 |
| 예측 신규 적응증 | 출혈을 동반한 식도 정맥류 (esophageal varices with bleeding) |
| TxGNN 예측 점수 | 0.9923 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부일 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Hydroxocobalamin Acetate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “시안화물은 극도로 독성이 강한 독극물이다. 신속하고 적절한 치료가 이루어지지 않으면, 고용량의 시안화물에 노출될 경우 시토크롬 산화효소 억제로 인한 세포 호흡 정지로 수 분 내에 사망에 이를 수 있다. […] 각 히드록소코발라민 분자는 3가 코발트 이온에 연결된 히드록소 리간드를 시안화물 이온으로 치환함으로써 시안화물 이온 1개와 결합하여 시아노코발라민을 형성하며, 이는 이후 소변으로 배설된다.” 영어 원문: "Cyanide is an extremely toxic poison. In the absence of rapid and adequate treatment, exposure to a high dose of cyanide can result in death within minutes due to the inhibition of cytochrome oxidase resulting in arrest of cellular respiration. […] Each hydroxocobalamin molecule can bind one cyanide ion by substituting it for the hydroxo ligand linked to the trivalent cobalt ion, to form cyanocobalamin, which is then excreted in the urine." ([DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b), 버전 2023-04-27; 확인일 2026-12-20). 이 약은 비타민 B12의 한 형태로 알려져 있으며, 문門脈 고혈압이나 정맥류 출혈에서 확립된 역할은 없습니다.

가설 수준에서는 일산화질소(NO) 제거 작용이 문맥 고혈압에서의 내장 혈관 확장에 영향을 줄 가능성이 거론될 수 있습니다. 그러나 이는 검증되지 않은 추정이며, 이번에 정리한 데이터로는 뒷받침되지 않습니다.

정맥류 출혈의 표준 치료(혈관활성 약물, 내시경적 밴드 결찰술, 비선택적 베타차단제)는 이미 확립되어 있습니다. 히드록소코발라민이 이를 대체하거나 보완할 수 있다는 근거는 없습니다. 같은 점수(0.9923)로 예측된 출혈을 동반하지 않는 식도 정맥류와 구분되지 않는 점으로 보아, 모델이 두 질환 노드를 변별하지 못했을 가능성도 있습니다.

## 한국 시판 정보

아래는 확인된 허가 중 단일 성분 제제 주요 5건입니다. 허가증이 최소 20건이며 목록은 일부일 수 있습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197000037 | 아로나민골드정 | 1. 내수용 : 이 약은 적색의 필름코팅정이다. 2. 수출용 : 이 약은… | 일동제약(주) | — | 유효 |
| 198901883 | 라노빈주사액(히드록소코발라민)(수출명: HYCODON Injection) | 맑은 암적색의 용액이 든 갈색앰플 | 알보젠코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198901883/EE) | 유효 |
| 199301198 | 비오라민정 | 적색의 타원형 필름코팅정 (수출용: 적갈색의 타원형 필름코팅정) | 명인제약(주) | — | 유효 |
| 200101414 | 비코라민주(히드록소코발라민) | 맑은 암적색의 용액이 든 갈색 앰플 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200101414/EE) | 유효 |
| 200103845 | 타루펜주(히드록소코발라민) | 갈색 앰플내의 암적색액이 들어있는 주사제 | 한국프라임제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200103845/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 직접 뒷받침하는 임상시험과 문헌이 없고 작용 기전 데이터도 없어 근거 수준은 L5입니다. 정맥류 출혈에는 확립된 표준 치료가 있으며, 이 약이 추가 이점을 준다는 증거도 없습니다.

**진행하려면 필요한 것:**
- 작용 기전(MOA) 데이터 확보 및 문맥 고혈압과의 기전적 연관성 검증
- 식도 정맥류 또는 문맥 고혈압에 대한 전임상·임상 연구 문헌 탐색
- 허가사항(경고, 금기, 상호작용) 확보를 통한 안전성 검토
- 표준 치료 대비 추가 이점을 평가할 수 있는 연구 설계

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

