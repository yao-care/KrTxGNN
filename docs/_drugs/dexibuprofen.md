---
layout: default
title: Dexibuprofen
parent: 모델 예측만 (L5)
nav_order: 270
evidence_level: L5
indication_count: 8
monitor_inn: "Dexibuprofen"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "WHIM syndrome"]
last_modified_at: 2026-11-24
description: "Dexibuprofen: 예측 신규 적응증 짧은손가락증-합지증 증후군 (근거 수준 L5). 기존 적응증: 만성 다발성 관절염, 류마티스관절염, 관절증, 강직척추염, 외상 및 수술 후 통증성 부종 또는 염증…"
---

# Dexibuprofen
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

## Dexibuprofen: 관절염·통증·발열에서 짧은손가락증-합지증 증후군으로
{: .text-alpha }

## 한 문장 요약

Dexibuprofen은 한국에서 만성 다발성 관절염, 류마티스관절염, 강직척추염 등의 치료와 급성 상기도 감염으로 인한 발열 시 해열에 허가된 약물입니다.
TxGNN 모델은 **짧은손가락증-합지증 증후군(brachydactyly-syndactyly syndrome)**에 효과가 있을 수 있다고 예측하지만, 이 예측을 지지하는 **임상시험은 0건, 문헌도 0편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 만성 다발성 관절염, 류마티스관절염, 관절증, 강직척추염, 외상 및 수술 후 통증성 부종 또는 염증, 염증·통증·발열을 수반하는 감염증의 치료보조 |
| 예측 신규 적응증 | 짧은손가락증-합지증 증후군 |
| TxGNN 예측 점수 | 0.9987 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Dexibuprofen의 작용 기전(비공식 번역): “사이클로옥시게나제 억제제”. 영어 원문: "Cyclooxygenase inhibitor" ([ChEMBL CHEMBL175 (dexibuprofen): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL175), CC BY-SA 3.0; 확인일 2026-11-19). Dexibuprofen은 COX 억제 계열의 소염진통제(NSAID)로 알려져 있으며, 통증·염증·발열 치료에 사용됩니다.

합지증·단지증 증후군은 유전적 원인의 선천성 사지 기형입니다. 항염증 기전이 발생 과정의 근본 병리를 바꿀 것으로 기대하기 어려워, 기전상 연결고리를 찾지 못했습니다. 높은 예측 점수는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영했을 수 있으나 생물학적 근거는 아니며, 이를 뒷받침하는 임상시험이나 문헌은 없습니다.

## 한국 시판 정보

목록은 일부일 수 있으며, 주요 허가 5건을 제시합니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200512203 | 솔루펜연질캡슐(덱시부프로펜) | 1처방: 무색 내지 연한 청색의 투명한 내용물이 든 청색의 투명한 타원형… | 현대약품(주) | — | 유효 |
| 200900041 | 덱시엔연질캡슐(덱시부프로펜) | 무색 내지 연한 청색의 투명한 내용물이 든 청색의 투명한 타원형 연질캡슐 | 에스케이케미칼(주) | — | 유효 |
| 200100960 | 펜타우드정(덱시부프로펜) | 흰색의 장방형 필름코팅정 | (주)제뉴파마 | — | 유효 |
| 201903568 | 독립덱시부펜시럽(덱시부프로펜) | 과일향을 가진 흰색 내지 연한 노란색의 액이 갈색 유리병 또는 흰색의 플… | 독립바이오제약(주) | — | 유효 |
| 202401446 | 펜다나프로연질캡슐(덱시부프로펜) | 무색 내지 연한 청색의 투명한 내용물이 든 청색의 투명한 타원형 연질캡슐 | 신일제약(주) | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 직접 뒷받침하는 임상시험과 문헌이 없고, 기전상 연결고리도 확인되지 않았습니다. 이 증후군은 선천성 유전 질환이어서 소염진통제로 근본 병리를 바꾸기 어렵습니다. 근거 수준은 L5입니다.

**진행하려면 필요한 것:**
- 허가사항의 경고 및 금기 정보 확보 (현재 누락)
- Dexibuprofen의 작용 기전 데이터 확보
- 짧은손가락증-합지증 증후군과 관련한 전임상 또는 임상 근거 탐색
- 현재 한국 시판 상태(취소 여부) 확인

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL175 (dexibuprofen): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL175) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

