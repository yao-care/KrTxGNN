---
layout: default
title: Benzoyl Peroxide
parent: 모델 예측만 (L5)
nav_order: 138
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Benzoyl Peroxide: 예측 신규 적응증 외음부 역전성 모낭각화증 (vulvar inverted follicular keratosis) (근거 수준 L5). 기존 적응증: 심상성 여드름(보통여드름)"
monitor_inn: "BENZOYL PEROXIDE"
predicted_indications: ["vulvar inverted follicular keratosis", "2-hydroxyethyl methacrylate sensitization", "acrodermatitis chronica atrophicans", "acne keloid"]
---

# Benzoyl Peroxide
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Benzoyl Peroxide: 심상성 여드름에서 외음부 역전성 모낭각화증으로
{: .text-alpha }

## 한 문장 요약

Benzoyl Peroxide(과산화벤조일)는 원래 **심상성 여드름(보통 여드름)** 치료에 사용되어 온 외용제입니다.
TxGNN 모델은 **외음부 역전성 모낭각화증(vulvar inverted follicular keratosis)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0편**으로 모델 예측 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 심상성 여드름(보통여드름) |
| 예측 신규 적응증 | 외음부 역전성 모낭각화증 (vulvar inverted follicular keratosis) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 10건 / 전체 16건) |
| 허가증 수 | 16건 (유효 10건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Benzoyl Peroxide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “벤조일 퍼옥사이드는 살균 및 각질용해 효과를 가진 산화제이나, 주사(rosacea) 치료에서의 정확한 작용기전은 알려져 있지 않다.” 영어 원문: "Benzoyl peroxide is an oxidizing agent with bactericidal and keratolytic effects but the precise mechanism of action in the treatment of rosacea is unknown." ([DailyMed: Epsolay (benzoyl peroxide) prescribing information, Mayne Pharma Commercial LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=641981e6-460b-44dd-8146-306c47e5367c), 버전 2025-08-11; 확인일 2026-11-19). 알려진 정보에 따르면, Benzoyl Peroxide는 각질용해, 항균(C. acnes 대상), 항염 작용을 가진 여드름 치료제이며, 이는 모낭 각화 병변과 일부 연관될 수 있습니다.

다만 역전성 모낭각화증은 양성 종양 유사 병변이어서, 약리학적 근거는 약하고 뒷받침하는 자료도 없습니다. 0.9992에 이르는 높은 점수는 모델의 예측일 뿐, 실제 효능을 의미하지 않습니다.

### 그 밖의 예측 적응증 (참고)

| 순위 | 예측 질환 | TxGNN 점수 | 근거 수준 | 비고 |
|------|---------|-----------|---------|------|
| 2 | 2-hydroxyethyl methacrylate 감작 | 0.9943 | L5 | 치료 기회보다 **안전성 우려**에 가깝습니다. Benzoyl Peroxide 자체가 접촉 감작원이며 아크릴레이트 중합 개시제로 쓰여, 모델 연관성은 화학적 맥락의 공유를 반영했을 가능성이 큽니다. 사용 시 감작이 악화될 수 있습니다. |
| 3 | 만성 위축성 말단피부염 | 0.9917 | L5 | 보렐리아 감염의 후기 피부 증상으로 전신 항생제가 필요합니다. 외용 Benzoyl Peroxide는 보렐리아에 대한 활성이 확립되어 있지 않고 병변 깊이에도 도달하지 못합니다. |
| 4 | 여드름성 켈로이드(acne keloid) | 0.9906 | L5 | 모낭 염증 요소에는 기전상 관련성이 있으나, 확인된 문헌은 간접 근거뿐입니다. 연구 질문 수준입니다. |

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

참고로, 4순위 예측 질환인 여드름성 켈로이드에서는 간접 근거로 다음 문헌 1편이 확인되었습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [39090034](https://pubmed.ncbi.nlm.nih.gov/39090034/) | 2024 | Review | Dermatology online journal | 흑인 소아 여드름 환자 77명의 후향적 차트 검토로, 여드름이 흉터·켈로이드 형성·염증 후 색소침착을 유발할 수 있음을 보고했습니다. 켈로이드 자체를 직접 다룬 연구는 아닙니다. |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200204186 | 벤지드로션5%(과산화벤조일) | 백색의 로오숀 | (주)나노팜 | — | 취하 |
| 199907220 | 벤작에이씨겔2.5%(과산화벤조일) | 흰색에서 미백색의 부드럽고 균질한 겔 | 갈더마코리아(주) | — | 유효기간만료 |

위 표는 허가 16건 중 2건입니다.

<!-- licenses:end -->

## 안전성 고려사항

허가사항의 경고·금기 정보는 이번 보고서에 반영되지 못했습니다. 안전성 정보는 허가사항을 참조하세요.

참고용으로, 지식 그래프(PrimeKG)의 약물-질환 금기 관계에는 다음 질환이 포함되어 있습니다. 허가사항 문구가 아니므로 해석에 주의가 필요합니다.

- **피부·광과민 관련**: 광과민성 질환, 광발작 반응, 박탈성 피부염, 피부염, 피부 위축
- **혈관 관련**: 모세혈관확장증, 유전성 출혈성 모세혈관확장증, 모세혈관 질환, 말초혈관질환, 말초동맥질환, 간헐적 파행
- **감염·바이러스성**: 항문생식기 인유두종바이러스 감염, 보통사마귀
- **소화기·염증성 장질환**: 크론병, 크론 대장염, 염증성 장질환, 궤양성 대장염, Clostridium difficile 대장염, 신생아 괴사성 장염
- **대사·내분비·신장**: 당뇨병, 당뇨병성 케톤산증, 부신피질기능부전, 애디슨병, 신장 질환, 요관 농양

약물 상호작용 정보는 조회되지 않았습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
1순위 예측(외음부 역전성 모낭각화증)은 임상시험·문헌이 전혀 없는 L5 수준의 모델 예측이며, 약리학적 근거도 약합니다. 점막 인접 부위인 외음부에 자극성 외용제를 쓰는 것은 안전성 측면에서도 근거 없이 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고·금기 정보 확보 (MFDS 사이트에서 첨부문서 PDF 확보 후 분석)
- 상세한 작용 기전(MOA) 데이터 확보 (DrugBank 조회)
- 외음부 역전성 모낭각화증 관련 임상·병리 문헌 조사 및 증례 수준 근거 확보
- 외음부 점막·피부 부위 적용 시 자극 및 접촉 감작 위험 평가
- 여드름성 켈로이드는 별도의 연구 질문으로 두고, 직접 근거(Benzoyl Peroxide와 이 질환을 다룬 문헌)를 추가로 탐색

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Epsolay (benzoyl peroxide) prescribing information, Mayne Pharma Commercial LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=641981e6-460b-44dd-8146-306c47e5367c) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

