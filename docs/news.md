---
layout: default
title: 건강 뉴스
nav_order: 30
permalink: /news/
has_children: true
description: "KrTxGNN의 의약품과 예측 적응증에 관한 건강 뉴스를 자동으로 모았습니다"
---

# 건강 뉴스

<div class="key-takeaway">
KrTxGNN의 의약품과 예측 적응증에 관한 건강 뉴스를 자동으로 모았습니다. 각 페이지는 의약품 보고서로 연결되며 뉴스가 연결된 근거를 보여줍니다.
</div>

---

## 전체 뉴스

{% assign items = site.news | where_exp: "n", "n.layout != 'id_redirect'" | sort: 'title' %}
{% if items.size == 0 %}
아직 관련 뉴스가 없습니다.
{% else %}
{% for item in items %}- [{{ item.title }}]({{ item.url | relative_url }})
{% endfor %}
{% endif %}

---

<div class="disclaimer">
<strong>면책 조항</strong><br>
이 페이지의 뉴스는 시스템이 자동으로 수집한 것으로 연구 참고용일 뿐이며 의학적 조언을 구성하지 않습니다.
</div>
