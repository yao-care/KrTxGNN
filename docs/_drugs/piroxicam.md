---
layout: default
title: Piroxicam
parent: 모델 예측만 (L5)
nav_order: 606
drugbank_id: DB00554
evidence_level: L5
indication_count: 10
monitor_inn: "Piroxicam"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "WHIM syndrome", "rheumatoid nodulosis", "juvenile idiopathic arthritis"]
last_modified_at: 2026-11-24
description: "Piroxicam: 예측 신규 적응증 안구결손 소안구증-근위부 사지 이형성 증후군 (근거 수준 L5). 기존 적응증: 퇴행성관절염(골관절염), 어깨관절주위염, 건·건초염, 건주위염, 상완골상과염, 근육통, 외상 후 종창·동통의 진통·소염"
---

# Piroxicam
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

## Piroxicam: 퇴행성관절염 등 근골격계 염증·통증에서 안구결손 소안구증-근위부 사지 이형성 증후군으로
{: .text-alpha }

## 한 문장 요약

Piroxicam은 비선택적 COX 억제제(NSAID)로, 한국에서 퇴행성관절염, 건초염, 근육통, 외상 후 통증 등의 진통·소염에 허가되어 사용되어 왔습니다.
TxGNN 모델은 **안구결손 소안구증-근위부 사지 이형성 증후군(colobomatous microphthalmia-rhizomelic dysplasia syndrome)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 **임상시험은 0건, 문헌도 0편**입니다.
예측 점수는 매우 높지만 이를 뒷받침하는 근거는 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 퇴행성관절염(골관절염), 어깨관절주위염, 건·건초염, 건주위염, 상완골상과염, 근육통, 외상 후 종창·동통의 진통·소염 |
| 예측 신규 적응증 | 안구결손 소안구증-근위부 사지 이형성 증후군 |
| TxGNN 예측 점수 | 1.0000 (전체 순위 217위) |
| 근거 수준 | L5 (모델 예측만 있음) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Piroxicam 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “피록시캄은 진통, 항염 및 해열 특성을 갖는다. 피록시캄 캡슐의 작용기전은 다른 NSAID와 마찬가지로 완전히 밝혀지지 않았으나, 시클로옥시게나제(COX-1 및 COX-2)의 억제가 관여한다.” 영어 원문: "Piroxicam has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of Piroxicam Capsules, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: piroxicam prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41425352-2a59-43ef-bccc-f8cc69e72be4), 버전 2026-09-29; 확인일 2026-11-19). 일반적으로 piroxicam은 COX-1/COX-2를 억제해 프로스타글란딘 합성을 줄이고, 이를 통해 염증과 통증을 완화하는 NSAID로 알려져 있습니다.

그러나 예측된 질환은 유전적 원인의 희귀 발달성 골격·안구 질환입니다. 프로스타글란딘 합성 억제가 이 질환의 병인에 관여한다는 근거는 찾을 수 없습니다. 기존 적응증(염증성·퇴행성 근골격계 통증)과의 연관성도 뚜렷하지 않습니다.

따라서 높은 점수는 생물학적 근거라기보다 TxGNN 모델(딥러닝)이 관련 질환 간에 학습한 유사성을 반영한 결과일 가능성이 큽니다. 기전상 타당한 연결 고리는 없다고 판단합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

식품의약품안전처(MFDS) 허가 기록 중 적응증 문구가 확인되는 주요 허가 5건입니다. 전체 목록은 최소 20건이며 일부일 수 있습니다. 겔제, 첩부제(플라스타·패취), 캡슐, 정제, 주사제가 있고, 일부는 수출용입니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201805282 | 피록스겔(피록시캄) | 알콜냄새가 나는 황색투명한 겔제 | 한국코러스(주) | — | 유효 |
| 198800043 | 로시덴겔(피록시캄) | 내수용: 연노랑색의 투명한 겔제 수출용: 투명한 노란색의 겔제 | 신풍제약(주) | — | 유효 |
| 202008405 | 트라스트플라스타(피록시캄) | 이 약은 연노랑의 점착성물질을 연한 노랑 분홍의 린트포에 도포하여 점착제… | 에스케이케미칼(주) | — | 유효 |
| 199901056 | 파인스겔(피록시캄) | 알콜냄새가 나는 황색투명한 겔제 | 태극제약(주) | — | 유효 |
| 201903189 | 일양피록시겔(피록시캄) | 연노랑색의 투명한 겔제 | 일양약품(주) | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

허가사항상의 경고·금기 정보는 이번 자료에서 확인되지 않았습니다. 해당 내용은 허가사항(첨부문서)을 참조하세요.

**약물 상호작용**: 총 100건이 조회되었습니다. 이 중 일부 주요 항목은 다음과 같습니다.
- **중등도(Moderate)**: 아세틸살리실산(아스피린), 메트포르민, 글리메피리드, 클로르프로파미드, 히드로코르티손, 덱사메타손, 베타메타손, 트리암시놀론, 부데소나이드, 메살라진, 발살라자이드, 아프레피탄트, 구연산칼륨, 중탄산칼륨, 피코설페이트, 폴리에틸렌글리콜(전해질 함유)
- **경미(Minor)**: 파모티딘, 라니티딘, 시메티딘, 리나클로타이드

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 매우 높지만 임상시험과 문헌이 전혀 없고, COX 억제와 이 희귀 유전질환의 병인 사이에 기전적 연결 고리도 없습니다. 모델 예측만으로는 재창출을 추진할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항상의 경고·금기 정보 확보 (MFDS 첨부문서 확인)
- 상세한 작용 기전 데이터 확보
- 해당 질환에서 COX/프로스타글란딘 경로가 관여하는지에 대한 전임상 또는 기전 연구

**참고: 다른 후보 질환.** 같은 예측 목록의 10위 후보인 **소아특발성관절염(JIA)**은 기존 근골격계 염증 적응증과 기전상 일관됩니다. 이 질환에는 piroxicam과 naproxen을 비교한 소규모 임상 연구, 소아 약동학 연구, NSAID 체계적 문헌고찰·네트워크 메타분석 등 문헌 11편이 있습니다. 다만 3상 RCT는 확인되지 않았고 메타분석은 NSAID 계열 전체를 다룹니다. 소아 위장관·신장 독성도 신중히 고려해야 합니다. 이 후보는 별도의 연구 질문으로 평가할 가치가 있습니다.

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: piroxicam prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41425352-2a59-43ef-bccc-f8cc69e72be4) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

