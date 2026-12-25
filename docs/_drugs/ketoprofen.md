---
layout: default
title: Ketoprofen
parent: 모델 예측만 (L5)
nav_order: 449
evidence_level: L5
indication_count: 9
monitor_inn: "Ketoprofen"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "pseudoachondroplasia", "WHIM syndrome", "juvenile arthritis due to defect in LACC1"]
last_modified_at: 2026-11-24
description: "Ketoprofen: 예측 신규 적응증 말단중간형 이형성증, Hunter-Thompson형 (근거 수준 L5). 기존 적응증: 퇴행성관절염(골관절염), 어깨관절주위염, 건·건초염, 건주위염, 상완골상과염(테니스 엘보우 등), 근육통…"
---

# Ketoprofen
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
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

## Ketoprofen: 퇴행성관절염 등 근골격계 통증·염증에서 말단중간이형성증 헌터-톰슨형으로
{: .text-alpha }

## 한 문장 요약

Ketoprofen은 비스테로이드성 소염진통제(NSAID)로, 한국에서 퇴행성관절염, 어깨관절주위염, 건·건초염, 근육통, 외상 후 종창·통증의 진통·소염에 허가되어 있습니다.
TxGNN 모델은 **말단중간형 이형성증, Hunter-Thompson형(acromesomelic dysplasia, Hunter-Thompson type)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험은 0건, 문헌도 0건**입니다.
따라서 현재는 모델 예측만 있는 단계(L5)입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 퇴행성관절염(골관절염), 어깨관절주위염, 건·건초염, 건주위염, 상완골상과염(테니스 엘보우 등), 근육통, 외상 후 종창·동통의 진통·소염 |
| 예측 신규 적응증 | 말단중간형 이형성증, Hunter-Thompson형 |
| TxGNN 예측 점수 | 0.9998 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 18건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ketoprofen 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “항염 모델에서 케토프로펜은 프로스타글란딘 및 류코트리엔 합성에 대한 억제 효과, 항브라디키닌 활성, 그리고 리소좀 막 안정화 작용을 갖는 것으로 나타났다. 그러나 그 작용 방식은 다른 비스테로이드성 소염진통제와 마찬가지로 완전히 밝혀지지 않았다.” 영어 원문: "In anti-inflammatory models ketoprofen has been shown to have inhibitory effects on prostaglandin and leukotriene synthesis, to have antibradykinin activity, as well as to have lysosomal membrane-stabilizing action. However, its mode of action, like that of other non-steroidal anti-inflammatory drugs, is not fully understood." ([DailyMed: Orudis (ketoprofen) prescribing information, Allegis Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=47d0b808-7142-c7a9-e063-6394a90a6e0d), 버전 2026-01-07; 확인일 2026-11-19). 일반적으로 Ketoprofen은 COX-1/COX-2를 억제하여 프로스타글란딘 합성을 줄이는 소염진통제로 알려져 있으며, 한국 허가 적응증도 이 소염·진통 작용에 기반합니다.

예측된 질환은 CDMP1/GDF5 기능상실로 생기는 희귀 골격 이형성증으로, 뼈 성장 신호 이상이 본질입니다. COX 억제가 이 발달 결함을 교정할 기전적 근거는 확인되지 않습니다. 기껏해야 근골격계 통증에 대한 대증적 진통 효과를 기대할 수 있는 정도입니다. 높은 점수는 TxGNN 모델(딥러닝)이 산출한 값으로, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다.

같은 상위 예측군(2~7위)도 대부분 희귀 골격·발달 이상 질환(brachyolmia, pseudoachondroplasia 등)입니다. 이 중 LACC1 결손에 의한 소아 관절염(9위)과 pseudoachondroplasia(7위)는 허가 적응증인 관절염 통증과 간접적으로 겹치지만, 이 역시 대증 치료 가설에 그칩니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

확인된 허가는 최소 20건이며, 목록은 일부일 수 있습니다. 아래는 주요 5건입니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199201803 | 케바논겔(케토프로펜) | 전질이 고른 투명한 겔 | 대화제약(주) | — | 유효 |
| 201706431 | 제일케토파워카타플라스마(케토프로펜) | 연한 분홍색 또는 분홍색의 점착성 고체를 부직포 위에 도포하고 뒷면에 밀… | 제일헬스사이언스(주) | — | 유효 |
| 200002439 | 케바논첩부제(케토프로펜)(수출명:PlasterJoint,PolyArtritoPlast,KEPAX) | 내수용(S-Type), 수출용①(S-Type), 수출용③(S-Type):… | 대화제약(주) | — | 유효 |
| 199400367 | 케노펜겔(케토프로펜) | 무색의 투명한 겔제 | 일동제약(주) | — | 유효 |
| 198801250 | 부광케토프로펜주100밀리그램 | 갈색의 유리앰플 주사제 | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198801250/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-ketoprofen-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ketoprofen의 자료에는 허가 20건이 있고, 그중 18건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M051464]케토프로펜 | 18 |
| 업체 | 대화제약(주) | 3 |
| 업체 | 제일헬스사이언스(주) | 3 |
| 업체 | 신신제약(주) | 1 |
| 업체 | 제이더블유중외제약(주) | 1 |
| 업체 | (주)재우스팜 | 1 |
| 업체 | 그 밖에 9종 | 9 |
| 제형 구성 | 단일제 | 18 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 18건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ketoprofen-1 -->

## 안전성 고려사항

- **약물 상호작용**: 조회 결과 총 100건이 확인되었으며, 이 중 일부는 다음과 같습니다.
  - 중등도: Acetylsalicylic acid, Hydrocortisone, Dexamethasone, Betamethasone, Triamcinolone, Budesonide, Metformin, Glimepiride, Chlorpropamide, Mesalazine, Balsalazide, Naltrexone, Potassium citrate, Potassium bicarbonate 등
  - 경미: Famotidine, Ranitidine, Cimetidine, Linaclotide

경고·금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 질환에 대한 임상시험과 문헌이 전혀 없고, COX 억제와 GDF5 결손 골 발달 이상을 잇는 기전적 근거도 확인되지 않습니다. 모델 점수만으로는 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- Ketoprofen의 작용 기전 데이터 확보
- 예측 질환에 대한 전임상·임상 연구 또는 문헌 근거
- 허가사항(경고·금기) 확인 및 안전성 검토
- 현실적인 목표 설정: 질병 조절이 아닌 대증적 통증 완화(예: 이차성 관절 통증)로 가설을 한정하고, 이 경우 제형·투여 경로 적합성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Orudis (ketoprofen) prescribing information, Allegis Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=47d0b808-7142-c7a9-e063-6394a90a6e0d) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 18건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

