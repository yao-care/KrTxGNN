---
layout: default
title: Tobramycin Sulfate
parent: 모델 예측만 (L5)
nav_order: 1022
evidence_level: L5
indication_count: 10
drugbank_id: DB00684
monitor_inn: "Tobramycin"
predicted_indications: ["exposure keratitis", "non-human animal disease", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "epidemic keratoconjunctivitis"]
last_modified_at: 2026-12-20
description: "Tobramycin Sulfate: 예측 신규 적응증 노출성 각막염 (exposure keratitis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Tobramycin Sulfate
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

## Tobramycin Sulfate: 노출성 각막염 (exposure keratitis)
{: .text-alpha }

## 한 문장 요약

Tobramycin Sulfate는 아미노글리코사이드 계열 항생제로, 녹농균과 포도상구균 같은 세균 감염에 사용됩니다.
TxGNN 모델은 **노출성 각막염(exposure keratitis)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험이나 문헌은 없습니다.
현재 확인된 **임상시험은 0건**이며, 간접적인 **문헌 8편**(세균성 각막염, 각막 상피 독성 등)만 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201803990/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403504/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200401647/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201504139/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199904140/EE);  |
| 예측 신규 적응증 | 노출성 각막염 (exposure keratitis) |
| TxGNN 예측 점수 | 0.9993 |
| 근거 수준 | L5 |
| 한국 시판 현황 | ✓ 시판 중 |
| 허가증 수 | 최소 20건 (목록이 일부일 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Tobramycin Sulfate 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “토브라마이신은 아미노글리코사이드계 항균제이다. […] 토브라마이신은 Streptomyces tenebrarius가 생산하는 아미노글리코사이드계 항균제이다. 이 약은 주로 단백질 합성을 교란하여 세포막 투과성의 변화, 세포 외피의 점진적 파괴, 그리고 궁극적인 세포 사멸을 초래함으로써 작용한다.” 영어 원문: "Tobramycin is an aminoglycoside antibacterial. […] Tobramycin is an aminoglycoside antibacterial produced by Streptomyces tenebrarius. It acts primarily by disrupting protein synthesis leading to altered cell membrane permeability, progressive disruption of the cell envelope, and eventual cell death." ([DailyMed: Tobi Podhaler (tobramycin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4b5bb1f-e158-4ac1-9c35-e98a416c743a), 버전 2026-04-15; 확인일 2026-12-20). 알려진 정보에 따르면 tobramycin은 녹농균(Pseudomonas)과 포도상구균(Staphylococcus)에 활성이 있는 국소 아미노글리코사이드 항생제이며, 이 균들은 세균성 각막염의 흔한 원인균입니다.

노출성 각막염은 눈꺼풀이 완전히 닫히지 않아 각막 표면이 건조해지는 질환으로, 이차 세균 감염으로 이어질 수 있습니다. 이 경우 항균제 예방 또는 치료가 기전상 가능성이 있습니다.

다만 검색된 문헌은 모두 간접적입니다. 세균성 각막염 증례, 항생제 감수성 연구, 아미노글리코사이드의 각막 상피 세포독성 in vitro 연구가 대부분이며, 노출성 각막염 자체를 다룬 연구는 없습니다. 손상된 안구 표면에서는 각막 상피 독성이 오히려 안전성 우려가 될 수 있습니다. 직접 연구가 없으므로 근거 수준은 L5로 판정합니다.

## 문헌 근거

노출성 각막염을 직접 다룬 문헌은 없으며, 아래는 관련 질환 및 기전에 대한 간접 근거입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [42842711](https://pubmed.ncbi.nlm.nih.gov/42842711/) | 2026 | 코호트 | Cornea | MRSA와 MSSA 황색포도상구균 각막염의 임상 특성, 감수성, 치료 양상 및 결과 비교 |
| [2707046](https://pubmed.ncbi.nlm.nih.gov/2707046/) | 1989 | in vitro | Current Eye Research | 토끼 각막 상피세포에서 네오마이신, 겐타마이신, 토브라마이신, 아미카신의 세포독성 평가 |
| [17228760](https://pubmed.ncbi.nlm.nih.gov/17228760/) | 2006 | in vitro | Nippon Ganka Gakkai Zasshi | 일본 감염성 각막염 분리균에 대한 점안 항생제의 최소억제농도 및 항생제 후 효과 비교 |
| [12861116](https://pubmed.ncbi.nlm.nih.gov/12861116/) | 2003 | 증례 보고 | Eye & Contact Lens | 굴절교정각막절제술 후 발생한 양안 MRSA 각막염 |
| [11581057](https://pubmed.ncbi.nlm.nih.gov/11581057/) | 2001 | 증례 보고 | Ophthalmology | 콘택트렌즈 착용과 관련된 Bacillus cereus 각막염 |
| [34987857](https://pubmed.ncbi.nlm.nih.gov/34987857/) | 2021 | 증례 보고 | Oxford Medical Case Reports | 눈을 감지 못하는 환자에서 발생한 다제내성 Shewanella algae 세균성 각막염 |
| [14574976](https://pubmed.ncbi.nlm.nih.gov/14574976/) | 2003 | 증례 보고 | Yan Ke Xue Bao | 그레이브스 안병증에서 나타난 드문 각막 델렌 |
| [42358321](https://pubmed.ncbi.nlm.nih.gov/42358321/) | 2026 | in vitro (수의학) | Frontiers in Veterinary Science | 개의 안구 세균에서 플루오로메톨론이 항생제 감수성에 미치는 in vitro 영향 |

## 한국 시판 정보

확인된 허가 목록은 일부일 수 있습니다(최소 20건 중 20건 표시). 아래는 주요 5건이며, 허가 적응증 본문은 데이터에 기재되어 있지 않고 허가사항 문서 링크만 제공됩니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199100322 | 트로나점안액(토브라마이신)(수출명:국제트로나점안액,비제토신점안액) | 무색내지 미황색의 점안액 | 국제약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199100322/EE) | 유효 |
| 199300663 | 토브라주100밀리그램(토브라마이신) | 무색 투명한 액체의 바이알 주사제 | (주)대웅제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199300663/EE) | 유효 |
| 199400547 | 오큐라신점안액(토브라마이신)(수출명: OcuRacin 오큐라신, BeeOcuRacin 비오큐라신, Samitot 사미토트) | 무색 내지 연한노란색의 수용성 점안액 | 삼일제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199400547/EE) | 유효 |
| 199402224 | 오클점안액(토브라마이신) | 무색 내지 미황색의 점안액 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199402224/EE) | 유효 |
| 199904140 | 대한뉴팜황산토브라마이신주(수출용) | 무색 투명한 액체가 들어있는 앰플주사제 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199904140/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

문헌상 참고할 점: 아미노글리코사이드는 in vitro에서 각막 상피세포 독성이 보고되어 있어, 이미 손상된 안구 표면에서는 주의가 필요할 수 있습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
노출성 각막염을 직접 연구한 임상시험이나 문헌이 없고, 간접 근거만 있어 근거 수준은 L5입니다. 기전상 가능성은 있으나 각막 상피 독성 우려가 있어 현재 단계에서 진행을 권하기 어렵습니다.

**진행하려면 필요한 것:**
- 노출성 각막염에서 tobramycin의 예방 또는 치료 효과를 직접 평가한 임상 또는 전임상 연구
- 손상된 각막 상피에서의 국소 안전성 평가
- 허가사항(경고, 금기)의 확인 및 정리
- 작용 기전(MOA) 데이터 보완

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Tobi Podhaler (tobramycin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4b5bb1f-e158-4ac1-9c35-e98a416c743a) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Tobi Podhaler (tobramycin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4b5bb1f-e158-4ac1-9c35-e98a416c743a) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

