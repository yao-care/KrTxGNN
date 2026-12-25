---
layout: default
title: Chlorzoxazone
parent: 모델 예측만 (L5)
nav_order: 208
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Chlorzoxazone: 예측 신규 적응증 편두통 (Migraine Disorder) (근거 수준 L5). 기존 적응증: 신경통, 요통(허리통), 어깨결림"
monitor_inn: "Chlorzoxazone"
predicted_indications: ["migraine disorder", "nephrogenic syndrome of inappropriate antidiuresis", "migraine with brainstem aura", "pulmonary hypertension", "atrophoderma vermiculata", "ulerythema ophryogenesis", "kyphoscoliotic heart disease", "rheumatoid arthritis"]
---

# Chlorzoxazone
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## Chlorzoxazone: 신경통·요통에서 편두통으로
{: .text-alpha }

## 한 문장 요약

Chlorzoxazone은 중추성 근이완제로, 한국에서 신경통, 요통(허리통), 어깨결림 치료에 사용되고 있습니다.
TxGNN 모델은 **편두통(Migraine Disorder)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험은 0건**이며 관련 문헌 3편도 소뇌 운동실조와 어지럼증을 다룬 것으로 편두통 치료 효과를 직접 뒷받침하지 않습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 신경통, 요통(허리통), 어깨결림 |
| 예측 신규 적응증 | 편두통 (Migraine Disorder) |
| TxGNN 예측 점수 | 0.9973 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Chlorzoxazone 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “동물 실험 및 인체 연구에서 얻은 자료에 따르면, 클로르족사존은 주로 척수 및 뇌의 피질하 영역 수준에서 작용하며, 이곳에서 다양한 병인에 의한 골격근 연축의 발생 및 유지에 관여하는 다연접 반사궁을 억제한다. 그 임상적 결과는 골격근 연축의 감소와 함께 통증 완화 및 해당 근육의 운동성 증가이다.” 영어 원문: "Data available from animal experiments as well as human study indicate that chlorzoxazone acts primarily at the level of the spinal cord and subcortical areas of the brain where it inhibits multisynaptic reflex arcs involved in producing and maintaining skeletal muscle spasm of varied etiology. The clinical result is a reduction of the skeletal muscle spasm with relief of pain and increased mobility of the involved muscles." ([DailyMed: chlorzoxazone prescribing information, Solubiomix](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c3d40a90-6df8-4b44-bc61-d7655c52bacb), 버전 2026-10-05; 확인일 2026-11-19). 알려진 정보에 따르면 Chlorzoxazone은 근골격계 통증과 근육 경련에 쓰이는 중추성 근이완제이며, 칼슘 의존성 칼륨 채널(SK/IK)을 활성화한다고 보고되어 있습니다.

편두통과 이어지는 유일한 연결고리는 이 이온 채널 조절 가능성입니다. 편두통의 일부 유전형(예: CACNA1A 변이)은 채널 이상과 관련되며, 마우스 모델 연구(PMID 23115190)에서 칼슘 의존성 칼륨 채널 활성화제가 CaV2.1 채널 이상으로 인한 운동실조를 완화했습니다. 다만 이는 운동실조 모델이며 편두통 자체에 대한 근거는 아닙니다.

