---
layout: default
title: Lisinopril
parent: 모델 예측만 (L5)
nav_order: 480
evidence_level: L5
indication_count: 6
monitor_inn: "LISINOPRIL"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome", "chronic pulmonary heart disease", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome"]
last_modified_at: 2026-11-24
description: "Lisinopril: 예측 신규 적응증 저산소증 및/또는 폐질환에 의한 폐고혈압 (pulmonary hypertension owing to lung disease and/or hypoxia) (근거 수준 L5). 기존 적응증: 1.고혈압 2.울혈성 심부전: 이뇨제 또는 디기랄리스 투여시의 보조치료제 3.당뇨병 환자의 신장합병증:…"
---

# Lisinopril
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **6** 건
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

## Lisinopril: ACE 억제제 → 저산소증 및/또는 폐질환에 의한 폐고혈압 (pulmonary hypertension owing to lung disease and/or hypoxia)
{: .text-alpha }

## 한 문장 요약

Lisinopril은 안지오텐신 전환효소(ACE)를 억제하는 계열의 약물입니다.
TxGNN 모델은 **저산소증 및/또는 폐질환에 의한 폐고혈압(pulmonary hypertension owing to lung disease and/or hypoxia)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험은 없고 문헌도 간접적인 전임상·기전 연구가 대부분입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1.고혈압 2.울혈성 심부전: 이뇨제 또는 디기랄리스 투여시의 보조치료제 3.당뇨병 환자의 신장합병증: 정상혈압의 인슐린 의존성, 고혈압의 인슐린 비의존성 당뇨병의 합병증으로 미세알부민뇨를 나타내는 초기 신증 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199002095/EE)) |
| 예측 신규 적응증 | 저산소증 및/또는 폐질환에 의한 폐고혈압 (pulmonary hypertension owing to lung disease and/or hypoxia) |
| TxGNN 예측 점수 | 0.9989 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Lisinopril 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Lisinopril은 인간 대상자 및 동물에서 안지오텐신 전환 효소(ACE)를 억제한다. ACE는 angiotensin I이 혈관수축 물질인 angiotensin II로 전환되는 것을 촉매하는 펩티딜 디펩티다아제이다. Angiotensin II는 또한 부신피질에 의한 aldosterone 분비를 자극한다.” 영어 원문: "Lisinopril inhibits angiotensin-converting enzyme (ACE) in human subjects and animals. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II. Angiotensin II also stimulates aldosterone secretion by the adrenal cortex." ([DailyMed: Qbrelis (lisinopril) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6e4e57-a489-4b36-b093-b93865d3717c), 버전 2025-12-16; 확인일 2026-11-19). 알려진 정보에 따르면 Lisinopril은 ACE 억제제 계열 약물이며, 레닌-안지오텐신계(RAS)는 폐혈관 수축과 혈관 리모델링에 관여하는 것으로 알려져 있어 기전상 이 질환에 적용 가능할 수 있습니다.

다만 검색된 문헌은 골격근, 미숙아 망막병증, 췌장 섬유화, 어류 생리, 스타틴 효과 등 대부분 이 질환과 직접 관련이 없습니다. 저산소증이나 폐질환에 의한 폐고혈압에서 Lisinopril을 직접 평가한 임상 연구는 확인되지 않았습니다. 따라서 근거는 간접적입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [10456287](https://pubmed.ncbi.nlm.nih.gov/10456287/) | 1999 | 전임상 | Fundam Clin Pharmacol | 쥐 폐동맥의 저산소성 수축 반응에는 엔도텔린이 기여하고 안지오텐신 II는 기여하지 않음 |
| [16698853](https://pubmed.ncbi.nlm.nih.gov/16698853/) | 2006 | 전임상 | Am J Physiol Lung Cell Mol Physiol | 시맘바스타틴이 중증 폐고혈압 쥐 모델에서 내피세포 세포사멸을 유도하고 병변을 완화 (Lisinopril 연구 아님) |
| [8016291](https://pubmed.ncbi.nlm.nih.gov/8016291/) | 1994 | 기전 연구 | Puerto Rico Health Sci J | ACE 억제제 설하 투여 후 폐동맥압과 폐혈관저항이 일시적으로 상승; 무스카린 및 신경펩타이드 Y 수용체와의 상호작용은 없음 |
| [3208727](https://pubmed.ncbi.nlm.nih.gov/3208727/) | 1988 | 전임상 | Exp Lung Res | 저산소 적응이 쥐의 산소 독성으로부터 폐 내피 대사 기능을 보호 |
| [2849698](https://pubmed.ncbi.nlm.nih.gov/2849698/) | 1988 | 전임상 | Lung | 저산소 적응과 고산소 노출이 쥐 폐 ACE 함량에 미치는 영향 |
| [26407530](https://pubmed.ncbi.nlm.nih.gov/26407530/) | 2016 | 전임상/생리 | Scand J Med Sci Sports | ACE 억제가 운동 후 혈관신생·미토콘드리아 유전자 발현을 변화시킴 |
| [1371757](https://pubmed.ncbi.nlm.nih.gov/1371757/) | 1992 | 전임상 | Diabetologia | Lisinopril이 당뇨 쥐에서 근육·신경 기능 저하를 예방하고 혈관신생을 촉진 |
| [8405086](https://pubmed.ncbi.nlm.nih.gov/8405086/) | 1993 | 기전 연구 | Eur J Pharmacol | Lisinopril이 배양 심근세포의 재산소화 회복과 산화 손상 저항성을 증가 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199002095 | 현대제스트릴정10밀리그램(리시노프릴) | 이 약은 엷은 적갈색의 원형정제이다. | 현대약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199002095/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-lisinopril-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Lisinopril의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M023167]리시노프릴 | 1 |
| 업체 | 현대약품(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-lisinopril-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건의 상호작용이 조회되었습니다. 주요(Major) 등급은 구연산칼륨(Potassium citrate), 탄산수소칼륨(Potassium bicarbonate)이며, 고칼륨혈증 위험에 유의해야 합니다. 중등도(Moderate) 등급에는 코르티코스테로이드(히드로코르티손, 덱사메타손, 베타메타손, 부데소니드, 트리암시놀론), 당뇨병 치료제(메트포르민, 알로글립틴, 삭사글립틴, 카나글리플로진, 다파글리플로진, 엠파글리플로진, 클로르프로파미드), 아스피린, 모르핀, 부프로피온, 드로나비놀 등이 포함됩니다.
- 그 외 경고 및 금기는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 질환을 직접 다룬 임상시험이나 문헌이 없고, 검색된 문헌은 대부분 전임상·기전 연구이거나 관련이 없어 근거 수준은 L5입니다. 높은 모델 점수만으로는 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 저산소증/폐질환 관련 폐고혈압에서 Lisinopril을 직접 평가한 임상 연구 또는 임상시험
- 상세한 작용 기전(MOA) 데이터
- 허가사항(경고·금기 등) 확보 및 안전성 검토, 특히 저산소 환경에서 ACE 억제제 투여 후 일시적 폐동맥압 상승 보고(PMID 8016291) 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Qbrelis (lisinopril) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6e4e57-a489-4b36-b093-b93865d3717c) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

