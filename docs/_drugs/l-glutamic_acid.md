---
layout: default
title: L-Glutamic Acid
parent: 모델 예측만 (L5)
nav_order: 596
evidence_level: L5
indication_count: 4
drugbank_id: DB00142
monitor_inn: "Glutamic acid"
predicted_indications: ["postmenopausal osteoporosis", "pregnancy associated osteoporosis", "primary hereditary glaucoma", "gastroparesis (disease)"]
last_modified_at: 2026-12-20
description: "L-Glutamic Acid: 예측 신규 적응증 폐경 후 골다공증 (postmenopausal osteoporosis) (근거 수준 L5). 기존 적응증: 이 약은 전립선비대에 의한 배뇨곤란, 잔뇨 및 잔뇨감, 빈뇨에 사용합니다"
---

# L-Glutamic Acid
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## L-Glutamic Acid: 폐경 후 골다공증 (postmenopausal osteoporosis)
{: .text-alpha }

## 한 문장 요약

L-글루탐산은 체내에 널리 존재하는 아미노산 성분으로, 한국에서는 주로 복합제 형태로 허가되어 있습니다.
TxGNN 모델은 **폐경 후 골다공증(postmenopausal osteoporosis)**에 효과가 있을 수 있다고 예측합니다.
다만 관련 임상시험은 **0건**이고, 검토된 **문헌 10편** 중 L-글루탐산 자체를 이 질환에서 평가한 연구는 없어 근거는 모델 예측 수준입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 전립선비대에 의한 배뇨곤란, 잔뇨 및 잔뇨감, 빈뇨에 사용합니다.; 이 약은 전립선 비대에 의한 배뇨(소변을 눔)곤란 또는 잔뇨 및 잔뇨감, 빈뇨에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202400081/EE); 이 약은 전립선비대에 의한 배뇨(소변을 눔)곤란 · 잔뇨 및 잔뇨감 · 빈뇨에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202300631/EE); https://nedrug.mfds.go.kr/pbp/cm |
| 예측 신규 적응증 | 폐경 후 골다공증 (postmenopausal osteoporosis) |
| TxGNN 예측 점수 | 0.9934 |
| 근거 수준 | L5 |
| 한국 시판 현황 | ✓ 시판 중 (유효 허가는 모두 복합제) |
| 허가증 수 | 최소 20건 (목록은 일부일 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 없습니다. 알려진 정보에 따르면 글루탐산 신호(NMDA/AMPA 수용체, 글루탐산 수송체)는 뼈를 만드는 골아세포와 뼈를 흡수하는 파골세포에도 존재하며, 뼈 재형성을 조절할 가능성이 있습니다. 다만 이 연결 고리는 간접적이고 약합니다.

직접적인 근거는 난소절제 생쥐 연구(PMID 26144993) 한 편뿐입니다. 이 연구에서 글루탐산은 에스트로겐 결핍으로 생긴 폐경 유사 증상을 완화했습니다. 다만 평가 대상이 골다공증이 아니라 폐경 유사 증상이었고, 동물 실험입니다.

검색된 나머지 문헌은 비타민 K·D, VKORC1 유전자 다형성, 뼈 표적 고분자 소포체, 폴리감마글루탐산의 칼슘 흡수 등을 다룹니다. 이들은 "글루탐산"이라는 용어나 감마카르복실화 과정을 공유할 뿐, L-글루탐산을 골다공증 치료제로 평가한 연구가 아닙니다. 따라서 0.9934라는 높은 TxGNN 점수는 계산에 의한 예측값이며 임상 자료로 뒷받침되지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [19172219](https://pubmed.ncbi.nlm.nih.gov/19172219/) | 2009 | 무작위 배정 전향 연구 | Journal of Bone and Mineral Metabolism | 폐경 후 골다공증 환자 109명에서 메나테트레논(비타민 K2) 6개월 투여 시 오스테오칼신 감마카르복실화 증가. L-글루탐산 연구는 아님 |
| [14529146](https://pubmed.ncbi.nlm.nih.gov/14529146/) | 2003 | 리뷰 | The Keio Journal of Medicine | 폐경 후 골다공증에서 비타민 D3·K2 치료 검토. 글루탐산 자체는 평가 대상 아님 |
| [14584089](https://pubmed.ncbi.nlm.nih.gov/14584089/) | 2003 | 리뷰 | Yonsei Medical Journal | 비타민 K2와 비스포스포네이트 병용 치료 검토. 글루탐산 자체는 평가 대상 아님 |
| [11668761](https://pubmed.ncbi.nlm.nih.gov/11668761/) | 2001 | 리뷰 | Tidsskrift for den Norske Laegeforening | 노르웨이 식이의 비타민 K와 골다공증 관련 문헌 요약 (간접 근거) |
| [26144993](https://pubmed.ncbi.nlm.nih.gov/26144993/) | 2015 | 동물 연구 | Nutrition Research | 난소절제 생쥐에서 글루탐산이 에스트로겐 결핍성 폐경 유사 증상을 완화 |
| [18187428](https://pubmed.ncbi.nlm.nih.gov/18187428/) | 2007 | 소규모 인체 생리 연구 | Journal of the American College of Nutrition | 폐경 후 여성에서 폴리감마글루탐산의 급성 칼슘 흡수 효과 (다른 화합물) |
| [34529430](https://pubmed.ncbi.nlm.nih.gov/34529430/) | 2021 | 전임상 약물 전달 연구 | Nano Letters | 글루탐산 기반 고분자 소포체를 이용한 뼈 표적 에스트라디올 전달 (간접 근거) |
| [29437025](https://pubmed.ncbi.nlm.nih.gov/29437025/) | 2018 | 유전자 연관 연구 | Endocrine, Metabolic & Immune Disorders Drug Targets | 폐경 후 여성에서 VKORC1 -1639G>A 다형성과 골다공증의 연관성 (간접 근거) |
| [40950804](https://pubmed.ncbi.nlm.nih.gov/40950804/) | 2025 | 코호트·대사체 연관 연구 | Journal of Diabetes and Metabolic Disorders | 이란 고령자에서 혈청 아미노산 프로파일, 노화, 성호르몬의 연관성 |
| [18414001](https://pubmed.ncbi.nlm.nih.gov/18414001/) | 2008 | 유전·기능 연구 | Molecules and Cells | 한국 골다공증 여성에서 SLC22A11(hOAT4) 단일염기다형성 확인 (간접 근거) |

## 한국 시판 정보

한국 허가증은 모두 복합제입니다. 이 목록은 단일 성분 L-글루탐산의 허가나 시판 상태를 나타내지 않으며, 전체 목록 중 일부일 수 있습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198400178 | 푸로아민주 | 무색투명한 액이 무색투명한 바이알에 든 주사제 | 한올바이오파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198400178/EE) | 유효 |
| 198700578 | 영진인트라푸신10%주 | 무색 투명한 유리병에 든 무색-미황색의 약액으로 수액용 고무 마개를 한… | 영진약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198700578/EE) | 유효 |
| 198900130 | 포텐아민주 | 이약은 백색-미황색의 투명한 액체가 충진된주사제임. | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900130/EE) | 유효 |
| 199100441 | 한올아미닉주 | 무색투명한 액이 무색투명한 유리바이알에 든 주사제 | 한올바이오파마(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199100441/EE) | 유효 |
| 199300320 | 크레타민주 | 이 약은 무색 내지 미황색의 투명한 약액이 폴리프로필렌제 수성주사제용기에… | 제이더블유중외제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199300320/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
폐경 후 골다공증에 대한 TxGNN 점수는 높지만(0.9934), 임상시험이 없고 L-글루탐산 자체를 이 질환에서 평가한 문헌도 없어 근거 수준은 L5입니다. 기전적 연결도 간접적이며 동물 실험 한 편에 그칩니다.

**진행하려면 필요한 것:**
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 허가사항의 경고·금기 정보 확보 (안전성 1차 검토에 필요)
- 골아세포·파골세포에서의 글루탐산 작용을 확인하는 전임상 연구와, 골다공증 동물 모델에서의 효능 검증
- 전임상 결과가 긍정적일 경우에 한해 소규모 탐색적 임상시험 설계 검토
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

