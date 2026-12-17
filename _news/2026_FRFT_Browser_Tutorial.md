---
layout: post
title: "FRFT in the browser + an interactive tutorial"
date: 2026-05-14 12:00:00-0400
inline: false
---

To make the fractional Fourier transform easier to explore, Esteban Gutiérrez and I ported it to WebAssembly and built a set of interactive widgets that run directly in the browser.
We also wrote an interactive tutorial on sound synthesis with the FRFT, built with these widgets.

{% assign tutorial = site.posts | where: "title", "Synthesis Using Fractional Fourier Transform (FRFT)" | first %}
{% if tutorial %}
  {% include display_post_card.html doc=tutorial %}
{% endif %}

{% assign project = site.posts | where: "title", "FRFT in the Browser" | first %}
{% if project %}
  {% include display_post_card.html doc=project %}
{% endif %}
