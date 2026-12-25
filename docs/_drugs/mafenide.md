---
layout: default
title: Mafenide
parent: 모델 예측만 (L5)
nav_order: 489
drugbank_id: DB06795
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Mafenide: 예측 신규 적응증 과민성 장 증후군 (irritable bowel syndrome) (근거 수준 L5). 기존 적응증: 2-3도 국소화상 치료시 보조요법"
monitor_inn: "Mafenide"
predicted_indications: ["irritable bowel syndrome", "cauda equina syndrome", "panuveitis (disease)", "iris disease", "uveitis", "acne (disease)", "isolated iridoschisis", "abnormal pupillary function (disease)", "benign neoplasm of iris", "iris cancer"]
---

# Mafenide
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

## Mafenide: 화상 창상 감염에서 과민성 장 증후군으로
{: .text-alpha }

## 한 문장 요약

Mafenide는 국소 도포용 설폰아마이드계 항균제로, 원래 화상 창상 감염 치료에 사용되어 왔습니다.
TxGNN 모델은 **과민성 장 증후군(irritable bowel syndrome)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 뒷받침하는 **임상시험은 0건**, **문헌도 0편**입니다.
모델 예측만 존재하는 단계이며, 기전상 타당한 근거도 확인되지 않았습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 2-3도 국소화상 치료시 보조요법 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200301079/EE)) |
| 예측 신규 적응증 | 과민성 장 증후군 (irritable bowel syndrome) |
| TxGNN 예측 점수 | 0.9997 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 2건) |
| 허가증 수 | 2건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Mafenide 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “SULFAMYLON 크림을 국소 도포하면 2도 및 3도 화상의 무혈관 조직에 존재하는 세균 수가 현저히 감소한다. SULFAMYLON 크림 도포 후 세균 증식의 감소는 심재성 부분층 화상의 자연 치유를 가능하게 하여, 화상 창상이 부분층에서 전층으로 전환되는 것을 예방한다고도 보고되었다.” 영어 원문: "SULFAMYLON Cream, applied topically produces a marked reduction in the bacterial population present in the avascular tissues of second- and third-degree burns. Reduction in bacterial growth after application of SULFAMYLON Cream has also been reported to permit spontaneous healing of deep partial-thickness burns, and thus prevent conversion of burn wounds from partial-thickness to full-thickness." ([DailyMed: Sulfamylon (mafenide acetate) prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=008eaa23-8f19-4e39-85ff-540c1c834a9e), 버전 2023-07-03; 확인일 2026-11-19). 알려진 정보에 따르면 Mafenide는 국소 도포용 설폰아마이드계 항균제이며 탄산탈수효소 억제 활성이 있습니다. 주로 화상 창상 감염에 사용됩니다.

과민성 장 증후군은 기능성 장 질환으로, 국소 항균제가 작용할 수 있는 뚜렷한 기전적 연결고리가 확인되지 않습니다. TxGNN 모델(딥러닝)의 점수는 높지만, 이 점수는 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다.

참고로 같은 모델이 예측한 다른 후보(상위 10위 이내)는 포도막염, 여드름, 홍채 질환 등입니다. 이 중 여드름은 국소 항균 작용으로 *Cutibacterium acnes*를 겨냥할 수 있어 기전상 가장 그럴듯하지만, 임상 자료가 없고 국소 독성(통증, 작열감, 과민반응, 넓은 면적 사용 시 대사성 산증)이 알려져 있으며 이미 확립된 대체 치료제가 있습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200301079 | 메페드크림(마페니드아세트산염) | 미황색 내지 흰색의 크림제 | (주)동구바이오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200301079/EE) | 유효 |

위 표는 허가 2건 중 1건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-mafenide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Mafenide의 자료에는 허가 2건이 있고, 그중 1건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M252201]마페니드아세트산염 | 1 |
| 업체 | (주)동구바이오제약 | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-mafenide-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 높지만 임상시험과 문헌이 모두 없어 근거 수준이 L5에 머뭅니다. 또한 국소 크림 제형의 항균제가 기능성 장 질환에 작용할 기전적 근거가 없고, 허가 문서상 안전성 정보도 확인되지 않았습니다.

**진행하려면 필요한 것:**
- 허가 문서(첨부문서)에서 적응증, 경고 및 금기 정보 확보
- 작용 기전(MOA) 데이터 확보
- 과민성 장 증후군과의 기전적 연관성을 뒷받침하는 전임상 또는 문헌 근거
- 투여 경로 적합성 검토 (현재 국소 크림제만 있으며, 장 질환에 적용 가능한 제형 없음)
- 대안으로 여드름 등 기전상 더 타당한 후보를 우선 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Sulfamylon (mafenide acetate) prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=008eaa23-8f19-4e39-85ff-540c1c834a9e) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

