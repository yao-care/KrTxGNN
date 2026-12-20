---
layout: default
title: L-Arginine
parent: 모델 예측만 (L5)
nav_order: 592
evidence_level: L5
indication_count: 1
drugbank_id: DB00125
monitor_inn: "Arginine"
predicted_indications: ["gastroparesis (disease)"]
last_modified_at: 2026-12-20
description: "L-Arginine: 예측 신규 적응증 위마비 (gastroparesis (disease)) (근거 수준 L5). 기존 적응증: 이 약은 간질환의 보조 치료에 사용합니다"
---

# L-Arginine
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## L-Arginine: 위마비 (gastroparesis (disease))
{: .text-alpha }

## 한 문장 요약

L-Arginine은 산화질소(NO) 합성의 기질이 되는 아미노산 성분입니다.
TxGNN 모델은 **위마비(gastroparesis)**에 효과가 있을 수 있다고 예측합니다.
다만 현재 이 질환을 직접 연구한 임상시험은 없고, 문헌 9편도 모두 동물 실험이나 간접 연구여서 근거는 모델 예측 수준에 머물러 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 간질환의 보조 치료에 사용합니다.; 이 약은 간기능장애에 의한 소화불량의 보조 치료에 사용합니다.; [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200931/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197700052/EE) |
| 예측 신규 적응증 | 위마비 (gastroparesis (disease)) |
| TxGNN 예측 점수 | 0.9942 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 |
| 허가증 수 | 20건 이상 (목록이 일부만 표시되었을 수 있음) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 L-Arginine 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “R-Gene ® 10을 정맥 주입하면 뇌하수체 기능이 정상인 피험자에서 혈장 중 인간 성장호르몬(HGH) 농도가 현저히 상승하는 경우가 많다. 이러한 상승은 이 기능이 손상된 환자에서는 대개 감소되거나 나타나지 않는다.” 영어 원문: "Intravenous infusion of R-Gene ® 10 often induces a pronounced rise in the plasma level of human growth hormone (HGH) in subjects with intact pituitary function. This rise is usually diminished or absent in patients with impairment of this function." ([DailyMed: R-Gene (arginine hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6accf33f-9841-4327-8923-93c42020ef12), 버전 2024-04-02; 확인일 2026-12-20). 다만 L-Arginine은 신경형 산화질소 합성효소(nNOS)의 기질로 알려져 있습니다. 이 경로로 만들어지는 NO는 위 이완(gastric accommodation)과 유문부 괄약근 기능에 중요한 역할을 합니다.

위마비, 특히 당뇨성 위마비에서는 nNOS 신경 소실과 NO 신호 이상이 특징으로 보고됩니다. 따라서 기질인 L-아르기닌이 부족하면 위 운동이 저하될 수 있다는 가설이 가능합니다. 마우스 연구(PMID 25057793)에서는 글루코코르티코이드가 L-아르기닌 고갈을 통해 위마비를 유발한다고 보고했습니다.

그러나 이 근거는 동물 실험뿐이며, 높은 TxGNN 점수는 컴퓨터 예측일 뿐 임상적 근거가 아닙니다. L-아르기닌을 보충하면 위마비가 개선된다는 사람 대상 데이터는 확인되지 않았습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [25057793](https://pubmed.ncbi.nlm.nih.gov/25057793/) | 2014 | 전임상(마우스) | Endocrinology | 글루코코르티코이드가 L-아르기닌 고갈을 통해 마우스에서 위마비를 유발 |
| [35380456](https://pubmed.ncbi.nlm.nih.gov/35380456/) | 2022 | 전임상(쥐) | Am J Physiol Gastrointest Liver Physiol | 파킨슨병 모델 쥐에서 유문부 괄약근의 질소성 이완 장애 |
| [18312542](https://pubmed.ncbi.nlm.nih.gov/18312542/) | 2008 | 전임상(쥐) | Neurogastroenterol Motil | 당뇨 BB 쥐의 공장 근층신경병증과 nNOS 발현 특성 |
| [19023028](https://pubmed.ncbi.nlm.nih.gov/19023028/) | 2009 | 전임상(개) | Am J Physiol Gastrointest Liver Physiol | 동기화 위 전기자극이 질소성 경로를 통해 미주신경 절단 후 위 이완 장애를 개선 |
| [31984783](https://pubmed.ncbi.nlm.nih.gov/31984783/) | 2020 | 전임상(쥐) | Am J Physiol Gastrointest Liver Physiol | 천골신경 자극이 쥐의 위 이완을 증가 |
| [21193530](https://pubmed.ncbi.nlm.nih.gov/21193530/) | 2011 | 전임상 | Am J Physiol Gastrointest Liver Physiol | 고혈당에 의한 위 운동 억제는 결절신경절 KATP 채널이 매개 |
| [18322959](https://pubmed.ncbi.nlm.nih.gov/18322959/) | 2008 | 전임상(마우스) | World J Gastroenterol | 위마비 당뇨 마우스에서 그렐린과 GHRP-6의 위 운동 효과 |
| [8194696](https://pubmed.ncbi.nlm.nih.gov/8194696/) | 1994 | 전임상(쥐) | Gastroenterology | 식품 단백질 유발 아나필락시스에서 쥐의 위 운동 반응 |
| [33867519](https://pubmed.ncbi.nlm.nih.gov/33867519/) | 2021 | 증례 보고 | Am J Case Rep | m.3243A>G 보인자에서 생활습관 변화로 혈청 젖산 정상화 (위마비와의 직접 연관성은 낮음) |

## 한국 시판 정보

아래는 확인된 허가 중 일부이며, 전체 목록은 20건 이상으로 일부만 표시될 수 있습니다. 대부분은 복합제 허가이고, 단일 성분 허가는 1건입니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197700052 | 바이타솔주(수출명:CHOONGWAEEVASOLINJ.) | 이 약은 폴리프로필렌제 수성 주사제 용기에 든 무색 내지 미황색의 투명한… | 제이더블유생명과학(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197700052/EE) | 유효 |
| 199302537 | 헤파토스시럽 | 엷은 담갈색의 액체가 들어있는 앰플, 병, 포 및 플라스틱 용기 | 조아제약(주) | — | 유효 |
| 199500495 | 리드판액 | 갈색의 유리 바이알에 든 연한 담갈색의 액제 | 일양약품(주) | — | 유효 |
| 199801343 | 리프레스액 | 갈색의 플라스틱 바이알에 든 연한 담갈색의 액제 | (주)동구바이오제약 | — | 유효 |
| 200002782 | 헬스리바액 | 갈색의 플라스틱 바이알에 든 연한 담갈색의 액제 | (주)테라젠이텍스 | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
위마비를 직접 연구한 임상시험이나 사람 대상 문헌이 없고, 지지 근거가 동물 실험과 모델 예측에 한정되어 근거 수준은 L5입니다. 작용 기전 및 안전성 데이터도 확보되지 않았습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)의 경고 및 금기 정보 확보
- DrugBank 등에서 상세 작용 기전 데이터 확보
- L-아르기닌 보충이 위 배출을 개선하는지 확인하는 전임상 및 소규모 탐색적 임상 연구
- 위마비 환자에서의 용량, 제형(경구/주사) 및 투여 경로 적합성 검토

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: R-Gene (arginine hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6accf33f-9841-4327-8923-93c42020ef12) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: R-Gene (arginine hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6accf33f-9841-4327-8923-93c42020ef12) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

