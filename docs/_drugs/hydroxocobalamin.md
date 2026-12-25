---
layout: default
title: Hydroxocobalamin
parent: 모델 예측만 (L5)
nav_order: 406
drugbank_id: DB00200
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Hydroxocobalamin: 예측 신규 적응증 식도 정맥류 출혈 (esophageal varices with bleeding) (근거 수준 L5). 기존 적응증: 육체피로, 임신ㆍ수유기, 병중ㆍ병후의 체력 저하 시 비타민 B1, B6의 보급과 신경통, 근육통, 관절통, 구각염, 구순염…"
monitor_inn: "HYDROXOCOBALAMIN"
predicted_indications: ["esophageal varices with bleeding", "esophageal varices without bleeding"]
---

# Hydroxocobalamin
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

## Hydroxocobalamin: 비타민 보급 및 신경통 완화에서 식도 정맥류 출혈로
{: .text-alpha }

## 한 문장 요약

Hydroxocobalamin은 비타민 B12의 한 형태로, 한국에서는 육체피로나 체력 저하 시 비타민 보급과 신경통, 근육통, 관절통 등의 증상 완화에 사용되어 왔습니다.
TxGNN 모델은 **식도 정맥류 출혈(esophageal varices with bleeding)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다.
모델 예측 점수만 있는 상태이므로 근거 수준은 가장 낮은 L5입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 육체피로, 임신ㆍ수유기, 병중ㆍ병후의 체력 저하 시 비타민 B1, B6의 보급과 신경통, 근육통, 관절통, 구각염, 구순염, 구내염, 설염, 습진, 피부염 증상의 완화, 각기, 눈의 피로 |
| 예측 신규 적응증 | 식도 정맥류 출혈 (esophageal varices with bleeding) |
| TxGNN 예측 점수 | 0.9923 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Hydroxocobalamin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “시안화물은 극도로 독성이 강한 독극물이다. 신속하고 적절한 치료가 이루어지지 않으면, 고용량의 시안화물에 노출될 경우 시토크롬 산화효소 억제로 인한 세포 호흡 정지로 수 분 내에 사망에 이를 수 있다. […] 각 히드록소코발라민 분자는 3가 코발트 이온에 연결된 히드록소 리간드를 시안화물 이온으로 치환함으로써 시안화물 이온 1개와 결합하여 시아노코발라민을 형성하며, 이는 이후 소변으로 배설된다.” 영어 원문: "Cyanide is an extremely toxic poison. In the absence of rapid and adequate treatment, exposure to a high dose of cyanide can result in death within minutes due to the inhibition of cytochrome oxidase resulting in arrest of cellular respiration. […] Each hydroxocobalamin molecule can bind one cyanide ion by substituting it for the hydroxo ligand linked to the trivalent cobalt ion, to form cyanocobalamin, which is then excreted in the urine." ([DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b), 버전 2023-04-27; 확인일 2026-11-19). 알려진 정보에 따르면 hydroxocobalamin은 비타민 B12의 한 형태로, 메티오닌 합성효소와 메틸말로닐-CoA 뮤타제 경로의 보조인자로 작용합니다. 다만 이 기전이 문맥압 항진, 정맥류 벽 긴장도, 지혈과 연결된다는 근거는 확인되지 않았습니다.

이론적으로는 hydroxocobalamin이 一酸化窒素(nitric oxide)를 제거하는 성질이 있어 내장 혈관 확장에 영향을 줄 가능성이 있습니다. 그러나 이는 추측일 뿐이며, 이번에 정리된 데이터에서는 이를 뒷받침하는 근거가 없습니다. 따라서 이번 예측 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 실제 치료 신호라기보다 모델이 관련 질환 간에 학습한 유사성을 반영한 결과일 수 있고 생물학적 근거는 아닙니다.

참고로 정맥류 출혈이 없는 식도 정맥류(esophageal varices without bleeding)도 동일한 점수(0.9923)로 예측되어, 모델이 두 질환 노드를 구분하지 못하는 것으로 보입니다. 이 질환에는 비선택적 베타차단제와 내시경적 밴드 결찰술이라는 확립된 표준 치료가 있으며, 현재 데이터에는 여기에 hydroxocobalamin을 추가할 근거가 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

허가 건수와 상태는 빠른 개요와 아래 표에 있습니다. 주요 허가 5건은 다음과 같습니다.

