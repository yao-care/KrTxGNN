---
layout: default
title: Clopidogrel Besylate
parent: 모델 예측만 (L5)
nav_order: 263
evidence_level: L5
indication_count: 7
drugbank_id: DB00758
monitor_inn: "Clopidogrel"
predicted_indications: ["migraine with brainstem aura", "migraine disorder", "osteoarthritis", "tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa", "rheumatoid arthritis"]
last_modified_at: 2026-12-19
description: "Clopidogrel Besylate: 예측 신규 적응증 뇌간 조짐 편두통 (migraine with brainstem aura) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Clopidogrel Besylate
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

## Clopidogrel Besylate: 뇌간 조짐 편두통 (migraine with brainstem aura)
{: .text-alpha }

## 한 문장 요약

Clopidogrel besylate는 P2Y12 수용체를 억제하는 항혈소판제 계열 약물입니다.
TxGNN 모델은 **뇌간 조짐 편두통(migraine with brainstem aura)**에 효과가 있을 수 있다고 예측합니다.
이 아형을 직접 다룬 임상시험은 **0건**입니다. 검색된 문헌 16편은 대부분 난원공 개존증(PFO)을 동반한 조짐 편두통이나 다른 질환을 다루며, 이 아형만을 직접 연구한 문헌은 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206830/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600522/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201800144/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201907801/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200805936/EE);  |
| 예측 신규 적응증 | 뇌간 조짐 편두통 (migraine with brainstem aura) |
| TxGNN 예측 점수 | 0.9944 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 확보되어 있지 않습니다. 알려진 정보에 따르면 clopidogrel은 혈소판의 P2Y12 수용체를 차단하는 항혈소판제입니다. 이 점에서 혈소판 활성화가 관여하는 병태에는 기전상 적용 가능성을 생각해 볼 수 있습니다.

관련 문헌에서는 PFO를 동반한 조짐 편두통에서 clopidogrel 등 P2Y12 억제제가 발작을 줄일 수 있다는 가설이 제시됩니다. 설명으로는 심방 중격을 통한 역설적 미세색전이나 혈소판에서 유래한 혈관활성 물질의 방출을 줄인다는 것이 거론됩니다.

다만 이 가설은 뇌간 조짐 편두통이라는 특정 아형에서 검증된 적이 없습니다. 이 예측 점수는 컴퓨터 모델에 의한 예측값일 뿐이며, 실제 근거는 간접적입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

