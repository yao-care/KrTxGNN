---
layout: default
title: Pentobarbital Sodium
parent: 모델 예측만 (L5)
nav_order: 803
evidence_level: L5
indication_count: 9
drugbank_id: DB00312
monitor_inn: "Pentobarbital"
predicted_indications: ["obesity disorder", "manic bipolar affective disorder", "hypervitaminosis", "proximal 16p11.2 microdeletion syndrome", "obsolete hypertelorism (disease)", "major affective disorder", "frontorhiny", "monogenic obesity", "trichotillomania"]
last_modified_at: 2026-12-20
description: "Pentobarbital Sodium: 예측 신규 적응증 비만 (obesity disorder) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Pentobarbital Sodium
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

## Pentobarbital Sodium: 비만 (obesity disorder)
{: .text-alpha }

## 한 문장 요약

Pentobarbital Sodium은 GABA-A 수용체를 조절하는 바르비투르산계 진정·최면제입니다.
TxGNN 모델은 **비만(obesity disorder)**에 효과가 있을 수 있다고 예측했지만, 이 질환을 직접 연구한 임상시험은 없고 문헌 20편은 모두 동물·생리학 연구로 약물이 마취제 등 실험 도구로 쓰인 것입니다. 근거는 **모델 예측 수준(L5)**에 머뭅니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198802975/EE) |
| 예측 신규 적응증 | 비만 (obesity disorder) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Pentobarbital Sodium의 작용 기전(비공식 번역): “GABA-A 수용체; 음이온 채널 양성 알로스테릭 조절제”. 영어 원문: "GABA-A receptor; anion channel positive allosteric modulator" ([ChEMBL CHEMBL448 (pentobarbital): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL448), CC BY-SA 3.0; 확인일 2026-12-20). 일반적으로 바르비투르산계 약물은 GABA-A 수용체를 양성 조절하여 진정과 최면 효과를 냅니다. 그러나 이 기전이 체중 감소나 지방 대사 개선과 연결된다는 근거는 확립되어 있지 않습니다.

검색된 문헌에서 pentobarbital은 치료제가 아니라 실험동물의 마취제나 안락사 용도로 사용되었습니다. 진정 작용과 대사 둔화는 오히려 비만 치료에 불리할 수 있습니다. 따라서 매우 높은 예측 점수는 모델 내부의 연관성에서 나온 결과일 가능성이 크며, 실제 기전상 타당성은 확인되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

비만을 직접 대상으로 약물의 효능을 평가한 연구는 없습니다. 아래는 검색된 문헌 중 일부이며, 모두 전임상·생리학 연구입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [39563316](https://pubmed.ncbi.nlm.nih.gov/39563316/) | 2024 | 전임상 | Cardiovascular diabetology | 당뇨병 관련 심장 기능 이상에서 리폭신 A4의 심장 리모델링 개선 (pentobarbital과 직접 관련 없음) |
| [7649094](https://pubmed.ncbi.nlm.nih.gov/7649094/) | 1995 | 전임상 | Endocrinology | Zucker 비만 쥐의 인슐린 회전율 연구, pentobarbital은 마취 목적 |
| [34072024](https://pubmed.ncbi.nlm.nih.gov/34072024/) | 2021 | 전임상 | Molecules | 브라질너트 추출물이 고열량 식이 마우스의 불안 행동과 지질 감소, pentobarbital 유도 수면 시간 연장 |
| [2674924](https://pubmed.ncbi.nlm.nih.gov/2674924/) | 1989 | 전임상 | Poultry science | 시상하부 기저내측부 병변이 닭의 비만과 섭식에 미치는 영향 |
| [28347670](https://pubmed.ncbi.nlm.nih.gov/28347670/) | 2017 | 전임상 | Brain research | 합성 렙틴 모방 펩타이드의 마우스 시상하부 내 분포 |
| [19321699](https://pubmed.ncbi.nlm.nih.gov/19321699/) | 2009 | 전임상 | Am J Physiol Regul Integr Comp Physiol | 고지방식 토끼에서 신장 교감신경 반응 변화, pentobarbital 마취 하 실험 |
| [9145938](https://pubmed.ncbi.nlm.nih.gov/9145938/) | 1997 | 전임상 | Physiology & Behavior | 시상하부 복내측핵 병변이 식후 열생성을 감소시킴 |
| [1427611](https://pubmed.ncbi.nlm.nih.gov/1427611/) | 1992 | 전임상 | Horm Metab Res | 실험적 비만 쥐에서 당분해효소 활성 변화 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198802975 | 엔토발주100밀리그램(펜토바르비탈나트륨) | 무색 액이 든 무색 투명한 앰플제 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198802975/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
비만을 직접 연구한 임상시험과 문헌이 없고, 검색된 논문은 pentobarbital을 실험 도구로 사용한 동물 연구입니다. 알려진 약리 작용(진정, 대사 둔화)도 비만 치료와 맞지 않아 높은 점수는 모델 산출물일 가능성이 큽니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확인
- 작용 기전(MOA) 데이터 확보 및 비만과의 기전적 연결 가능성 검토
- 비만에서 pentobarbital의 효과를 직접 평가한 전임상 또는 임상 근거

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL448 (pentobarbital): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL448) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL448 (pentobarbital): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL448) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

