---
layout: default
title: Tenofovir Disoproxil Phosphate
parent: 모델 예측만 (L5)
nav_order: 998
evidence_level: L5
indication_count: 4
drugbank_id: DB00300
monitor_inn: "Tenofovir disoproxil"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
last_modified_at: 2026-12-20
description: "Tenofovir Disoproxil Phosphate: 예측 신규 적응증 원숭이 면역결핍 바이러스 감염 (simian immunodeficiency virus infection) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Tenofovir Disoproxil Phosphate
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

## Tenofovir Disoproxil Phosphate: 원숭이 면역결핍 바이러스 감염 (simian immunodeficiency virus infection)
{: .text-alpha }

## 한 문장 요약

Tenofovir disoproxil phosphate는 세포 내에서 tenofovir 이인산으로 전환되어 바이러스 DNA 사슬 신장을 종결시키는 핵산 역전사효소 억제제입니다.
TxGNN 모델은 **원숭이 면역결핍 바이러스 감염(simian immunodeficiency virus infection)**에 효과가 있을 수 있다고 예측하며, 임상시험은 없고 주로 마카크 등 동물을 대상으로 한 **문헌 20편**이 이 방향을 지지합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201708448/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706564/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201902189/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201802720/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706562/EE);  |
| 예측 신규 적응증 | 원숭이 면역결핍 바이러스 감염 (simian immunodeficiency virus infection) |
| TxGNN 예측 점수 | 0.9995 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부일 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터(DrugBank)가 수집되지 않았습니다. 알려진 정보에 따르면 tenofovir disoproxil은 핵산 역전사효소 억제제 계열로, 세포 내에서 활성형인 tenofovir 이인산으로 전환되어 바이러스 DNA 합성을 중단시킵니다.

SIV는 HIV와 가까운 렌티바이러스이며 동일한 역전사 기전을 사용하므로 기전상 생물학적 근거는 강합니다. 마카크 노출 전 예방 연구, 마카크 항레트로바이러스 치료 연구, 사육 침팬지의 SIVcpz 유발 면역결핍 치료 사례 등이 이를 뒷받침합니다.

다만 SIV는 주로 HIV 연구용 동물 모델에서 쓰이는 동물 감염병입니다. 따라서 사람을 대상으로 한 독립적인 재창출 기회라기보다 연구 및 전임상 번역 모델로서의 가치가 큽니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

모두 전임상(동물) 연구, 리뷰 또는 관련 보고이며, 사람 대상 SIV 연구는 아닙니다. 선별한 10편은 다음과 같습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [26743846](https://pubmed.ncbi.nlm.nih.gov/26743846/) | 2016 | 전임상(비인간 영장류) | J Infect Dis | 클라미디아·트리코모나스 동반 감염 마카크에서도 emtricitabine/TDF가 질내 SHIV 감염을 예방 |
| [16960777](https://pubmed.ncbi.nlm.nih.gov/16960777/) | 2006 | 전임상(비인간 영장류) | J Infect Dis | 반복 바이러스 노출 시 TDF 화학예방이 SHIV 감염에 부분적 보호 효과 |
| [24914761](https://pubmed.ncbi.nlm.nih.gov/24914761/) | 2014 | 전임상(비인간 영장류) | AIDS Res Hum Retroviruses | HIV 백신과 부분 보호 경구 PrEP 병용이 마카크의 SHIV 감염을 예방 |
| [20497048](https://pubmed.ncbi.nlm.nih.gov/20497048/) | 2010 | 전임상(비인간 영장류) | J Infect Dis | HAART 치료 SIV 감염 마카크에서 중추신경계 바이러스 복제와 염증 감소, 바이러스 DNA는 잔존 |
| [28576126](https://pubmed.ncbi.nlm.nih.gov/28576126/) | 2017 | 증례 보고 | Retrovirology | 사육 서부 침팬지의 SIVcpz 유발 면역결핍에 대한 효과적 치료 |
| [39559349](https://pubmed.ncbi.nlm.nih.gov/39559349/) | 2024 | 전임상(인간화 마우스) | Front Immunol | SIV와 HIV 모두에 대한 항바이러스 전략을 시험할 수 있는 이중 목적 모델 |
| [22964889](https://pubmed.ncbi.nlm.nih.gov/22964889/) | 2012 | 리뷰 | Curr Opin HIV AIDS | 항레트로바이러스 예방의 동물 모델에서 얻은 교훈과 향후 전임상 PrEP 연구 방향 |
| [22067069](https://pubmed.ncbi.nlm.nih.gov/22067069/) | 2012 | 리뷰 | Biochem Pharmacol | TDF 및 TDF/FTC가 PrEP 병용요법의 핵심 구성 요소임을 정리 |
| [20371467](https://pubmed.ncbi.nlm.nih.gov/20371467/) | 2010 | 전임상(마카크) | Sci Transl Med | 간헐적 경구 Truvada가 마카크의 직장 SHIV 감염을 방지 |
| [12404171](https://pubmed.ncbi.nlm.nih.gov/12404171/) | 2002 | 전임상(영아 마카크) | J Infect Dis | 저용량 TDF 국소(경구) 투여로 영아 마카크의 반복 SIV 노출에 대한 보호 효과를 평가 |

## 한국 시판 정보

허가 목록은 일부일 수 있으며, 허가 적응증 텍스트는 문서 링크만 제공되어 요약하지 않았습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201706549 | 테포비어정(테노포비르디소프록실인산염) | 연한 파란색의 타원형 모양의 필름코팅정 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706549/EE) | 유효 |
| 201706551 | 테노원정(테노포비르디소프록실) | 연한 파란색의 아몬드 모양의 필름코팅정 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706551/EE) | 유효 |
| 201706556 | 프리어드정(테노포비르디소프록실) | 연한 파란색의 아몬드 모양의 필름코팅정 | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706556/EE) | 유효 |
| 201706560 | 리노페드정(테노포비르디소프록실) | 연한 파란색의 아몬드 모양의 필름코팅정 | 삼일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706560/EE) | 유효 |
| 201706562 | 비리헤파정(테노포비르디소프록실) | 연한 파란색의 아몬드 모양의 필름코팅정 | (주)대웅제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706562/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 예측을 직접 다룬 임상시험은 없고, 근거는 마카크 등 동물 연구와 리뷰에 한정되어 근거 수준은 L5입니다. SIV는 동물 감염병으로 HIV 연구의 모델 성격이 강해 사람 대상 신규 재창출 기회로 보기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기) 및 작용 기전 데이터 확보
- SIV 자체에 대한 직접 연구와 연구 모델로서의 활용 목적 명확화
- 이 예측을 개발 방향으로 둘지에 대한 별도 타당성 검토
## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