<!-- review:begin kr-lic-20261124c-hydroxocobalamin-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “허가증은 총 15건이며, 모두 단일제이고 유효합니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목에는 단일 성분 제제와 복합 성분 제제가 함께 있습니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-hydroxocobalamin-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200903935 | 활비에이캡슐 | 어두운 적색의 결정 또는 가루가 소량 섞여 있는 미황색의 과립 및 분말이… | 조아제약(주) | — | 유효 |
| 201605486 | 비맥스액티브정 | 적갈색의 타원형 필름코팅정제 | (유)한풍제약 | — | 유효 |
| 201604382 | 파인하이민주(히드록소코발라민) | 맑은 암적색의 용액이 든 갈색 앰플 | 한올바이오파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201604382/EE) | 유효 |
| 200103845 | 타루펜주(히드록소코발라민) | 갈색 앰플내의 암적색액이 들어있는 주사제 | 한국프라임제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200103845/EE) | 유효 |
| 201708334 | 지씨비타일이주(히드록소코발라민) | 맑은 암적색의 용액이 든 갈색 앰플 | (주)녹십자웰빙 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201708334/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-hydroxocobalamin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Hydroxocobalamin의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M051985]히드록소코발라민 | 11 |
| 주성분 (MFDS 원문) | [M248795]피리독살포스페이트수화물\|[M223357]히드록소코발라민아세트산염\|[M258605]티아민 디설피드 | 1 |
| 주성분 (MFDS 원문) | [M223289]폴산\|[M204304]피리독신염산염\|[M243439]판토텐산칼슘\|[M247683]콜린타르타르산염\|[M281413]콜레칼시페롤농축분말\|[M040064]니코틴산아미드\|[M223167]우르소데옥시콜산\|[M248795]피리독살포스페이트수화물\|[M255819]토코페롤아세테이트 2배산\|[M244365]셀레늄함유건조효모\|[M040262]산화마그네슘\|[M096428]벤포티아민\|[M243785]산화아연\|[M223357]히드록소코발라민아세트산염\|[M050704]비오틴\|[M040488]이노시톨\|[M040133]리보플라빈\|[M222995]리보플라빈부티레이트\|[M208932]γ-오리자놀\|[M236913]제피아스코르브산 | 1 |
| 주성분 (MFDS 원문) | [M051415]푸르설티아민\|[M248795]피리독살포스페이트수화물\|[M255819]토코페롤아세테이트 2배산\|[M223357]히드록소코발라민아세트산염\|[M222995]리보플라빈부티레이트\|[M258994]아스코르브산 | 1 |
| 주성분 (MFDS 원문) | [M255819]토코페롤아세테이트 2배산\|[M248795]피리독살포스페이트수화물\|[M051415]푸르설티아민\|[M236926]직타용아스코르브산\|[M223357]히드록소코발라민아세트산염\|[M222995]리보플라빈부티레이트 | 1 |
| 주성분 (MFDS 원문) | [M241191]티아민질산염3배산\|[M247683]콜린타르타르산염\|[M223289]폴산\|[M223369]인산수소칼슘수화물\|[M248244]레티놀팔미테이트과립\|[M202809]감마-오리자놀\|[M244748]판토텐산칼슘\|[M051865]인산피리독살\|[M223357]히드록소코발라민아세트산염\|[M222995]리보플라빈부티레이트\|[M258994]아스코르브산 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 4종 | 4 |
| 업체 | 일동제약(주) | 2 |
| 업체 | 안국약품(주) | 2 |
| 업체 | 조아제약(주) | 1 |
| 업체 | 한올바이오파마(주) | 1 |
| 업체 | 한국프라임제약(주) | 1 |
| 업체 | 그 밖에 13종 | 13 |
| 제형 구성 | 단일제 | 11 |
| 제형 구성 | 복합제 | 9 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-hydroxocobalamin-1 -->

## 안전성 고려사항

- **지식 그래프 기반 금기 질환**: 고혈압성 장애(hypertensive disorder), 고혈압(hypertension). 이는 라벨 문구가 아니라 TxGNN 지식 그래프(PrimeKG)의 약물-질환 금기 연결에서 도출된 정보입니다.
- **약물 상호작용**: 총 32건이 확인되었으며, 이 중 20건이 조회되었습니다. 등급이 확인된 항목은 아래와 같습니다.
  - 중등도(Moderate): Arsenic trioxide, Chloramphenicol, Iodide I-131, Iodide I-123
  - 등급 미상(Unknown): Omeprazole, Lansoprazole, Simvastatin, Loperamide, Prednisolone, Ranitidine, Acetylsalicylic acid, Budesonide, Folic acid, Valsartan, Ramipril, Lorazepam, Citalopram, Acetaminophen, Mirtazapine, Levothyroxine

허가사항의 경고 및 주의사항은 이번 데이터에서 확인되지 않았으므로, 상세 내용은 허가사항(식약처 의약품안전나라)을 직접 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 예측 점수(0.9923) 외에는 임상시험, 문헌, 작용 기전 등 어떤 근거도 없습니다. 또한 식도 정맥류에는 확립된 표준 치료가 있고, 지식 그래프상 고혈압이 금기 질환으로 연결되어 있어 현 단계에서 진행하기는 어렵습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(경고, 금기)의 확보 및 분석. 안전성 선별 단계로 진행하기 위한 필수 선결 과제입니다.
- DrugBank 등을 통한 작용 기전(MOA) 데이터 보완
- hydroxocobalamin(질소산화물 제거 작용)과 문맥압 항진 사이의 생물학적 연관성에 대한 전임상 또는 문헌 근거 탐색
- 출혈 유무에 따른 두 질환 예측이 구분되는지 모델 결과 재검증
- 고혈압 금기 연결의 임상적 의미 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b) |
| 2026-11-24 | 단일·복합 표기: “허가증은 총 15건이며, 모두 단일제이고 유효합니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

