---
layout: default
title: Mupirocin Calcium
parent: 모델 예측만 (L5)
nav_order: 720
evidence_level: L5
indication_count: 2
drugbank_id: DB00410
monitor_inn: "Mupirocin"
predicted_indications: ["pleural empyema (disease)", "punctate epithelial keratoconjunctivitis"]
last_modified_at: 2026-12-20
description: "Mupirocin Calcium: 예측 신규 적응증 흉막 농흉 (pleural empyema (disease)) (근거 수준 L5). 기존 적응증: 이 약은 메치실린 내성균주를 포함한 황색포도상구균(포도알균), 기타 포도상구균(포도알균)…"
---

# Mupirocin Calcium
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

## Mupirocin Calcium: 흉막 농흉 (pleural empyema (disease))
{: .text-alpha }

## 한 문장 요약

Mupirocin Calcium은 세균의 이소류실-tRNA 합성효소를 억제하는 국소 항균제입니다.
TxGNN 모델은 **흉막 농흉(pleural empyema)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험은 0건, 문헌도 0편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 메치실린 내성균주를 포함한 황색포도상구균(포도알균), 기타 포도상구균(포도알균), 연쇄상구균과 같은 대부분의 피부감염증의 원인균, 대장균 및 인플루엔자균과 같은 그람음성균에 감염된 농가진(고름딱지증), 모낭염, 종기증, 감염성 습진과 외상 및 화상에서의 세균성 피부 감염증에 사용합니다.; 이 약은 메치실린 내성균주를 포함한 황색포도상구균, 기타 포도상구균, 연쇄 상구균과 같은 대부분의 피부감염증의 원인균, 대장균 및 인플루엔자균과 같은 그람음성균, 농가진, 모낭염, 종기증, 감염성 습진과 같은 세균성 피부 감염증, 외상 및 |
| 예측 신규 적응증 | 흉막 농흉 (pleural empyema (disease)) |
| TxGNN 예측 점수 | 0.9949 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 17건 / 전체 20건) |
| 허가증 수 | 20건 (유효 17건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Mupirocin Calcium 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “무피로신은 RNA 합성효소 억제제 계열의 항균제이다. […] 무피로신은 세균의 이소류실-전달 RNA(tRNA) 합성효소에 가역적이고 특이적으로 결합함으로써 세균의 단백질 합성을 억제한다. 무피로신은 국소 투여로 도달하는 농도에서 살균성을 나타낸다.” 영어 원문: "Mupirocin is an RNA synthetase inhibitor antibacterial. […] Mupirocin inhibits bacterial protein synthesis by reversibly and specifically binding to bacterial isoleucyl-transfer RNA (tRNA) synthetase. Mupirocin is bactericidal at concentrations achieved by topical administration." ([DailyMed: mupirocin prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1692855a-c6c1-4c30-aaa8-a761d635d931), 버전 2026-10-29; 확인일 2026-12-20). 일반적으로 알려진 바에 따르면 mupirocin은 세균의 이소류실-tRNA 합성효소를 억제하며, 메치실린 내성 균주(MRSA)를 포함한 황색포도상구균과 일부 연쇄상구균에 활성을 보입니다. 이들 균은 농흉의 원인균이 될 수 있어 병원체 수준에서는 명목상의 연결고리가 있습니다.

그러나 약리학적으로 실현 가능성은 낮습니다. 농흉은 밀폐된 공간의 감염으로 전신 항생제와 배액이 필요합니다. Mupirocin은 국소 도포용으로만 사용되며, 전신에 흡수되면 비활성 대사체(모닉산)로 빠르게 대사되어 전신 이용률이 낮습니다. 흉막강 내 또는 전신 투여에도 적합하지 않습니다.

따라서 이 예측은 다른 항균제와의 네트워크 수준 유사성을 반영한 결과일 가능성이 높습니다. 점수는 매우 높지만 계산상의 예측일 뿐입니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199902738 | 에스로반연고(무피로신) | 에스로반연고(무피로신) : 엷은 흰색의 전질균등한 연고제 에스로반연고(무… | 제이더블유신약(주) | — | 유효 |
| 200200886 | 벤타손연고(무피로신) | 엷은 흰색의 연고 | (주)제뉴파마 | — | 유효 |
| 200300813 | 박트리안연고(무피로신) | 백색의연고제 | 태극제약(주) | — | 유효 |
| 200606546 | 에이프로젠무피로신연고 | 엷은 흰색의 연고 | (주)에이프로젠바이오로직스 | — | 유효 |
| 200606621 | 박테로신연고(무피로신)(수출명: KM MUPIROCIN Oint) | 엷은 흰색의 연고제 | 주식회사제뉴원사이언스 | — | 유효 |

위 표는 허가 20건 중 5건입니다.

<!-- licenses:end -->

허가증 20건 중 일부만 표에 나열했으며, 모두 단일 성분 제제입니다.

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 높지만 직접 뒷받침하는 임상시험과 문헌이 없어 근거 수준이 L5입니다. 또한 mupirocin은 국소 전용이며 전신 이용률이 낮아 농흉 치료에 약리학적으로 적합하지 않습니다.

**진행하려면 필요한 것:**
- 흉막 농흉에 대한 mupirocin의 전임상 또는 임상 근거
- 작용 기전(MOA) 데이터 보완
- 투여 경로 적합성 검토 (흉막강 내 투여 가능성 포함)
- 허가사항 기반의 경고·금기 등 안전성 정보 확보

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: mupirocin prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1692855a-c6c1-4c30-aaa8-a761d635d931) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

