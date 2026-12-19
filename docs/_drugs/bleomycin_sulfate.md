---
layout: default
title: Bleomycin Sulfate
parent: 모델 예측만 (L5)
nav_order: 158
evidence_level: L5
indication_count: 5
drugbank_id: DB00290
monitor_inn: "Bleomycin"
predicted_indications: ["cauda equina neoplasm", "adult astrocytic tumour", "primary pulmonary lymphoma", "pulmonary blastoma", "well-differentiated fetal adenocarcinoma of the lung"]
last_modified_at: 2026-12-19
description: "Bleomycin Sulfate: 예측 신규 적응증 마미신경 종양 (cauda equina neoplasm) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Bleomycin Sulfate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Bleomycin Sulfate: 마미신경 종양 (cauda equina neoplasm)
{: .text-alpha }

## 한 문장 요약

Bleomycin Sulfate는 DNA 가닥을 끊어 세포를 손상시키는 세포독성 당 펩타이드 계열 항종양제입니다.
TxGNN 모델은 **마미신경 종양(cauda equina neoplasm)**에 효과가 있을 수 있다고 예측하지만, 현재 **임상시험 등록은 0건**이며 간접적인 **문헌 1편**만 있어 근거는 매우 제한적입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199801568/EE) |
| 예측 신규 적응증 | 마미신경 종양 (cauda equina neoplasm) |
| TxGNN 예측 점수 | 0.9930 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 허가는 되었으나 시판되지 않음 (수출용 허가만 있음) |
| 허가증 수 | 1건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 Bleomycin은 DNA 가닥 절단을 일으키는 세포독성 약물이며, 생식세포종 등에서 백금 계열 약물과 함께 쓰는 병용 화학요법 처방의 구성 성분으로 사용되어 왔습니다.

이번 예측과 연결되는 문헌은 1편뿐입니다. 이 문헌은 1차 화학요법(카보플라틴, 에토포사이드, 블레오마이신) 후 재발한 중추신경계 생식세포종에서 방사선 치료의 구제 효과를 후향적으로 평가한 연구입니다. 마미신경 종양은 주로 상의세포종 등 원발성 척수 종양이어서 생식세포종과는 다른 질환이므로, 이 연결은 종양 유형 간 외삽에 의존한 간접적인 것입니다. 높은 TxGNN 점수는 계산상의 예측값일 뿐 임상적 근거가 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [9440744](https://pubmed.ncbi.nlm.nih.gov/9440744/) | 1998 | 코호트 (후향적) | Journal of Clinical Oncology | 카보플라틴·에토포사이드·블레오마이신 1차 화학요법 후 재발한 중추신경계 생식세포종에서 방사선 치료의 구제 효과 평가. 마미신경 종양을 직접 다룬 연구는 아님 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199801568 | 브로이신에스주(블레오마이신황산염)(수출용)(수출명:BLEONCOforInj.,Bleonco-S15I.U.forInj.,BLEOCINforinj.… | 흰색의 동결건조 분말이 든 바이알과 투명한 용액이 든 앰플 | 한국유나이티드제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199801568/EE) | 유효 |

<!-- licenses:end -->

수출용 허가 1건만 확인되며, 국내 시판 허가는 없습니다.

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (DNA 가닥 절단 당 펩타이드 계열) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요 (이 약은 폐독성이 알려져 있어 폐기능 모니터링이 중요) |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
마미신경 종양을 직접 연구한 임상시험이나 문헌이 없고, 연결된 1편은 중추신경계 생식세포종에 관한 후향적 연구라 근거 수준은 L5입니다. TxGNN 점수가 높아도 이는 모델 예측일 뿐이며, 허가사항의 안전성 정보도 아직 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 마미신경 종양(상의세포종 등)에서 블레오마이신의 효능을 직접 평가한 전임상 또는 임상 근거
- 상세한 약물 작용 기전(MOA) 데이터
- 허가사항(경고·금기) 확보 및 안전성 검토
- 척수·신경계 종양에서의 투여 경로와 용량에 대한 검토
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

