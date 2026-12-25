---
layout: default
title: Pemetrexed
parent: 모델 예측만 (L5)
nav_order: 586
evidence_level: L5
indication_count: 3
monitor_inn: "pemetrexed"
predicted_indications: ["pleural adenomatoid tumor", "pericardium cancer", "iminoglycinuria"]
last_modified_at: 2026-11-24
description: "Pemetrexed: 예측 신규 적응증 흉막 선양종양 (pleural adenomatoid tumor) (근거 수준 L5). 기존 적응증: - 화학 요법을 받은 적이 없는 수술 불가능한 악성 흉막 중피종 환자에게 시스플라틴과 병용하여 사용 -…"
---

# Pemetrexed
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Pemetrexed: 항엽산제 계열 세포독성 항암제 → 흉막 선양종양 (pleural adenomatoid tumor)
{: .text-alpha }

## 한 문장 요약

Pemetrexed는 엽산 대사를 억제하는 항엽산제 계열의 세포독성 항암제입니다. TxGNN 모델은 **흉막 선양종양(pleural adenomatoid tumor)**에 효과가 있을 수 있다고 예측했습니다. 그러나 이 질환을 직접 다룬 **임상시험은 0건, 문헌도 0편**이어서 현재 근거는 모델 예측뿐입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | - 화학 요법을 받은 적이 없는 수술 불가능한 악성 흉막 중피종 환자에게 시스플라틴과 병용하여 사용 - 편평상피세포 조직을 갖는 경우를 제외한 국소 진행성 혹은 전이성 비소세포폐암 환자에게 일차치료제로서 시스플라틴과 병용하여 사용 - 이전 화학요법 실시 후, 편평상피세포 조직을 갖는… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201204635/EE)) |
| 예측 신규 적응증 | 흉막 선양종양 (pleural adenomatoid tumor) |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 19건 / 전체 20건) |
| 허가증 수 | 20건 (유효 19건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Pemetrexed 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “페메트렉시드는 세포 복제에 필수적인 엽산 의존성 대사 과정을 교란하는 엽산 유사체 대사 억제제이다. 시험관 내 연구에서 페메트렉시드는 티미딘 및 퓨린 뉴클레오타이드의 de novo 생합성에 관여하는 엽산 의존성 효소인 티미딜산 합성효소(TS), 디하이드로엽산 환원효소(DHFR) 및 글리신아미드 리보뉴클레오타이드 포르밀전이효소(GARFT)를 억제하는 것으로 나타났다.” 영어 원문: "Pemetrexed is a folate analog metabolic inhibitor that disrupts folate-dependent metabolic processes essential for cell replication. In vitro studies show that pemetrexed inhibits thymidylate synthase (TS), dihydrofolate reductase (DHFR), and glycinamide ribonucleotide formyltransferase (GARFT), which are folate-dependent enzymes involved in the de novo biosynthesis of thymidine and purine nucleotides." ([DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0), 버전 2026-06-18; 확인일 2026-11-19). 알려진 정보에 따르면 pemetrexed는 엽산 의존적 핵산 합성 경로를 방해하는 항엽산제입니다. 따라서 빠르게 분열하는 악성 세포에 작용하는 세포독성 약물로 분류됩니다.

예측 점수가 높은 것은 중피(mesothelium) 유래 질환과의 유사성에 기반한 것으로 보입니다. 선양종양은 대체로 중피세포에서 기원하는 양성 병변입니다. 증식이 느린 양성 병변에 세포독성 항암제를 쓰는 것은 임상적으로 정당화하기 어렵습니다. 기전상 적용 가능성은 가설 수준에 머뭅니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

주요 허가는 아래와 같습니다.

<!-- review:begin kr-lic-20261105-pemetrexed-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “이번 보고서를 위해 정리된 데이터에서 20건 모두 유효 상태이며 단일 성분 제제입니다. 이 중 수출용 허가도 포함되어 있습니다. 주요 5건은 아래와 같습니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-pemetrexed-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201204635 | 페림타주500밀리그램(페메트렉시드이나트륨염2.5수화물) | 흰색 내지 연황색 또는 황록색의 주사용 동결건조 분말이 충진된 바이알 | 광동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201204635/EE) | 유효 |
| 201800591 | 메인타주사액100밀리그램(페메트렉시드이나트륨2.5수화물) | 무색 내지 미황색의 투명한 액이 무색투명한 바이알에 든 주사제 | 동아에스티(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201800591/EE) | 유효 |
| 201501028 | 펨타주25밀리그램/밀리리터(페메트렉시드이나트륨2.5수화물) | 무색 내지 황색 또는 황록색의 투명한 액이 무색투명한 유리바이알에 든 주… | 에이치케이이노엔(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201501028/EE) | 취하 |
| 201505185 | 알림시드주800밀리그램(페메트렉시드이나트륨염2.5수화물) | 흰색 내지 연황색 또는 황록색의 주사용 동결건조 분말이 충진된 바이알 | (주)보령바이오파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201505185/EE) | 유효 |
| 201203021 | 알지크주사500밀리그램(페메트렉시드이나트륨염2.5수화물) | 흰색 내지 연황색 또는 황록색의 주사용 동결건조 분말이 충전된 바이알 | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201203021/EE) | 유효 |

