---
layout: default
title: Dobutamine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 330
evidence_level: L5
indication_count: 10
drugbank_id: DB00841
monitor_inn: "Dobutamine"
predicted_indications: ["alopecia", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "open-angle glaucoma", "Raynaud disease", "primary hereditary glaucoma", "headache disorder", "hypertrichosis (disease)", "migraine disorder"]
last_modified_at: 2026-12-19
description: "Dobutamine Hydrochloride: 예측 신규 적응증 탈모증 (alopecia) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Dobutamine Hydrochloride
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

## Dobutamine Hydrochloride: 탈모증 (alopecia)
{: .text-alpha }

## 한 문장 요약

Dobutamine Hydrochloride는 급성 심부전 등에서 심근 수축력을 높이는 데 쓰이는 베타-1 아드레날린 작용제 계열의 주사제입니다.
TxGNN 모델은 **탈모증(alopecia)**에 효과가 있을 수 있다고 예측했지만, 이 질환을 직접 다룬 임상시험은 없고 문헌 1편도 다른 약물(미녹시딜)의 중독 사례 보고에 그칩니다.
따라서 현재 근거는 모델 예측 수준(L5)에 머뭅니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199101486/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199803048/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199702368/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701637/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600296/EE);  |
| 예측 신규 적응증 | 탈모증 (alopecia) |
| TxGNN 예측 점수 | 0.9985 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 12건 / 전체 12건) |
| 허가증 수 | 12건 (유효 12건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Dobutamine Hydrochloride 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “도부타민 염산염은 직접 작용하는 강심제로, 주된 활성은 심장의 베타 수용체 자극에 의한 것이며, 비교적 경미한 변시성, 혈압상승, 부정맥 유발 및 혈관확장 효과를 나타낸다. 도파민과 달리 내인성 노르에피네프린의 분비를 유발하지 않는다.” 영어 원문: "Dobutamine hydrochloride is a direct-acting inotropic agent whose primary activity results from stimulation of the beta-receptors of the heart while producing comparatively mild chronotropic, hypertensive, arrhythmogenic, and vasodilative effects. It does not cause the release of endogenous norepinephrine, as does dopamine." ([DailyMed: Dobutamine Hydrochloride In Dextrose (dobutamine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b17b98b-e06d-42ed-925f-69aa2699dead), 버전 2023-09-08; 확인일 2026-12-19). 일반적으로 알려진 바로는 dobutamine은 베타-1 수용체를 자극해 심근 수축력을 높이는 강심제이며, 병원에서 단기 정맥 주입으로 사용됩니다.

탈모증과 기전상 연결되는 근거는 확인되지 않았습니다. 예측 점수가 높은 이유는 dobutamine 고유의 모낭 생물학 때문이 아니라, 모델 내에서 탈모 치료에도 쓰이는 혈관확장제 minoxidil과 가까운 위치에 있기 때문으로 보입니다. 검색된 유일한 문헌도 minoxidil 중독으로 인한 고양이 심부전 사례로, dobutamine이 탈모에 이롭다는 증거가 아닙니다.

따라서 이 예측은 기전적으로 뒷받침되지 않는 가설 수준으로 판단합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [41046802](https://pubmed.ncbi.nlm.nih.gov/41046802/) | 2025 | 증례 보고(수의학) | Journal of Veterinary Cardiology | minoxidil 중독 고양이의 심부전 증례. 저혈압 때문에 dobutamine을 사용했으며, 탈모에 대한 dobutamine의 효과를 보여주지 않음 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199000148 | 토부렉스주(도부타민염산염) | 무색 내지 미황색의 투명한 액이 무색 투명한 앰플에 든 주사제 | 이연제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199000148/EE) | 유효 |
| 199101486 | 도부란주(도부타민염산염) | 무색 내지는 미황색의 액이 든 무색의 앰플 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199101486/EE) | 유효 |
| 199302808 | 명문도부타민염산염주사 (수출명 : 두민주사(Dumin Inj.)) | 무색내지 미황색의 투명한 액이 든 무색투명한 앰플주사제이다. | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199302808/EE) | 유효 |
| 199701637 | 도바민주(도부타민염산염)(수출용) | 무색 투명한 앰플내의 무색-미황색의 액이 들어 있는 주사제 | (주)한국파마 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701637/EE) | 유효 |
| 199702368 | 하나도부타민염산염주사 | 무색내지 미황색의 투명한 액이든 무색 투명한 앰플 주사제 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199702368/EE) | 유효 |

위 표는 허가 12건 중 5건입니다.

<!-- licenses:end -->

전체 12건 중 5건만 표시했으며, 모두 주사제입니다. 이 외에 수출용 제품과 수액 백 형태의 복합제 2건(이노엔도부타민프리믹스 100㎎, 200㎎)이 있습니다.

<!-- review:begin kr-lf-20261225-dobutamine_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Dobutamine Hydrochloride의 자료에는 허가 12건이 있고, 그중 12건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222834]도부타민염산염 | 9 |
| 주성분 (MFDS 원문) | [M044300]포도당일수화물\|[M222834]도부타민염산염 | 2 |
| 주성분 (MFDS 원문) | [M080779]염산도부타민 | 1 |
| 업체 | 에이치케이이노엔(주) | 2 |
| 업체 | 한국유나이티드제약(주) | 1 |
| 업체 | (주)휴온스 | 1 |
| 업체 | 하나제약(주) | 1 |
| 업체 | (주)한국파마 | 1 |
| 업체 | 그 밖에 6종 | 6 |
| 제형 구성 | 단일제 | 10 |
| 제형 구성 | 복합제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 12건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-dobutamine_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
탈모증을 직접 연구한 임상시험이나 문헌이 없고, 높은 예측 점수는 minoxidil과의 모델 내 근접성에서 비롯된 것으로 보입니다. 또한 dobutamine은 병원 내 단기 정맥 주입 약물이어서 만성 질환인 탈모에 적용하기도 어렵습니다.

**진행하려면 필요한 것:**
- 탈모증 또는 모낭 생물학에 대한 dobutamine의 전임상·임상 근거
- 작용 기전(MOA) 데이터 확보
- 허가사항의 경고·금기 정보 확보 및 안전성 검토
- 투여 경로(국소 제형 등) 적합성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Dobutamine Hydrochloride In Dextrose (dobutamine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b17b98b-e06d-42ed-925f-69aa2699dead) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 12건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

