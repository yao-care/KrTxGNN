---
layout: default
title: Fentanyl Citrate
parent: 모델 예측만 (L5)
nav_order: 448
evidence_level: L5
indication_count: 2
drugbank_id: DB00813
monitor_inn: "Fentanyl"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
last_modified_at: 2026-12-20
description: "Fentanyl Citrate: 예측 신규 적응증 신성 항이뇨호르몬 부적절 분비 증후군 (nephrogenic syndrome of inappropriate antidiuresis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Fentanyl Citrate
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

## Fentanyl Citrate: 신성 항이뇨호르몬 부적절 분비 증후군 (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## 한 문장 요약

Fentanyl Citrate는 뮤-오피오이드 수용체 작용제 계열의 약물로, 한국에서 주사제, 패취, 설하정, 구강정 등 다양한 제형으로 허가되어 있습니다.
TxGNN 모델은 **신성 항이뇨호르몬 부적절 분비 증후군(nephrogenic syndrome of inappropriate antidiuresis)**에 효과가 있을 수 있다고 예측하지만, 현재 이 방향을 지지하는 **임상시험과 문헌은 없습니다**.
따라서 이 예측은 모델 예측 단계에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202100399/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403356/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201601706/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201506803/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199704613/EE);  |
| 예측 신규 적응증 | 신성 항이뇨호르몬 부적절 분비 증후군 (nephrogenic syndrome of inappropriate antidiuresis) |
| TxGNN 예측 점수 | 0.9946 |
| 근거 수준 | L5 |
| 한국 시판 현황 | ✓ 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부일 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Fentanyl Citrate 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “펜타닐시트르산염 주사액은 오피오이드 효능제로, 치료적 가치가 있는 주된 작용은 진통 및 진정이다.” 영어 원문: "Fentanyl Citrate Injection is an opioid agonist, whose principal actions of therapeutic value are analgesia and sedation." ([DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11), 버전 2026-10-23; 확인일 2026-12-20). 알려진 정보에 따르면 Fentanyl은 강력한 뮤-오피오이드 수용체 작용제입니다. 오피오이드는 중추에서 바소프레신 분비에 영향을 줄 수 있고, 일부 보고에서는 SIADH 유사 효과와 연관되기도 했습니다.

그러나 이 질환은 바소프레신 V2 수용체(AVPR2)의 기능획득 변이로 인해, 바소프레신과 무관하게 수분이 저류되는 병태입니다. Fentanyl의 작용은 수용체보다 상위 단계에 있어 수용체 수준의 구성적 활성화 결함을 해결하기 어렵습니다. 따라서 신뢰할 만한 기전적 연결고리는 확인되지 않았습니다.

높은 TxGNN 점수(0.9946)는 모델 기반 예측일 뿐이며, 임상시험이나 문헌으로 검증되지 않았습니다.

## 한국 시판 정보

목록은 일부만 제시된 것일 수 있으며, 허가 적응증은 허가사항 문서 링크로만 제공되어 본문 텍스트가 기록되어 있지 않습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199403310 | 비씨펜타닐시트르산염주사 | 무색투명한 액이 갈색 유리앰플, 갈색 유리바이알에 든 주사제 | (주)비씨월드제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199403310/EE) | 유효 |
| 199604972 | 구주구연산펜타닐주사 | 무색투명한 액이 든 갈색앰플제 | 구주제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199604972/EE) | 유효 |
| 199704613 | 하나구연산펜타닐주사 | 갈색 유리앰플, 갈색 유리바이알 또는 플라스틱제수성주사제용기에 무색투명한… | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199704613/EE) | 유효 |
| 200605330 | 액틱구강정800마이크로그램(펜타닐시트르산염) | 흰색 플라스틱 지지대에 부착된, 아랫면은 편평하고 윗면은 반구형인 흰색의… | 현대약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200605330/EE) | 유효 |
| 201200585 | 대원펜타닐시트르산염주사액 | 무색 투명한 액이 든 갈색 바이알제 | 대원제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201200585/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
임상시험과 문헌이 전혀 없고 기전적 연결고리도 확인되지 않아 근거 수준은 L5입니다. 또한 Fentanyl은 호흡억제, 남용 가능성, 내성 및 의존성 위험이 큰 약물이어서, 근거 없이 신규 적응증을 추진하기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기 포함) 확보 및 안전성 검토
- 상세한 작용 기전(MOA) 데이터 확보
- 오피오이드와 AVPR2 기능획득 변이 사이의 연결을 검증할 전임상 또는 기전 연구
- 해당 질환을 직접 다룬 임상시험 또는 문헌 근거 확인

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