위 표는 허가 20건 중 5건입니다.

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (항엽산제 계열) |
| 골수억제 위험 | 중~고 (호중구감소증, 혈소판감소증, 빈혈 등 혈액학적 독성에 주의) |
| 구토 유발성 등급 | 저~중 |
| 모니터링 항목 | CBC(분류 포함), 신기능, 간기능 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-pemetrexed-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pemetrexed의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M254413]페메트렉시드이나트륨염2.5수화물 | 14 |
| 주성분 (MFDS 원문) | [M256078]페메트렉시드 이나트륨 2.5수화물 | 5 |
| 업체 | (주)종근당 | 4 |
| 업체 | 동아에스티(주) | 4 |
| 업체 | 한국유나이티드제약(주) | 3 |
| 업체 | (주)삼양바이오팜 | 3 |
| 업체 | (주)보령바이오파마 | 2 |
| 업체 | 그 밖에 2종 | 3 |
| 제형 구성 | 단일제 | 19 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pemetrexed-1 -->

## 안전성 고려사항

- **주의가 필요한 질환**: 신장 질환 및 신기능 저하, 호중구감소증, 무과립구증, 혈소판감소증, 빈혈 등이 정리되어 있습니다. 이는 허가사항 문구가 아니므로 실제 금기 여부는 허가사항으로 확인해야 합니다.
- **약물 상호작용**: 총 367건이 확인되었습니다. 이 중 확인된 항목은 모두 중등도(Moderate) 수준이며, 주요 항목은 다음과 같습니다.
  - 아스피린(acetylsalicylic acid)
  - 파모티딘, 라니티딘, 시메티딘
  - 메트포르민
  - 암포테리신 B 제제
  - 아미노글리코시드계 항생제(카나마이신, 네오마이신)
  - 반코마이신
  - 레보플록사신
  - 메살라진 계열

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 이 질환을 직접 다룬 임상시험과 문헌이 없어 근거는 모델 예측뿐(L5)입니다.
- 대상이 대체로 양성 병변이어서 독성이 큰 세포독성 약물을 쓸 임상적 타당성이 낮습니다.

**진행하려면 필요한 것:**
- 흉막 선양종양에 대한 직접 근거(증례, 전임상 또는 임상 연구)
- 양성 병변에서 세포독성 항암제 사용의 이익과 위험에 대한 평가
- 작용 기전 데이터 보완 및 허가사항(경고, 금기) 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “이번 보고서를 위해 정리된 데이터에서 20건 모두 유효 상태이며 단일 성분 제제입니다. 이 중 수출용 허가도 포함되어 있습니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

