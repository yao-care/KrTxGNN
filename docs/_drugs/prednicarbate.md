---
layout: default
title: Prednicarbate
parent: 모델 예측만 (L5)
nav_order: 623
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-25
description: "Prednicarbate: 예측 신규 적응증 외음부 역전성 모낭각화증 (Vulvar inverted follicular keratosis) (근거 수준 L5). 기존 적응증: 다음의 코르티코이드 반응성 피부질환: 습진·피부염군(아토피피부염, 지루피부염, 접촉성알레르기…"
monitor_inn: "PREDNICARBATE"
predicted_indications: ["vulvar inverted follicular keratosis", "annular atrophic lichen planus", "lichen planus pigmentosus", "hypertrophic lichen planus", "lichen planus pemphigoides", "2-hydroxyethyl methacrylate sensitization", "primary cutaneous B-cell lymphoma"]
---

# Prednicarbate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Prednicarbate: 국소 피부 염증 질환에서 외음부 역전성 모낭각화증으로
{: .text-alpha }

## 한 문장 요약

Prednicarbate는 중등도 효력의 국소 코르티코스테로이드로, 한국에서 크림·연고·로션·액제 등 외용제로 시판되고 있습니다.
TxGNN 모델은 **외음부 역전성 모낭각화증(vulvar inverted follicular keratosis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다.
따라서 이 예측은 모델 예측 수준(L5)에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 다음의 코르티코이드 반응성 피부질환: 습진·피부염군(아토피피부염, 지루피부염, 접촉성알레르기 피부염,유사건선, 편평태선, 가려움발진 포함), 건선 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201406045/EE)) |
| 예측 신규 적응증 | 외음부 역전성 모낭각화증 (Vulvar inverted follicular keratosis) |
| TxGNN 예측 점수 | 0.9988 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 18건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

### 기타 예측 적응증 (참고)

| 순위 | 예측 질환 | TxGNN 점수 | 근거 수준 |
|-----|---------|-----------|---------|
| 2 | 비후성 편평태선 (Hypertrophic lichen planus) | 0.9964 | L5 |
| 3 | 환상 위축성 편평태선 (Annular atrophic lichen planus) | 0.9964 | L5 |
| 4 | 색소성 편평태선 (Lichen planus pigmentosus) | 0.9964 | L5 |
| 5 | 편평태선 유사천포창 (Lichen planus pemphigoides) | 0.9953 | L5 |
| 6 | 2-hydroxyethyl methacrylate 감작 | 0.9947 | L5 |
| 7 | 원발성 피부 B세포 림프종 | 0.9940 | L5 |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Prednicarbate의 작용 기전(비공식 번역): “글루코코르티코이드 수용체 작용제”. 영어 원문: "Glucocorticoid receptor agonist" ([ChEMBL CHEMBL1200386 (prednicarbate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200386), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면 Prednicarbate는 항염증 및 항증식 작용을 가진 중등도 효력의 국소 코르티코스테로이드이며, 한국에서는 외용제로만 허가되어 있습니다.

1순위 예측인 외음부 역전성 모낭각화증은 지루각화증의 변형인 양성 상피 병변으로, 보통 절제나 파괴적 방법으로 치료합니다. 따라서 코르티코스테로이드 기전과의 연관성은 약합니다. 0.9988라는 높은 점수는 일반적인 피부질환·코르티코스테로이드 연관성에서 비롯된 모델 예측일 가능성이 있습니다.

반면 2~5순위인 편평태선 계열은 T세포 매개 염증성 피부질환으로, 국소 코르티코스테로이드가 표준 1차 치료입니다. 기전상 타당성은 더 높습니다. 다만 비후성 병변에는 보통 고효력 이상의 제제가 쓰이므로 중등도 효력의 Prednicarbate는 효과가 부족할 수 있습니다. 환상 위축성 편평태선은 코르티코스테로이드의 피부 위축 위험 때문에 주의가 필요합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

허가증 중 주요 5건입니다(허가 건수와 상태는 빠른 개요 참조). 허가 적응증 항목은 문서 링크만 제공되어 있고 본문 텍스트는 확인되지 않았습니다.

<!-- review:begin kr-lic-20261125c-prednicarbate-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “허가증 20건 중 주요 5건입니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-25 데이터) 기준으로 수정했습니다: 이 페이지의 자료는 허가의 일부만 수록하고 있어(빠른 개요에 「최소 …건」으로 표시), 본문에 쓴 건수가 전체 건수가 아닙니다. 건수는 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125c-prednicarbate-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201406045 | 프레드린로션(프레드니카르베이트) | 흰색의 로션제 | (주)마더스제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201406045/EE) | 유효 |
| 199902723 | 티티베크림(프레드니카르베이트) | 흰색의 크림제 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199902723/EE) | 유효 |
| 198900818 | 더마톱연고0.25%(프레드니카르베이트) | 백색연고. | (주)한독 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900818/EE) | 유효 |
| 199400777 | 더마톱크림0.25%(프레드니카르베이트) | 백색크림. | (주)한독 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199400777/EE) | 유효 |
| 201600502 | 프레칼액0.25%(프레드니카르베이트) | 불투명한 흰색 플라스틱 용기에 든 무색 혹은 연한 노란색의 맑고 투명한… | 성원애드콕제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201600502/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

- **지식그래프 기반 금기 연관 질환** (허가사항 문구가 아니라 모델 지식그래프의 약물-질환 금기 관계): 부신피질기능부전, 애디슨병, 피부 위축, 모세혈관확장증, 모세혈管 질환, 유전성 출혈성 모세혈관확장증, 말초혈관질환, 간헐적 파행, 말초동맥질환

그 외 경고·금기·약물 상호작용 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
1순위 예측인 외음부 역전성 모낭각화증은 임상시험과 문헌 근거가 전혀 없고, 코르티코스테로이드 기전과의 연관성도 약합니다. 다른 예측(특히 편평태선 계열)은 기전상 타당하지만 역시 근거가 모델 예측뿐입니다. 원발성 피부 B세포 림프종은 표준 치료를 대체할 경우 임상적 위험이 있습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 적응증, 경고, 금기 정보 확보
- 상세한 약물 작용 기전(MOA) 데이터
- 편평태선 계열 등 기전상 타당한 적응증에 대한 문헌 및 임상시험 검색
- 중등도 효력 제제의 적합성 검토 (비후성 병변에서 고효력 제제와 비교)
- 피부 위축 등 금기 연관 질환에 대한 안전성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL1200386 (prednicarbate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200386) |
| 2026-11-25 | 허가 건수: “허가증 20건 중 주요 5건입니다.” → 건수를 쓰지 않도록 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