따라서 현재 편두통에 대한 직접적인 기전적 근거는 확립되어 있지 않습니다. 0.9973이라는 높은 예측 점수는 계산 모델의 결과일 뿐 임상적 뒷받침이 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [27083881](https://pubmed.ncbi.nlm.nih.gov/27083881/) | 2016 | Review | Journal of Neurology | 소뇌 및 중추 전정 질환의 약물치료 개관. 편두통 치료 근거는 아님 |
| [24000301](https://pubmed.ncbi.nlm.nih.gov/24000301/) | 2013 | Review | Deutsches Arzteblatt International | 말초성·중추성 어지럼증의 치료와 자연 경과. 전정 편두통이 전체 어지럼증의 11.4% |
| [23115190](https://pubmed.ncbi.nlm.nih.gov/23115190/) | 2012 | 전임상(동물 연구) | Journal of Neuroscience | Cacna1a 변이 마우스에서 칼슘 의존성 칼륨 채널 활성화제가 소뇌 운동실조를 완화 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202400777 | 렉스펜에스정 | 흰색의 원형 필름코팅정 | 한솔신약(주) | — | 유효 |
| 202400815 | 티엔클라젠정 | 흰색의 원형 필름코팅정 | (주)넥스팜코리아 | — | 유효 |
| 202400957 | 다푸러펜정 | 흰색의 원형 필름코팅정 | 경남제약(주) | — | 유효 |
| 201402338 | 케어담정 | 흰색의 장방형 필름코팅정 | 조아제약(주) | — | 유효 |
| 202400351 | 리렉스담정 | 흰색의 원형 필름코팅정 | 한미약품(주) | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

허가 건수와 상태는 빠른 개요와 위 표에 있습니다.

<!-- review:begin kr-lic-20261124c-chlorzoxazone-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “전체 20건이 모두 단일제이며 유효 상태입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 단일·복합 표기와 건수를 본문에 고정해 쓰지 않고, 매주 갱신되는 허가 자료를 반영하는 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 2026-11-25에 식품의약품안전처 품목허가 상세 자료(2026-03)의 주성분명으로 품목별로 다시 확인한 결과, 이 자료에 수록된 허가 품목은 모두 복합 성분 제제입니다. 이 자료에는 허가의 일부만 수록되어 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124c-chlorzoxazone-1 -->

<!-- review:begin kr-lf-20261225-chlorzoxazone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Chlorzoxazone의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040417]에텐자미드\|[M223184]카페인수화물\|[M040614]클로르족사존 | 20 |
| 업체 | 제일헬스사이언스(주) | 1 |
| 업체 | 한솔신약(주) | 1 |
| 업체 | (주)넥스팜코리아 | 1 |
| 업체 | (주)유유제약 | 1 |
| 업체 | (주)옵투스제약 | 1 |
| 업체 | 그 밖에 15종 | 15 |
| 제형 구성 | 복합제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-chlorzoxazone-1 -->

## 안전성 고려사항

- **금기(지식그래프 기반 참고 정보, 허가 문서 아님)**: 간부전, 간질환, 담낭질환, 약물 남용/의존, 약물유발 간손상, 아세트아미노펜 중독과 관련된 것으로 나타납니다.
- **약물 상호작용**: 총 72건이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - **Major**: Morphine, Morphine(리포좀)
  - **Moderate**: Dronabinol, Metoclopramide, Nabilone, Naltrexone, Opium, Sibutramine, Ethanol, Promethazine
- **기타 안전 신호**: 다중 약물 과다복용 사례(PMID 19606800)에서 메트헤모글로빈혈증이 보고되었습니다. 이는 효능 근거가 아닌 안전성 신호입니다.

허가사항 상의 경고 및 금기는 확인되지 않았으므로, 상세 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
편두통에 대한 임상시험이 없고 문헌도 소뇌·전정 질환 및 동물 모델에 국한되어 있어 근거 수준은 L5입니다. 높은 예측 점수만으로는 진행 근거가 부족하며, 간질환 관련 금기 정보도 고려해야 합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확보 및 안전성 검토
- 작용 기전(MOA) 데이터 보강, 특히 칼륨 채널 조절과 편두통 병태생리의 연결 검증
- 편두통 또는 긴장형 두통에 대한 전임상·관찰 연구 및 소규모 탐색 임상시험
- 참고: 순위 9의 류마티스 관절염(근이완제를 통증·경련 보조요법으로 사용하는 가능성, L4)은 질병 조절 효과는 없고 오래된 보고 위주이지만, 별도 후속 연구 질문으로 검토할 수 있습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: chlorzoxazone prescribing information, Solubiomix](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c3d40a90-6df8-4b44-bc61-d7655c52bacb) |
| 2026-11-24 | 단일·복합 표기: “전체 20건이 모두 단일제이며 유효 상태입니다.” → 고정된 단일·복합 표기와 건수 삭제(건수는 빠른 개요와 표) | 정정 (2026-11-25 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

