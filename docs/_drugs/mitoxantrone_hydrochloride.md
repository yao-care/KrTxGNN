---
layout: default
title: Mitoxantrone Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 640
evidence_level: L5
indication_count: 7
drugbank_id: DB01204
monitor_inn: "Mitoxantrone"
predicted_indications: ["upper aerodigestive tract neoplasm", "small cell lung carcinoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "pulmonary blastoma", "head and neck cancer", "bladder exstrophy-epispadias-cloacal exstrophy complex"]
last_modified_at: 2026-12-19
description: "Mitoxantrone Hydrochloride: 예측 신규 적응증 상기도소화관 종양 (upper aerodigestive tract neoplasm) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Mitoxantrone Hydrochloride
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

## Mitoxantrone Hydrochloride: 상기도소화관 종양 (upper aerodigestive tract neoplasm)
{: .text-alpha }

## 한 문장 요약

Mitoxantrone Hydrochloride는 DNA 삽입과 토포이소머라제 II 억제로 작용하는 안트라센디온계 항종양제입니다.
TxGNN 모델은 **상기도소화관 종양(upper aerodigestive tract neoplasm)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험은 없고 문헌도 간접적이거나 소규모 연구가 대부분입니다.
따라서 현재 근거는 모델 예측 수준에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199300259/EE) |
| 예측 신규 적응증 | 상기도소화관 종양 (upper aerodigestive tract neoplasm) |
| TxGNN 예측 점수 | 0.9978 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Mitoxantrone Hydrochloride 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “미톡산트론은 수소 결합을 통해 데옥시리보핵산(DNA)에 삽입되는 DNA 반응성 약제로서, 가교결합 및 가닥 절단을 일으킨다. 미톡산트론은 또한 리보핵산(RNA)을 방해하며, 손상된 DNA의 풀림 및 복구를 담당하는 효소인 토포이소머라아제 II의 강력한 억제제이다.” 영어 원문: "Mitoxantrone, a DNA-reactive agent that intercalates into deoxyribonucleic acid (DNA) through hydrogen bonding, causes crosslinks and strand breaks. Mitoxantrone also interferes with ribonucleic acid (RNA) and is a potent inhibitor of topoisomerase II, an enzyme responsible for uncoiling and repairing damaged DNA." ([DailyMed: mitoxantrone prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1634528a-30c5-4309-acc8-4c0293ae14ae), 버전 2026-09-01; 확인일 2026-12-19). 다만 수집된 문헌에 따르면 mitoxantrone은 독소루비신과 구조적으로 유사한 안트라센디온계 항종양제이며, 토포이소머라제 II 억제와 DNA 손상을 통해 고형암과 혈액암에서 세포독성을 나타냅니다.

두경부암과 침샘 악성종양, 비인두암 등 상기도소화관 부위의 종양에서 소규모 연구가 보고되어 있어 기전상 적용 가능성은 있습니다. 그러나 이러한 자료는 대부분 오래되었거나 규모가 작고, 예측된 질환 자체를 직접 대상으로 한 연구는 아닙니다.

## 임상시험 근거

현재 이 예측 질환과 직접 연결된 임상시험 등록이 없습니다. 두경부암·비인두암 관련 시험은 별도 항목에서 평가됩니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [12045460](https://pubmed.ncbi.nlm.nih.gov/12045460/) | 2002 | 2상 임상연구 | Anti-cancer drugs | 재발·전이성 침샘 악성종양 14명에서 mitoxantrone과 cisplatin 병용의 안전성·효능 평가 |
| [1735075](https://pubmed.ncbi.nlm.nih.gov/1735075/) | 1992 | 약동학/약력학 임상연구 | Cancer | 진행성 비인두암 15명에서 mitoxantrone 약동학 분석 |
| [31324333](https://pubmed.ncbi.nlm.nih.gov/31324333/) | 2019 | 체계적 문헌고찰 | Bulletin du cancer | 두경부 선양낭포암의 전신 치료 고찰 |
| [3512224](https://pubmed.ncbi.nlm.nih.gov/3512224/) | 1986 | 리뷰 | Drug Intell Clin Pharm | mitoxantrone 개관, 두경부암에서 일부 활성 보고 |
| [8418245](https://pubmed.ncbi.nlm.nih.gov/8418245/) | 1993 | 2상 임상시험 | J Clin Oncol | 동남아 진행성 비인두암에서 mitoxantrone 안전성·효능 평가 |
| [39472118](https://pubmed.ncbi.nlm.nih.gov/39472118/) | 2024 | 임상연구 | Zhonghua Er Bi Yan Hou Tou Jing Wai Ke Za Zhi | 갑상선암 수술 중 림프절 영상용 추적자로 사용(항종양 치료 아님) |
| [36070368](https://pubmed.ncbi.nlm.nih.gov/36070368/) | 2022 | 전임상 약물유전체 스크리닝 | Sci Transl Med | 두경부 편평세포암 환자 유래 세포 대상 약물 스크리닝 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199300259 | 미트론주(미톡산트론염산염) | 무색투명 바이알에 충진된 짙은 청색의 주사액 | 이연제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199300259/EE) | 유효 |

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (안트라센디온계, 토포이소머라제 II 억제제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 (일반적으로 혈구 수 검사 등) |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

<!-- review:begin kr-lf-20261225-mitoxantrone_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Mitoxantrone Hydrochloride의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M246141]미톡산트론염산염 | 1 |
| 업체 | 이연제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-mitoxantrone_hydrochloride-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
상기도소화관 종양에 대한 TxGNN 예측 점수는 높지만, 이 질환을 직접 다룬 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 한국 허가사항의 안전성 정보도 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 한국 허가사항(경고·금기) 확인 및 안전성 검토
- 작용 기전(MOA) 데이터 보완
- 상기도소화관 종양을 직접 대상으로 한 임상 또는 전임상 근거 확보
- 두경부암·비인두암 관련 진행 중 시험(리포솜 제형 포함)의 결과 추적

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: mitoxantrone prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1634528a-30c5-4309-acc8-4c0293ae14ae) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