아래는 가장 관련성이 높은 문헌입니다. 모두 뇌간 조짐 편두통 자체가 아니라, 조짐 편두통과 PFO 또는 편두통 일반을 다룹니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [24836213](https://pubmed.ncbi.nlm.nih.gov/24836213/) | 2014 | 파일럿 RCT | Cephalalgia | 클로피도그렐이 편두통 발작을 예방할 수 있다는 일화적 보고를 바탕으로 한 예비 무작위 시험 |
| [30478066](https://pubmed.ncbi.nlm.nih.gov/30478066/) | 2018 | 후향적 코호트 | Neurology | PFO를 동반한 편두통 환자에서 티에노피리딘계 약물의 적응증 외 사용 경험을 후향적으로 검토 |
| [30478067](https://pubmed.ncbi.nlm.nih.gov/30478067/) | 2018 | 공개 라벨 파일럿 | Neurology | 티카그렐러(clopidogrel과 다른 계열의 P2Y12 억제제)의 난치성 편두통·PFO 효과를 소규모로 탐색 |
| [32848048](https://pubmed.ncbi.nlm.nih.gov/32848048/) | 2020 | 코호트/관찰 연구 | J Investig Med | 기존 예방약 2종 이상에 반응이 불충분한 PFO 동반 편두통에서 clopidogrel 75 mg/일을 추가해 예방 효과를 평가 |
| [24770421](https://pubmed.ncbi.nlm.nih.gov/24770421/) | 2014 | 후향적 검토 | Cephalalgia | 우-좌 단락 병변이 있는 편두통 환자에서 clopidogrel을 1차 치료로 쓴 경험 검토 |
| [16103551](https://pubmed.ncbi.nlm.nih.gov/16103551/) | 2005 | 관찰 코호트 | Heart | 심방 단락 폐쇄술 후 항응고 요법을 바꾸는 과정에서 조짐 편두통 증상이 어떻게 달라졌는지 보고 |
| [15966922](https://pubmed.ncbi.nlm.nih.gov/15966922/) | 2005 | 환자 시리즈 | J Interv Cardiol | 심방중격결손 폐쇄술 후 13명 중 5명에서 심한 편두통이 발생했고, clopidogrel 300 mg 투여 후 통증이 거의 즉시 완화됨 |
| [39989443](https://pubmed.ncbi.nlm.nih.gov/39989443/) | 2025 | 체계적 문헌고찰 | Headache | 항혈전제가 편두통 예방 약제로서 어떤 역할을 하는지 기존 근거를 정리 |
| [43163069](https://pubmed.ncbi.nlm.nih.gov/43163069/) | 2026 | 리뷰 | Front Neurol | PFO 연관 편두통에서 항혈전 요법의 기전, COMPETE 시험, 폐쇄술 대상 선정을 논의 |
| [26908949](https://pubmed.ncbi.nlm.nih.gov/26908949/) | 2016 | RCT (약물 아님) | Eur Heart J | 약물 치료에 불응하는 조짐 편두통에서 PFO 경피적 폐쇄술의 효과를 본 PRIMA 시험으로, 약물 근거는 아님 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200501667 | 클로피젠정(클로피도그렐황산염) | 분홍색의 원형 필름코팅정 | (주)셀릭스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200501667/EE) | 유효 |
| 200600522 | 크라빅스정(클로피도그렐황산수소염) | 분홍색의 원형 필름코팅정 | 영풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600522/EE) | 유효 |
| 200608038 | 클로아트정(클로피도그렐황산염) | 분홍색의 원형 필름코팅정제 | (주)대웅제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200608038/EE) | 유효 |
| 200805936 | 필그렐정(클로피도그렐황산수소염) | 분홍색의 원형필름코팅정 | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200805936/EE) | 유효 |
| 201206830 | 프라임테보랄정(황산수소클로피도그렐)(수출용) | 분홍색의 원형 필름코팅정 | 한국프라임제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206830/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

한국에서는 단일 성분 제제 다수와 복합제 1건이 유효 상태이며, 취소된 허가는 복합제 1건입니다. 시판 현황은 '시판 중'이고, 조회된 허가 목록은 일부일 수 있습니다. 개별 허가 정보는 식약처 허가사항을 참조하세요.

<!-- review:begin kr-lf-20261225-clopidogrel_besylate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Clopidogrel Besylate의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M250716]클로피도그렐황산염 | 6 |
| 주성분 (MFDS 원문) | [M250362]클로피도그렐황산수소염 | 4 |
| 주성분 (MFDS 원문) | [M243848]클로피도그렐황산수소염 | 3 |
| 주성분 (MFDS 원문) | [M250541]클로피도그렐황산염 | 2 |
| 주성분 (MFDS 원문) | [M102275]황산수소클로피도그렐 | 1 |
| 주성분 (MFDS 원문) | [M250716]클로피도그렐황산염\|[M115079]아스피린 장용펠렛 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 2종 | 2 |
| 업체 | 한국프라임제약(주) | 2 |
| 업체 | 영풍제약(주) | 1 |
| 업체 | 지엘파마(주) | 1 |
| 업체 | (주)엘앤씨바이오 | 1 |
| 업체 | 제일약품(주) | 1 |
| 업체 | 그 밖에 13종 | 13 |
| 제형 구성 | 단일제 | 18 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-clopidogrel_besylate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
뇌간 조짐 편두통을 직접 다룬 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 높은 예측 점수(0.9944)는 모델 계산값이며, 간접 근거는 PFO 동반 조짐 편두통과 심방중격결손 폐쇄술 후 편두통에 한정됩니다.

**진행하려면 필요한 것:**
- 뇌간 조짐 편두통 환자군에서 clopidogrel의 효과를 직접 평가한 임상 데이터 (관찰 연구 또는 소규모 시험)
- 이 아형에서 PFO 등 우-좌 단락 동반 여부와 clopidogrel 반응의 관련성 확인
- 작용 기전(MOA) 데이터 보완
- 허가사항의 경고·금기 등 안전성 정보 확보 및 출혈 위험 평가 (항혈소판제 특성상 필요)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

